import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import type {
  DesktopEditorSetting,
  DesktopEditorSettingInput,
  DesktopEditorState,
  DesktopEditorTestResult
} from '@/global'

import { DevelopmentSettings } from './development-settings'

const VSCODE_COMMAND = '/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code'

function makeState(patch: Partial<DesktopEditorSetting> = {}): DesktopEditorState {
  return {
    editors: [
      {
        command: VSCODE_COMMAND,
        found: true,
        id: 'vscode',
        label: 'Visual Studio Code',
        source: 'install'
      },
      { command: null, found: false, id: 'cursor', label: 'Cursor', source: null }
    ],
    setting: { command: null, id: 'auto', openOnClick: true, ...patch }
  }
}

function installBridge(state: DesktopEditorState) {
  const editor = {
    get: vi.fn(async () => state),
    open: vi.fn(async () => ({ ok: true })),
    pick: vi.fn(async () => ({ canceled: true, path: null })),
    reset: vi.fn(async () => makeState()),
    set: vi.fn(async (patch: DesktopEditorSettingInput) => makeState({ ...state.setting, ...patch })),
    test: vi.fn(
      async (): Promise<DesktopEditorTestResult> => ({
        editor: { command: VSCODE_COMMAND, id: 'vscode', label: 'Visual Studio Code' },
        ok: true,
        output: '1.96.0'
      })
    )
  }

  Object.defineProperty(window, 'elidiaDesktop', {
    configurable: true,
    value: { editor }
  })

  return editor
}

beforeEach(() => {
  Object.defineProperty(window, 'elidiaDesktop', { configurable: true, value: undefined })
})

afterEach(() => {
  cleanup()
  vi.restoreAllMocks()
})

describe('DevelopmentSettings', () => {
  it('lists every known editor and marks the ones that are not installed', async () => {
    installBridge(makeState())

    render(<DevelopmentSettings query="" />)

    expect(await screen.findByText('Visual Studio Code')).toBeTruthy()
    expect(screen.getByText('Cursor')).toBeTruthy()
    expect(screen.getByText('Not found')).toBeTruthy()
    expect(screen.getByText(VSCODE_COMMAND)).toBeTruthy()
  })

  it('saves the selected editor', async () => {
    const editor = installBridge(makeState())

    render(<DevelopmentSettings query="" />)

    fireEvent.click(await screen.findByText('Visual Studio Code'))

    await waitFor(() => expect(editor.set).toHaveBeenCalledWith({ id: 'vscode' }))
  })

  it('reports the real result of the editor test', async () => {
    installBridge(makeState({ id: 'vscode' }))

    render(<DevelopmentSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: /Test editor/ }))

    expect(await screen.findByText('Visual Studio Code responded: 1.96.0')).toBeTruthy()
  })

  it('shows the failure message when the editor cannot start', async () => {
    const editor = installBridge(makeState({ id: 'vscode' }))

    editor.test.mockResolvedValueOnce({ error: 'spawn code ENOENT', ok: false })

    render(<DevelopmentSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: /Test editor/ }))

    expect(await screen.findByText('spawn code ENOENT')).toBeTruthy()
  })

  it('persists the file-tree click behaviour toggle', async () => {
    const editor = installBridge(makeState())

    render(<DevelopmentSettings query="" />)

    fireEvent.click(await screen.findByRole('switch', { name: 'Open files on click' }))

    await waitFor(() => expect(editor.set).toHaveBeenCalledWith({ openOnClick: false }))
  })

  it('resets the editor to automatic', async () => {
    const editor = installBridge(makeState({ id: 'vscode' }))

    render(<DevelopmentSettings query="" />)

    fireEvent.click(await screen.findByRole('button', { name: 'Reset' }))

    await waitFor(() => expect(editor.reset).toHaveBeenCalled())
  })

  it('explains itself instead of pretending when the desktop bridge is missing', () => {
    render(<DevelopmentSettings query="" />)

    expect(screen.getByText(/runs in the Elidia desktop app/i)).toBeTruthy()
  })
})
