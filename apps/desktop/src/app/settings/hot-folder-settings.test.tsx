import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import type { HotFolderStatus } from '@/types/elidia'

import { HotFolderSettings } from './hot-folder-settings'

interface ApiRequest {
  body?: unknown
  method?: string
  path: string
}

const api = vi.fn<(request: ApiRequest) => Promise<unknown>>()
const selectPaths = vi.fn<(options?: unknown) => Promise<string[]>>()

/**
 * The pane talks to the backend only through `window.elidiaDesktop.api`, so
 * the bridge is the seam under test — the request path, method and body are
 * asserted directly instead of mocking the client module.
 */
function installBridge(initial: HotFolderStatus, onUpdate?: (body: unknown) => HotFolderStatus) {
  api.mockReset()
  api.mockImplementation(async request => {
    if (request.path === '/api/hot-folder/scan') {
      return { running: true, started: true }
    }

    if (request.path === '/api/hot-folder' && request.method === 'PUT') {
      return onUpdate ? onUpdate(request.body) : initial
    }

    return initial
  })
  selectPaths.mockReset()

  Object.defineProperty(window, 'elidiaDesktop', {
    configurable: true,
    value: { api, selectPaths }
  })
}

function status(
  patch: Partial<HotFolderStatus> = {},
  config: Partial<HotFolderStatus['config']> = {}
): HotFolderStatus {
  return {
    aiutils_ready: true,
    config: {
      collection: 'hot-folder',
      enabled: true,
      path: '/Users/me/inbox',
      poll_seconds: 30,
      recursive: false,
      ...config
    },
    files: [
      {
        at: '2026-12-19T10:00:00Z',
        chunks: 4,
        name: 'ledger.xlsx',
        path: '/Users/me/inbox/ledger.xlsx',
        reason: null,
        status: 'ingested'
      },
      {
        at: '2026-12-19T10:01:00Z',
        chunks: 0,
        name: '.env',
        path: '/Users/me/inbox/.env',
        reason: 'Credential files are skipped.',
        status: 'skipped'
      }
    ],
    last_error: null,
    last_scan_at: '2026-12-19T10:02:00Z',
    last_summary: { failed: 0, ingested: 1, skipped: 1, status: 'ok', unchanged: 0 },
    limits: { max_files_per_scan: 2_000, max_office_mb: 25, max_text_mb: 5 },
    scanning: false,
    supported_extensions: ['.txt', '.pdf', '.xlsx'],
    watcher_running: true,
    ...patch
  }
}

beforeEach(() => {
  installBridge(status())
})

afterEach(() => {
  cleanup()
  vi.clearAllMocks()
})

describe('HotFolderSettings', () => {
  it('shows the watched folder, what the last scan did and the recent documents', async () => {
    render(<HotFolderSettings query="" />)

    expect(await screen.findByText('Watched folder')).toBeTruthy()
    expect(screen.getByText('/Users/me/inbox')).toBeTruthy()
    expect(screen.getByText('1 stored · 0 unchanged · 1 skipped · 0 failed')).toBeTruthy()
    expect(screen.getByText('ledger.xlsx')).toBeTruthy()
    expect(screen.getByText('Credential files are skipped.')).toBeTruthy()
    expect(screen.getByText('.xlsx')).toBeTruthy()
  })

  it('turning the watcher off sends only `enabled` — never the folder again', async () => {
    render(<HotFolderSettings query="" />)

    const toggle = await screen.findByRole('switch', { name: 'Watch the hot folder' })

    fireEvent.click(toggle)

    await waitFor(() =>
      expect(api).toHaveBeenCalledWith({ path: '/api/hot-folder', method: 'PUT', body: { enabled: false } })
    )
  })

  it('turning it on with no folder asks for one first, then saves it enabled', async () => {
    installBridge(status({}, { enabled: false, path: null }))
    selectPaths.mockResolvedValue(['/Users/me/new-inbox'])

    render(<HotFolderSettings query="" />)

    const toggle = await screen.findByRole('switch', { name: 'Watch the hot folder' })

    fireEvent.click(toggle)

    await waitFor(() =>
      expect(selectPaths).toHaveBeenCalledWith(
        expect.objectContaining({ directories: true, multiple: false })
      )
    )
    await waitFor(() =>
      expect(api).toHaveBeenCalledWith({
        path: '/api/hot-folder',
        method: 'PUT',
        body: { enabled: true, path: '/Users/me/new-inbox' }
      })
    )
  })

  it('scan now posts to the scan endpoint', async () => {
    render(<HotFolderSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: 'Scan now' }))

    await waitFor(() => expect(api).toHaveBeenCalledWith({ path: '/api/hot-folder/scan', method: 'POST' }))
  })

  it('the search box filters the document list', async () => {
    render(<HotFolderSettings query="ledger" />)

    expect(await screen.findByText('ledger.xlsx')).toBeTruthy()
    expect(screen.queryByText('.env')).toBeNull()
  })

  it('says so when the AiUtils key is missing instead of pretending documents are stored', async () => {
    installBridge(status({ aiutils_ready: false }))

    render(<HotFolderSettings query="" />)

    expect(await screen.findByText(/AiUtils Developer API key is missing/)).toBeTruthy()
  })
})
