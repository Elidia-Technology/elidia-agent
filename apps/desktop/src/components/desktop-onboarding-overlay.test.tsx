import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

const setEnvVar = vi.fn()
const startOAuthLogin = vi.fn()
const getGlobalModelOptions = vi.fn()

vi.mock('@/elidia', () => ({
  setEnvVar: (key: string, value: string) => setEnvVar(key, value),
  startOAuthLogin: (providerId: string) => startOAuthLogin(providerId),
  getGlobalModelOptions: () => getGlobalModelOptions(),
  listOAuthProviders: vi.fn(),
  submitOAuthCode: vi.fn(),
  pollOAuthSession: vi.fn(),
  cancelOAuthSession: vi.fn(),
  getRecommendedDefaultModel: vi.fn(),
  setModelAssignment: vi.fn()
}))

// Notifications hit nanostores/timers we don't care about here.
vi.mock('@/store/notifications', () => ({
  notify: vi.fn(),
  notifyError: vi.fn()
}))

import { $desktopOnboarding, type DesktopOnboardingState, type OnboardingContext } from '@/store/onboarding'
import type { OAuthProvider } from '@/types/elidia'

import { Picker } from './desktop-onboarding-overlay'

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

function setProviders(providers: OAuthProvider[], mode: DesktopOnboardingState['mode'] = 'oauth') {
  $desktopOnboarding.set({
    configured: false,
    flow: { status: 'idle' },
    mode,
    providers,
    reason: null,
    requested: false,
    manual: false
  } satisfies DesktopOnboardingState)
}

const ctx: OnboardingContext = { requestGateway: async () => undefined as never }

beforeEach(() => {
  // getGlobalModelOptions backs completeWithModelConfirm's default-model
  // lookup after a key/OAuth connect succeeds. An empty provider list makes
  // that lookup a no-op (no default to confirm), which is all these tests
  // need — they assert on the connect call itself, not the post-connect
  // model-confirmation step.
  getGlobalModelOptions.mockResolvedValue({ providers: [] })
})

afterEach(() => {
  cleanup()
  vi.clearAllMocks()
  $desktopOnboarding.set({
    configured: null,
    flow: { status: 'idle' },
    mode: 'oauth',
    providers: null,
    reason: null,
    requested: false,
    manual: false
  })
})

describe('onboarding Picker', () => {
  it('features Elidia Portal as a recommended key-entry card, with other OAuth providers collapsed behind a disclosure', () => {
    setProviders([provider('anthropic', 'Anthropic Claude'), provider('openai-codex', 'OpenAI Codex / ChatGPT')])
    render(<Picker ctx={ctx} />)

    expect(screen.getByText('Elidia Portal')).toBeTruthy()
    expect(screen.getByText('Recommended')).toBeTruthy()
    expect(screen.queryByText('Anthropic Claude')).toBeNull()

    fireEvent.click(screen.getByRole('button', { name: 'Other providers' }))

    expect(screen.getByText('Anthropic Claude')).toBeTruthy()
    expect(screen.getByText('OpenAI Codex / ChatGPT')).toBeTruthy()
    expect(screen.getByText("Another provider's API key")).toBeTruthy()
    expect(screen.getByRole('button', { name: 'Collapse' })).toBeTruthy()
  })

  it('falls back straight to the API-key form, with AiUtils preselected, when no OAuth providers are offered', () => {
    setProviders([], 'apikey')
    render(<Picker ctx={ctx} />)

    // No OAuth providers to go back to.
    expect(screen.queryByText('Back to sign in')).toBeNull()
    // AiUtils is API_KEY_OPTIONS[0], so it's selected by default.
    expect(screen.getByText('Elidia Portal (AiUtils)')).toBeTruthy()
    expect(screen.getByText(/billed to your AiUtils credits/)).toBeTruthy()
    const docsLink = screen.getByRole('link', { name: /Get a key/ })
    expect(docsLink.getAttribute('href')).toBe('https://developer.aiutils.io/')
  })

  it('opens the AiUtils key form from the featured card, without starting OAuth', () => {
    setProviders([provider('anthropic', 'Anthropic Claude')])
    render(<Picker ctx={ctx} />)

    fireEvent.click(screen.getByRole('button', { name: /Elidia Portal/ }))

    expect(startOAuthLogin).not.toHaveBeenCalled()
    // Landed on the API-key form with AiUtils preselected.
    expect(screen.getByText('Elidia Portal (AiUtils)')).toBeTruthy()
    expect(screen.getByPlaceholderText('ak-dev-…')).toBeTruthy()
  })

  it('rejects an AiUtils key that does not start with ak-dev-', async () => {
    setProviders([], 'apikey')
    render(<Picker ctx={ctx} />)

    fireEvent.change(screen.getByPlaceholderText('ak-dev-…'), { target: { value: 'sk-not-a-dev-key' } })
    fireEvent.click(screen.getByRole('button', { name: 'Connect' }))

    expect(await screen.findByText(/start with "ak-dev-"/)).toBeTruthy()
    expect(setEnvVar).not.toHaveBeenCalled()
  })

  it('saves a valid ak-dev- AiUtils key under AIUTILS_API_KEY', async () => {
    setProviders([], 'apikey')
    render(<Picker ctx={ctx} />)

    fireEvent.change(screen.getByPlaceholderText('ak-dev-…'), { target: { value: 'ak-dev-abc123' } })
    fireEvent.click(screen.getByRole('button', { name: 'Connect' }))

    await waitFor(() => expect(setEnvVar).toHaveBeenCalledWith('AIUTILS_API_KEY', 'ak-dev-abc123'))
  })
})

