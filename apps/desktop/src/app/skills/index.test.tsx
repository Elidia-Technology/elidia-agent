import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

const getSkills = vi.fn()
const getToolsets = vi.fn()
const toggleSkill = vi.fn()
const toggleToolset = vi.fn()
const getToolsetConfig = vi.fn()
const selectToolsetProvider = vi.fn()
const searchSkillsHub = vi.fn()
const installSkillFromHub = vi.fn()
const updateSkillsFromHub = vi.fn()
const getActionStatus = vi.fn()

vi.mock('@/elidia', () => ({
  getSkills: () => getSkills(),
  getToolsets: () => getToolsets(),
  toggleSkill: (name: string, enabled: boolean) => toggleSkill(name, enabled),
  toggleToolset: (name: string, enabled: boolean) => toggleToolset(name, enabled),
  getToolsetConfig: (name: string) => getToolsetConfig(name),
  selectToolsetProvider: (toolset: string, provider: string) => selectToolsetProvider(toolset, provider),
  searchSkillsHub: (query: string) => searchSkillsHub(query),
  installSkillFromHub: (identifier: string) => installSkillFromHub(identifier),
  updateSkillsFromHub: () => updateSkillsFromHub(),
  getActionStatus: (name: string) => getActionStatus(name),
  deleteEnvVar: vi.fn(),
  revealEnvVar: vi.fn(),
  setEnvVar: vi.fn()
}))

// Notifications hit nanostores/timers we don't care about here.
vi.mock('@/store/notifications', () => ({
  notify: vi.fn(),
  notifyError: vi.fn()
}))

function toolset(overrides: Record<string, unknown> = {}) {
  return {
    name: 'web',
    label: 'Web Search',
    description: 'web_search, web_extract',
    enabled: true,
    available: true,
    configured: true,
    tools: ['web_search', 'web_extract'],
    ...overrides
  }
}

function skill(overrides: Record<string, unknown> = {}) {
  return {
    name: 'excel-author',
    description: 'Build Excel workbooks.',
    category: 'productivity',
    enabled: true,
    version: '1.2.0',
    tags: ['excel'],
    source: 'local',
    requirements: { status: 'ready', env_vars: [], commands: [], credential_files: [], missing: [] },
    recommended_by: [],
    ...overrides
  }
}

function renderSkills(tab: 'skills' | 'toolsets' | 'discover' = 'toolsets') {
  return import('./index').then(({ SkillsView }) =>
    render(
      <MemoryRouter initialEntries={[`/skills?tab=${tab}`]}>
        <SkillsView />
      </MemoryRouter>
    )
  )
}

beforeEach(() => {
  getSkills.mockResolvedValue([])
  getToolsets.mockResolvedValue([toolset()])
  toggleToolset.mockResolvedValue({ ok: true, name: 'web', enabled: false })
  getToolsetConfig.mockResolvedValue({ has_category: false, active_provider: null, providers: [] })
  searchSkillsHub.mockResolvedValue({ results: [] })
  installSkillFromHub.mockResolvedValue({ ok: true, pid: 1, name: 'skills-install' })
  getActionStatus.mockResolvedValue({ name: 'skills-install', running: false, exit_code: 0, pid: 1, lines: [] })
})

afterEach(() => {
  cleanup()
  vi.clearAllMocks()
})

describe('SkillsView toolset management', () => {
  it('renders a switch for each toolset and toggles it off', async () => {
    await renderSkills()

    const sw = await screen.findByRole('switch', { name: 'Toggle Web Search toolset' })
    expect(sw.getAttribute('aria-checked')).toBe('true')

    fireEvent.click(sw)

    await waitFor(() => expect(toggleToolset).toHaveBeenCalledWith('web', false))
  })

  it('keeps the configured pill alongside the switch', async () => {
    await renderSkills()

    await screen.findByRole('switch', { name: 'Toggle Web Search toolset' })
    expect(screen.getByText('Configured')).toBeTruthy()
  })

  it('expands the provider config panel when the configured pill is clicked', async () => {
    await renderSkills()

    const configureBtn = await screen.findByRole('button', { name: 'Configure Web Search' })
    fireEvent.click(configureBtn)

    await waitFor(() => expect(getToolsetConfig).toHaveBeenCalledWith('web'))
  })
})

