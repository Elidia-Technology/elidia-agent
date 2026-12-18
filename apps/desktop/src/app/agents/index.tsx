import { useStore } from '@nanostores/react'
import { type ReactNode, useEffect, useMemo, useState } from 'react'

import { useElapsedSeconds } from '@/components/chat/activity-timer'
import { ActivityTimerText } from '@/components/chat/activity-timer-text'
import { BrailleSpinner } from '@/components/ui/braille-spinner'
import { Button } from '@/components/ui/button'
import { FadeText } from '@/components/ui/fade-text'
import { sessionTitle } from '@/lib/chat-runtime'
import { AlertCircle, CheckCircle2, ChevronDown, Sparkles, Square, Terminal } from '@/lib/icons'
import { useEnterAnimation } from '@/lib/use-enter-animation'
import { cn } from '@/lib/utils'
import { $desktopActionTasks, buildRailTasks, type RailTask, type RailTaskStatus } from '@/store/activity'
import { $previewServerRestart } from '@/store/preview'
import { $activeSessionId, $sessions, $workingSessionIds } from '@/store/session'
import {
  $subagentsBySession,
  buildSubagentTree,
  type SubagentNode,
  type SubagentStatus,
  type SubagentStreamEntry
} from '@/store/subagents'

import { OverlayView } from '../overlays/overlay-view'

// Mirrors statusGlyph() in tool-fallback.tsx so subagent rows speak the
// same visual vocabulary as the chat tool blocks.
function statusGlyph(status: SubagentStatus): ReactNode {
  if (status === 'running' || status === 'queued') {
    return (
      <BrailleSpinner
        ariaLabel="Running"
        className="size-3.5 shrink-0 text-[0.95rem] text-muted-foreground/80"
        spinner="breathe"
      />
    )
  }

  if (status === 'failed' || status === 'interrupted') {
    return <AlertCircle aria-label="Failed" className="size-3.5 shrink-0 text-destructive" />
  }

  return <CheckCircle2 aria-label="Done" className="size-3.5 shrink-0 text-emerald-600/85 dark:text-emerald-400/85" />
}

function railStatusGlyph(status: RailTaskStatus): ReactNode {
  if (status === 'running') {
    return (
      <BrailleSpinner
        ariaLabel="Running"
        className="size-3.5 shrink-0 text-[0.95rem] text-muted-foreground/80"
        spinner="breathe"
      />
    )
  }

  if (status === 'error') {
    return <AlertCircle aria-label="Failed" className="size-3.5 shrink-0 text-destructive" />
  }

  return <CheckCircle2 aria-label="Done" className="size-3.5 shrink-0 text-emerald-600/85 dark:text-emerald-400/85" />
}

const STREAM_TONE: Record<SubagentStreamEntry['kind'], string> = {
  progress: 'text-muted-foreground/75',
  summary: 'text-foreground/85',
  thinking: 'text-muted-foreground/80',
  tool: 'text-foreground/85'
}

function streamGlyph(entry: SubagentStreamEntry): ReactNode {
  if (entry.isError) {
    return <AlertCircle aria-hidden className="mt-0.5 size-3 shrink-0 text-destructive" />
  }

  if (entry.kind === 'tool') {
    return <span aria-hidden className="mt-0.5 size-1.5 shrink-0 rounded-full bg-foreground/55" />
  }

  if (entry.kind === 'summary') {
    return <CheckCircle2 aria-hidden className="mt-0.5 size-3 shrink-0 text-emerald-600/85 dark:text-emerald-400/85" />
  }

  if (entry.kind === 'thinking') {
    return (
      <span aria-hidden className="font-mono text-[0.7rem] leading-none text-muted-foreground/70">
        …
      </span>
    )
  }

  return <span aria-hidden className="mt-0.5 size-1 shrink-0 rounded-full bg-muted-foreground/55" />
}

