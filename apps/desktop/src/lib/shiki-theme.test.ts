import { describe, expect, it } from 'vitest'

import { SHIKI_THEME_BY_MODE, shikiThemeFor } from './shiki-theme'

describe('shikiThemeFor', () => {
  it('picks a distinct theme per colour mode', () => {
    expect(shikiThemeFor('light')).not.toBe(shikiThemeFor('dark'))
  })

  it('maps each mode to the matching GitHub theme', () => {
    // The theme must agree with `--ui-code-surface` in styles.css: a light
    // theme on a dark surface (or the reverse) is exactly the white-on-white
    // code panel this replaces.
    expect(SHIKI_THEME_BY_MODE.light).toBe('github-light-default')
    expect(SHIKI_THEME_BY_MODE.dark).toBe('github-dark-default')
  })
})
