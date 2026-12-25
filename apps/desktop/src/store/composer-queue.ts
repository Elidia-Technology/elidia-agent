import { atom } from 'nanostores'

import type { ComposerAttachment } from './composer'

export interface QueuedPromptEntry {
  id: string
  text: string
  attachments: ComposerAttachment[]
  queuedAt: number
}

type QueueState = Record<string, QueuedPromptEntry[]>

const STORAGE_KEY = 'elidia.desktop.composerQueue.v1'

const load = (): QueueState => {
  if (typeof window === 'undefined') {
    return {}
  }

  try {
    const raw = window.localStorage.getItem(STORAGE_KEY)
    const parsed = raw ? JSON.parse(raw) : null

    return parsed && typeof parsed === 'object' && !Array.isArray(parsed) ? (parsed as QueueState) : {}
  } catch {
    return {}
  }
}

const save = (state: QueueState) => {
  if (typeof window === 'undefined') {
    return
  }

  try {
    if (Object.keys(state).length === 0) {
      window.localStorage.removeItem(STORAGE_KEY)
    } else {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state))
    }
  } catch {
    // best-effort: storage may be unavailable, queue still works in-memory
  }
}

export const $queuedPromptsBySession = atom<QueueState>(load())

const writeSession = (sid: string, queue: QueuedPromptEntry[]) => {
  const current = $queuedPromptsBySession.get()
  const next = { ...current }

  if (queue.length === 0) {
    delete next[sid]
  } else {
    next[sid] = queue
  }

  $queuedPromptsBySession.set(next)
  save(next)
}

const sidOf = (key: string | null | undefined): null | string => {
  const trimmed = key?.trim()

  return trimmed ? trimmed : null
}

const queueFor = (sid: string) => $queuedPromptsBySession.get()[sid] ?? []

const nextId = () => `queued-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`

const cloneAttachments = (attachments: ComposerAttachment[]) => attachments.map(a => ({ ...a }))

export const getQueuedPrompts = (key: string | null | undefined): QueuedPromptEntry[] => {
  const sid = sidOf(key)

  return sid ? queueFor(sid) : []
}

export const enqueueQueuedPrompt = (
  key: string | null | undefined,
  payload: { text: string; attachments: ComposerAttachment[] },
  options: { front?: boolean } = {}
): null | QueuedPromptEntry => {
  const sid = sidOf(key)

  if (!sid) {
    return null
  }

  const entry: QueuedPromptEntry = {
    id: nextId(),
    text: payload.text,
    attachments: cloneAttachments(payload.attachments),
    queuedAt: Date.now()
  }

  // `front` is used by the interrupt delivery mode: the message the user just
  // sent outranks anything that was already waiting, so it must be the head the
  // settle handler drains next.
  writeSession(sid, options.front ? [entry, ...queueFor(sid)] : [...queueFor(sid), entry])

  return entry
}

export const dequeueQueuedPrompt = (key: string | null | undefined): null | QueuedPromptEntry => {
  const sid = sidOf(key)

  if (!sid) {
    return null
  }

  const [head, ...rest] = queueFor(sid)

  if (!head) {
    return null
  }

  writeSession(sid, rest)

  return head
}

export const removeQueuedPrompt = (key: string | null | undefined, id: string): boolean => {
  const sid = sidOf(key)

  if (!sid) {
    return false
  }

  const queue = queueFor(sid)
  const next = queue.filter(e => e.id !== id)

  if (next.length === queue.length) {
    return false
  }

  writeSession(sid, next)

  return true
}

export const updateQueuedPrompt = (
  key: string | null | undefined,
  id: string,
  update: { text: string; attachments?: ComposerAttachment[] }
): boolean => {
  const sid = sidOf(key)

  if (!sid) {
    return false
  }

  const queue = queueFor(sid)
  let changed = false

  const next = queue.map(entry => {
    if (entry.id !== id) {
      return entry
    }

    const attachments = update.attachments ? cloneAttachments(update.attachments) : entry.attachments

    if (entry.text === update.text && !update.attachments) {
      return entry
    }

    changed = true

    return { ...entry, text: update.text, attachments }
  })

  if (!changed) {
    return false
  }

  writeSession(sid, next)

  return true
}

export const updateQueuedPromptText = (key: string | null | undefined, id: string, text: string): boolean =>
  updateQueuedPrompt(key, id, { text })

export const clearQueuedPrompts = (key: string | null | undefined) => {
  const sid = sidOf(key)

  if (!sid || !(sid in $queuedPromptsBySession.get())) {
    return
  }

  writeSession(sid, [])
}

/** Inputs to {@link shouldAutoDrainOnSettle}, captured at a `busy` transition. */
export interface AutoDrainSettleInput {
  /**
   * The head of the queue was parked by the `interrupt` delivery mode, i.e. the
   * user's message is waiting for the turn it cancelled to release. Such a head
   * is sent as soon as the session is idle, even when no true→false edge is
   * observed — the composer can read `busy` from a render taken before the turn
   * settled, and without this the parked message would wait for a manual send.
   */
  headParked?: boolean
  wasBusy: boolean
  isBusy: boolean
  queueLength: number
  userInterrupted: boolean
}

/**
 * Decide whether the composer should auto-drain the next queued prompt when a
 * turn settles (busy transitions true → false).
 *
 * The queue auto-advances when a turn *completes naturally*, but must NOT
 * advance when the user *explicitly interrupted* the turn via the Stop button.
 * Conflating the two made the Stop button appear to "never work": cancelling a
 * turn flipped busy → false, the queue immediately re-fired its head, and the
 * agent kept running. An explicit interrupt means stop — the queued turns are
 * preserved and the user resumes them deliberately (Cmd/Ctrl+K, Enter, or the
 * per-row "send now" arrow).
 *
 * A parked head is the one exception to the edge requirement: it is a message
 * the user already sent (via interrupt mode), so it must go out once the
 * session is idle. It is still suppressed by an explicit Stop.
 */
export const shouldAutoDrainOnSettle = (params: AutoDrainSettleInput): boolean => {
  const { headParked, isBusy, queueLength, userInterrupted, wasBusy } = params

  // A running session can take nothing right now.
  if (isBusy || queueLength === 0) {
    return false
  }

  // An explicit Stop suppresses exactly one auto-drain, parked head or not.
  if (userInterrupted) {
    return false
  }

  // Otherwise only react to a true → false transition; a parked head does not
  // need one.
  return wasBusy || Boolean(headParked)
}