const fmtAge = (updatedAt: number, nowMs: number) => {
  const s = Math.max(0, Math.round((nowMs - updatedAt) / 1000))

  if (s < 2) {
    return 'now'
  }

  if (s < 60) {
    return `${s}s ago`
  }

  const m = Math.floor(s / 60)

  if (m < 60) {
    return `${m}m ago`
  }

  return `${Math.floor(m / 60)}h ago`
}

const shortenPath = (path: string) => {
  const home = path.match(/^(\/Users\/[^/]+|\/home\/[^/]+|[A-Za-z]:\\Users\\[^\\]+)(.*)$/)

  return home ? `~${home[2]}` : path
}

const pathBasename = (path: string) => path.replace(/[/\\]+$/, '').split(/[/\\]/).pop() || path

const flatten = (nodes: readonly SubagentNode[]): SubagentNode[] =>
  nodes.flatMap(node => [node, ...flatten(node.children)])

interface AgentsViewProps {
  onClose: () => void
  /** Stop a running turn. Only wired when the gateway supports interrupts. */
  onInterruptSession?: (sessionId: string) => void
  /** Jump to the session that owns a running task. */
  onOpenSession: (sessionId: string) => void
}

export function AgentsView({ onClose, onInterruptSession, onOpenSession }: AgentsViewProps) {
  const activeSessionId = useStore($activeSessionId)
  const sessions = useStore($sessions)
  const workingSessionIds = useStore($workingSessionIds)
  const actionTasks = useStore($desktopActionTasks)
  const previewRestart = useStore($previewServerRestart)
  const subagentsBySession = useStore($subagentsBySession)

  // Single source for "what is this statusbar badge counting" — sessions with a
  // running turn, the preview server restart, and desktop background actions.
  const railTasks = useMemo(
    () => buildRailTasks(workingSessionIds, sessions, previewRestart, actionTasks),
    [actionTasks, previewRestart, sessions, workingSessionIds]
  )

  const sessionTasks = useMemo(() => railTasks.filter(task => task.sessionId), [railTasks])
  const backgroundTasks = useMemo(() => railTasks.filter(task => !task.sessionId), [railTasks])

  const sessionsById = useMemo(() => new Map(sessions.map(session => [session.id, session])), [sessions])

  // Subagents are keyed by runtime session id; show every session that has a
  // live tree, not only the one currently in view.
  const subagentGroups = useMemo(() => {
    const ids = [...new Set([...(activeSessionId ? [activeSessionId] : []), ...workingSessionIds])]

    return ids
      .map(id => {
        const items = subagentsBySession[id] ?? []
        const session = sessionsById.get(id)

        return {
          id,
          items,
          tree: buildSubagentTree(items),
          title: session ? sessionTitle(session) : 'Session'
        }
      })
      .filter(group => group.items.length > 0)
  }, [activeSessionId, sessionsById, subagentsBySession, workingSessionIds])

  const subagentsRunning = subagentGroups.reduce(
    (sum, group) =>
      sum +
      flatten(group.tree).filter(node => node.status === 'running' || node.status === 'queued').length,
    0
  )

  const running = railTasks.filter(task => task.status === 'running').length
  const failed = railTasks.filter(task => task.status === 'error').length

  // Relative timestamps need a clock while anything is in flight; finished
  // rows are static, so the ticker stops when everything is idle.
  const [nowMs, setNowMs] = useState(() => Date.now())

  useEffect(() => {
    if (running === 0 || typeof window === 'undefined') {
      return
    }

    const id = window.setInterval(() => setNowMs(Date.now()), 1000)

    return () => window.clearInterval(id)
  }, [running])

  const summary = [
    running > 0 ? `${running} running` : '',
    subagentsRunning > 0 ? `${subagentsRunning} subagent${subagentsRunning === 1 ? '' : 's'}` : '',
    failed > 0 ? `${failed} failed` : '',
    railTasks.length > 0 ? `${railTasks.length} task${railTasks.length === 1 ? '' : 's'} tracked` : ''
  ].filter(Boolean)

  const empty = railTasks.length === 0 && subagentGroups.length === 0

  return (
    <OverlayView
      closeLabel="Close agents"
      contentClassName="px-5 pt-5 pb-4 sm:px-6"
      onClose={onClose}
      rootClassName="mx-auto max-w-3xl"
    >
      <header className="mb-3 shrink-0">
        <h2 className="text-sm font-semibold text-foreground">Agent activity</h2>
        <p className="text-xs text-muted-foreground/80">
          {summary.length > 0
            ? summary.join(' · ')
            : 'Everything Elidia is doing right now: agent turns, background tasks and subagents.'}
        </p>
      </header>

      {empty ? (
        <div className="grid place-items-center gap-3 py-12 text-center">
          <Sparkles className="size-6 text-muted-foreground/60" />
          <p className="text-sm font-medium text-foreground/90">Nothing is running</p>
          <p className="max-w-md text-xs leading-relaxed text-muted-foreground/75">
            Sessions with a running turn, preview restarts, background commands and subagents appear here while they
            work.
          </p>
        </div>
      ) : (
        <div className="min-h-0 min-w-0 flex-1 overflow-x-hidden overflow-y-auto overscroll-contain pr-1">
          <div className="flex min-w-0 flex-col gap-6">
            {sessionTasks.length > 0 ? (
              <section className="grid min-w-0 gap-2">
                <SectionHeading count={sessionTasks.length} label="Running sessions" />
                <div className="grid min-w-0 gap-2">
                  {sessionTasks.map(task => (
                    <RailTaskRow
                      key={task.id}
                      nowMs={nowMs}
                      onInterruptSession={onInterruptSession}
                      onOpenSession={onOpenSession}
                      task={task}
                    />
                  ))}
                </div>
              </section>
            ) : null}

            {backgroundTasks.length > 0 ? (
              <section className="grid min-w-0 gap-2">
                <SectionHeading count={backgroundTasks.length} label="Background tasks" />
                <div className="grid min-w-0 gap-2">
                  {backgroundTasks.map(task => (
                    <RailTaskRow
                      key={task.id}
                      nowMs={nowMs}
                      onInterruptSession={onInterruptSession}
                      onOpenSession={onOpenSession}
                      task={task}
                    />
                  ))}
                </div>
              </section>
            ) : null}

            {subagentGroups.map(group => (
              <section className="grid min-w-0 gap-2" key={group.id}>
                <SectionHeading
                  count={flatten(group.tree).length}
                  label={subagentGroups.length > 1 ? `Subagents · ${group.title}` : 'Subagents'}
                />
                <SubagentTree tree={group.tree} />
              </section>
            ))}
          </div>
        </div>
      )}
    </OverlayView>
  )
}

