import { afterEach, beforeEach, describe, expect, it } from 'vitest'

import {
  $currentCwd,
  adoptSessionCwd,
  getRememberedWorkspaceCwd,
  setCurrentCwd
} from './session'

const STORAGE_KEY = 'elidia.desktop.workspace-cwd'

describe('workspace cwd persistence', () => {
  beforeEach(() => {
    window.localStorage.clear()
    $currentCwd.set('')
  })

  afterEach(() => {
    window.localStorage.clear()
    $currentCwd.set('')
  })

  it('remembers an explicit workspace choice', () => {
    setCurrentCwd('/Users/me/project')

    expect($currentCwd.get()).toBe('/Users/me/project')
    expect(window.localStorage.getItem(STORAGE_KEY)).toBe('/Users/me/project')
    expect(getRememberedWorkspaceCwd()).toBe('/Users/me/project')
  })

  it('clears the remembered key when the workspace is cleared explicitly', () => {
    setCurrentCwd('/Users/me/project')
    setCurrentCwd('')

    expect(window.localStorage.getItem(STORAGE_KEY)).toBeNull()
  })

  it('reflects a resumed session workspace without rewriting the remembered one', () => {
    setCurrentCwd('/Users/me/project')

    setCurrentCwd('/Users/me/other-session', { persist: false })

    expect($currentCwd.get()).toBe('/Users/me/other-session')
    expect(getRememberedWorkspaceCwd()).toBe('/Users/me/project')
  })

  it('never adopts a backend cwd over an existing workspace', () => {
    setCurrentCwd('/Users/me/project')

    const changed = adoptSessionCwd('/opt/elidia-agent')

    expect(changed).toBe(false)
    expect($currentCwd.get()).toBe('/Users/me/project')
    expect(getRememberedWorkspaceCwd()).toBe('/Users/me/project')
  })

  it('never adopts a backend cwd when only the remembered workspace exists', () => {
    window.localStorage.setItem(STORAGE_KEY, '/Users/me/project')
    $currentCwd.set('')

    const changed = adoptSessionCwd('/opt/elidia-agent')

    expect(changed).toBe(false)
    expect($currentCwd.get()).toBe('')
    expect(getRememberedWorkspaceCwd()).toBe('/Users/me/project')
  })

  it('fills an empty workspace on first run without persisting the launch dir', () => {
    const changed = adoptSessionCwd('/opt/elidia-agent')

    expect(changed).toBe(true)
    expect($currentCwd.get()).toBe('/opt/elidia-agent')
    expect(window.localStorage.getItem(STORAGE_KEY)).toBeNull()
    expect(getRememberedWorkspaceCwd()).toBe('')
  })

  it('ignores empty or whitespace-only backend cwds', () => {
    expect(adoptSessionCwd('')).toBe(false)
    expect(adoptSessionCwd('   ')).toBe(false)
    expect(adoptSessionCwd(null)).toBe(false)
    expect(adoptSessionCwd(undefined)).toBe(false)
    expect($currentCwd.get()).toBe('')
  })
})
