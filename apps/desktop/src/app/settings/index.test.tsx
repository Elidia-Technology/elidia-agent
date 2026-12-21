import { cleanup, fireEvent, render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { afterEach, describe, expect, it, vi } from 'vitest'

import { SettingsView } from './index'

// The shell is what these tests exercise; each pane is replaced by a marker so
// a pane's own data fetching cannot leak into them.
vi.mock('./about-settings', () => ({ AboutSettings: () => <div>about pane</div> }))
vi.mock('./appearance-settings', () => ({ AppearanceSettings: () => <div>appearance pane</div> }))
vi.mock('./config-settings', () => ({
  ConfigSettings: ({ query }: { query: string }) => <div>config pane:{query}</div>
}))
vi.mock('./gateway-settings', () => ({ GatewaySettings: () => <div>gateway pane</div> }))
vi.mock('./hot-folder-settings', () => ({ HotFolderSettings: () => <div>documents pane</div> }))
vi.mock('./keys-settings', () => ({ KeysSettings: () => <div>keys pane</div> }))
vi.mock('./marketplace-settings', () => ({ MarketplaceSettings: () => <div>marketplace pane</div> }))
vi.mock('./mcp-settings', () => ({ McpSettings: () => <div>mcp pane</div> }))
vi.mock('./orchestration-settings', () => ({ OrchestrationSettings: () => <div>orchestration pane</div> }))
vi.mock('./personas-settings', () => ({ PersonasSettings: () => <div>personas pane</div> }))
vi.mock('./sessions-settings', () => ({ SessionsSettings: () => <div>sessions pane</div> }))
vi.mock('./development-settings', () => ({ DevelopmentSettings: () => <div>development pane</div> }))

function renderAt(tab: string) {
  return render(
    <MemoryRouter initialEntries={[`/settings?tab=${tab}`]}>
      <SettingsView onClose={() => undefined} />
    </MemoryRouter>
  )
}

afterEach(() => {
  cleanup()
})

describe('SettingsView shell', () => {
  it('renders the pane for the routed tab', () => {
    renderAt('orchestration')

    expect(screen.getByText('orchestration pane')).toBeTruthy()
    expect(screen.getByPlaceholderText('Search persona, skills, tools, provider...')).toBeTruthy()
  })

  it('hides the search box on the single-form views it cannot filter', () => {
    const gateway = renderAt('gateway')

    expect(screen.getByText('gateway pane')).toBeTruthy()
    expect(screen.queryByPlaceholderText('Gateway connection...')).toBeNull()

    gateway.unmount()

    renderAt('about')

    expect(screen.getByText('about pane')).toBeTruthy()
    expect(screen.queryByPlaceholderText('About Elidia Desktop')).toBeNull()
  })

  it('sends a search typed on the Appearance tab to the full settings list', () => {
    renderAt('config:appearance')

    expect(screen.getByText('appearance pane')).toBeTruthy()

    fireEvent.change(screen.getByPlaceholderText('Search settings...'), { target: { value: 'proxy' } })

    expect(screen.getByText('config pane:proxy')).toBeTruthy()
    expect(screen.queryByText('appearance pane')).toBeNull()
  })
})
