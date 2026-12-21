import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import type { OAuthProvider } from '@/types/elidia'

import {
  $desktopOnboarding,
  type DesktopOnboardingState,
  type OnboardingContext,
  refreshOnboarding,
  requestDesktopOnboarding,
  saveOnboardingApiKey
} from './onboarding'

function provider(id: string, name = id): OAuthProvider {
  return {
    cli_command: `elidia login ${id}`,
    docs_url: `https://example.com/${id}`,
    flow: 'pkce',
    id,
    name,
    status: { logged_in: false }
  }
}

function baseState(overrides: Partial<DesktopOnboardingState> = {}): DesktopOnboardingState {
  return {
    configured: false,
    flow: { status: 'idle' },
    mode: 'oauth',
    providers: null,
    reason: null,
    requested: false,
    manual: false,
    ...overrides
  }
}

function installApiMock(api: (request: { path: string }) => Promise<unknown>) {
  Object.defineProperty(window, 'elidiaDesktop', {
    configurable: true,
    value: { api }
  })
}

function runtimeMismatchGateway(): OnboardingContext['requestGateway'] {
  return async method => {
    if (method === 'setup.status') {
      return { provider_configured: true } as never
    }

    if (method === 'setup.runtime_check') {
      return { error: 'Selected runtime is not available.', ok: false } as never
    }

    throw new Error(`unexpected gateway method: ${method}`)
  }
}

function onboardingContext(requestGateway: OnboardingContext['requestGateway']): OnboardingContext {
  return { requestGateway }
}

describe('refreshOnboarding', () => {
  beforeEach(() => {
    window.localStorage.clear()
    $desktopOnboarding.set(baseState())
  })

  afterEach(() => {
    window.localStorage.clear()
    $desktopOnboarding.set(baseState())
    vi.restoreAllMocks()
  })

  it('refreshes OAuth providers again when onboarding was explicitly requested', async () => {
    const api = vi.fn(async ({ path }: { path: string }) => {
      if (path === '/api/providers/oauth') {
        return { providers: [provider('fresh')] }
      }

      throw new Error(`unexpected api path: ${path}`)
    })

    installApiMock(api)
    $desktopOnboarding.set(baseState({ providers: [provider('cached')] }))
    requestDesktopOnboarding('Need provider setup')

    const ready = await refreshOnboarding(onboardingContext(runtimeMismatchGateway()))

    expect(ready).toBe(false)
    expect(api).toHaveBeenCalledTimes(1)
    expect($desktopOnboarding.get().providers?.map(p => p.id)).toEqual(['fresh'])
    expect($desktopOnboarding.get().reason).toContain('Selected runtime is not available.')
    expect($desktopOnboarding.get().reason).toContain('setup.status reports configured credentials')
  })

  it('keeps cached providers when onboarding was not re-requested', async () => {
    const api = vi.fn(async ({ path }: { path: string }) => {
      if (path === '/api/providers/oauth') {
        return { providers: [provider('fresh')] }
      }

      throw new Error(`unexpected api path: ${path}`)
    })

    installApiMock(api)
    $desktopOnboarding.set(baseState({ providers: [provider('cached')] }))

    const ready = await refreshOnboarding(onboardingContext(runtimeMismatchGateway()))

    expect(ready).toBe(false)
    expect(api).not.toHaveBeenCalled()
    expect($desktopOnboarding.get().providers?.map(p => p.id)).toEqual(['cached'])
  })

  it('deduplicates concurrent provider refresh calls', async () => {
    let resolveProviders!: (value: { providers: OAuthProvider[] }) => void

    const providersPromise = new Promise<{ providers: OAuthProvider[] }>(resolve => {
      resolveProviders = value => {
        resolve(value)
      }
    })

    const api = vi.fn(async ({ path }: { path: string }) => {
      if (path === '/api/providers/oauth') {
        return providersPromise
      }

      throw new Error(`unexpected api path: ${path}`)
    })

    installApiMock(api)
    $desktopOnboarding.set(baseState({ requested: true }))

    const first = refreshOnboarding(onboardingContext(runtimeMismatchGateway()))
    const second = refreshOnboarding(onboardingContext(runtimeMismatchGateway()))

    await vi.waitFor(() => expect(api).toHaveBeenCalledTimes(1))

    resolveProviders({ providers: [provider('shared')] })
    await Promise.all([first, second])

    expect($desktopOnboarding.get().providers?.map(p => p.id)).toEqual(['shared'])
  })
})

