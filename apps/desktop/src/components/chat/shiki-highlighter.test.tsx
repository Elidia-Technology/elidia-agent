import { render, waitFor } from '@testing-library/react'
import type { FC, ReactNode } from 'react'
import { beforeEach, describe, expect, it } from 'vitest'

import { ThemeProvider } from '@/themes'

import { SyntaxHighlighter } from './shiki-highlighter'

const MODE_KEY = 'elidia-desktop-mode-v1'

/** Streamdown hands the adapter its own `Pre`/`Code`; the card owns the styling. */
const Pre: FC<{ children?: ReactNode; className?: string }> = ({ children, className }) => (
  <pre className={className}>{children}</pre>
)

const Code: FC<{ children?: ReactNode; className?: string }> = ({ children, className }) => (
  <code className={className}>{children}</code>
)

const renderIn = (mode: 'dark' | 'light') => {
  window.localStorage.setItem(MODE_KEY, mode)

  return render(
    <ThemeProvider>
      <SyntaxHighlighter
        code={'const answer = 42'}
        components={{ Code, Pre }}
        language="typescript"
      />
    </ThemeProvider>
  )
}

beforeEach(() => {
  window.localStorage.clear()
})

describe('SyntaxHighlighter theme wiring', () => {
  it('highlights light mode with the light theme', async () => {
    const { container } = renderIn('light')

    await waitFor(() => {
      expect(container.innerHTML).toContain('github-light-default')
    })

    // Regression: with `defaultColor="light-dark()"` the token colours followed
    // CSS `color-scheme` while the card background came from the chat surface,
    // which rendered white-on-white code panels.
    expect(container.innerHTML).not.toContain('github-dark-default')

    // The painted surface must equal `--ui-code-surface` in `:root`, so token
    // colours always sit on their own background. react-shiki normalises the
    // theme's `#ffffff` to the equivalent `rgb()` form.
    expect(container.innerHTML).toContain('rgb(255, 255, 255)')
  })

  it('highlights dark mode with the dark theme', async () => {
    const { container } = renderIn('dark')

    await waitFor(() => {
      expect(container.innerHTML).toContain('github-dark-default')
    })

    expect(container.innerHTML).not.toContain('github-light-default')

    // Same invariant in dark mode: `--ui-code-surface` under `.dark` is
    // `#0d1117`, which react-shiki emits as `rgb(13, 17, 23)`.
    expect(container.innerHTML).toContain('rgb(13, 17, 23)')
  })
})
