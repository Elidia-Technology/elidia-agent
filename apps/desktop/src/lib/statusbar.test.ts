import { describe, expect, it } from 'vitest'

import type { UsageStats } from '@/types/elidia'

import { contextBarLabel, contextTooltip, formatK, usageContextLabel } from './statusbar'

const base: UsageStats = {
  calls: 1,
  input: 0,
  output: 0,
  total: 0
}

describe('formatK', () => {
  it('formats magnitudes', () => {
    expect(formatK(0)).toBe('0')
    expect(formatK(1_500)).toBe('1.5k')
    expect(formatK(2_400_000)).toBe('2.4M')
    expect(formatK(-5)).toBe('0')
  })
})

describe('usageContextLabel', () => {
  it('shows provider-reported prompt size against the model window', () => {
    expect(usageContextLabel({ ...base, context_max: 200_000, context_used: 12_000 })).toBe('12.0k/200.0k')
  })

  it('marks a rough preflight estimate so it is not mistaken for a real count', () => {
    expect(
      usageContextLabel({ ...base, context_max: 200_000, context_estimated: true, context_used: 12_000 })
    ).toBe('~12.0k/200.0k')
  })

  it('falls back to the cumulative token label only when the window is unknown', () => {
    expect(usageContextLabel({ ...base, total: 5_000 })).toBe('5.0k tok')
    expect(usageContextLabel(base)).toBe('')
  })
})

describe('contextBarLabel', () => {
  it('renders the bar with the percentage', () => {
    expect(contextBarLabel({ ...base, context_max: 200_000, context_percent: 25 })).toBe(
      '[███░░░░░░░] 25%'
    )
  })

  it('appends the auto-compression threshold', () => {
    expect(
      contextBarLabel({
        ...base,
        context_max: 200_000,
        context_percent: 25,
        context_threshold: 100_000,
        context_threshold_percent: 50
      })
    ).toBe('[███░░░░░░░] 25% · auto 50%')
  })

  it('marks estimated percentages and clamps out-of-range values', () => {
    expect(
      contextBarLabel({
        ...base,
        context_estimated: true,
        context_max: 200_000,
        context_percent: 130
      })
    ).toBe('[██████████] ~100%')
  })

  it('renders nothing without a model window', () => {
    expect(contextBarLabel({ ...base, context_percent: 10 })).toBe('')
  })

  it('shows 0% truthfully right after a compression instead of a stale number', () => {
    expect(
      contextBarLabel({
        ...base,
        compressions: 2,
        context_max: 200_000,
        context_percent: 0,
        context_used: 0
      })
    ).toBe('[░░░░░░░░░░] 0%')
  })
})

describe('contextTooltip', () => {
  it('explains the model window and threshold', () => {
    const hint = contextTooltip({
      ...base,
      compressions: 1,
      context_max: 200_000,
      context_threshold: 100_000,
      context_threshold_percent: 50,
      context_used: 12_000
    })

    expect(hint).toContain('12.0k of 200.0k tokens')
    expect(hint).toContain('provider-reported')
    expect(hint).toContain('auto-compression at 100.0k (50%)')
    expect(hint).toContain('1 compression')
    expect(hint).not.toContain('re-measured')
  })

  it('flags the estimate and the post-compression re-measure state', () => {
    const hint = contextTooltip({
      ...base,
      compressions: 3,
      context_estimated: true,
      context_max: 200_000,
      context_used: 12_000
    })

    expect(hint).toContain('estimated from the last preflight')
    expect(hint).toContain('3 compressions')

    const remeasuring = contextTooltip({
      ...base,
      compressions: 1,
      context_max: 200_000,
      context_used: 0
    })

    expect(remeasuring).toContain('re-measured after compression')
  })

  it('says the window is unknown when the model has no resolved context length', () => {
    expect(contextTooltip(base)).toBe('Context usage — model window unknown')
  })
})
