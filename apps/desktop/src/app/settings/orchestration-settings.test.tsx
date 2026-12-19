import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import type { OrchestrationPlan } from '@/types/elidia'

import { OrchestrationSettings } from './orchestration-settings'

interface ApiRequest {
  body?: unknown
  method?: string
  path: string
}

const api = vi.fn<(request: ApiRequest) => Promise<unknown>>()

function plan(patch: Partial<OrchestrationPlan> = {}): OrchestrationPlan {
  return {
    generated_at: '2026-12-19T10:00:00+00:00',
    mcp: {
      configured: 2,
      disabled: ['browser'],
      enabled: ['files'],
      toolsets: ['memory', 'web']
    },
    persona: {
      applied: true,
      category: 'finance',
      requested: 'accountant',
      resolved: 'accountant',
      source: 'builtin',
      title: 'Accountant'
    },
    provider: {
      api_mode: 'chat',
      aux: { model: 'sensenova-6.8-flash-lite', provider: 'sensenova', task: 'compression' },
      base_url_host: 'token.sensenova.ai',
      credential_present: true,
      model: 'sensenova-6.9-flash',
      provider: 'sensenova',
      requested_provider: 'sensenova',
      source: 'config'
    },
    skills: {
      disabled_count: 1,
      installed_count: 4,
      persona_recommended: [
        { enabled: true, installed: true, missing_count: 0, name: 'bookkeeping', status: 'ready' }
      ],
      preloaded: [
        { identifier: 'pdf', status: 'loaded' },
        { identifier: 'ghost', status: 'missing' }
      ],
      ready_count: 3,
      setup_needed_count: 1
    },
    warnings: [{ code: 'missing_skills', message: 'The preloaded skill ghost is not installed.' }],
    ...patch
  }
}

function installBridge(next: unknown) {
  api.mockReset()
  api.mockImplementation(async () => next)

  Object.defineProperty(window, 'elidiaDesktop', { configurable: true, value: { api } })
}

beforeEach(() => {
  installBridge(plan())
})

afterEach(() => {
  cleanup()
  vi.clearAllMocks()
})

describe('OrchestrationSettings', () => {
  it('shows the resolved persona, skills, toolsets and provider from the plan', async () => {
    render(<OrchestrationSettings query="" />)

    expect(await screen.findByText('Accountant')).toBeTruthy()
    expect(screen.getByText('Built-in persona')).toBeTruthy()
    expect(screen.getByText(/4 installed · 3 ready · 1 need setup · 1 disabled/)).toBeTruthy()
    expect(screen.getByText('pdf · loaded')).toBeTruthy()
    expect(screen.getByText('ghost · missing')).toBeTruthy()
    expect(screen.getByText('files')).toBeTruthy()
    expect(screen.getByText('browser · disabled')).toBeTruthy()
    expect(screen.getByText('2 restricted: memory, web')).toBeTruthy()
    expect(screen.getByText(/Endpoint host: token\.sensenova\.ai · chat mode/)).toBeTruthy()
    expect(screen.getByText(/sensenova-6\.9-flash/)).toBeTruthy()

    expect(api).toHaveBeenCalledWith({ path: '/api/orchestration' })
  })

  it('surfaces plan warnings and the missing-preload consequence', async () => {
    render(<OrchestrationSettings query="" />)

    expect(
      await screen.findByText('The preloaded skill ghost is not installed.')
    ).toBeTruthy()
    expect(screen.getByText(/Preloading a run with an unknown skill stops before it starts/)).toBeTruthy()
  })

  it('warns when the provider has no credentials', async () => {
    installBridge(
      plan({
        provider: {
          api_mode: '',
          aux: { model: '', provider: '', task: 'compression' },
          base_url_host: '',
          credential_present: false,
          model: 'anthropic/claude-sonnet-4',
          provider: 'anthropic',
          requested_provider: '',
          source: ''
        }
      })
    )

    render(<OrchestrationSettings query="" />)

    expect(await screen.findByText(/No API key is configured for this provider/)).toBeTruthy()
    expect(screen.getByText('No credentials')).toBeTruthy()
  })

  it('filters sections with the settings search', async () => {
    render(<OrchestrationSettings query="sensenova" />)

    expect(await screen.findByText(/Endpoint host: token\.sensenova\.ai/)).toBeTruthy()
    expect(screen.queryByText('Accountant')).toBeNull()
    expect(screen.queryByText('Configured servers')).toBeNull()
  })

  it('reports a failed load instead of rendering an empty plan', async () => {
    api.mockReset()
    api.mockRejectedValue(new Error('the gateway is offline'))
    Object.defineProperty(window, 'elidiaDesktop', { configurable: true, value: { api } })

    render(<OrchestrationSettings query="" />)

    expect(await screen.findByText('Could not read the run plan')).toBeTruthy()
    expect(screen.getByText('the gateway is offline')).toBeTruthy()
  })

  it('refetches the plan on refresh', async () => {
    render(<OrchestrationSettings query="" />)

    await screen.findByText('Accountant')

    api.mockImplementation(async () => plan({ warnings: [] }))
    fireEvent.click(screen.getByRole('button', { name: /Refresh/ }))

    await waitFor(() => expect(api).toHaveBeenCalledTimes(2))
    await waitFor(() => expect(screen.queryByText('Things to fix')).toBeNull())
  })

  it('renders a partial plan instead of crashing', async () => {
    // Version skew, a proxy or a future backend can send fewer fields. A
    // missing field used to throw during render and take Settings down.
    installBridge({ generated_at: '' } as unknown as OrchestrationPlan)

    render(<OrchestrationSettings query="" />)

    expect(await screen.findByText('No persona overlay')).toBeTruthy()
    expect(screen.getByText(/Toolset scope was not reported/)).toBeTruthy()
    expect(screen.getByText(/No auxiliary model could be determined/)).toBeTruthy()
  })
})
