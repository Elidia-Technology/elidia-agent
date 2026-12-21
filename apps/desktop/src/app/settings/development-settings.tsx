import { useCallback, useEffect, useMemo, useState } from 'react'

import { Button } from '@/components/ui/button'
import { Switch } from '@/components/ui/switch'
import type { DesktopEditorSettingInput, DesktopEditorState } from '@/global'
import { CheckCircle2, ExternalLink, FolderOpen, Play, Terminal } from '@/lib/icons'
import { notify, notifyError } from '@/store/notifications'

import { ListRow, Pill, SectionHeading, SettingsContent } from './primitives'
import type { SearchProps } from './types'

type TestState = { message: string; ok: boolean }

function editorBridge() {
  // Only present inside Electron. Guard the whole chain rather than chaining
  // `?.editor.get().then(...)`, which would throw in a browser/Vitest context.
  return window.elidiaDesktop?.editor
}

export function DevelopmentSettings({ query }: SearchProps) {
  const [state, setState] = useState<DesktopEditorState | null>(null)
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [testing, setTesting] = useState(false)
  const [testResult, setTestResult] = useState<null | TestState>(null)

  useEffect(() => {
    const bridge = editorBridge()

    if (!bridge) {
      setLoading(false)

      return
    }

    let alive = true

    void bridge
      .get()
      .then(next => {
        if (alive) {
          setState(next)
        }
      })
      .catch((err: unknown) => {
        if (alive) {
          notifyError(err, 'Could not read the editor setting')
        }
      })
      .finally(() => {
        if (alive) {
          setLoading(false)
        }
      })

    return () => {
      alive = false
    }
  }, [])

  const save = useCallback(async (patch: DesktopEditorSettingInput) => {
    const bridge = editorBridge()

    if (!bridge) {
      return
    }

    setBusy(true)
    setTestResult(null)

    try {
      const next = await bridge.set(patch)
      setState(next)
      notify({ durationMs: 2_000, kind: 'success', message: 'Editor setting updated' })
    } catch (err) {
      notifyError(err, 'Could not save the editor setting')
    } finally {
      setBusy(false)
    }
  }, [])

  const browse = useCallback(async () => {
    const bridge = editorBridge()

    if (!bridge) {
      return
    }

    try {
      const picked = await bridge.pick()

      if (picked.canceled || !picked.path) {
        return
      }

      await save({ command: picked.path, id: 'custom' })
    } catch (err) {
      notifyError(err, 'Could not pick an editor')
    }
  }, [save])

  const reset = useCallback(async () => {
    const bridge = editorBridge()

    if (!bridge) {
      return
    }

    setBusy(true)
    setTestResult(null)

    try {
      setState(await bridge.reset())
      notify({ durationMs: 2_000, kind: 'success', message: 'Editor reset to automatic' })
    } catch (err) {
      notifyError(err, 'Could not reset the editor')
    } finally {
      setBusy(false)
    }
  }, [])

  const test = useCallback(async () => {
    const bridge = editorBridge()

    if (!bridge || !state) {
      return
    }

    setTesting(true)

    try {
      const result = await bridge.test(state.setting)
      const label = result.editor?.label ?? 'The editor'

      setTestResult(
        result.ok
          ? {
              ok: true,
              message:
                result.mode === 'exists' ? `${label} exists and is executable.` : `${label} responded: ${result.output}`
            }
          : { ok: false, message: result.error || `${label} did not respond` }
      )
    } catch (err) {
      setTestResult({ ok: false, message: err instanceof Error ? err.message : String(err) })
    } finally {
      setTesting(false)
    }
  }, [state])

  const editors = useMemo(() => state?.editors ?? [], [state])
  const needle = query.trim().toLowerCase()

  const visibleEditors = useMemo(() => {
    if (!needle) {
      return editors
    }

    return editors.filter(editor =>
      [editor.label, editor.command ?? '', editor.id].join(' ').toLowerCase().includes(needle)
    )
  }, [editors, needle])

  const showCustom = !needle || 'custom executable browse'.includes(needle)

  if (loading) {
    return (
      <SettingsContent>
        <div className="py-8 text-center text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          Detecting code editors…
        </div>
      </SettingsContent>
    )
  }

  if (!state) {
    return (
      <SettingsContent>
        <SectionHeading icon={Terminal} title="Code editor" />
        <p className="text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          The editor integration runs in the Elidia desktop app. Open this project in the desktop build to choose an
          editor.
        </p>
      </SettingsContent>
    )
  }

  const selectedLabel =
    state.setting.id === 'auto'
      ? 'Automatic'
      : (editors.find(editor => editor.id === state.setting.id)?.label ?? 'Custom executable')

  return (
    <SettingsContent>
      <SectionHeading icon={Terminal} meta={selectedLabel} title="Code editor" />
      <p className="mb-3 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
        Clicking a file in the right-side explorer opens your project and that file in this editor. Double-click still
        previews the file inside Elidia.
      </p>

      <div className="mb-4 space-y-1">
        <EditorOption
          active={state.setting.id === 'auto'}
          description="Use the first installed editor Elidia can find."
          disabled={busy}
          label="Automatic"
          onSelect={() => void save({ id: 'auto' })}
        />
        {visibleEditors.map(editor => (
          <EditorOption
            active={state.setting.id === editor.id}
            description={editor.found ? (editor.command ?? '') : 'Not installed on this computer.'}
            disabled={busy}
            key={editor.id}
            label={editor.label}
            missing={!editor.found}
            onSelect={() => void save({ id: editor.id })}
          />
        ))}
        {showCustom && (
          <EditorOption
            active={state.setting.id === 'custom'}
            description={state.setting.command || 'Pick any editor executable (Emacs, Zed, Notepad++…).'}
            disabled={busy}
            label="Custom executable"
            onSelect={() => void browse()}
          />
        )}
      </div>

      <div className="mt-4 flex flex-wrap items-center gap-1.5">
        <Button disabled={busy || testing} onClick={() => void test()} size="sm" type="button" variant="outline">
          <Play className="size-3.5" />
          <span>{testing ? 'Testing…' : 'Test editor'}</span>
        </Button>
        <Button disabled={busy} onClick={() => void browse()} size="sm" type="button" variant="outline">
          <FolderOpen className="size-3.5" />
          <span>Browse…</span>
        </Button>
        <Button disabled={busy} onClick={() => void reset()} size="sm" type="button" variant="ghost">
          Reset
        </Button>
      </div>

      {testResult && (
        <div
          className={
            testResult.ok
              ? 'mt-2 flex items-start gap-1.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-secondary)'
              : 'mt-2 flex items-start gap-1.5 text-[length:var(--conversation-caption-font-size)] text-destructive'
          }
          role="status"
        >
          {testResult.ok && <CheckCircle2 className="mt-0.5 size-3.5 shrink-0" />}
          <span className="min-w-0 break-words">{testResult.message}</span>
        </div>
      )}

      <div className="mt-6">
        <SectionHeading icon={ExternalLink} title="File tree behaviour" />
        <ListRow
          action={
            <Switch
              aria-label="Open files on click"
              checked={state.setting.openOnClick}
              disabled={busy}
              onCheckedChange={checked => void save({ openOnClick: checked })}
            />
          }
          description="Off: a click only selects the file and you open it with the Browse… button or by double-clicking to preview."
          title="Open files on click"
        />
      </div>
    </SettingsContent>
  )
}

