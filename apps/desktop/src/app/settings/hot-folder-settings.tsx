import { useCallback, useEffect, useMemo, useRef, useState } from 'react'

import { Button } from '@/components/ui/button'
import { Switch } from '@/components/ui/switch'
import { getHotFolderStatus, scanHotFolder, updateHotFolderSettings } from '@/elidia'
import { FolderOpen, RefreshCw } from '@/lib/icons'
import { notify, notifyError } from '@/store/notifications'
import type { HotFolderFileRow, HotFolderStatus } from '@/types/elidia'

import { EmptyState, ListRow, SectionHeading, SettingsContent } from './primitives'

interface HotFolderSettingsProps {
  query: string
}

const POLL_INTERVAL_MS = 5_000

const STATUS_TONE: Record<HotFolderFileRow['status'], string> = {
  failed: 'bg-destructive/10 text-destructive',
  ingested: 'bg-primary/10 text-primary',
  missing: 'bg-muted text-muted-foreground',
  skipped: 'bg-amber-500/10 text-amber-600 dark:text-amber-400'
}

function formatStamp(value: null | string): string {
  if (!value) {
    return 'never'
  }

  const parsed = new Date(value)

  return Number.isNaN(parsed.getTime()) ? value : parsed.toLocaleString()
}

function summaryLine(status: HotFolderStatus): string {
  const summary = status.last_summary

  if (!summary) {
    return 'No scan has run yet.'
  }

  if (summary.status === 'disabled') {
    return 'The hot folder is off, so nothing was scanned.'
  }

  if (summary.status === 'busy') {
    return 'A scan is already running.'
  }

  return [
    `${summary.ingested ?? 0} stored`,
    `${summary.unchanged ?? 0} unchanged`,
    `${summary.skipped ?? 0} skipped`,
    `${summary.failed ?? 0} failed`
  ].join(' · ')
}

