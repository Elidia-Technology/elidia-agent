import type { ChangeEvent, ReactNode } from 'react'
import { useEffect, useMemo, useRef, useState } from 'react'

import { Input } from '@/components/ui/input'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Switch } from '@/components/ui/switch'
import { Textarea } from '@/components/ui/textarea'
import {
  getElevenLabsVoices,
  getElidiaConfigDefaults,
  getElidiaConfigRecord,
  getElidiaConfigSchema,
  saveElidiaConfig
} from '@/elidia'
import { Settings2 } from '@/lib/icons'
import { cn } from '@/lib/utils'
import { notify, notifyError } from '@/store/notifications'
import type { ConfigFieldSchema, ElidiaConfigRecord } from '@/types/elidia'

import {
  ALL_SETTINGS_SECTION_ID,
  CATEGORY_ICONS,
  CATEGORY_LABELS,
  CONTROL_TEXT,
  EMPTY_SELECT_VALUE,
  FIELD_DESCRIPTIONS,
  FIELD_LABELS,
  OTHER_OWNER_KEYS,
  SECRET_CONFIG_KEY,
  SECTIONS
} from './constants'
import { enumOptionsFor, getNested, includesQuery, prettyName, setNested } from './helpers'
import { ModelSettings } from './model-settings'
import { EmptyState, ListRow, LoadingState, Pill, SectionHeading, SettingsContent } from './primitives'
import type { SearchProps } from './types'

interface ConfigFieldProps {
  schemaKey: string
  schema: ConfigFieldSchema
  value: unknown
  enumOptions?: string[]
  optionLabels?: Record<string, string>
  onChange: (value: unknown) => void
  /** Credentials are rendered masked so the value is never shown on screen. */
  secret?: boolean
  /** Show the raw config key under the label — used outside the curated sections. */
  showKey?: boolean
  badge?: ReactNode
}

function ConfigField({
  schemaKey,
  schema,
  value,
  enumOptions,
  optionLabels,
  onChange,
  secret = false,
  showKey = false,
  badge
}: ConfigFieldProps) {
  const label = FIELD_LABELS[schemaKey] ?? prettyName(schemaKey.split('.').pop() ?? schemaKey)
  const normalize = (v: string) => v.toLowerCase().replace(/[^a-z0-9]+/g, '')
  const rawDescription = (FIELD_DESCRIPTIONS[schemaKey] ?? schema.description ?? '').trim()
  const normalizedDesc = normalize(rawDescription)

  const description =
    rawDescription && normalizedDesc !== normalize(label) && normalizedDesc !== normalize(schemaKey)
      ? rawDescription
      : undefined

  const caption = secret
    ? `${description ? `${description} ` : ''}Masked — the value is stored in your config file.`
    : description

  const title = badge ? (
    <span className="flex items-center gap-2">
      <span>{label}</span>
      {badge}
    </span>
  ) : (
    label
  )

  const row = (action: ReactNode, wide = false) => (
    <ListRow
      action={action}
      description={caption}
      hint={showKey ? schemaKey : undefined}
      title={title}
      wide={wide}
    />
  )

  if (schema.type === 'boolean') {
    return row(
      <div className="flex items-center justify-end gap-3">
        <span className="text-xs text-muted-foreground">{value ? 'On' : 'Off'}</span>
        <Switch checked={Boolean(value)} onCheckedChange={onChange} />
      </div>
    )
  }

  const selectOptions = enumOptions ?? (schema.type === 'select' ? (schema.options ?? []).map(String) : undefined)

  if (selectOptions) {
    return row(
      <Select
        onValueChange={next => onChange(next === EMPTY_SELECT_VALUE ? '' : next)}
        value={String(value ?? '') || EMPTY_SELECT_VALUE}
      >
        <SelectTrigger className={CONTROL_TEXT}>
          <SelectValue />
        </SelectTrigger>
        <SelectContent>
          {selectOptions.map(option => (
            <SelectItem key={option || EMPTY_SELECT_VALUE} value={option || EMPTY_SELECT_VALUE}>
              {option
                ? (optionLabels?.[option] ?? prettyName(option))
                : schemaKey === 'display.personality'
                  ? 'None'
                  : '(none)'}
            </SelectItem>
          ))}
        </SelectContent>
      </Select>
    )
  }

  if (schema.type === 'number') {
    return row(
      <Input
        className={cn('h-8', CONTROL_TEXT)}
        onChange={e => {
          const raw = e.target.value
          const n = raw === '' ? 0 : Number(raw)

          if (!Number.isNaN(n)) {
            onChange(n)
          }
        }}
        placeholder="Not set"
        type="number"
        value={value === undefined || value === null ? '' : String(value)}
      />
    )
  }

  if (schema.type === 'list') {
    return row(
      <Input
        className={cn('h-8', CONTROL_TEXT)}
        onChange={e =>
          onChange(
            e.target.value
              .split(',')
              .map(s => s.trim())
              .filter(Boolean)
          )
        }
        placeholder="comma-separated values"
        value={Array.isArray(value) ? value.join(', ') : String(value ?? '')}
      />
    )
  }

  if (typeof value === 'object' && value !== null) {
    return row(
      <Textarea
        className={cn('min-h-28 resize-y bg-background font-mono', CONTROL_TEXT)}
        onChange={e => {
          try {
            onChange(JSON.parse(e.target.value))
          } catch {
            /* keep last valid */
          }
        }}
        placeholder="Not set"
        spellCheck={false}
        value={JSON.stringify(value, null, 2)}
      />,
      true
    )
  }

  const isLong = !secret && (schema.type === 'text' || String(value ?? '').length > 100)

  return row(
    isLong ? (
      <Textarea
        className={cn('min-h-24 resize-y bg-background', CONTROL_TEXT)}
        onChange={e => onChange(e.target.value)}
        placeholder="Not set"
        value={String(value ?? '')}
      />
    ) : (
      <Input
        className={cn('h-8', CONTROL_TEXT)}
        onChange={e => onChange(e.target.value)}
        placeholder={secret && value ? '••••••••' : 'Not set'}
        type={secret ? 'password' : undefined}
        value={String(value ?? '')}
      />
    ),
    isLong
  )
}

