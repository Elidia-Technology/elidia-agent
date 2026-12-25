/**
 * One shiki theme per resolved app mode.
 *
 * The highlighter used to pass BOTH themes to shiki with
 * `defaultColor="light-dark()"`, which emits `color: light-dark(#light, #dark)`
 * and lets the CSS `color-scheme` property pick a side at paint time. That
 * couples the syntax colour to a CSS property that is set in a different place
 * from the surface the code is drawn on: any disagreement between the two (a
 * skin whose chat surface stays light while `color-scheme` resolves dark, a
 * window that never ran `applyTheme`, a `light-dark()`-unaware engine) renders
 * near-white tokens on a near-white card — a blank-looking code panel.
 *
 * Selecting the theme from the same React state that paints the surface removes
 * that whole failure class: the background and the token colours always come
 * from the same mode.
 */
export type ShikiMode = 'dark' | 'light'

export const SHIKI_THEME_BY_MODE = {
  dark: 'github-dark-default',
  light: 'github-light-default'
} as const satisfies Record<ShikiMode, string>

export const shikiThemeFor = (mode: ShikiMode): (typeof SHIKI_THEME_BY_MODE)[ShikiMode] =>
  SHIKI_THEME_BY_MODE[mode]