export function HotFolderSettings({ query }: HotFolderSettingsProps) {
  const [status, setStatus] = useState<HotFolderStatus | null>(null)
  const [loadError, setLoadError] = useState<null | string>(null)
  const [busy, setBusy] = useState<null | string>(null)
  const [collectionDraft, setCollectionDraft] = useState('')
  const mountedRef = useRef(true)

  const applyStatus = useCallback((next: HotFolderStatus) => {
    if (!mountedRef.current) {
      return
    }

    setStatus(next)
    setLoadError(null)
  }, [])

  const load = useCallback(async () => {
    try {
      applyStatus(await getHotFolderStatus())
    } catch (err) {
      if (mountedRef.current) {
        setLoadError(err instanceof Error ? err.message : String(err))
      }
    }
  }, [applyStatus])

  useEffect(() => {
    mountedRef.current = true
    void load()

    // The watcher rescans on its own interval, so the view refreshes rather
    // than only reacting to its own actions.
    const timer = window.setInterval(() => {
      void load()
    }, POLL_INTERVAL_MS)

    return () => {
      mountedRef.current = false
      window.clearInterval(timer)
    }
  }, [load])

  const config = status?.config
  const lastCollectionRef = useRef<null | string>(null)

  useEffect(() => {
    // Reset the draft only when the stored collection actually changes — the
    // status is polled every few seconds and must not overwrite typing.
    const next = config?.collection ?? null

    if (next && next !== lastCollectionRef.current) {
      lastCollectionRef.current = next
      setCollectionDraft(next)
    }
  }, [config?.collection])

  const save = useCallback(
    async (payload: Parameters<typeof updateHotFolderSettings>[0], label: string) => {
      setBusy(label)

      try {
        const next = await updateHotFolderSettings(payload)

        applyStatus(next)

        return next
      } catch (err) {
        notifyError(err, 'Could not update the hot folder')

        return null
      } finally {
        if (mountedRef.current) {
          setBusy(null)
        }
      }
    },
    [applyStatus]
  )

  const chooseFolder = useCallback(async () => {
    const bridge = window.elidiaDesktop?.selectPaths

    if (!bridge) {
      notify({ kind: 'warning', message: 'Choosing a folder needs the desktop app.' })

      return
    }

    const picked = await bridge({ directories: true, multiple: false, title: 'Choose a hot folder' })
    const path = picked[0]

    if (!path) {
      return
    }

    const next = await save({ enabled: true, path }, 'folder')

    if (next) {
      notify({ durationMs: 2_000, kind: 'success', message: 'Hot folder saved' })
    }
  }, [save])

  const toggleEnabled = useCallback(
    async (enabled: boolean) => {
      if (enabled && !config?.path) {
        await chooseFolder()

        return
      }

      await save({ enabled }, 'toggle')
    },
    [chooseFolder, config?.path, save]
  )

  const toggleRecursive = useCallback(
    async (recursive: boolean) => {
      await save({ recursive }, 'recursive')
    },
    [save]
  )

  const saveCollection = useCallback(async () => {
    const next = collectionDraft.trim()

    if (!next || next === config?.collection) {
      setCollectionDraft(config?.collection ?? '')

      return
    }

    const saved = await save({ collection: next }, 'collection')

    if (saved) {
      notify({ durationMs: 2_000, kind: 'success', message: 'Collection saved' })
    }
  }, [collectionDraft, config?.collection, save])

  const scanNow = useCallback(async () => {
    setBusy('scan')

    try {
      const result = await scanHotFolder()

      if (!result.started) {
        notify({ kind: 'info', message: result.message || 'A scan is already running.' })
      }

      await load()
    } catch (err) {
      notifyError(err, 'Could not start the scan')
    } finally {
      if (mountedRef.current) {
        setBusy(null)
      }
    }
  }, [load])

  const needle = query.trim().toLowerCase()

  const files = useMemo(() => {
    const rows = status?.files ?? []

    if (!needle) {
      return rows
    }

    return rows.filter(row =>
      [row.name, row.path, row.status, row.reason ?? ''].join(' ').toLowerCase().includes(needle)
    )
  }, [needle, status?.files])

  if (loadError && !status) {
    return (
      <SettingsContent>
        <EmptyState description={loadError} title="Could not read the hot folder" />
      </SettingsContent>
    )
  }

  if (!status || !config) {
    return (
      <SettingsContent>
        <div className="py-10 text-center text-xs text-muted-foreground">Reading the hot folder…</div>
      </SettingsContent>
    )
  }

  return (
    <SettingsContent>
      <div className="mb-6">
        <SectionHeading
          icon={FolderOpen}
          meta={status.watcher_running ? 'Watching' : config.enabled ? 'Not watching' : 'Off'}
          title="Hot folder"
        />
        <p className="mb-2 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          Drop documents into one folder and they are stored in your knowledge base, so the agent can find them
          in this and later sessions. Only new or changed files are read. Hidden files, credential files and
          symlinks are always skipped.
        </p>

        <ListRow
          action={
            <div className="flex items-center gap-2">
              <span className="text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
                {config.enabled ? 'On' : 'Off'}
              </span>
              <Switch
                aria-label="Watch the hot folder"
                checked={config.enabled}
                disabled={busy === 'toggle' || busy === 'folder'}
                onCheckedChange={value => void toggleEnabled(value)}
              />
            </div>
          }
          description={
            config.path
              ? config.path
              : 'No folder chosen yet. Choose one — the hot folder stays off until you do.'
          }
          title={config.path ? 'Watched folder' : 'No folder selected'}
        />

        <div className="flex flex-wrap gap-1.5 pb-2">
          <Button disabled={busy === 'folder'} onClick={() => void chooseFolder()} size="sm" type="button" variant="outline">
            <FolderOpen className="size-3.5" />
            <span>{config.path ? 'Change folder' : 'Choose folder'}</span>
          </Button>
          <Button disabled={busy === 'scan'} onClick={() => void scanNow()} size="sm" type="button" variant="outline">
            <RefreshCw className="size-3.5" />
            <span>{status.scanning ? 'Scanning…' : 'Scan now'}</span>
          </Button>
        </div>

        <ListRow
          action={
            <Switch
              aria-label="Include subfolders"
              checked={config.recursive}
              disabled={busy === 'recursive'}
              onCheckedChange={value => void toggleRecursive(value)}
            />
          }
          description="Subfolders are skipped unless this is on. .git, node_modules, venvs and build folders are always skipped."
          title="Include subfolders"
        />

        <ListRow
          action={
            <input
              aria-label="Knowledge base collection"
              className="w-full rounded-md border border-(--ui-border) bg-transparent px-2 py-1 text-[length:var(--conversation-text-font-size)]"
              disabled={busy === 'collection'}
              onBlur={() => void saveCollection()}
              onChange={event => setCollectionDraft(event.target.value)}
              onKeyDown={event => {
                if (event.key === 'Enter') {
                  event.preventDefault()
                  void saveCollection()
                }
              }}
              value={collectionDraft}
            />
          }
          description="Documents land in this collection in the AiUtils knowledge base. Press Enter to save."
          title="Collection"
        />

        <ListRow
          below={
            <div className="mt-1 flex flex-wrap gap-1">
              {status.supported_extensions.map(extension => (
                <span
                  className="rounded bg-muted px-1.5 py-0.5 font-mono text-[0.65rem] text-muted-foreground"
                  key={extension}
                >
                  {extension}
                </span>
              ))}
            </div>
          }
          description={`Rescanned every ${config.poll_seconds}s while Elidia is open. Files over ${status.limits.max_text_mb} MB (text) or ${status.limits.max_office_mb} MB (Office) are skipped with a reason.`}
          title="Supported types"
          wide
        />

        {!status.aiutils_ready && (
          <p className="rounded-md bg-amber-500/10 px-3 py-2 text-[length:var(--conversation-caption-font-size)] text-amber-600 dark:text-amber-400">
            The AiUtils Developer API key is missing, so documents cannot be stored yet. Add it in Settings → Keys;
            the next scan will pick up everything already in the folder.
          </p>
        )}

        {status.last_error && (
          <p className="mt-2 rounded-md bg-destructive/10 px-3 py-2 text-[length:var(--conversation-caption-font-size)] text-destructive">
            Last scan error: {status.last_error}
          </p>
        )}
      </div>

      <div>
        <SectionHeading
          icon={RefreshCw}
          meta={`Last scan ${formatStamp(status.last_scan_at)}`}
          title="Recent documents"
        />
        <p className="mb-2 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          {summaryLine(status)}
        </p>

        {files.length === 0 ? (
          <EmptyState
            description={
              needle
                ? 'No document matches this search.'
                : config.enabled
                  ? 'Nothing has been dropped into the folder yet.'
                  : 'Turn the hot folder on to start collecting documents.'
            }
            title={needle ? 'No matches' : 'No documents yet'}
          />
        ) : (
          <ul className="divide-y divide-(--ui-border)">
            {files.map(row => (
              <li className="flex items-start gap-3 py-2.5" key={row.path}>
                <span
                  className={`mt-0.5 shrink-0 rounded px-1.5 py-0.5 text-[0.65rem] font-medium uppercase ${STATUS_TONE[row.status]}`}
                >
                  {row.status}
                </span>
                <div className="min-w-0 flex-1">
                  <div className="truncate text-[length:var(--conversation-text-font-size)] font-medium">{row.name}</div>
                  {row.reason && (
                    <div className="mt-0.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
                      {row.reason}
                    </div>
                  )}
                  <div className="mt-0.5 font-mono text-[0.68rem] text-muted-foreground/45">
                    {row.chunks > 0 ? `${row.chunks} chunks · ` : ''}
                    {formatStamp(row.at)}
                  </div>
                </div>
              </li>
            ))}
          </ul>
        )}
      </div>
    </SettingsContent>
  )
}
