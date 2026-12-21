import { useCallback, useEffect, useRef, useState } from 'react'

import { Button } from '@/components/ui/button'
import { getOrchestrationPlan } from '@/elidia'
import { Activity, AlertTriangle, Globe, Layers3, RefreshCw, Sparkles, Wrench } from '@/lib/icons'
import type {
  OrchestrationMcp,
  OrchestrationPersona,
  OrchestrationPlan,
  OrchestrationProvider,
  OrchestrationSkills
} from '@/types/elidia'

import { EmptyState, ListRow, Pill, SectionHeading, SettingsContent } from './primitives'

interface OrchestrationSettingsProps {
  query: string
}

/**
 * A plan with every field the pane renders filled in.
 *
 * The sections render straight from the payload, so one missing field used to
 * throw during render and take the whole Settings view down — exactly what
 * happens under version skew or a rewriting proxy. Defaults are applied once,
 * here. ``mcp.toolsets`` keeps a third state: ``undefined`` means the payload
 * did not say, which is reported as unknown rather than as "unrestricted".
 */
type NormalizedPlan = Omit<OrchestrationPlan, 'mcp'> & {
  mcp: Omit<OrchestrationMcp, 'toolsets'> & { toolsets: null | string[] | undefined }
}

function normalizePlan(raw: Partial<OrchestrationPlan> | null | undefined): NormalizedPlan {
  const mcp = raw?.mcp
  const persona = raw?.persona
  const provider = raw?.provider
  const skills = raw?.skills

  return {
    generated_at: raw?.generated_at ?? '',
    mcp: {
      configured: mcp?.configured ?? 0,
      disabled: mcp?.disabled ?? [],
      enabled: mcp?.enabled ?? [],
      toolsets: mcp && 'toolsets' in mcp ? (mcp.toolsets ?? null) : undefined
    },
    persona: {
      applied: persona?.applied ?? false,
      category: persona?.category ?? '',
      requested: persona?.requested ?? '',
      resolved: persona?.resolved ?? '',
      source: persona?.source ?? 'none',
      title: persona?.title ?? ''
    },
    provider: {
      api_mode: provider?.api_mode ?? '',
      aux: {
        model: provider?.aux?.model ?? '',
        provider: provider?.aux?.provider ?? '',
        task: provider?.aux?.task ?? 'context compression'
      },
      base_url_host: provider?.base_url_host ?? '',
      credential_present: provider?.credential_present ?? false,
      error: provider?.error,
      model: provider?.model ?? '',
      provider: provider?.provider ?? '',
      requested_provider: provider?.requested_provider ?? '',
      source: provider?.source ?? ''
    },
    skills: {
      disabled_count: skills?.disabled_count ?? 0,
      installed_count: skills?.installed_count ?? 0,
      persona_recommended: skills?.persona_recommended ?? [],
      preloaded: skills?.preloaded ?? [],
      ready_count: skills?.ready_count ?? 0,
      setup_needed_count: skills?.setup_needed_count ?? 0
    },
    warnings: raw?.warnings ?? []
  }
}

const PERSONA_SOURCE_LABEL: Record<OrchestrationPersona['source'], string> = {
  builtin: 'Built-in persona',
  config_prompt: 'Custom system prompt from your config',
  none: 'No persona overlay — the base agent prompt is used',
  tone: 'Shipped tone preset',
  user: 'Your own persona'
}

function formatStamp(value: string): string {
  const parsed = new Date(value)

  return Number.isNaN(parsed.getTime()) ? value : parsed.toLocaleTimeString()
}

function PersonaSection({ persona }: { persona: OrchestrationPersona }) {
  const title = persona.applied ? persona.title || persona.resolved : 'No persona overlay'

  return (
    <div>
      <SectionHeading icon={Sparkles} meta={persona.applied ? 'Applied' : 'Off'} title="Persona" />
      <ListRow
        action={persona.resolved ? <Pill tone="primary">{persona.resolved}</Pill> : undefined}
        description={PERSONA_SOURCE_LABEL[persona.source]}
        hint={persona.requested && !persona.applied ? `Configured as “${persona.requested}”` : undefined}
        title={title}
      />
      {persona.category && (
        <p className="pb-2 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          Category: {persona.category}
        </p>
      )}
    </div>
  )
}