describe('SkillsView skill readiness', () => {
  it('flags a skill whose prerequisites are missing and lists them by name', async () => {
    getSkills.mockResolvedValue([
      skill({
        name: 'tenor-gifs',
        requirements: {
          status: 'setup_needed',
          env_vars: [{ name: 'TENOR_API_KEY', optional: false, present: false, help: 'https://developers.google.com/tenor' }],
          commands: [],
          credential_files: [],
          missing: [
            { kind: 'env_var', name: 'TENOR_API_KEY', help: 'https://developers.google.com/tenor' }
          ]
        }
      })
    ])

    await renderSkills('skills')

    const badge = await screen.findByRole('button', { name: 'Needs setup · 1' })
    fireEvent.click(badge)

    expect(await screen.findByText('$TENOR_API_KEY')).toBeTruthy()
    expect(screen.getByText(/environment variable not set/)).toBeTruthy()
    expect(screen.getByText(/values never leave the backend/)).toBeTruthy()
  })

  it('does not flag a ready skill', async () => {
    getSkills.mockResolvedValue([skill()])

    await renderSkills('skills')

    await screen.findByRole('switch', { name: 'Toggle excel-author skill' })
    expect(screen.queryByRole('button', { name: /Needs setup/ })).toBeNull()
  })

  it('filters to skills that need setup', async () => {
    getSkills.mockResolvedValue([
      skill({ name: 'ready-skill' }),
      skill({
        name: 'setup-skill',
        requirements: {
          status: 'setup_needed',
          env_vars: [],
          commands: [{ name: 'memo', present: false }],
          credential_files: [],
          missing: [{ kind: 'command', name: 'memo', help: '' }]
        }
      })
    ])

    await renderSkills('skills')

    fireEvent.click(await screen.findByRole('button', { name: 'Show only skills that need setup' }))
    await waitFor(() => expect(screen.queryByText('ready-skill')).toBeNull())
    expect(screen.getByText('setup-skill')).toBeTruthy()
  })

  it('shows which personas recommend a skill', async () => {
    getSkills.mockResolvedValue([
      skill({ name: 'tally', recommended_by: [{ name: 'accountant', title: 'Accountant' }] })
    ])

    await renderSkills('skills')

    expect(await screen.findByText('Recommended for Accountant')).toBeTruthy()
  })
})

describe('SkillsView discover', () => {
  it('searches the hub and installs a result through the background action', async () => {
    searchSkillsHub.mockResolvedValue({
      results: [
        {
          name: 'tenor-gifs',
          description: 'Find and send GIFs.',
          source: 'github',
          identifier: 'owner/tenor-gifs',
          trust_level: 'community',
          repo: 'owner/repo',
          tags: ['gif']
        }
      ]
    })

    await renderSkills('discover')

    fireEvent.change(screen.getByPlaceholderText(/Search the skills hub/), { target: { value: 'tenor' } })
    fireEvent.click(screen.getByRole('button', { name: 'Search hub' }))

    await waitFor(() => expect(searchSkillsHub).toHaveBeenCalledWith('tenor'))
    const install = await screen.findByRole('button', { name: 'Install tenor-gifs' })
    fireEvent.click(install)

    await waitFor(() => expect(installSkillFromHub).toHaveBeenCalledWith('owner/tenor-gifs'))
    await waitFor(() => expect(getActionStatus).toHaveBeenCalledWith('skills-install'))
    expect(await screen.findByText('tenor-gifs installed. Enable it in Skills.')).toBeTruthy()
  })

  it('reports a failed install with the action log', async () => {
    searchSkillsHub.mockResolvedValue({
      results: [
        {
          name: 'broken-skill',
          description: 'Fails to install.',
          source: 'github',
          identifier: 'owner/broken-skill',
          trust_level: 'community',
          repo: 'owner/repo',
          tags: []
        }
      ]
    })
    getActionStatus.mockResolvedValue({
      name: 'skills-install',
      running: false,
      exit_code: 1,
      pid: 1,
      lines: ['error: repository not found']
    })

    await renderSkills('discover')

    fireEvent.change(screen.getByPlaceholderText(/Search the skills hub/), { target: { value: 'broken' } })
    fireEvent.click(screen.getByRole('button', { name: 'Search hub' }))
    fireEvent.click(await screen.findByRole('button', { name: 'Install broken-skill' }))

    expect(await screen.findByText(/failed \(exit 1\)/)).toBeTruthy()
    expect(screen.getByText(/repository not found/)).toBeTruthy()
  })
})
