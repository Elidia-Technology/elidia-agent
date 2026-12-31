import { useCallback, useEffect, useMemo, useState } from 'react'
import type { ReactNode } from 'react'

import { Button } from '@/components/ui/button'
import {
  type ElidiaGateway,
  getMarketplace,
  installFromMarketplace,
  installSkillFromHub,
  searchSkillsHub,
  verifyMarketplaceKey
} from '@/elidia'
import { Check, Package, Search } from '@/lib/icons'
import { notify, notifyError } from '@/store/notifications'
import type {
  MarketplaceAccess,
  MarketplaceCatalogue,
  MarketplaceMcpRow,
  MarketplaceOptionalSkillRow,
  MarketplacePersonaRow,
  MarketplaceSkillRow,
  SkillHubResult
} from '@/types/elidia'

import { EmptyState, Pill, SectionHeading, SettingsContent } from './primitives'

interface MarketplaceSettingsProps {
  gateway?: ElidiaGateway | null
  onConfigSaved?: () => void
  query: string
}

const SECTIONS = ['personas', 'skills', 'mcp', 'discover'] as const
type Section = (typeof SECTIONS)[number]

const SECTION_LABELS: Record<Section, string> = {
  discover: 'Discover',
  mcp: 'MCP servers',
  personas: 'Personas',
  skills: 'Skills'
}

const ACCESS_TONE: Record<MarketplaceAccess['status'], string> = {
  invalid: 'bg-destructive/10 text-destructive',
  no_key: 'bg-amber-500/10 text-amber-600 dark:text-amber-400',
  no_sdk: 'bg-amber-500/10 text-amber-600 dark:text-amber-400',
  throttled: 'bg-amber-500/10 text-amber-600 dark:text-amber-400',
  unreachable: 'bg-amber-500/10 text-amber-600 dark:text-amber-400',
  valid: 'bg-primary/10 text-primary'
}

const ACCESS_LABEL: Record<MarketplaceAccess['status'], string> = {
  invalid: 'Key rejected',
  no_key: 'No key',
  no_sdk: 'SDK missing',
  throttled: 'Rate limited',
  unreachable: 'Cannot reach AiUtils',
  valid: 'Connected'
}

function accessDetail(access: MarketplaceAccess): string {
  if (access.status === 'valid' && access.account) {
    const name = access.account.display_name || access.account.id

    return `Connected to AiUtils as ${name}.`
  }

  return access.message
}

function matches(haystack: (null | string | undefined)[], needle: string): boolean {
  return haystack.join(' ').toLowerCase().includes(needle)
}

function categoryCounts<T extends { category: string }>(rows: T[]): { count: number; name: string }[] {
  const counts = new Map<string, number>()

  for (const row of rows) {
    const key = row.category || 'general'

    counts.set(key, (counts.get(key) ?? 0) + 1)
  }

  return [...counts.entries()]
    .map(([name, count]) => ({ count, name }))
    .sort((a, b) => a.name.localeCompare(b.name))
}

function CategoryFilter({
  counts,
  onChange,
  value
}: {
  counts: { count: number; name: string }[]
  onChange: (value: string) => void
  value: string
}) {
  if (counts.length < 2) {
    return null
  }

  const total = counts.reduce((sum, entry) => sum + entry.count, 0)

  return (
    <div className="mb-3 flex flex-wrap gap-1.5">
      <Button
        onClick={() => onChange('all')}
        size="sm"
        type="button"
        variant={value === 'all' ? 'default' : 'outline'}
      >
        All ({total})
      </Button>
      {counts.map(entry => (
        <Button
          key={entry.name}
          onClick={() => onChange(entry.name)}
          size="sm"
          type="button"
          variant={value === entry.name ? 'default' : 'outline'}
        >
          {entry.name} ({entry.count})
        </Button>
      ))}
    </div>
  )
}