function SectionHeading({ count, label }: { count: number; label: string }) {
  return (
    <p className="text-[0.66rem] font-medium uppercase tracking-wider text-muted-foreground/70">
      {label} <span className="text-muted-foreground/50">·</span> {count}
    </p>
  )
}

function RailTaskRow({
  nowMs,
  onInterruptSession,
  onOpenSession,
  task
}: {
  nowMs: number
  onInterruptSession?: (sessionId: string) => void
  onOpenSession: (sessionId: string) => void
  task: RailTask
}) {
  const [logsOpen, setLogsOpen] = useState(false)
  const enterRef = useEnterAnimation(true, `rail-task:${task.id}`)
  const running = task.status === 'running'
  const sessionId = task.sessionId

  const subtitle = [
    sessionId ? task.model : '',
    task.cwd ? `${pathBasename(task.cwd)} (${shortenPath(task.cwd)})` : '',
    running ? 'running' : task.detail,
    `updated ${fmtAge(task.updatedAt, nowMs)}`
  ].filter(Boolean)

  const lines = task.lines ?? []

  return (
    <article
      className="grid min-w-0 gap-2 rounded-lg border border-(--ui-stroke-secondary) px-3 py-2.5"
      data-slot="rail-task"
      ref={enterRef}
    >
      <div className="flex min-w-0 items-start gap-2.5">
        <span className="mt-0.5 flex h-[1.1rem] shrink-0 items-center">{railStatusGlyph(task.status)}</span>
        <div className="flex min-w-0 flex-1 flex-col gap-0.5">
          <p className="wrap-anywhere text-[0.82rem] font-medium leading-[1.1rem] text-foreground/90">{task.label}</p>
          {subtitle.length > 0 ? (
            <FadeText className="text-[0.66rem] leading-[1.05rem] text-muted-foreground/65" title={task.cwd}>
              {subtitle.join(' · ')}
            </FadeText>
          ) : null}
        </div>
        <div className="flex shrink-0 items-center gap-1">
          {sessionId ? (
            <Button
              className="text-[0.68rem] text-muted-foreground/80 hover:text-foreground"
              onClick={() => onOpenSession(sessionId)}
              size="xs"
              type="button"
              variant="ghost"
            >
              Open
            </Button>
          ) : null}
          {sessionId && running && onInterruptSession ? (
            <Button
              className="text-[0.68rem] text-destructive hover:text-destructive"
              onClick={() => onInterruptSession(sessionId)}
              size="xs"
              title="Interrupt this turn"
              type="button"
              variant="ghost"
            >
              <Square className="size-2.5" />
              Stop
            </Button>
          ) : null}
          {lines.length > 0 ? (
            <Button
              aria-expanded={logsOpen}
              className="text-muted-foreground/70 hover:text-foreground"
              onClick={() => setLogsOpen(open => !open)}
              size="icon-xs"
              title={logsOpen ? 'Hide output' : 'Show output'}
              type="button"
              variant="ghost"
            >
              <ChevronDown className={cn('size-3 transition-transform', logsOpen && 'rotate-180')} />
            </Button>
          ) : null}
        </div>
      </div>

      {logsOpen && lines.length > 0 ? (
        <pre className="max-h-48 overflow-auto rounded-md border bg-muted/50 px-2.5 py-2 font-mono text-[0.66rem] leading-relaxed whitespace-pre-wrap wrap-anywhere text-muted-foreground/85">
          {lines.join('\n')}
        </pre>
      ) : null}

      {!sessionId && task.detail && running ? (
        <div className="flex min-w-0 items-center gap-1.5 pl-6 text-[0.66rem] text-muted-foreground/65">
          <Terminal className="size-3 shrink-0" />
          <span className="wrap-anywhere">{task.detail}</span>
        </div>
      ) : null}
    </article>
  )
}