function SkillsSection({ skills }: { skills: OrchestrationSkills }) {
  const missing = skills.preloaded.filter(row => row.status === 'missing')
  const setupNeeded = skills.persona_recommended.filter(row => row.status === 'setup_needed')
  const notInstalled = skills.persona_recommended.filter(row => !row.installed)

  return (
    <div>
      <SectionHeading icon={Layers3} meta={`${skills.ready_count} ready`} title="Skills" />
      <p className="mb-2 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
        {skills.installed_count} installed · {skills.ready_count} ready · {skills.setup_needed_count} need setup ·{' '}
        {skills.disabled_count} disabled
      </p>

      <ListRow
        below={
          skills.preloaded.length > 0 ? (
            <div className="mt-1 flex flex-wrap gap-1">
              {skills.preloaded.map(row => (
                <Pill key={row.identifier} tone={row.status === 'loaded' ? 'primary' : 'muted'}>
                  {row.identifier} · {row.status}
                </Pill>
              ))}
            </div>
          ) : undefined
        }
        description={
          skills.preloaded.length === 0
            ? 'No skills are preloaded into the run. They stay available on demand through the skills tool.'
            : `${skills.preloaded.length} skill${skills.preloaded.length === 1 ? '' : 's'} are loaded into the prompt before the first message.`
        }
        title="Preloaded for this run"
        wide
      />

      {missing.length > 0 && (
        <p className="mb-2 rounded-md bg-destructive/10 px-3 py-2 text-[length:var(--conversation-caption-font-size)] text-destructive">
          Preloading a run with an unknown skill stops before it starts. Install{' '}
          {missing.map(row => row.identifier).join(', ')} or remove them from the preload list.
        </p>
      )}

      <ListRow
        below={
          skills.persona_recommended.length > 0 ? (
            <div className="mt-1 flex flex-wrap gap-1">
              {skills.persona_recommended.map(row => (
                <Pill key={row.name} tone={row.installed && row.status === 'ready' ? 'primary' : 'muted'}>
                  {row.name} · {row.installed ? row.status.replace('_', ' ') : 'not installed'}
                </Pill>
              ))}
            </div>
          ) : undefined
        }
        description={
          skills.persona_recommended.length === 0
            ? 'This persona does not recommend any skills.'
            : 'Recommended by the active persona. Nothing is installed or enabled automatically.'
        }
        title="Recommended by this persona"
        wide
      />

      {notInstalled.length > 0 && (
        <p className="pb-2 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          Install recommended skills from Settings → Marketplace.
        </p>
      )}
      {setupNeeded.length > 0 && (
        <p className="pb-2 text-[length:var(--conversation-caption-font-size)] text-amber-600 dark:text-amber-400">
          {setupNeeded.map(row => row.name).join(', ')} still need setup (credentials or commands) before they can run.
        </p>
      )}
    </div>
  )
}

function McpSection({ mcp }: { mcp: NormalizedPlan['mcp'] }) {
  const toolsets = mcp.toolsets

  const toolsetsText =
    toolsets === undefined
      ? 'Toolset scope was not reported; the platform default applies'
      : toolsets === null
        ? 'Every toolset the platform enables for this installation'
        : toolsets.length === 0
          ? 'No toolsets — the agent has no tools'
          : `${toolsets.length} restricted: ${toolsets.join(', ')}`

  return (
    <div>
      <SectionHeading icon={Wrench} meta={`${mcp.enabled.length} enabled`} title="MCP servers and tools" />
      <ListRow
        action={
          <div className="flex flex-wrap justify-end gap-1">
            {mcp.enabled.map(name => (
              <Pill key={name} tone="primary">
                {name}
              </Pill>
            ))}
            {mcp.disabled.map(name => (
              <Pill key={name}>{name} · disabled</Pill>
            ))}
          </div>
        }
        description={
          mcp.configured === 0
            ? 'No MCP servers are configured. Add one in Settings → MCP.'
            : `${mcp.configured} configured · ${mcp.disabled.length} disabled`
        }
        title="Configured servers"
      />
      <ListRow description={toolsetsText} title="Toolsets for this run" />
    </div>
  )
}

function ProviderSection({ provider }: { provider: OrchestrationProvider }) {
  const title = provider.provider
    ? `${provider.provider}${provider.model ? ` · ${provider.model}` : ''}`
    : 'No provider resolved'

  return (
    <div>
      <SectionHeading
        icon={Globe}
        meta={provider.credential_present ? 'Credentials present' : 'No credentials'}
        title="Provider"
      />
      <ListRow
        description={
          provider.error
            ? `Credentials could not be resolved (${provider.error}). A run started now would fail before the first message.`
            : provider.base_url_host
              ? `Endpoint host: ${provider.base_url_host}${provider.api_mode ? ` · ${provider.api_mode} mode` : ''}`
              : 'No endpoint resolved for this model.'
        }
        hint={provider.source ? `Source: ${provider.source}` : undefined}
        title={title}
      />
      <ListRow
        description={
          provider.aux.provider || provider.aux.model
            ? `${provider.aux.provider || 'same provider'}${provider.aux.model ? ` · ${provider.aux.model}` : ''} handles ${provider.aux.task} (context compression).`
            : 'No auxiliary model could be determined; context compression will use the main model.'
        }
        title="Auxiliary model"
      />
      {!provider.credential_present && !provider.error && (
        <p className="pb-2 rounded-md bg-amber-500/10 px-3 py-2 text-[length:var(--conversation-caption-font-size)] text-amber-600 dark:text-amber-400">
          No API key is configured for this provider. Add one in Settings → Keys before starting a chat.
        </p>
      )}
    </div>
  )
}

