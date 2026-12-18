import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import type { ElidiaConfigRecord } from '@/types/elidia'

const getElidiaConfigRecord = vi.fn()
const getElidiaConfigDefaults = vi.fn()
const getElidiaConfigSchema = vi.fn()
const saveElidiaConfig = vi.fn()
const getElevenLabsVoices = vi.fn()
const getGlobalModelInfo = vi.fn()
const getGlobalModelOptions = vi.fn()
const getAuxiliaryModels = vi.fn()
const setModelAssignment = vi.fn()

vi.mock('@/elidia', () => ({
  getAuxiliaryModels: () => getAuxiliaryModels(),
  getElevenLabsVoices: () => getElevenLabsVoices(),
  getElidiaConfigDefaults: () => getElidiaConfigDefaults(),
  getElidiaConfigRecord: () => getElidiaConfigRecord(),
  getElidiaConfigSchema: () => getElidiaConfigSchema(),
  getGlobalModelInfo: () => getGlobalModelInfo(),
  getGlobalModelOptions: () => getGlobalModelOptions(),
  saveElidiaConfig: (config: ElidiaConfigRecord) => saveElidiaConfig(config),
  setModelAssignment: (body: unknown) => setModelAssignment(body)
}))

const CONFIG = {
  auxiliary: { vision: { api_key: 'sk-test-secret' } },
  logging: { level: 'INFO' },
  model_context_length: 0,
  web: { search_backend: 'brave' }
}

const SCHEMA = {
  category_order: ['general', 'auxiliary', 'logging'],
  fields: {
    'auxiliary.vision.api_key': { category: 'auxiliary', description: 'Key for vision calls', type: 'string' },
    'display.personality': { category: 'display', type: 'select' },
    'hot_folder.enabled': { category: 'general', type: 'boolean' },
    'logging.level': { category: 'logging', type: 'string' },
    model: { category: 'general', type: 'string' },
    model_context_length: { category: 'general', type: 'number' },
    'web.search_backend': { category: 'general', description: 'Which search backend web_search uses', type: 'string' }
  }
}

beforeEach(() => {
  getElidiaConfigRecord.mockResolvedValue(CONFIG)
  getElidiaConfigDefaults.mockResolvedValue({})
  getElidiaConfigSchema.mockResolvedValue(SCHEMA)
  saveElidiaConfig.mockResolvedValue({ ok: true })
  getElevenLabsVoices.mockResolvedValue({ available: false, voices: [] })
})

afterEach(() => {
  cleanup()
  vi.clearAllMocks()
})

async function renderAllSettings(query = '') {
  const { ConfigSettings } = await import('./config-settings')

  return render(<ConfigSettings activeSectionId="all" importInputRef={{ current: null }} query={query} />)
}

describe('ConfigSettings — all settings', () => {
  it('lists the schema keys no curated section owns', async () => {
    await renderAllSettings()

    expect(await screen.findByText('Search Backend')).toBeTruthy()
    expect(screen.getByText('web.search_backend')).toBeTruthy()
    expect(screen.getByText('Level')).toBeTruthy()
    expect(screen.getByText('Api Key')).toBeTruthy()
    expect(screen.getByText(/3 of them live outside the curated sections/)).toBeTruthy()
  })

  it('leaves keys owned by a curated section or another pane out of the list', async () => {
    await renderAllSettings()

    await screen.findByText('Search Backend')

    // Curated: owned by the Model section.
    expect(screen.queryByText('model_context_length')).toBeNull()
    // Owned by the Personas pane.
    expect(screen.queryByText('display.personality')).toBeNull()
    // Owned by the Documents pane.
    expect(screen.queryByText('hot_folder.enabled')).toBeNull()
  })

  it('searches every schema key and says which section owns it', async () => {
    await renderAllSettings('search_backend')

    expect(await screen.findByText('1 result')).toBeTruthy()
    expect(screen.getByText('Search Backend')).toBeTruthy()
    expect(screen.getByText('General')).toBeTruthy()
  })

  it('finds a curated key from search as well', async () => {
    await renderAllSettings('model_context')

    expect(await screen.findByText('1 result')).toBeTruthy()
    expect(screen.getByText('Context Window')).toBeTruthy()
    expect(screen.getByText('Model')).toBeTruthy()
  })

  it('masks credential values', async () => {
    await renderAllSettings()

    const input = (await screen.findByDisplayValue('sk-test-secret')) as HTMLInputElement

    expect(input.type).toBe('password')
  })

  it('saves an edit to a key outside the curated sections', async () => {
    await renderAllSettings()

    fireEvent.change(await screen.findByDisplayValue('brave'), { target: { value: 'serper' } })

    await waitFor(() => expect(saveElidiaConfig).toHaveBeenCalled(), { timeout: 3_000 })

    const saved = saveElidiaConfig.mock.calls.at(-1)?.[0] as ElidiaConfigRecord

    expect(saved.web).toEqual({ search_backend: 'serper' })
  })
})
