import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import type { ElidiaGateway } from '@/elidia'
import type { MarketplaceAccess, MarketplaceCatalogue, SkillHubResult } from '@/types/elidia'

import { MarketplaceSettings } from './marketplace-settings'

interface ApiRequest {
  body?: unknown
  method?: string
  path: string
}

const api = vi.fn<(request: ApiRequest) => Promise<unknown>>()

function validAccess(patch: Partial<MarketplaceAccess> = {}): MarketplaceAccess {
  return {
    account: { account_type: 'team', display_name: 'Ada', id: 'acct_1' },
    checked_at: '2026-12-19T00:00:00+00:00',
    message: 'Connected to AiUtils.',
    status: 'valid',
    ...patch
  }
}

function noKeyAccess(): MarketplaceAccess {
  return {
    account: null,
    checked_at: '2026-12-19T00:00:00+00:00',
    message: 'No AiUtils Developer API key is set. Add one in Settings → Keys to use the marketplace.',
    status: 'no_key'
  }
}

function catalogue(access: MarketplaceAccess = validAccess()): MarketplaceCatalogue {
  return {
    access,
    counts: { mcp: 2, mcp_available: 1, personas: 2, skills: 1, skills_optional: 1, skills_setup_needed: 1 },
    generated_at: '2026-12-19T00:00:00+00:00',
    mcp: [
      {
        auth_type: 'none',
        description: 'Workflow automation.',
        enabled: false,
        installed: false,
        name: 'n8n',
        needs_install: false,
        required_env: [],
        transport: 'stdio'
      },
      {
        auth_type: 'env',
        description: 'Needs a token.',
        enabled: false,
        installed: false,
        name: 'linear',
        needs_install: false,
        required_env: [{ name: 'LINEAR_API_KEY', prompt: 'API key', required: true }],
        transport: 'http'
      }
    ],
    optional_skills: [
      {
        category: 'docs',
        description: 'Fill and extract PDF forms.',
        identifier: 'official/docs/pdf',
        name: 'pdf'
      }
    ],
    personas: [
      {
        builtin: true,
        category: 'finance',
        description: 'Bookkeeping and reconciliations.',
        name: 'accountant',
        selected: false,
        skills_missing: [],
        title: 'Accountant'
      },
      {
        builtin: true,
        category: 'marketing',
        description: 'Campaign planning.',
        name: 'marketing_manager',
        selected: true,
        skills_missing: [],
        title: 'Marketing Manager'
      }
    ],
    skills: [
      {
        category: 'docs',
        description: 'Read office files.',
        enabled: true,
        name: 'markitdown',
        recommended_by: ['Accountant'],
        state: 'setup_needed',
        tags: ['office'],
        version: '1.0.0'
      }
    ],
    sources: {
      mcp: 'The optional-mcps manifests shipped with Elidia',
      personas: 'Built-in professional personas and your own custom ones',
      skills: 'Skills installed on this machine'
    }
  }
}

const GITHUB_RESULT: SkillHubResult = {
  description: 'Create slide decks.',
  identifier: 'github:owner/pptx',
  name: 'pptx',
  repo: 'owner/pptx',
  source: 'github',
  tags: [],
  trust_level: 'community'
}

const OFFICIAL_RESULT: SkillHubResult = {
  description: 'Fill and extract PDF forms.',
  identifier: 'official/docs/pdf',
  name: 'pdf',
  repo: null,
  source: 'official',
  tags: [],
  trust_level: 'builtin'
}

function installBridge(
  initial: MarketplaceCatalogue,
  verified?: MarketplaceAccess,
  hubResults: SkillHubResult[] = [GITHUB_RESULT]
) {
  api.mockReset()
  api.mockImplementation(async request => {
    if (request.path === '/api/marketplace/verify') {
      return { access: verified ?? initial.access }
    }

    if (request.path === '/api/marketplace/install') {
      return { name: 'n8n', ok: true, pid: 1 }
    }

    if (request.path === '/api/skills/hub/install') {
      return { name: 'skills-install', ok: true, pid: 1 }
    }

    if (request.path.startsWith('/api/skills/hub/search')) {
      return { results: hubResults }
    }

    return initial
  })

  Object.defineProperty(window, 'elidiaDesktop', { configurable: true, value: { api } })
}

function fakeGateway() {
  const request = vi.fn(async (_method: string, _params: Record<string, unknown>) => ({ ok: true }))

  return { gateway: { request } as unknown as ElidiaGateway, request }
}

beforeEach(() => {
  installBridge(catalogue())
})

afterEach(() => {
  cleanup()
  vi.clearAllMocks()
})