function EditorOption({
  active,
  description,
  disabled,
  label,
  missing = false,
  onSelect
}: {
  active: boolean
  description: string
  disabled?: boolean
  label: string
  missing?: boolean
  onSelect: () => void
}) {
  return (
    <button
      aria-pressed={active}
      className={
        active
          ? 'flex w-full items-center gap-3 rounded-lg border border-primary/40 bg-primary/5 px-3 py-2 text-left transition'
          : 'flex w-full items-center gap-3 rounded-lg border border-transparent px-3 py-2 text-left transition hover:bg-(--chrome-action-hover)'
      }
      disabled={disabled}
      onClick={onSelect}
      type="button"
    >
      <span
        aria-hidden
        className={
          active
            ? 'grid size-3.5 shrink-0 place-items-center rounded-full border-2 border-primary'
            : 'grid size-3.5 shrink-0 place-items-center rounded-full border border-muted-foreground/40'
        }
      >
        {active && <span className="size-1.5 rounded-full bg-primary" />}
      </span>
      <span className="min-w-0 flex-1">
        <span className="flex items-center gap-2">
          <span className="truncate text-[length:var(--conversation-text-font-size)] font-medium text-foreground">
            {label}
          </span>
          {missing && <Pill>Not found</Pill>}
        </span>
        <span className="mt-0.5 block truncate font-mono text-[0.68rem] text-muted-foreground/60">{description}</span>
      </span>
    </button>
  )
}