const ANTHROPIC_KEY_PLACEHOLDER = 'API key (leave blank if the endpoint needs none)'

describe('onboarding Anthropic-compatible endpoint', () => {
  it('saves the base URL and the optional credential together', async () => {
    setProviders([], 'apikey')
    render(<Picker ctx={ctx} />)

    fireEvent.click(screen.getByRole('button', { name: /Anthropic-compatible endpoint/ }))

    // Endpoint options hold a URL, so the field is plain text, not a masked key.
    const baseUrl = screen.getByPlaceholderText('https://my-gateway.example.com')
    expect((baseUrl as HTMLInputElement).type).toBe('text')

    fireEvent.change(baseUrl, { target: { value: ' https://gw.example.com ' } })
    fireEvent.change(screen.getByPlaceholderText(ANTHROPIC_KEY_PLACEHOLDER), {
      target: { value: ' sk-ant-test ' }
    })
    fireEvent.click(screen.getByRole('button', { name: 'Connect' }))

    // The credential is written first so the runtime check inside the save
    // path already sees a complete endpoint.
    await waitFor(() =>
      expect(setEnvVar.mock.calls).toEqual([
        ['ANTHROPIC_API_KEY', 'sk-ant-test'],
        ['ANTHROPIC_BASE_URL', 'https://gw.example.com']
      ])
    )
  })

  it('saves only the base URL when the credential field is left blank', async () => {
    setProviders([], 'apikey')
    render(<Picker ctx={ctx} />)

    fireEvent.click(screen.getByRole('button', { name: /Anthropic-compatible endpoint/ }))
    fireEvent.change(screen.getByPlaceholderText('https://my-gateway.example.com'), {
      target: { value: 'https://gw.example.com' }
    })
    fireEvent.click(screen.getByRole('button', { name: 'Connect' }))

    await waitFor(() => expect(setEnvVar.mock.calls).toEqual([['ANTHROPIC_BASE_URL', 'https://gw.example.com']]))
  })

  it('shows a single key field for options without a companion credential', () => {
    setProviders([], 'apikey')
    render(<Picker ctx={ctx} />)

    fireEvent.click(screen.getByRole('button', { name: /OpenRouter/ }))

    expect(screen.queryByPlaceholderText(ANTHROPIC_KEY_PLACEHOLDER)).toBeNull()
    expect(screen.getByPlaceholderText('Paste API key')).toBeTruthy()
  })

  it('surfaces a save failure instead of silently closing', async () => {
    setEnvVar.mockRejectedValueOnce(new Error('disk is read-only'))
    setProviders([], 'apikey')
    render(<Picker ctx={ctx} />)

    fireEvent.click(screen.getByRole('button', { name: /OpenRouter/ }))
    fireEvent.change(screen.getByPlaceholderText('Paste API key'), { target: { value: 'sk-or-test' } })
    fireEvent.click(screen.getByRole('button', { name: 'Connect' }))

    expect(await screen.findByText('disk is read-only')).toBeTruthy()
    expect(setEnvVar).toHaveBeenCalledTimes(1)
  })
})

const LOCAL_KEY_PLACEHOLDER = 'API key for that endpoint (leave blank for keyless servers)'

describe('onboarding OpenAI-compatible endpoint', () => {
  it('saves the endpoint key before the base URL', async () => {
    setProviders([], 'apikey')
    render(<Picker ctx={ctx} />)

    fireEvent.click(screen.getByRole('button', { name: /Local \/ custom endpoint/ }))
    fireEvent.change(screen.getByPlaceholderText('http://127.0.0.1:8000/v1'), {
      target: { value: ' https://my-gw.example/v1 ' }
    })
    fireEvent.change(screen.getByPlaceholderText(LOCAL_KEY_PLACEHOLDER), {
      target: { value: ' gw-key-test ' }
    })
    fireEvent.click(screen.getByRole('button', { name: 'Connect' }))

    await waitFor(() =>
      expect(setEnvVar.mock.calls).toEqual([
        ['OPENAI_API_KEY', 'gw-key-test'],
        ['OPENAI_BASE_URL', 'https://my-gw.example/v1']
      ])
    )
  })
})
