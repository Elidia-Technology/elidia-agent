import { describe, expect, it } from 'vitest'

import type { ElidiaConfigRecord } from '@/types/elidia'

import { getNested, providerGroup, providerPriority, setNested } from './helpers'

describe('settings helpers', () => {
  it('reads and writes nested config paths', () => {
    const config: ElidiaConfigRecord = { display: { theme: 'mono' } }
    const next = setNested(config, 'display.theme', 'slate')

    expect(getNested(next, 'display.theme')).toBe('slate')
    expect(getNested(config, 'display.theme')).toBe('mono')
  })

  it('rejects prototype-polluting config paths', () => {
    const config: ElidiaConfigRecord = {}

    expect(() => setNested(config, '__proto__.polluted', true)).toThrow('Unsafe config path')
    expect(() => setNested(config, 'constructor.prototype.polluted', true)).toThrow('Unsafe config path')
    expect(({} as Record<string, unknown>).polluted).toBeUndefined()
  })
})

describe('provider grouping', () => {
  it('files SenseNova keys under their own provider group', () => {
    expect(providerGroup('SENSENOVA_API_KEY')).toBe('SenseNova (SenseTime)')
    expect(providerGroup('SENSENOVA_BASE_URL')).toBe('SenseNova (SenseTime)')
    expect(providerPriority('SenseNova (SenseTime)')).toBeLessThan(99)
  })

  it('keeps unknown keys in the Other group', () => {
    expect(providerGroup('SOME_UNLISTED_VAR')).toBe('Other')
    expect(providerPriority('Other')).toBe(99)
  })
})
