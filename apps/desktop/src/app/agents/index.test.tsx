import { cleanup, fireEvent, render, screen } from '@testing-library/react'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { $desktopActionTasks } from '@/store/activity'
import { $previewServerRestart } from '@/store/preview'
import { $activeSessionId, $sessions, $workingSessionIds } from '@/store/session'
import { $subagentsBySession } from '@/store/subagents'
import type { SessionInfo } from '@/types/elidia'

import { AgentsView } from './index'

const T0 = 1_700_000_000_000

// jsdom has no Web Animations API; the enter animation calls el.animate().
Element.prototype.animate = function animate() {
  return { cancel: () => {}, finished: Promise.resolve() } as unknown as Animation
}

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

function renderView(props: { onInterruptSession?: (sessionId: string) => void; onOpenSession?: (id: string) => void } = {}) {
  return render(
    <AgentsView
      onClose={() => undefined}
      onInterruptSession={props.onInterruptSession}
      onOpenSession={props.onOpenSession ?? (() => undefined)}
    />
  )
}

describe('AgentsView', () => {
  beforeEach(() => {
    $activeSessionId.set(null)
    $sessions.set([])
    $workingSessionIds.set([])
    $desktopActionTasks.set({})
    $previewServerRestart.set(null)
    $subagentsBySession.set({})
  })

  afterEach(() => {
    cleanup()
    $activeSessionId.set(null)
    $sessions.set([])
    $workingSessionIds.set([])
    $desktopActionTasks.set({})
    $previewServerRestart.set(null)
    $subagentsBySession.set({})
    vi.useRealTimers()
  })

  it('lists the sessions counted by the statusbar badge instead of an empty popup', () => {
    $workingSessionIds.set(['sess-1'])
    $sessions.set([makeSession()])

    renderView()

    expect(screen.getByText('Refactor billing')).toBeTruthy()
    expect(screen.getByText(/Running sessions/)).toBeTruthy()
    expect(screen.getByText(/1 running/)).toBeTruthy()
    expect(screen.queryByText('Nothing is running')).toBeNull()
  })

  it('opens and interrupts the exact session from its row', () => {
    const onOpenSession = vi.fn()
    const onInterruptSession = vi.fn()

    $workingSessionIds.set(['sess-1'])
    $sessions.set([makeSession()])

    renderView({ onInterruptSession, onOpenSession })

    fireEvent.click(screen.getByRole('button', { name: 'Open' }))
    fireEvent.click(screen.getByRole('button', { name: /Stop/ }))

    expect(onOpenSession).toHaveBeenCalledWith('sess-1')
    expect(onInterruptSession).toHaveBeenCalledWith('sess-1')
  })

  it('shows background tasks with their captured output on demand', () => {
    $desktopActionTasks.set({
      'npm test': {
        status: { exit_code: 1, lines: ['1 failing test', 'assertion error'], name: 'npm test', pid: 99, running: false },
        updatedAt: Date.now()
      }
    })

    renderView()

    expect(screen.getByText('npm test')).toBeTruthy()
    expect(screen.getByText(/Failed \(1\)/)).toBeTruthy()
    expect(screen.queryByText(/1 failing test/)).toBeNull()

    fireEvent.click(screen.getByRole('button', { name: 'Show output' }))

    expect(screen.getByText(/1 failing test/)).toBeTruthy()
  })

  it('states that nothing is running when every source is idle', () => {
    renderView()

    expect(screen.getByText('Nothing is running')).toBeTruthy()
  })

  it('renders the preview restart as its own background task', () => {
    $previewServerRestart.set({ message: 'port in use', status: 'error', taskId: 'task-9', url: 'http://127.0.0.1:5174' })

    renderView()

    expect(screen.getByText('Preview restart')).toBeTruthy()
    expect(screen.getByText(/port in use/)).toBeTruthy()
    expect(screen.queryByText('Nothing is running')).toBeNull()
  })

  it('shows the subagent tree of the active session', () => {
    $activeSessionId.set('sess-1')
    $sessions.set([makeSession()])
    $subagentsBySession.set({
      'sess-1': [
        {
          filesRead: [],
          filesWritten: [],
          goal: 'Map the billing module',
          id: 'sub-1',
          model: 'gpt-test',
          parentId: null,
          startedAt: T0,
          status: 'running',
          stream: [],
          taskCount: 1,
          taskIndex: 0,
          updatedAt: T0
        }
      ]
    })

    renderView()

    expect(screen.getByText('Map the billing module')).toBeTruthy()
    expect(screen.getByText(/Subagents/)).toBeTruthy()
  })
})