const fmtDuration = (seconds?: number) => {
  if (!seconds || seconds <= 0) {
    return ''
  }

  if (seconds < 60) {
    return `${seconds.toFixed(1)}s`
  }

  const m = Math.floor(seconds / 60)
  const s = Math.round(seconds % 60)

  return `${m}m ${s}s`
}

const fmtTokens = (value?: number) => {
  if (!value) {
    return ''
  }

  return value >= 1000 ? `${(value / 1000).toFixed(1)}k tok` : `${value} tok`
}

interface RootGroup {
  id: string
  label: string
  nodes: SubagentNode[]
  taskCount: number
}

function groupDelegations(roots: readonly SubagentNode[]): RootGroup[] {
  const groups: RootGroup[] = []
  let n = 0

  for (const node of roots) {
    const prev = groups.at(-1)
    const prevTail = prev?.nodes.at(-1)
    const closeInTime = prevTail ? Math.abs(node.startedAt - prevTail.startedAt) <= 5_000 : false
    const sameShape = prev && node.taskCount > 1 && prev.taskCount === node.taskCount
    const uniqueStep = prev ? !prev.nodes.some(item => item.taskIndex === node.taskIndex) : false

    if (prev && sameShape && closeInTime && uniqueStep) {
      prev.nodes.push(node)

      continue
    }

    if (node.taskCount > 1) {
      n += 1
      groups.push({ id: `delegation-${n}`, label: `Delegation ${n}`, nodes: [node], taskCount: node.taskCount })

      continue
    }

    groups.push({ id: node.id, label: '', nodes: [node], taskCount: node.taskCount })
  }

  return groups
}

