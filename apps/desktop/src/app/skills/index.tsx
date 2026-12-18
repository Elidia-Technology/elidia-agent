import type * as React from 'react'
import { useCallback, useEffect, useMemo, useRef, useState } from 'react'

import { PageLoader } from '@/components/page-loader'
import { Button } from '@/components/ui/button'
import { Codicon } from '@/components/ui/codicon'
import { Switch } from '@/components/ui/switch'
import { TextTab, TextTabMeta } from '@/components/ui/text-tab'
import {
  getActionStatus,
  getSkills,
  getToolsets,
  installSkillFromHub,
  searchSkillsHub,
  toggleSkill,
  toggleToolset,
  updateSkillsFromHub
} from '@/elidia'
import { cn } from '@/lib/utils'
import { notify, notifyError } from '@/store/notifications'
import type { SkillHubResult, SkillInfo, ToolsetInfo } from '@/types/elidia'

import { useRouteEnumParam } from '../hooks/use-route-enum-param'
import { PageSearchShell } from '../page-search-shell'
import { asText, includesQuery, prettyName, toolNames } from '../settings/helpers'
import { ToolsetConfigPanel } from '../settings/toolset-config-panel'
import type { SetStatusbarItemGroup } from '../shell/statusbar-controls'

const SKILLS_MODES = ['skills', 'toolsets', 'discover'] as const
type SkillsMode = (typeof SKILLS_MODES)[number]

function categoryFor(skill: SkillInfo): string {
  return asText(skill.category) || 'general'
}

function needsSetup(skill: SkillInfo): boolean {
  return skill.requirements?.status === 'setup_needed'
}

function filteredSkills(
  skills: SkillInfo[],
  query: string,
  category: string | null,
  setupOnly: boolean
): SkillInfo[] {
  const q = query.trim().toLowerCase()

  return skills
    .filter(skill => {
      if (setupOnly && !needsSetup(skill)) {
        return false
      }

      if (category && categoryFor(skill) !== category) {
        return false
      }

      if (!q) {
        return true
      }

      return (
        includesQuery(skill.name, q) ||
        includesQuery(skill.description, q) ||
        includesQuery(skill.category, q) ||
        (skill.tags ?? []).some(tag => includesQuery(tag, q)) ||
        (skill.recommended_by ?? []).some(persona => includesQuery(persona.title, q))
      )
    })
    .sort((a, b) => asText(a.name).localeCompare(asText(b.name)))
}

function filteredToolsets(toolsets: ToolsetInfo[], query: string): ToolsetInfo[] {
  const q = query.trim().toLowerCase()

  return toolsets
    .filter(toolset => {
      if (!q) {
        return true
      }

      return (
        includesQuery(toolset.name, q) ||
        includesQuery(toolset.label, q) ||
        includesQuery(toolset.description, q) ||
        toolNames(toolset).some(name => includesQuery(name, q))
      )
    })
    .sort((a, b) => asText(a.label || a.name).localeCompare(asText(b.label || b.name)))
}

const ACTION_POLL_INTERVAL_MS = 1200

/** Poll a background action until it exits. Resolves with its final status. */
async function waitForAction(name: string, isCancelled: () => boolean): Promise<{ exit_code: number | null; lines: string[] }> {
  for (;;) {
    const status = await getActionStatus(name, 80)

    if (!status.running) {
      return { exit_code: status.exit_code, lines: status.lines }
    }

    if (isCancelled()) {
      throw new Error('Cancelled')
    }

    await new Promise(resolve => setTimeout(resolve, ACTION_POLL_INTERVAL_MS))
  }
}

interface SkillsViewProps extends React.ComponentProps<'section'> {
  setStatusbarItemGroup?: SetStatusbarItemGroup
}