export function ConfigSettings({
  query,
  activeSectionId,
  onConfigSaved,
  onMainModelChanged,
  importInputRef
}: SearchProps & {
  activeSectionId: string
  onConfigSaved?: () => void
  onMainModelChanged?: (provider: string, model: string) => void
  importInputRef: React.RefObject<HTMLInputElement | null>
}) {
  const [config, setConfig] = useState<ElidiaConfigRecord | null>(null)
  const [_defaults, setDefaults] = useState<ElidiaConfigRecord | null>(null)
  const [schema, setSchema] = useState<Record<string, ConfigFieldSchema> | null>(null)
  const [categoryOrder, setCategoryOrder] = useState<string[]>([])
  const [elevenLabsVoiceOptions, setElevenLabsVoiceOptions] = useState<string[] | null>(null)
  const [elevenLabsVoiceLabels, setElevenLabsVoiceLabels] = useState<Record<string, string>>({})
  const saveVersionRef = useRef(0)
  const [saveVersion, setSaveVersion] = useState(0)

  useEffect(() => {
    let cancelled = false
    Promise.all([getElidiaConfigRecord(), getElidiaConfigDefaults(), getElidiaConfigSchema()])
      .then(([c, d, s]) => {
        if (cancelled) {
          return
        }

        setConfig(c)
        setDefaults(d)
        setSchema(s.fields)
        setCategoryOrder(s.category_order ?? [])
      })
      .catch(err => notifyError(err, 'Settings failed to load'))

    return () => void (cancelled = true)
  }, [])

  useEffect(() => {
    let cancelled = false

    getElevenLabsVoices()
      .then(result => {
        if (cancelled || !result.available) {
          return
        }

        setElevenLabsVoiceOptions(result.voices.map(voice => voice.voice_id))
        setElevenLabsVoiceLabels(Object.fromEntries(result.voices.map(voice => [voice.voice_id, voice.label])))
      })
      .catch(() => {
        if (!cancelled) {
          setElevenLabsVoiceOptions(null)
          setElevenLabsVoiceLabels({})
        }
      })

    return () => void (cancelled = true)
  }, [])

  useEffect(() => {
    if (!config || saveVersion === 0) {
      return
    }

    const v = saveVersion

    const t = window.setTimeout(() => {
      void (async () => {
        try {
          await saveElidiaConfig(config)

          if (saveVersionRef.current === v) {
            onConfigSaved?.()
          }
        } catch (err) {
          if (saveVersionRef.current === v) {
            notifyError(err, 'Autosave failed')
          }
        }
      })()
    }, 550)

    return () => window.clearTimeout(t)
  }, [config, onConfigSaved, saveVersion])

  const updateConfig = (next: ElidiaConfigRecord) => {
    saveVersionRef.current += 1
    setConfig(next)
    setSaveVersion(saveVersionRef.current)
  }

  const sectionFields = useMemo(() => {
    if (!schema) {
      return new Map<string, [string, ConfigFieldSchema][]>()
    }

    return new Map(
      SECTIONS.map(s => [s.id, s.keys.flatMap(k => (schema[k] ? [[k, schema[k]] as [string, ConfigFieldSchema]] : []))])
    )
  }, [schema])

  // Which curated section owns a key — shown on search results so it is clear
  // where a field lives outside the flat list.
  const ownerByKey = useMemo(() => {
    const map = new Map<string, string>()

    for (const s of SECTIONS) {
      for (const k of s.keys) {
        map.set(k, s.label)
      }
    }

    return map
  }, [])

  // Every schema key no curated section owns. Before this existed those keys
  // were reachable only by editing the config file by hand.
  const allFields = useMemo(() => {
    if (!schema) {
      return []
    }

    return Object.entries(schema)
      .filter(([key]) => !ownerByKey.has(key) && !OTHER_OWNER_KEYS.includes(key))
      .sort(([a], [b]) => a.localeCompare(b))
  }, [ownerByKey, schema])

  const allGroups = useMemo(() => {
    const byCategory = new Map<string, [string, ConfigFieldSchema][]>()

    for (const entry of allFields) {
      const category = entry[1].category ?? 'general'
      const bucket = byCategory.get(category)

      if (bucket) {
        bucket.push(entry)
      } else {
        byCategory.set(category, [entry])
      }
    }

    const ordered = [
      ...categoryOrder.filter(category => byCategory.has(category)),
      ...[...byCategory.keys()].filter(category => !categoryOrder.includes(category)).sort()
    ]

    return ordered.map(category => ({ category, fields: byCategory.get(category) ?? [] }))
  }, [allFields, categoryOrder])

  const matched = useMemo(() => {
    const q = query.trim().toLowerCase()

    if (!schema || !q) {
      return []
    }

    return Object.entries(schema)
      .filter(([k, item]) => {
        const label = prettyName(k.split('.').pop() ?? k)

        return (
          k.toLowerCase().includes(q) ||
          label.toLowerCase().includes(q) ||
          includesQuery(item.category, q) ||
          includesQuery(item.description, q)
        )
      })
      .sort(([a], [b]) => Number(!ownerByKey.has(a)) - Number(!ownerByKey.has(b)) || a.localeCompare(b))
  }, [ownerByKey, schema, query])

  const fields = query.trim() ? matched : (sectionFields.get(activeSectionId) ?? [])

  function handleImport(e: ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0]

    if (!file) {
      return
    }

    const reader = new FileReader()

    reader.onload = () => {
      try {
        updateConfig(JSON.parse(String(reader.result)))
        notify({ kind: 'success', title: 'Config imported', message: 'Saving…' })
      } catch (err) {
        notifyError(err, 'Invalid config JSON')
      }
    }

    reader.readAsText(file)
    e.target.value = ''
  }

  if (!config || !schema) {
    return <LoadingState label="Loading Elidia configuration..." />
  }

  const renderField = ([key, field]: [string, ConfigFieldSchema]) => {
    const owner = ownerByKey.get(key)
    const category = field.category ?? 'general'

    return (
      <ConfigField
        badge={
          query.trim() ? (
            <Pill tone={owner ? 'primary' : 'muted'}>
              {owner ?? CATEGORY_LABELS[category] ?? prettyName(category)}
            </Pill>
          ) : undefined
        }
        enumOptions={
          key === 'tts.elevenlabs.voice_id'
            ? enumOptionsFor(key, getNested(config, key), config, elevenLabsVoiceOptions ?? undefined)
            : enumOptionsFor(key, getNested(config, key), config)
        }
        key={key}
        onChange={value => updateConfig(setNested(config, key, value))}
        optionLabels={key === 'tts.elevenlabs.voice_id' ? elevenLabsVoiceLabels : undefined}
        schema={field}
        schemaKey={key}
        secret={SECRET_CONFIG_KEY.test(key)}
        showKey={activeSectionId === ALL_SETTINGS_SECTION_ID || Boolean(query.trim())}
        value={getNested(config, key)}
      />
    )
  }

  return (
    <SettingsContent>
      {activeSectionId === 'model' && !query.trim() && (
        <div className="mb-6">
          <ModelSettings onMainModelChanged={onMainModelChanged} />
        </div>
      )}
      {query.trim() && (
        <div className="mb-4 text-xs text-muted-foreground">
          {fields.length} result{fields.length === 1 ? '' : 's'}
        </div>
      )}
      {activeSectionId === ALL_SETTINGS_SECTION_ID && !query.trim() ? (
        allGroups.length === 0 ? (
          <EmptyState
            description="The backend reported no settings outside the curated sections."
            title="Nothing extra to configure"
          />
        ) : (
          <div className="space-y-6">
            <p className="text-xs leading-5 text-muted-foreground">
              Every key the backend exposes — {allFields.length} of them live outside the curated sections above.
              Model, persona and hot folder keys are owned by their own panes and are not listed here.
            </p>
            {allGroups.map(({ category, fields: groupFields }) => {
              const Icon = CATEGORY_ICONS[category] ?? Settings2

              return (
                <div key={category}>
                  <SectionHeading
                    icon={Icon}
                    meta={String(groupFields.length)}
                    title={CATEGORY_LABELS[category] ?? prettyName(category)}
                  />
                  <div className="divide-y divide-border/40">{groupFields.map(renderField)}</div>
                </div>
              )
            })}
          </div>
        )
      ) : fields.length === 0 ? (
        <EmptyState description="Try a different search term or choose another section." title="No matching settings" />
      ) : (
        <div className="divide-y divide-border/40">{fields.map(renderField)}</div>
      )}
      <input
        accept=".json,application/json"
        className="hidden"
        onChange={handleImport}
        ref={importInputRef}
        type="file"
      />
    </SettingsContent>
  )
}