function CategoryGroups<T extends { category: string }>({
  render,
  rows
}: {
  render: (row: T) => ReactNode
  rows: T[]
}) {
  const groups = new Map<string, T[]>()

  for (const row of rows) {
    const key = row.category || 'general'
    const list = groups.get(key)

    if (list) {
      list.push(row)
    } else {
      groups.set(key, [row])
    }
  }

  return (
    <>
      {[...groups.entries()].map(([name, items]) => (
        <div className="mt-4" key={name}>
          <div className="mb-1 text-[length:var(--conversation-caption-font-size)] font-semibold tracking-wide text-(--ui-text-tertiary) uppercase">
            {name} · {items.length}
          </div>
          <ul className="divide-y divide-(--ui-border)">{items.map(render)}</ul>
        </div>
      ))}
    </>
  )
}

export function MarketplaceSettings({ gateway, onConfigSaved, query }: MarketplaceSettingsProps) {
  const [data, setData] = useState<MarketplaceCatalogue | null>(null)
  const [loadError, setLoadError] = useState<null | string>(null)
  const [busy, setBusy] = useState<null | string>(null)
  const [section, setSection] = useState<Section>('personas')
  const [category, setCategory] = useState('all')
  const [optionalCategory, setOptionalCategory] = useState('all')
  const [hubQuery, setHubQuery] = useState('')
  const [hubResults, setHubResults] = useState<null | SkillHubResult[]>(null)
  const [hubBusy, setHubBusy] = useState(false)
  const [hubError, setHubError] = useState<null | string>(null)

  const load = useCallback(async () => {
    try {
      const next = await getMarketplace()

      setData(next)
      setLoadError(null)
    } catch (err) {
      setLoadError(err instanceof Error ? err.message : String(err))
    }
  }, [])

  useEffect(() => {
    void load()
  }, [load])

  const access = data?.access ?? null

  const checkAccess = useCallback(async () => {
    setBusy('access')

    try {
      const result = await verifyMarketplaceKey()

      setData(current => (current ? { ...current, access: result.access } : current))
      notify({
        kind: result.access.status === 'valid' ? 'success' : 'warning',
        message: accessDetail(result.access)
      })
    } catch (err) {
      notifyError(err, 'Could not check the key')
    } finally {
      setBusy(null)
    }
  }, [])

  const install = useCallback(
    async (kind: 'mcp' | 'skill', identifier: string) => {
      setBusy(`${kind}:${identifier}`)

      try {
        if (identifier.startsWith('official/')) {
          await installSkillFromHub(identifier)

          notify({
            durationMs: 2_500,
            kind: 'success',
            message: `Installing ${identifier} — it appears here when it finishes.`
          })
        } else {
          const result = await installFromMarketplace({ identifier, kind })

          notify({
            durationMs: 2_500,
            kind: 'success',
            message: result.background
              ? `Installing ${identifier} — it appears here when it finishes.`
              : `${identifier} installed`
          })
        }
        await load()
      } catch (err) {
        notifyError(err, 'Install failed')
      } finally {
        setBusy(null)
      }
    },
    [load]
  )

  const applyPersona = useCallback(
    async (persona: MarketplacePersonaRow) => {
      if (!gateway) {
        notify({ kind: 'warning', message: 'Reconnect the gateway before choosing a persona.' })

        return
      }

      setBusy(`persona:${persona.name}`)

      try {
        await gateway.request('config.set', { key: 'personality', value: persona.name })
        setData(current =>
          current
            ? {
                ...current,
                personas: current.personas.map(row => ({ ...row, selected: row.name === persona.name }))
              }
            : current
        )
        notify({ durationMs: 2_000, kind: 'success', message: `${persona.title} applied` })
        onConfigSaved?.()
      } catch (err) {
        notifyError(err, 'Could not apply the persona')
      } finally {
        setBusy(null)
      }
    },
    [gateway, onConfigSaved]
  )

  const runSearch = useCallback(async () => {
    const text = hubQuery.trim()

    if (!text) {
      return
    }

    setHubBusy(true)
    setHubError(null)

    try {
      const result = await searchSkillsHub(text)

      setHubResults(result.results)
    } catch (err) {
      setHubError(err instanceof Error ? err.message : String(err))
    } finally {
      setHubBusy(false)
    }
  }, [hubQuery])

  const needle = query.trim().toLowerCase()

  const inCategory = <T extends { category: string }>(rows: T[]): T[] =>
    category === 'all' ? rows : rows.filter(row => row.category === category)

  const inOptionalCategory = <T extends { category: string }>(rows: T[]): T[] =>
    optionalCategory === 'all' ? rows : rows.filter(row => row.category === optionalCategory)

  const personas = useMemo(
    () =>
      (data?.personas ?? []).filter(
        row => !needle || matches([row.name, row.title, row.category, row.description], needle)
      ),
    [data?.personas, needle]
  )

  const skills = useMemo(
    () =>
      (data?.skills ?? []).filter(
        row =>
          !needle ||
          matches([row.name, row.description, row.category, ...row.tags, ...row.recommended_by], needle)
      ),
    [data?.skills, needle]
  )

  const mcp = useMemo(
    () =>
      (data?.mcp ?? []).filter(
        row => !needle || matches([row.name, row.description, row.transport, row.auth_type], needle)
      ),
    [data?.mcp, needle]
  )

  const optionalSkills = useMemo(
    () =>
      (data?.optional_skills ?? []).filter(
        row => !needle || matches([row.name, row.description, row.category], needle)
      ),
    [data?.optional_skills, needle]
  )

  if (loadError && !data) {
    return (
      <SettingsContent>
        <EmptyState description={loadError} title="Could not read the marketplace" />
      </SettingsContent>
    )
  }

  if (!data || !access) {
    return (
      <SettingsContent>
        <div className="py-10 text-center text-xs text-muted-foreground">Reading the marketplace…</div>
      </SettingsContent>
    )
  }

  const renderMcp = (row: MarketplaceMcpRow) => {
    const needsSetup = row.required_env.some(variable => variable.required)
    const disabled = needsSetup || busy !== null

    const reason = needsSetup
      ? `Needs ${row.required_env.map(variable => variable.name).join(', ')} — set it up in Settings → MCP.`
      : undefined

    return (
      <li className="flex items-start gap-3 py-3" key={row.name}>
        <div className="min-w-0 flex-1">
          <div className="flex items-center gap-2">
            <span className="truncate text-[length:var(--conversation-text-font-size)] font-medium">{row.name}</span>
            {row.installed && <Pill tone="primary">Installed</Pill>}
            {row.installed && row.enabled && <Pill>Enabled</Pill>}
            <span className="font-mono text-[0.68rem] text-muted-foreground/60">{row.transport}</span>
          </div>
          <div className="mt-0.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            {row.description}
          </div>
          {needsSetup && (
            <div className="mt-1 text-[length:var(--conversation-caption-font-size)] text-amber-600 dark:text-amber-400">
              Needs {row.required_env.map(variable => variable.name).join(', ')} — set it up in Settings → MCP.
            </div>
          )}
        </div>
        {row.installed ? (
          <span className="shrink-0 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            {row.enabled ? 'On' : 'Off'}
          </span>
        ) : (
          <Button
            disabled={disabled}
            onClick={() => void install('mcp', row.name)}
            size="sm"
            title={reason}
            type="button"
            variant="outline"
          >
            {busy === `mcp:${row.name}` ? 'Installing…' : 'Install'}
          </Button>
        )}
      </li>
    )
  }

  const renderPersona = (row: MarketplacePersonaRow) => (
    <li className="flex items-start gap-3 py-3" key={row.name}>
      <div className="min-w-0 flex-1">
        <div className="flex items-center gap-2">
          <span className="truncate text-[length:var(--conversation-text-font-size)] font-medium">{row.title}</span>
          <span className="text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            {row.category}
          </span>
          {row.selected && (
            <Pill tone="primary">
              <Check className="mr-0.5 inline size-3" />
              Active
            </Pill>
          )}
        </div>
        <div className="mt-0.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          {row.description}
        </div>
        {row.skills_missing.length > 0 && (
          <div className="mt-1 text-[length:var(--conversation-caption-font-size)] text-amber-600 dark:text-amber-400">
            Works best with {row.skills_missing.join(', ')} — not installed.
          </div>
        )}
      </div>
      {!row.selected && (
        <Button
          disabled={busy !== null}
          onClick={() => void applyPersona(row)}
          size="sm"
          type="button"
          variant="outline"
        >
          {busy === `persona:${row.name}` ? 'Applying…' : 'Use persona'}
        </Button>
      )}
    </li>
  )

  const renderSkill = (row: MarketplaceSkillRow) => (
    <li className="flex items-start gap-3 py-3" key={row.name}>
      <div className="min-w-0 flex-1">
        <div className="flex items-center gap-2">
          <span className="truncate text-[length:var(--conversation-text-font-size)] font-medium">{row.name}</span>
          <span className="text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            {row.category}
          </span>
          {row.state === 'setup_needed' ? (
            <Pill>Needs setup</Pill>
          ) : (
            <Pill tone="primary">Ready</Pill>
          )}
          {!row.enabled && <Pill>Disabled</Pill>}
        </div>
        <div className="mt-0.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          {row.description}
        </div>
        {row.recommended_by.length > 0 && (
          <div className="mt-1 text-[length:var(--conversation-caption-font-size)] text-muted-foreground/70">
            Recommended by {row.recommended_by.join(', ')}
          </div>
        )}
      </div>
    </li>
  )

  const renderOptionalSkill = (row: MarketplaceOptionalSkillRow) => (
    <li className="flex items-start gap-3 py-3" key={row.identifier}>
      <div className="min-w-0 flex-1">
        <div className="flex items-center gap-2">
          <span className="truncate text-[length:var(--conversation-text-font-size)] font-medium">{row.name}</span>
          <span className="text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            {row.category}
          </span>
          <Pill>Official</Pill>
        </div>
        <div className="mt-0.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          {row.description}
        </div>
      </div>
      <Button
        disabled={busy !== null}
        onClick={() => void install('skill', row.identifier)}
        size="sm"
        type="button"
        variant="outline"
      >
        {busy === `skill:${row.identifier}` ? 'Installing…' : 'Install'}
      </Button>
    </li>
  )

  return (
    <SettingsContent>
      <div className="mb-6">
        <SectionHeading
          icon={Package}
          meta={`${data.counts.personas} personas · ${data.counts.skills} installed skills · ${data.counts.skills_optional} optional skills · ${data.counts.mcp} MCP`}
          title="Marketplace"
        />
        <p className="mb-2 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          Everything installable for this agent in one place — grouped by category, with a filter. Every persona,
          skill and MCP server installs free; no key is required.
        </p>

        <div className={`rounded-md px-3 py-2 text-[length:var(--conversation-caption-font-size)] ${ACCESS_TONE[access.status]}`}>
          <div className="flex items-center justify-between gap-3">
            <span>
              <span className="font-medium">{ACCESS_LABEL[access.status]}</span> · {accessDetail(access)}
            </span>
            <Button
              disabled={busy === 'access'}
              onClick={() => void checkAccess()}
              size="sm"
              type="button"
              variant="outline"
            >
              {busy === 'access' ? 'Checking…' : 'Check again'}
            </Button>
          </div>
          {access.status === 'no_key' && (
            <div className="mt-1 opacity-80">
              Add the key in Settings → Keys to connect your account. Installs are free and work without it.
            </div>
          )}
        </div>

        <div className="mt-3 flex flex-wrap gap-1.5">
          {SECTIONS.map(id => (
            <Button
              key={id}
              onClick={() => {
                setSection(id)
                setCategory('all')
                setOptionalCategory('all')
              }}
              size="sm"
              type="button"
              variant={section === id ? 'default' : 'outline'}
            >
              {SECTION_LABELS[id]}
            </Button>
          ))}
        </div>
      </div>

      {section === 'personas' && (
        <div>
          <p className="mb-1 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            {data.sources.personas}
          </p>
          <CategoryFilter counts={categoryCounts(personas)} onChange={setCategory} value={category} />
          {personas.length === 0 ? (
            <EmptyState description="No persona matches this search." title="No matches" />
          ) : (
            <CategoryGroups render={renderPersona} rows={inCategory(personas)} />
          )}
        </div>
      )}

      {section === 'skills' && (
        <div>
          <p className="mb-1 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            {data.sources.skills}
            {data.counts.skills_setup_needed > 0 &&
              ` · ${data.counts.skills_setup_needed} need setup before they can run`}
            . Install more from the Discover tab.
          </p>
          <CategoryFilter counts={categoryCounts(skills)} onChange={setCategory} value={category} />
          {skills.length === 0 ? (
            <EmptyState description="No skill matches this search." title="No matches" />
          ) : (
            <CategoryGroups render={renderSkill} rows={inCategory(skills)} />
          )}
          {optionalSkills.length > 0 && (
            <div className="mt-6">
              <SectionHeading
                icon={Package}
                meta={`${optionalSkills.length} official`}
                title="Optional (installable)"
              />
              <CategoryFilter
                counts={categoryCounts(optionalSkills)}
                onChange={setOptionalCategory}
                value={optionalCategory}
              />
              <CategoryGroups render={renderOptionalSkill} rows={inOptionalCategory(optionalSkills)} />
            </div>
          )}
        </div>
      )}

      {section === 'mcp' && (
        <div>
          <p className="mb-1 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            {data.sources.mcp}. Servers that need an API key or login are set up in Settings → MCP, because they ask
            for the value at install time.
          </p>
          <CategoryFilter counts={categoryCounts(mcp)} onChange={setCategory} value={category} />
          {mcp.length === 0 ? (
            <EmptyState description="No MCP server matches this search." title="No matches" />
          ) : (
            <CategoryGroups render={renderMcp} rows={inCategory(mcp)} />
          )}
        </div>
      )}

      {section === 'discover' && (
        <div>
          <SectionHeading icon={Search} meta="Skills hub" title="Discover skills" />
          <p className="mb-2 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            Search the skill hub across every configured source. Results are installed by identifier and appear in
            the Skills tab once they finish.
          </p>

          <div className="mb-3 flex gap-2">
            <input
              aria-label="Search the skills hub"
              className="w-full rounded-md border border-(--ui-border) bg-transparent px-2 py-1 text-[length:var(--conversation-text-font-size)]"
              disabled={hubBusy}
              onChange={event => setHubQuery(event.target.value)}
              onKeyDown={event => {
                if (event.key === 'Enter') {
                  event.preventDefault()
                  void runSearch()
                }
              }}
              placeholder="e.g. invoice, seo, pptx"
              value={hubQuery}
            />
            <Button disabled={hubBusy || !hubQuery.trim()} onClick={() => void runSearch()} size="sm" type="button">
              {hubBusy ? 'Searching…' : 'Search'}
            </Button>
          </div>

          {hubError && (
            <p className="mt-2 rounded-md bg-destructive/10 px-3 py-2 text-[length:var(--conversation-caption-font-size)] text-destructive">
              Hub search failed: {hubError}
            </p>
          )}

          {hubResults && hubResults.length === 0 && (
            <EmptyState description="Nothing in the hub matched. Try a broader word." title="No results" />
          )}

          {hubResults && hubResults.length > 0 && (
            <ul className="divide-y divide-(--ui-border)">
              {hubResults.map(result => {
                const identifier = result.identifier || result.name

                return (
                  <li className="flex items-start gap-3 py-3" key={`${result.source}:${identifier}`}>
                    <div className="min-w-0 flex-1">
                      <div className="flex items-center gap-2">
                        <span className="truncate text-[length:var(--conversation-text-font-size)] font-medium">
                          {result.name}
                        </span>
                        <span className="font-mono text-[0.68rem] text-muted-foreground/60">{result.source}</span>
                        {result.trust_level && <Pill>{result.trust_level}</Pill>}
                      </div>
                      <div className="mt-0.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
                        {result.description}
                      </div>
                    </div>
                    <Button
                      disabled={busy !== null}
                      onClick={() => void install('skill', identifier)}
                      size="sm"
                      type="button"
                      variant="outline"
                    >
                      {busy === `skill:${identifier}` ? 'Installing…' : 'Install'}
                    </Button>
                  </li>
                )
              })}
            </ul>
          )}
        </div>
      )}
    </SettingsContent>
  )
}