export function OrchestrationSettings({ query }: OrchestrationSettingsProps) {
  const [plan, setPlan] = useState<NormalizedPlan | null>(null)
  const [loadError, setLoadError] = useState<null | string>(null)
  const [refreshing, setRefreshing] = useState(false)
  const mountedRef = useRef(true)

  const load = useCallback(async () => {
    try {
      const next = await getOrchestrationPlan()

      if (mountedRef.current) {
        setPlan(normalizePlan(next))
        setLoadError(null)
      }
    } catch (err) {
      if (mountedRef.current) {
        setLoadError(err instanceof Error ? err.message : String(err))
      }
    }
  }, [])

  useEffect(() => {
    mountedRef.current = true
    void load()

    return () => {
      mountedRef.current = false
    }
  }, [load])

  const refresh = useCallback(async () => {
    setRefreshing(true)
    await load()

    if (mountedRef.current) {
      setRefreshing(false)
    }
  }, [load])

  if (loadError && !plan) {
    return (
      <SettingsContent>
        <EmptyState description={loadError} title="Could not read the run plan" />
      </SettingsContent>
    )
  }

  if (!plan) {
    return (
      <SettingsContent>
        <div className="py-10 text-center text-xs text-muted-foreground">Resolving the run plan…</div>
      </SettingsContent>
    )
  }

  const needle = query.trim().toLowerCase()
  const matches = (text: string) => !needle || text.toLowerCase().includes(needle)

  const personaText = [plan.persona.title, plan.persona.resolved, plan.persona.category, plan.persona.source].join(' ')

  const skillsText = [
    ...plan.skills.preloaded.map(row => row.identifier),
    ...plan.skills.persona_recommended.map(row => row.name)
  ].join(' ')

  const mcpText = [
    ...plan.mcp.enabled,
    ...plan.mcp.disabled,
    ...(plan.mcp.toolsets ?? []),
    'mcp toolset tools'
  ].join(' ')

  const providerText = [
    plan.provider.provider,
    plan.provider.model,
    plan.provider.base_url_host,
    plan.provider.aux.provider,
    plan.provider.aux.model,
    'provider'
  ].join(' ')

  const showPersona = matches(personaText)
  const showSkills = matches(skillsText)
  const showMcp = matches(mcpText)
  const showProvider = matches(providerText)
  const warnings = plan.warnings.filter(row => matches(`${row.code} ${row.message}`))
  const showAnything = showPersona || showSkills || showMcp || showProvider || warnings.length > 0

  return (
    <SettingsContent>
      <div className="mb-6">
        <SectionHeading icon={Activity} meta={`Resolved ${formatStamp(plan.generated_at)}`} title="Run plan" />
        <p className="mb-2 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          Exactly what the next chat is built from. This is resolved by the same code that assembles the agent, so it
          cannot disagree with the run. Prompts and keys are never included.
        </p>
        <Button disabled={refreshing} onClick={() => void refresh()} size="sm" type="button" variant="outline">
          <RefreshCw className="size-3.5" />
          <span>{refreshing ? 'Refreshing…' : 'Refresh'}</span>
        </Button>
        {loadError && (
          <p className="mt-2 rounded-md bg-destructive/10 px-3 py-2 text-[length:var(--conversation-caption-font-size)] text-destructive">
            Last refresh failed: {loadError}
          </p>
        )}
      </div>

      {warnings.length > 0 && (
        <div className="mb-6">
          <SectionHeading icon={AlertTriangle} meta={`${warnings.length}`} title="Things to fix" />
          <ul className="space-y-1">
            {warnings.map((row, index) => (
              <li
                className="rounded-md bg-amber-500/10 px-3 py-2 text-[length:var(--conversation-caption-font-size)] text-amber-600 dark:text-amber-400"
                key={`${row.code}-${index}`}
              >
                {row.message}
              </li>
            ))}
          </ul>
        </div>
      )}

      {!showAnything && (
        <EmptyState description="No part of the run plan matches this search." title="No matches" />
      )}

      <div className="space-y-6">
        {showPersona && <PersonaSection persona={plan.persona} />}
        {showSkills && <SkillsSection skills={plan.skills} />}
        {showMcp && <McpSection mcp={plan.mcp} />}
        {showProvider && <ProviderSection provider={plan.provider} />}
      </div>
    </SettingsContent>
  )
}
