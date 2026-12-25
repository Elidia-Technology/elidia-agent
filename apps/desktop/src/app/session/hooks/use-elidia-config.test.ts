import { act, renderHook } from '@testing-library/react'
import type { MutableRefObject } from 'react'
import { beforeEach, describe, expect, it, vi } from 'vitest'

const mocks = vi.hoisted(() => ({
  getElidiaConfig: vi.fn(),
  getElidiaConfigDefaults: vi.fn(),
  getPersonas: vi.fn()
}))

vi.mock('@/elidia', () => ({
  getElidiaConfig: () => mocks.getElidiaConfig(),
  getElidiaConfigDefaults: () => mocks.getElidiaConfigDefaults(),
  getPersonas: () => mocks.getPersonas()
}))

import { $busyInputMode, DEFAULT_BUSY_INPUT_MODE } from '@/store/busy-input'

import { useElidiaConfig } from './use-elidia-config'

/**
 * The busy-input mode must come from the RAW config (`config.get {key:'full'}`).
 * `/api/config` deep-merges the framework defaults, so it always reports
 * `interrupt` — the CLI default — and would make a follow-up typed mid-turn
 * cancel the running turn. These tests drive the real hook: the merged payload
 * says `interrupt` in every case, and only the raw one may decide.
 */
const MERGED = { display: { busy_input_mode: 'interrupt' } }

const renderConfig = (requestGateway: (method: string, params?: Record<string, unknown>) => Promise<any>) =>
  renderHook(() =>
    useElidiaConfig({
      activeSessionIdRef: { current: null } as MutableRefObject<string | null>,
      refreshProjectBranch: async () => {},
      requestGateway
    })
  )

const refresh = async (result: { current: { refreshElidiaConfig: () => Promise<void> } }) => {
  await act(async () => {
    await result.current.refreshElidiaConfig()
  })
}

describe('useElidiaConfig — busy input mode', () => {
  beforeEach(() => {
    mocks.getElidiaConfig.mockResolvedValue(MERGED)
    mocks.getElidiaConfigDefaults.mockResolvedValue(MERGED)
    mocks.getPersonas.mockResolvedValue(null)
    $busyInputMode.set(DEFAULT_BUSY_INPUT_MODE)
  })

  it('uses the desktop default when the raw config never set the key', async () => {
    const requestGateway = vi.fn(async () => ({ config: { display: {} } }))
    const { result } = renderConfig(requestGateway)

    await refresh(result)

    expect(requestGateway).toHaveBeenCalledWith('config.get', { key: 'full' })
    expect($busyInputMode.get()).toBe('steer')
  })

  it('honours an explicit interrupt set in the raw config', async () => {
    const requestGateway = vi.fn(async () => ({ config: { display: { busy_input_mode: 'interrupt' } } }))
    const { result } = renderConfig(requestGateway)

    await refresh(result)

    expect($busyInputMode.get()).toBe('interrupt')
  })

  it('honours queue and steer from the raw config', async () => {
    for (const mode of ['queue', 'steer'] as const) {
      const requestGateway = vi.fn(async () => ({ config: { display: { busy_input_mode: mode } } }))
      const { result } = renderConfig(requestGateway)

      await refresh(result)

      expect($busyInputMode.get()).toBe(mode)
    }
  })

  it('falls back to the desktop default for an unrecognised raw value', async () => {
    const requestGateway = vi.fn(async () => ({ config: { display: { busy_input_mode: 'drop' } } }))
    const { result } = renderConfig(requestGateway)

    await refresh(result)

    expect($busyInputMode.get()).toBe('steer')
  })

  it('keeps the last-good mode when the raw read fails', async () => {
    $busyInputMode.set('queue')

    const requestGateway = vi.fn(async () => {
      throw new Error('gateway not connected')
    })

    const { result } = renderConfig(requestGateway)

    await refresh(result)

    expect($busyInputMode.get()).toBe('queue')
  })
})
