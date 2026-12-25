import { describe, expect, it } from 'vitest'

import { BUILTIN_THEMES, DEFAULT_SKIN_NAME, renderedModeFor } from '@/themes'
import type { DesktopThemeColors } from '@/themes'

/**
 * `renderedModeFor` decides whether the `.dark` class is applied, which is what
 * every per-mode token — including `--ui-code-surface`, the surface behind
 * highlighted code — is keyed off. Anything that picks its own colours (the
 * shiki theme in particular) must agree with it, or the tokens and the surface
 * disagree and code renders invisible. A palette may be bright in dark mode or
 * dark in light mode, so the requested mode alone is not enough.
 */
const paletteWith = (background: string): DesktopThemeColors => ({
  ...BUILTIN_THEMES[DEFAULT_SKIN_NAME].colors,
  background
})

describe('renderedModeFor', () => {
  it('renders a dark background as dark', () => {
    expect(renderedModeFor(paletteWith('#0d1117'), 'dark')).toBe('dark')
  })

  it('renders a bright background as light', () => {
    expect(renderedModeFor(paletteWith('#ffffff'), 'light')).toBe('light')
  })

  it('renders a palette that stays bright in dark mode as light', () => {
    expect(renderedModeFor(paletteWith('#f5f5f5'), 'dark')).toBe('light')
  })

  it('renders a palette that stays dark in light mode as dark', () => {
    expect(renderedModeFor(paletteWith('#111827'), 'light')).toBe('dark')
  })

  it('falls back to the requested mode when the background cannot be parsed', () => {
    expect(renderedModeFor(paletteWith('oklch(0.2 0 0)'), 'dark')).toBe('dark')
    expect(renderedModeFor(paletteWith('oklch(0.2 0 0)'), 'light')).toBe('light')
  })

  it('renders the dark palette of every built-in skin as dark', () => {
    for (const [name, theme] of Object.entries(BUILTIN_THEMES)) {
      expect(renderedModeFor(theme.darkColors ?? theme.colors, 'dark'), name).toBe('dark')
    }
  })
})