function SubagentTree({ tree }: { tree: SubagentNode[] }) {
  const flat = useMemo(() => flatten(tree), [tree])
  const groups = useMemo(() => groupDelegations(tree), [tree])
  const [nowMs, setNowMs] = useState(() => Date.now())

  const active = flat.filter(n => n.status === 'running' || n.status === 'queued').length
  const failed = flat.filter(n => n.status === 'failed' || n.status === 'interrupted').length
  const tools = flat.reduce((sum, n) => sum + (n.toolCount ?? 0), 0)
  const files = flat.reduce((sum, n) => sum + n.filesRead.length + n.filesWritten.length, 0)
  const tokens = flat.reduce((sum, n) => sum + (n.inputTokens ?? 0) + (n.outputTokens ?? 0), 0)
  const cost = flat.reduce((sum, n) => sum + (n.costUsd ?? 0), 0)

  useEffect(() => {
    if (active <= 0 || typeof window === 'undefined') {
      return
    }

    const id = window.setInterval(() => setNowMs(Date.now()), 500)

    return () => window.clearInterval(id)
  }, [active])

  if (tree.length === 0) {
    return (
      <div className="grid place-items-center gap-3 py-8 text-center">
        <Sparkles className="size-6 text-muted-foreground/60" />
        <p className="text-sm font-medium text-foreground/90">No live subagents</p>
        <p className="max-w-md text-xs leading-relaxed text-muted-foreground/75">
          When a turn delegates work, child agents stream their progress here.
        </p>
      </div>
    )
  }

  const summary = [
    `${flat.length} ${flat.length === 1 ? 'agent' : 'agents'}`,
    active > 0 ? `${active} active` : '',
    failed > 0 ? `${failed} failed` : '',
    tools > 0 ? `${tools} tools` : '',
    files > 0 ? `${files} files` : '',
    tokens > 0 ? fmtTokens(tokens) : '',
    cost > 0 ? `$${cost.toFixed(2)}` : ''
  ].filter(Boolean)

  return (
    <div className="flex min-h-0 min-w-0 flex-col gap-3">
      <p className="shrink-0 text-[0.7rem] text-muted-foreground/70">{summary.join(' · ')}</p>
      <div className="flex min-w-0 flex-col gap-6">
        {groups.map(group => (
          <DelegationGroup group={group} key={group.id} nowMs={nowMs} />
        ))}
      </div>
    </div>
  )
}

function DelegationGroup({ group, nowMs }: { group: RootGroup; nowMs: number }) {
  if (group.nodes.length === 1 && group.taskCount <= 1) {
    return <SubagentRow node={group.nodes[0]!} nowMs={nowMs} />
  }

  const activeWorkers = group.nodes.filter(n => n.status === 'running' || n.status === 'queued').length

  return (
    <section className="grid min-w-0 gap-3">
      <p className="text-[0.66rem] font-medium uppercase tracking-wider text-muted-foreground/70">
        {group.label} <span className="text-muted-foreground/50">·</span> {group.nodes.length} workers
        {activeWorkers > 0 ? <span className="text-primary/85"> · {activeWorkers} active</span> : null}
      </p>
      <div className="grid min-w-0 gap-4">
        {group.nodes.map(node => (
          <SubagentRow key={node.id} node={node} nowMs={nowMs} />
        ))}
      </div>
    </section>
  )
}

function StreamLine({
  active,
  entry,
  parentRunning,
  rowKey
}: {
  active: boolean
  entry: SubagentStreamEntry
  parentRunning: boolean
  rowKey: string
}) {
  const enterRef = useEnterAnimation(parentRunning, `subagent-stream:${rowKey}`)
  const isMono = entry.kind === 'tool'
  const tone = entry.isError ? 'text-destructive' : STREAM_TONE[entry.kind]

  return (
    <div className="flex min-w-0 items-baseline gap-2 text-[0.72rem] leading-relaxed" ref={enterRef}>
      <span className="flex h-[0.95rem] shrink-0 items-center">{streamGlyph(entry)}</span>
      <span className={cn('min-w-0 flex-1 wrap-anywhere', tone, isMono && 'font-mono text-[0.69rem]')}>
        {entry.text}
        {active ? (
          <BrailleSpinner
            ariaLabel="Streaming"
            className="ml-1 inline-block size-2.5 align-middle text-muted-foreground/70"
            spinner="breathe"
          />
        ) : null}
      </span>
    </div>
  )
}

