import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import type { PreviewServerRestart } from '@/store/preview'
import type { ActionStatusResponse, SessionInfo } from '@/types/elidia'

import { $desktopActionTasks, buildRailTasks, type DesktopActionTask, upsertDesktopActionTask } from './activity'

const T0 = 1_700_000_000_000

function makeSession(overrides: Partial<SessionInfo> = {}): SessionInfo {
  return {
    cwd: '/Users/dev/project',
    ended_at: null,
    id: 'sess-1',
    input_tokens: 0,
    is_active: true,
    last_active: T0,
    message_count: 1,
    model: 'gpt-test',
    output_tokens: 0,
    preview: null,
    source: null,
    started_at: T0 - 60_000,
    title: 'Refactor billing',
    tool_call_count: 0,
    ...overrides
  }
}

function makeAction(overrides: Partial<ActionStatusResponse> = {}): ActionStatusResponse {
  return {
    exit_code: 0,
    lines: ['done'],
    name: 'npm test',
    pid: 4242,
    running: false,
    ...overrides
  }
}

const restart = (overrides: Partial<PreviewServerRestart> = {}): PreviewServerRestart => ({
  status: 'running',
  taskId: 'task-1',
  url: 'http://127.0.0.1:5174',
  ...overrides
})

describe('buildRailTasks', () => {
  beforeEach(() => {
    $desktopActionTasks.set({})
    vi.useFakeTimers()
    vi.setSystemTime(T0)
  })

  afterEach(() => {
    $desktopActionTasks.set({})
    vi.useRealTimers()
  })

  it('builds a running row for each working session with the data the activity view needs', () => {
    const tasks = buildRailTasks(['sess-1'], [makeSession()], null, {})

    expect(tasks).toHaveLength(1)
    expect(tasks[0]).toMatchObject({
      detail: 'Agent task running',
      id: 'session:sess-1',
      label: 'Refactor billing',
      model: 'gpt-test',
      cwd: '/Users/dev/project',
      sessionId: 'sess-1',
      status: 'running',
      updatedAt: T0
    })
  })

  it('falls back to preview text, then a generic label, for sessions without a title', () => {
    const titled = buildRailTasks(['sess-1'], [makeSession({ preview: 'hello there', title: null })], null, {})

    expect(titled[0]?.label).toBe('hello there')

    const unknown = buildRailTasks(['sess-missing'], [], null, {})

    expect(unknown[0]?.label).toBe('Session task')
    expect(unknown[0]?.sessionId).toBe('sess-missing')
    expect(unknown[0]?.model).toBeUndefined()
    expect(unknown[0]?.cwd).toBeUndefined()
  })

  it('maps background action exit codes to statuses and keeps the captured output', () => {
    const actionTasks: Record<string, DesktopActionTask> = {
      ok: { status: makeAction({ lines: ['all green'], name: 'ok' }), updatedAt: T0 + 2 },
      bad: { status: makeAction({ exit_code: 2, lines: ['boom'], name: 'bad' }), updatedAt: T0 + 1 },
      busy: { status: makeAction({ exit_code: null, name: 'busy', running: true }), updatedAt: T0 + 3 }
    }

    const tasks = buildRailTasks([], [], null, actionTasks)

    expect(tasks.map(task => [task.id, task.status, task.detail])).toEqual([
      ['action:busy', 'running', 'Running'],
      ['action:ok', 'success', 'Completed'],
      ['action:bad', 'error', 'Failed (2)']
    ])
    expect(tasks.find(task => task.id === 'action:ok')?.lines).toEqual(['all green'])
    expect(tasks.find(task => task.id === 'action:busy')?.sessionId).toBeUndefined()
  })

  it('surfaces a preview restart as a background task with its own status', () => {
    const running = buildRailTasks([], [], restart(), {})

    expect(running[0]).toMatchObject({
      detail: 'http://127.0.0.1:5174',
      id: 'preview:task-1',
      label: 'Preview restart',
      status: 'running'
    })

    expect(buildRailTasks([], [], restart({ status: 'error', message: 'port in use' }), {})[0]).toMatchObject({
      detail: 'port in use',
      status: 'error'
    })

    expect(buildRailTasks([], [], restart({ status: 'complete' }), {})[0]?.status).toBe('success')
  })

  it('sorts every source newest-first so the view mirrors the statusbar counter', () => {
    const actionTasks: Record<string, DesktopActionTask> = {
      later: { status: makeAction({ name: 'later' }), updatedAt: T0 + 10 }
    }

    const tasks = buildRailTasks(['sess-1'], [makeSession({ last_active: T0 - 10 })], restart(), actionTasks)

    expect(tasks.map(task => task.id)).toEqual(['action:later', 'preview:task-1', 'session:sess-1'])
  })

  it('expires completed actions after five minutes but keeps running ones', () => {
    upsertDesktopActionTask(makeAction({ name: 'done' }))
    upsertDesktopActionTask(makeAction({ name: 'long', running: true }))

    vi.setSystemTime(T0 + 5 * 60 * 1000 + 1)

    // Read-side: the view must not keep showing a finished action forever.
    const visible = buildRailTasks([], [], null, $desktopActionTasks.get())

    expect(visible.map(task => task.id)).toEqual(['action:long'])

    // Write-side: the store drops it on the next update as well.
    upsertDesktopActionTask(makeAction({ name: 'next' }))

    expect(Object.keys($desktopActionTasks.get()).sort()).toEqual(['long', 'next'])
  })
})

describe('upsertDesktopActionTask', () => {
  beforeEach(() => {
    $desktopActionTasks.set({})
    vi.useFakeTimers()
    vi.setSystemTime(T0)
  })

  afterEach(() => {
    $desktopActionTasks.set({})
    vi.useRealTimers()
  })

  it('tracks each action by name and keeps the latest status', () => {
    upsertDesktopActionTask(makeAction({ name: 'build', running: true }))
    upsertDesktopActionTask(makeAction({ exit_code: 1, lines: ['failed'], name: 'build' }))

    const tasks = $desktopActionTasks.get()

    expect(Object.keys(tasks)).toEqual(['build'])
    expect(tasks.build?.status.exit_code).toBe(1)
    expect(tasks.build?.status.lines).toEqual(['failed'])
    expect(tasks.build?.updatedAt).toBe(T0)
  })

  it('caps the history at the eight most recent actions', () => {
    for (let i = 0; i < 12; i += 1) {
      upsertDesktopActionTask(makeAction({ name: `task-${i}` }))
    }

    expect(Object.keys($desktopActionTasks.get())).toHaveLength(8)
  })
})
