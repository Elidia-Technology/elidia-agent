import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import type { ElidiaGateway } from '@/elidia'
import type { PersonaCatalogueResponse } from '@/types/elidia'

import { PersonasSettings } from './personas-settings'

const api = vi.fn<(request: { path: string }) => Promise<unknown>>()

/**
 * Drive the pane through the real client: `getPersonas()` calls
 * `window.elidiaDesktop.api({ path: '/api/personas' })`, so the bridge is the
 * seam. That keeps the request shape under test too.
 */
function installBridge(response: () => Promise<PersonaCatalogueResponse>) {
  api.mockReset()
  api.mockImplementation(async () => response())

  Object.defineProperty(window, 'elidiaDesktop', {
    configurable: true,
    value: { api }
  })
}

function catalogue(patch: Partial<PersonaCatalogueResponse> = {}): PersonaCatalogueResponse {
  return {
    categories: [
      { id: 'finance', label: 'Finance' },
      { id: 'marketing', label: 'Marketing' }
    ],
    personas: [
      {
        builtin: true,
        category: 'finance',
        description: 'Bookkeeping, reconciliations and statutory reports.',
        inputs: ['Tally exports', 'Excel workbooks'],
        name: 'accountant',
        outputs: ['Reconciliations', 'GST filings'],
        skills: ['excel-author', 'not-installed-skill'],
        skills_available: ['excel-author'],
        skills_missing: ['not-installed-skill'],
        style: '',
        title: 'Accountant',
        tone: 'precise'
      },
      {
        builtin: true,
        category: 'marketing',
        description: 'Campaign planning, positioning and reporting.',
        inputs: ['Briefs'],
        name: 'marketing_manager',
        outputs: ['Campaign plans'],
        skills: ['searxng-search'],
        skills_available: ['searxng-search'],
        skills_missing: [],
        style: '',
        title: 'Marketing Manager',
        tone: 'persuasive'
      }
    ],
    selected: '',
    ...patch
  }
}

function fakeGateway(): { gateway: ElidiaGateway; request: ReturnType<typeof vi.fn> } {
  const request = vi.fn(async () => ({ key: 'personality', value: 'accountant' }))

  return { gateway: { request } as unknown as ElidiaGateway, request }
}

beforeEach(() => {
  api.mockReset()
})

afterEach(() => {
  cleanup()
  vi.restoreAllMocks()
})

describe('PersonasSettings', () => {
  it('groups the catalogue by category and shows what each persona works from', async () => {
    installBridge(async () => catalogue())

    render(<PersonasSettings gateway={fakeGateway().gateway} query="" />)

    expect(await screen.findByText('Accountant')).toBeTruthy()
    expect(api).toHaveBeenCalledWith({ path: '/api/personas' })
    expect(screen.getByText('Finance')).toBeTruthy()
    expect(screen.getByText('Marketing')).toBeTruthy()
    expect(screen.getByText('Tally exports, Excel workbooks')).toBeTruthy()
    expect(screen.getByText('Reconciliations, GST filings')).toBeTruthy()
  })

  it('filters on inputs and outputs, not only the title', async () => {
    installBridge(async () => catalogue())

    render(<PersonasSettings gateway={fakeGateway().gateway} query="gst" />)

    expect(await screen.findByText('Accountant')).toBeTruthy()
    expect(screen.queryByText('Marketing Manager')).toBeNull()
  })

  it('marks recommended skills that are not installed', async () => {
    installBridge(async () => catalogue())

    render(<PersonasSettings gateway={fakeGateway().gateway} query="" />)

    const missing = await screen.findByText('not-installed-skill')

    expect(missing.getAttribute('title')).toBe('Not installed on this machine')
    expect(screen.getByText('excel-author').getAttribute('title')).toBe('Installed')
  })

  it('applies the chosen persona through the gateway and marks it active', async () => {
    installBridge(async () => catalogue())

    const { gateway, request } = fakeGateway()

    render(<PersonasSettings gateway={gateway} query="" />)

    // Catalogue order is Finance first, so the first "Use persona" button is
    // the Accountant card.
    const [accountantButton] = await screen.findAllByRole('button', { name: 'Use persona' })

    fireEvent.click(accountantButton)

    await waitFor(() =>
      expect(request).toHaveBeenCalledWith('config.set', { key: 'personality', value: 'accountant' })
    )
    expect(await screen.findByText('Active')).toBeTruthy()
  })

  it('clears the persona with the same key the gateway expects', async () => {
    installBridge(async () => catalogue({ selected: 'accountant' }))

    const { gateway, request } = fakeGateway()

    render(<PersonasSettings gateway={gateway} query="" />)

    fireEvent.click(await screen.findByRole('button', { name: /No persona/ }))

    await waitFor(() => expect(request).toHaveBeenCalledWith('config.set', { key: 'personality', value: 'none' }))
  })

  it('explains a failed load instead of rendering an empty catalogue', async () => {
    installBridge(async () => Promise.reject(new Error('gateway offline')))

    render(<PersonasSettings gateway={fakeGateway().gateway} query="" />)

    expect(await screen.findByText(/Could not load the persona catalogue: gateway offline/)).toBeTruthy()
  })
})