export function SkillsView({ setStatusbarItemGroup: _setStatusbarItemGroup, ...props }: SkillsViewProps) {
  const [mode, setMode] = useRouteEnumParam('tab', SKILLS_MODES, 'skills')

  const [query, setQuery] = useState('')
  const [skills, setSkills] = useState<SkillInfo[] | null>(null)
  const [toolsets, setToolsets] = useState<ToolsetInfo[] | null>(null)
  const [activeCategory, setActiveCategory] = useState<string | null>(null)
  const [setupOnly, setSetupOnly] = useState(false)
  const [refreshing, setRefreshing] = useState(false)
  const [savingSkill, setSavingSkill] = useState<string | null>(null)
  const [savingToolset, setSavingToolset] = useState<string | null>(null)
  const [expandedToolset, setExpandedToolset] = useState<string | null>(null)

  const [hubResults, setHubResults] = useState<SkillHubResult[] | null>(null)
  const [hubBusy, setHubBusy] = useState<'searching' | 'installing' | 'updating' | null>(null)
  const [hubMessage, setHubMessage] = useState<string | null>(null)
  const [hubLog, setHubLog] = useState<string[] | null>(null)
  const cancelledRef = useRef(false)

  useEffect(() => {
    return () => {
      cancelledRef.current = true
    }
  }, [])

  const refreshCapabilities = useCallback(async () => {
    setRefreshing(true)

    try {
      const [nextSkills, nextToolsets] = await Promise.all([getSkills(), getToolsets()])
      setSkills(nextSkills)
      setToolsets(nextToolsets)
    } catch (err) {
      notifyError(err, 'Skills failed to load')
    } finally {
      setRefreshing(false)
    }
  }, [])

  const refreshToolsets = useCallback(() => {
    getToolsets()
      .then(setToolsets)
      .catch(err => notifyError(err, 'Toolsets failed to refresh'))
  }, [])

  useEffect(() => {
    void refreshCapabilities()
  }, [refreshCapabilities])

  const categories = useMemo(() => {
    if (!skills) {
      return []
    }

    const counts = new Map<string, number>()

    for (const skill of skills) {
      const key = categoryFor(skill)
      counts.set(key, (counts.get(key) || 0) + 1)
    }

    return Array.from(counts.entries())
      .sort(([a], [b]) => a.localeCompare(b))
      .map(([key, count]) => ({ key, count }))
  }, [skills])

  const visibleSkills = useMemo(
    () => (skills ? filteredSkills(skills, query, mode === 'skills' ? activeCategory : null, setupOnly) : []),
    [activeCategory, mode, query, setupOnly, skills]
  )

  const visibleToolsets = useMemo(() => (toolsets ? filteredToolsets(toolsets, query) : []), [query, toolsets])

  const skillGroups = useMemo(() => {
    const groups = new Map<string, SkillInfo[]>()

    for (const skill of visibleSkills) {
      const key = categoryFor(skill)
      groups.set(key, [...(groups.get(key) || []), skill])
    }

    return Array.from(groups.entries()).sort(([a], [b]) => a.localeCompare(b))
  }, [visibleSkills])

  const totalSkills = skills?.length || 0
  const setupCount = skills?.filter(needsSetup).length || 0
  const enabledToolsets = toolsets?.filter(toolset => toolset.enabled).length || 0

  async function handleToggleSkill(skill: SkillInfo, enabled: boolean) {
    setSavingSkill(skill.name)

    try {
      await toggleSkill(skill.name, enabled)
      setSkills(current => current?.map(row => (row.name === skill.name ? { ...row, enabled } : row)) ?? current)
      notify({
        kind: 'success',
        title: enabled ? 'Skill enabled' : 'Skill disabled',
        message: `${skill.name} applies to new sessions.`
      })
    } catch (err) {
      notifyError(err, `Failed to update ${skill.name}`)
    } finally {
      setSavingSkill(null)
    }
  }

  async function handleToggleToolset(toolset: ToolsetInfo, enabled: boolean) {
    setSavingToolset(toolset.name)

    try {
      await toggleToolset(toolset.name, enabled)
      setToolsets(current =>
        current?.map(row => (row.name === toolset.name ? { ...row, enabled, available: enabled } : row)) ?? current
      )
      notify({
        kind: 'success',
        title: enabled ? 'Toolset enabled' : 'Toolset disabled',
        message: `${asText(toolset.label || toolset.name)} applies to new sessions.`
      })
    } catch (err) {
      notifyError(err, `Failed to update ${asText(toolset.label || toolset.name)}`)
    } finally {
      setSavingToolset(null)
    }
  }

  async function handleHubSearch() {
    const q = query.trim()

    if (q.length < 2) {
      return
    }

    setHubBusy('searching')
    setHubMessage(null)
    setHubLog(null)

    try {
      const { results } = await searchSkillsHub(q)
      setHubResults(results)
      setHubMessage(results.length === 0 ? `No hub skills match "${q}".` : null)
    } catch (err) {
      setHubResults(null)
      setHubMessage(err instanceof Error ? err.message : 'Hub search failed')
    } finally {
      setHubBusy(null)
    }
  }

  async function runHubAction(name: 'skills-install' | 'skills-update', start: () => Promise<unknown>, success: string) {
    setHubBusy(name === 'skills-install' ? 'installing' : 'updating')
    setHubMessage(null)
    setHubLog(null)

    try {
      await start()
      const result = await waitForAction(name, () => cancelledRef.current)

      if (result.exit_code === 0) {
        setHubMessage(success)
        notify({ kind: 'success', title: 'Skills hub', message: success })
        await refreshCapabilities()
      } else {
        setHubMessage(`${success.replace(/\.$/, '')} failed (exit ${result.exit_code ?? 'unknown'}).`)
        setHubLog(result.lines)
      }
    } catch (err) {
      if (cancelledRef.current) {
        return
      }

      notifyError(err, 'Skills hub action failed')
      setHubMessage(err instanceof Error ? err.message : 'Skills hub action failed')
    } finally {
      setHubBusy(null)
    }
  }

  const hubBusyAny = hubBusy !== null
  const canSearchHub = query.trim().length >= 2 && !hubBusyAny

  return (
    <PageSearchShell
      {...props}
      filters={
        <>
          <div className="flex flex-wrap items-center justify-center gap-x-2 gap-y-1">
            <TextTab active={mode === 'skills'} onClick={() => setMode('skills')}>
              Skills
            </TextTab>
            <TextTab active={mode === 'toolsets'} onClick={() => setMode('toolsets')}>
              Toolsets
            </TextTab>
            <TextTab active={mode === 'discover'} onClick={() => setMode('discover')}>
              Discover
            </TextTab>
          </div>
          {mode === 'skills' && categories.length > 0 && (
            <div className="flex flex-wrap justify-center gap-x-2 gap-y-1">
              <TextTab active={activeCategory === null} onClick={() => setActiveCategory(null)}>
                All <TextTabMeta>{totalSkills}</TextTabMeta>
              </TextTab>
              {setupCount > 0 && (
                <TextTab
                  active={setupOnly}
                  aria-label="Show only skills that need setup"
                  onClick={() => setSetupOnly(current => !current)}
                >
                  Needs setup <TextTabMeta>{setupCount}</TextTabMeta>
                </TextTab>
              )}
              {categories.map(category => (
                <TextTab
                  active={activeCategory === category.key}
                  key={category.key}
                  onClick={() => setActiveCategory(activeCategory === category.key ? null : category.key)}
                >
                  {prettyName(category.key)} <TextTabMeta>{category.count}</TextTabMeta>
                </TextTab>
              ))}
            </div>
          )}
          {mode === 'discover' && (
            <div className="flex flex-wrap items-center justify-center gap-1.5">
              <Button disabled={!canSearchHub} onClick={() => void handleHubSearch()} size="xs" type="button" variant="outline">
                {hubBusy === 'searching' ? 'Searching…' : 'Search hub'}
              </Button>
              <Button
                disabled={hubBusyAny}
                onClick={() => void runHubAction('skills-update', updateSkillsFromHub, 'Installed skills updated.')}
                size="xs"
                type="button"
                variant="ghost"
              >
                {hubBusy === 'updating' ? 'Updating…' : 'Update installed'}
              </Button>
            </div>
          )}
        </>
      }
      onSearchChange={setQuery}
      searchPlaceholder={
        mode === 'skills'
          ? 'Search skills, tags, personas...'
          : mode === 'toolsets'
            ? 'Search toolsets...'
            : 'Search the skills hub (press Search hub)...'
      }
      searchTrailingAction={
        <Button
          aria-label={refreshing ? 'Refreshing skills' : 'Refresh skills'}
          className="text-(--ui-text-tertiary) hover:bg-transparent hover:text-foreground"
          disabled={refreshing}
          onClick={() => void refreshCapabilities()}
          size="icon-xs"
          title={refreshing ? 'Refreshing skills' : 'Refresh skills'}
          type="button"
          variant="ghost"
        >
          <Codicon name="refresh" size="0.875rem" spinning={refreshing} />
        </Button>
      }
      searchValue={query}
    >
      {!skills || !toolsets ? (
        <PageLoader label="Loading capabilities..." />
      ) : mode === 'skills' ? (
        <div className="h-full overflow-y-auto px-4 py-3">
          {visibleSkills.length === 0 ? (
            <EmptyState description="Try a broader search or different category." title="No skills found" />
          ) : (
            <div className="space-y-4">
              {skillGroups.map(([category, list]) => (
                <div className="space-y-1.5" key={category}>
                  <div className="text-[0.68rem] font-semibold uppercase tracking-[0.12em] text-muted-foreground">
                    {prettyName(category)}
                  </div>
                  <div className="divide-y divide-(--ui-stroke-quaternary)">
                    {list.map(skill => (
                      <SkillRow
                        key={skill.name}
                        onToggle={enabled => void handleToggleSkill(skill, enabled)}
                        saving={savingSkill === skill.name}
                        skill={skill}
                      />
                    ))}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      ) : mode === 'toolsets' ? (
        <div className="h-full overflow-y-auto px-4 py-3">
          {visibleToolsets.length === 0 ? (
            <EmptyState description="Try a broader search query." title="No toolsets found" />
          ) : (
            <div className="space-y-2">
              <div className="text-xs text-muted-foreground">
                {enabledToolsets}/{toolsets.length} toolsets enabled
              </div>
              <div className="divide-y divide-(--ui-stroke-quaternary)">
                {visibleToolsets.map(toolset => {
                  const tools = toolNames(toolset)
                  const label = asText(toolset.label || toolset.name)
                  const expanded = expandedToolset === toolset.name

                  return (
                    <div className="px-0 py-2.5" key={toolset.name}>
                      <div className="flex items-center justify-between gap-2">
                        <div className="truncate text-sm font-medium">{label}</div>
                        <div className="flex shrink-0 items-center gap-1.5">
                          <button
                            aria-expanded={expanded}
                            aria-label={`Configure ${label}`}
                            className="cursor-pointer rounded-full outline-none focus-visible:ring-2 focus-visible:ring-ring/50"
                            onClick={() => setExpandedToolset(current => (current === toolset.name ? null : toolset.name))}
                            type="button"
                          >
                            <StatusPill active={toolset.configured}>
                              {toolset.configured ? 'Configured' : 'Needs keys'}
                            </StatusPill>
                          </button>
                          <Switch
                            aria-label={`Toggle ${label} toolset`}
                            checked={toolset.enabled}
                            disabled={savingToolset === toolset.name}
                            onCheckedChange={checked => void handleToggleToolset(toolset, checked)}
                          />
                        </div>
                      </div>
                      <p className="mt-1 text-xs text-muted-foreground">
                        {asText(toolset.description) || 'No description.'}
                      </p>
                      {tools.length > 0 && (
                        <div className="mt-2 flex flex-wrap gap-1">
                          {tools.map(name => (
                            <span
                              className="rounded-md bg-(--ui-bg-quinary) px-1.5 py-0.5 font-mono text-[0.65rem] text-(--ui-text-tertiary)"
                              key={name}
                            >
                              {name}
                            </span>
                          ))}
                        </div>
                      )}
                      {expanded && <ToolsetConfigPanel onConfiguredChange={refreshToolsets} toolset={toolset.name} />}
                    </div>
                  )
                })}
              </div>
            </div>
          )}
        </div>
      ) : (
        <DiscoverPanel
          busy={hubBusy}
          log={hubLog}
          message={hubMessage}
          onInstall={result =>
            void runHubAction(
              'skills-install',
              () => installSkillFromHub(result.identifier),
              `${result.name} installed. Enable it in Skills.`
            )
          }
          results={hubResults}
          searched={hubResults !== null || hubMessage !== null}
        />
      )}
    </PageSearchShell>
  )
}

interface SkillRowProps {
  onToggle: (enabled: boolean) => void
  saving: boolean
  skill: SkillInfo
}

function SkillRow({ onToggle, saving, skill }: SkillRowProps) {
  const [expanded, setExpanded] = useState(false)
  const requirements = skill.requirements
  const missing = requirements?.missing ?? []
  const recommendations = skill.recommended_by ?? []

  return (
    <div className="grid gap-3 px-0 py-2.5 sm:grid-cols-[minmax(0,1fr)_auto] sm:items-start">
      <div className="min-w-0">
        <div className="flex flex-wrap items-center gap-x-2 gap-y-1">
          <span className="truncate text-sm font-medium">{skill.name}</span>
          {skill.version && (
            <span className="font-mono text-[0.65rem] text-(--ui-text-tertiary)">v{skill.version}</span>
          )}
          {missing.length > 0 && (
            <button
              aria-expanded={expanded}
              className="cursor-pointer rounded-full outline-none focus-visible:ring-2 focus-visible:ring-ring/50"
              onClick={() => setExpanded(current => !current)}
              type="button"
            >
              <span className="inline-flex items-center rounded-full bg-amber-500/15 px-1.5 py-0.5 text-[0.64rem] text-amber-600 dark:text-amber-400">
                Needs setup · {missing.length}
              </span>
            </button>
          )}
        </div>
        <p className="mt-0.5 text-xs text-muted-foreground">{asText(skill.description) || 'No description.'}</p>
        {recommendations.length > 0 && (
          <p className="mt-1 text-[0.65rem] text-(--ui-text-tertiary)">
            Recommended for {recommendations.map(persona => persona.title).join(', ')}
          </p>
        )}
        {expanded && requirements && (
          <div className="mt-2 space-y-1 rounded-lg border border-(--ui-stroke-quaternary) bg-(--ui-bg-quinary) px-2.5 py-2">
            <div className="text-[0.68rem] font-semibold uppercase tracking-[0.1em] text-muted-foreground">
              Required before this skill can run
            </div>
            {requirements.missing.map(item => (
              <div className="text-xs" key={`${item.kind}:${item.name}`}>
                <span className="font-mono text-(--ui-text-secondary)">
                  {item.kind === 'env_var' ? `$${item.name}` : item.name}
                </span>
                <span className="text-muted-foreground">
                  {' '}
                  —{' '}
                  {item.kind === 'env_var'
                    ? 'environment variable not set'
                    : item.kind === 'command'
                      ? 'command not found on PATH'
                      : 'credential file not found'}
                  {item.help ? ` · ${item.help}` : ''}
                </span>
              </div>
            ))}
            <div className="pt-1 text-[0.65rem] text-(--ui-text-tertiary)">
              Keys live in Settings → Keys. This list shows names only — values never leave the backend.
            </div>
          </div>
        )}
      </div>
      <Switch aria-label={`Toggle ${skill.name} skill`} checked={skill.enabled} disabled={saving} onCheckedChange={onToggle} />
    </div>
  )
}

interface DiscoverPanelProps {
  busy: 'searching' | 'installing' | 'updating' | null
  log: string[] | null
  message: string | null
  onInstall: (result: SkillHubResult) => void
  results: SkillHubResult[] | null
  searched: boolean
}

function DiscoverPanel({ busy, log, message, onInstall, results, searched }: DiscoverPanelProps) {
  return (
    <div className="h-full overflow-y-auto px-4 py-3">
      {message && <div className="mb-3 text-xs text-muted-foreground">{message}</div>}
      {log && log.length > 0 && (
        <pre className="mb-3 max-h-56 overflow-auto rounded-lg bg-(--ui-bg-quinary) px-2.5 py-2 font-mono text-[0.68rem] text-(--ui-text-tertiary)">
          {log.join('\n')}
        </pre>
      )}
      {!searched ? (
        <EmptyState
          description="Type at least two characters and press Search hub to look through the configured skill sources."
          title="Discover skills"
        />
      ) : !results || results.length === 0 ? (
        message ? null : <EmptyState description="Try different words." title="Nothing found" />
      ) : (
        <div className="divide-y divide-(--ui-stroke-quaternary)">
          {results.map(result => (
            <div className="grid gap-3 px-0 py-2.5 sm:grid-cols-[minmax(0,1fr)_auto] sm:items-center" key={result.identifier}>
              <div className="min-w-0">
                <div className="flex flex-wrap items-center gap-x-2 gap-y-1">
                  <span className="truncate text-sm font-medium">{result.name}</span>
                  <span className="text-[0.64rem] text-(--ui-text-tertiary)">
                    {result.source}
                    {result.trust_level ? ` · ${result.trust_level}` : ''}
                  </span>
                </div>
                <p className="mt-0.5 text-xs text-muted-foreground">{result.description || 'No description.'}</p>
                {result.tags.length > 0 && (
                  <div className="mt-1 flex flex-wrap gap-1">
                    {result.tags.slice(0, 6).map(tag => (
                      <span
                        className="rounded-md bg-(--ui-bg-quinary) px-1.5 py-0.5 text-[0.62rem] text-(--ui-text-tertiary)"
                        key={tag}
                      >
                        {tag}
                      </span>
                    ))}
                  </div>
                )}
              </div>
              <Button
                aria-label={`Install ${result.name}`}
                disabled={busy !== null}
                onClick={() => onInstall(result)}
                size="xs"
                type="button"
                variant="outline"
              >
                {busy === 'installing' ? 'Installing…' : 'Install'}
              </Button>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

function StatusPill({ active, children }: { active: boolean; children: string }) {
  return (
    <span
      className={cn(
        'inline-flex items-center rounded-full px-1.5 py-0.5 text-[0.64rem]',
        active ? 'bg-(--ui-bg-tertiary) text-(--ui-text-secondary)' : 'bg-(--ui-bg-quinary) text-(--ui-text-tertiary)'
      )}
    >
      {children}
    </span>
  )
}

function EmptyState({ title, description }: { title: string; description: string }) {
  return (
    <div className="grid min-h-52 place-items-center text-center">
      <div>
        <div className="text-sm font-medium">{title}</div>
        <div className="mt-1 text-xs text-muted-foreground">{description}</div>
      </div>
    </div>
  )
}