function SubagentRow({ node, depth = 0, nowMs }: { node: SubagentNode; depth?: number; nowMs: number }) {
  const running = node.status === 'running' || node.status === 'queued'
  const elapsed = useElapsedSeconds(running, `subagent:${node.id}`)

  const durationSeconds =
    typeof node.durationSeconds === 'number' ? Math.max(0, Math.round(node.durationSeconds)) : elapsed

  const [open, setOpen] = useState(() => running || depth < 2)
  const enterRef = useEnterAnimation(true, `subagent-row:${node.id}`)

  useEffect(() => {
    if (running) {
      setOpen(true)
    }
  }, [running])

  const visibleRows = open ? node.stream.slice(-10) : node.stream.slice(-2)
  const fileLines = [...node.filesWritten.map(p => `+ ${p}`), ...node.filesRead.map(p => `· ${p}`)]

  const subtitle = [
    node.model,
    fmtDuration(durationSeconds),
    node.toolCount ? `${node.toolCount} tools` : '',
    fmtTokens((node.inputTokens ?? 0) + (node.outputTokens ?? 0)),
    `updated ${fmtAge(node.updatedAt, nowMs)}`
  ].filter(Boolean)

  return (
    <div className={cn('grid min-w-0 max-w-full gap-2', depth > 0 && 'pl-4')} data-slot="tool-block" ref={enterRef}>
      <button
        aria-expanded={open}
        className="group flex w-full min-w-0 items-start gap-2.5 text-left"
        onClick={() => setOpen(v => !v)}
        type="button"
      >
        <span className="mt-0.5 flex h-[1.1rem] shrink-0 items-center">{statusGlyph(node.status)}</span>
        <span className="flex min-w-0 flex-1 flex-col gap-0.5">
          <span
            className={cn(
              'wrap-anywhere text-[0.82rem] font-medium leading-[1.1rem] text-foreground/90 transition-colors group-hover:text-foreground',
              running && 'shimmer text-foreground/65'
            )}
          >
            {node.goal}
          </span>
          {subtitle.length > 0 ? (
            <FadeText className="text-[0.66rem] leading-[1.05rem] text-muted-foreground/65">
              {subtitle.join(' · ')}
            </FadeText>
          ) : null}
        </span>
        {running ? <ActivityTimerText className="mt-1 shrink-0 text-[0.6rem]" seconds={durationSeconds} /> : null}
      </button>

      {visibleRows.length > 0 ? (
        <div className="grid min-w-0 gap-1 pl-6">
          {visibleRows.map((entry, i) => (
            <StreamLine
              active={running && i === visibleRows.length - 1}
              entry={entry}
              key={`${entry.kind}:${entry.at}:${i}`}
              parentRunning={running}
              rowKey={`${node.id}:${entry.kind}:${entry.at}`}
            />
          ))}
        </div>
      ) : null}

      {open && fileLines.length > 0 ? (
        <div className="grid min-w-0 gap-0.5 pl-6">
          <p className="text-[0.58rem] font-medium tracking-wider text-muted-foreground/60 uppercase">Files</p>
          {fileLines.slice(0, 8).map(line => (
            <p className="wrap-break-word font-mono text-[0.67rem] leading-relaxed text-muted-foreground/80" key={line}>
              {line}
            </p>
          ))}
          {fileLines.length > 8 ? (
            <p className="font-mono text-[0.67rem] leading-relaxed text-muted-foreground/65">
              +{fileLines.length - 8} more files
            </p>
          ) : null}
        </div>
      ) : null}

      {node.children.length > 0 ? (
        <div className="grid min-w-0 gap-3 pl-6">
          {node.children.map(child => (
            <SubagentRow depth={depth + 1} key={child.id} node={child} nowMs={nowMs} />
          ))}
        </div>
      ) : null}
    </div>
  )
}