describe('MarketplaceSettings', () => {
  it('shows the access verdict and the real catalogue counts', async () => {
    render(<MarketplaceSettings query="" />)

    expect(await screen.findByText('Connected')).toBeTruthy()
    expect(screen.getByText(/Connected to AiUtils as Ada/)).toBeTruthy()
    expect(screen.getByText('2 personas · 1 installed skills · 1 optional skills · 2 MCP')).toBeTruthy()
    expect(screen.getByText('Accountant')).toBeTruthy()
    expect(screen.getByText('Marketing Manager')).toBeTruthy()
  })

  it('lists optional skills with an install action that uses the hub install route', async () => {
    render(<MarketplaceSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: 'Skills' }))

    expect(await screen.findByText('Optional (installable)')).toBeTruthy()
    expect(screen.getByText('pdf')).toBeTruthy()

    fireEvent.click(screen.getByRole('button', { name: 'Install' }))

    await waitFor(() =>
      expect(api).toHaveBeenCalledWith({
        path: '/api/skills/hub/install',
        method: 'POST',
        body: { identifier: 'official/docs/pdf' }
      })
    )
  })

  it('re-checks the key with a live call when asked', async () => {
    installBridge(catalogue(noKeyAccess()), validAccess())

    render(<MarketplaceSettings query="" />)

    expect(await screen.findByText('No key')).toBeTruthy()

    fireEvent.click(screen.getByRole('button', { name: 'Check again' }))

    await waitFor(() => expect(api).toHaveBeenCalledWith({ path: '/api/marketplace/verify', method: 'POST' }))
    expect(await screen.findByText('Connected')).toBeTruthy()
  })

  it('applies a persona through the gateway', async () => {
    const { gateway, request } = fakeGateway()

    render(<MarketplaceSettings gateway={gateway} query="" />)

    fireEvent.click(await screen.findByRole('button', { name: 'Use persona' }))

    await waitFor(() =>
      expect(request).toHaveBeenCalledWith('config.set', { key: 'personality', value: 'accountant' })
    )
  })

  it('installs an MCP server from the marketplace', async () => {
    render(<MarketplaceSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: 'MCP servers' }))

    const installs = await screen.findAllByRole('button', { name: 'Install' })
    const enabled = installs.find(button => !(button as HTMLButtonElement).disabled)

    expect(enabled).toBeTruthy()
    fireEvent.click(enabled as HTMLButtonElement)

    await waitFor(() =>
      expect(api).toHaveBeenCalledWith({
        path: '/api/marketplace/install',
        method: 'POST',
        body: { identifier: 'n8n', kind: 'mcp' }
      })
    )
  })

  it('does not offer to install a server that needs a secret it cannot ask for', async () => {
    render(<MarketplaceSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: 'MCP servers' }))

    const installs = await screen.findAllByRole('button', { name: 'Install' })
    const enabled = installs.filter(button => !(button as HTMLButtonElement).disabled)

    expect(enabled).toHaveLength(1)
    expect(screen.getByText(/LINEAR_API_KEY/)).toBeTruthy()
  })

  it('keeps discovery open without a valid key, and explains why third-party installs need one', async () => {
    installBridge(catalogue(noKeyAccess()), undefined, [OFFICIAL_RESULT, GITHUB_RESULT])

    render(<MarketplaceSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: 'Discover' }))

    const input = await screen.findByLabelText('Search the skills hub')

    expect((input as HTMLInputElement).disabled).toBe(false)
    expect(screen.getAllByText(/No AiUtils Developer API key is set/).length).toBeGreaterThan(0)

    fireEvent.change(input, { target: { value: 'pdf' } })
    fireEvent.click(screen.getByRole('button', { name: 'Search' }))

    expect(await screen.findByText('pdf')).toBeTruthy()
    expect(await screen.findByText('pptx')).toBeTruthy()

    const installs = screen.getAllByRole('button', { name: 'Install' }) as HTMLButtonElement[]
    expect(installs).toHaveLength(2)
    expect(installs.filter(button => !button.disabled)).toHaveLength(1)

    fireEvent.click(installs.find(button => !button.disabled) as HTMLButtonElement)

    await waitFor(() =>
      expect(api).toHaveBeenCalledWith({
        path: '/api/skills/hub/install',
        method: 'POST',
        body: { identifier: 'official/docs/pdf' }
      })
    )
  })

  it('searches the hub and installs the chosen result by identifier', async () => {
    render(<MarketplaceSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: 'Discover' }))

    fireEvent.change(await screen.findByLabelText('Search the skills hub'), { target: { value: 'pptx' } })
    fireEvent.click(screen.getByRole('button', { name: 'Search' }))

    expect(await screen.findByText('pptx')).toBeTruthy()

    fireEvent.click(screen.getByRole('button', { name: 'Install' }))

    await waitFor(() =>
      expect(api).toHaveBeenCalledWith({
        path: '/api/marketplace/install',
        method: 'POST',
        body: { identifier: 'github:owner/pptx', kind: 'skill' }
      })
    )
  })
})