describe('saveOnboardingApiKey', () => {
  beforeEach(() => {
    window.localStorage.clear()
    $desktopOnboarding.set(baseState({ mode: 'apikey' }))
  })

  afterEach(() => {
    window.localStorage.clear()
    $desktopOnboarding.set(baseState())
    delete (window as { elidiaDesktop?: unknown }).elidiaDesktop
    vi.restoreAllMocks()
  })

  function modelOptionsGateway() {
    return async () => undefined as never
  }

  it('uses the explicit provider slug to preselect the default model', async () => {
    const api = vi.fn(async ({ path }: { path: string }) => {
      if (path === '/api/model/options') {
        return {
          providers: [
            { models: ['openrouter-model'], name: 'OpenRouter', slug: 'openrouter' },
            { models: ['claude-from-gateway'], name: 'Anthropic', slug: 'anthropic' }
          ]
        }
      }

      return { ok: true }
    })

    installApiMock(api)

    const result = await saveOnboardingApiKey(
      'ANTHROPIC_BASE_URL',
      ' https://gw.example.com ',
      'Anthropic-compatible endpoint',
      onboardingContext(modelOptionsGateway()),
      'anthropic'
    )

    expect(result).toEqual({ ok: true })
    expect(api).toHaveBeenCalledWith({
      body: { key: 'ANTHROPIC_BASE_URL', value: 'https://gw.example.com' },
      method: 'PUT',
      path: '/api/env'
    })
    expect($desktopOnboarding.get().flow).toMatchObject({
      currentModel: 'claude-from-gateway',
      providerSlug: 'anthropic',
      status: 'confirming_model'
    })
  })

  it('derives the slug from the env var when no explicit slug is given', async () => {
    const api = vi.fn(async ({ path }: { path: string }) => {
      if (path === '/api/model/options') {
        return {
          providers: [
            { models: ['anthropic-model'], name: 'Anthropic', slug: 'anthropic' },
            { models: ['openrouter-model'], name: 'OpenRouter', slug: 'openrouter' }
          ]
        }
      }

      return { ok: true }
    })

    installApiMock(api)

    await saveOnboardingApiKey(
      'OPENROUTER_API_KEY',
      'sk-or-test',
      'OpenRouter',
      onboardingContext(modelOptionsGateway())
    )

    expect($desktopOnboarding.get().flow).toMatchObject({
      currentModel: 'openrouter-model',
      providerSlug: 'openrouter',
      status: 'confirming_model'
    })
  })

  it('routes an OpenAI-compatible base URL to the openai-api provider', async () => {
    const api = vi.fn(async ({ path }: { path: string }) => {
      if (path === '/api/model/options') {
        return {
          providers: [
            { models: ['openrouter-model'], name: 'OpenRouter', slug: 'openrouter' },
            { models: ['gpt-5.5'], name: 'OpenAI API', slug: 'openai-api' }
          ]
        }
      }

      return { ok: true }
    })

    installApiMock(api)

    await saveOnboardingApiKey(
      'OPENAI_BASE_URL',
      'https://my-gw.example/v1',
      'Local / custom endpoint',
      onboardingContext(modelOptionsGateway()),
      'openai-api'
    )

    // openai-api is the provider whose resolver honours OPENAI_BASE_URL, so
    // the base URL saved above actually reaches the wire.
    expect($desktopOnboarding.get().flow).toMatchObject({
      currentModel: 'gpt-5.5',
      providerSlug: 'openai-api',
      status: 'confirming_model'
    })
  })
})
