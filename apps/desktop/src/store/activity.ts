import { atom } from 'nanostores'

import { sessionTitle } from '@/lib/chat-runtime'
import type { PreviewServerRestart } from '@/store/preview'
import type { ActionStatusResponse, SessionInfo } from '@/types/elidia'

const HISTORY_LIMIT = 8
const COMPLETED_TTL_MS = 5 * 60 * 1000

export type RailTaskStatus = 'error' | 'running' | 'success'

export interface RailTask {
  id: string
  label: string
  detail: string
  status: RailTaskStatus
  updatedAt: number
  /** Runtime session id for session rows — lets the activity view open or
   *  interrupt the exact session that is running. */
  sessionId?: string
  /** Model reported by the stored session, when known. */
  model?: string
  /** Workspace the session runs in, when known. */
  cwd?: string
  /** Captured output of a background desktop action (already redacted by the
   *  action runner), so the activity view can show logs without a new RPC. */
  lines?: string[]
}

export interface DesktopActionTask {
  status: ActionStatusResponse
  updatedAt: number
}

export const $desktopActionTasks = atom<Record<string, DesktopActionTask>>({})

export function upsertDesktopActionTask(status: ActionStatusResponse): void {
  $desktopActionTasks.set(prune({ ...$desktopActionTasks.get(), [status.name]: { status, updatedAt: Date.now() } }))
}

export function buildRailTasks(
  workingSessionIds: readonly string[],
  sessions: readonly SessionInfo[],
  previewRestart: PreviewServerRestart | null,
  actionTasks: Record<string, DesktopActionTask>
): RailTask[] {
  const sessionsById = new Map(sessions.map(session => [session.id, session]))

  const sessionTasks: RailTask[] = workingSessionIds.map((id, index) => {
    const session = sessionsById.get(id)

    return {
      id: `session:${id}`,
      label: session ? sessionTitle(session) : 'Session task',
      detail: 'Agent task running',
      status: 'running',
      updatedAt: session?.last_active || Date.now() - index,
      sessionId: id,
      model: session?.model ?? undefined,
      cwd: session?.cwd ?? undefined
    }
  })

  const previewTasks: RailTask[] = previewRestart
    ? [
        {
          id: `preview:${previewRestart.taskId}`,
          label: 'Preview restart',
          detail: previewRestart.message || previewRestart.url,
          status:
            previewRestart.status === 'error' ? 'error' : previewRestart.status === 'running' ? 'running' : 'success',
          updatedAt: Date.now()
        }
      ]
    : []

  // Pruning runs on write, so a finished action whose TTL elapsed while the
  // user sat still would otherwise linger here forever. Expire on read too.
  const now = Date.now()

  const actions: RailTask[] = Object.values(actionTasks)
    .filter(({ status, updatedAt }) => status.running || now - updatedAt <= COMPLETED_TTL_MS)
    .map(({ status, updatedAt }) => ({
      id: `action:${status.name}`,
      label: status.name,
      detail: actionDetail(status),
      status: actionStatus(status),
      updatedAt,
      lines: status.lines
    }))

  return [...sessionTasks, ...previewTasks, ...actions].sort((left, right) => right.updatedAt - left.updatedAt)
}

function actionStatus(status: ActionStatusResponse): RailTaskStatus {
  if (status.running) {
    return 'running'
  }

  return status.exit_code === 0 ? 'success' : 'error'
}

function actionDetail(status: ActionStatusResponse): string {
  if (status.running) {
    return 'Running'
  }

  return status.exit_code === 0 ? 'Completed' : `Failed (${status.exit_code ?? 'unknown'})`
}

function prune(tasks: Record<string, DesktopActionTask>): Record<string, DesktopActionTask> {
  const now = Date.now()

  return Object.fromEntries(
    Object.entries(tasks)
      .filter(([, task]) => task.status.running || now - task.updatedAt <= COMPLETED_TTL_MS)
      .sort(([, left], [, right]) => right.updatedAt - left.updatedAt)
      .slice(0, HISTORY_LIMIT)
  )
}
