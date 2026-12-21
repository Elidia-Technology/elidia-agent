import { useCallback, useEffect, useMemo, useState } from 'react'

import { Button } from '@/components/ui/button'
import { type ElidiaGateway, getPersonas } from '@/elidia'
import { Check, Users } from '@/lib/icons'
import { notify, notifyError } from '@/store/notifications'
import type { PersonaCatalogueEntry, PersonaCatalogueResponse } from '@/types/elidia'

import { EmptyState, Pill, SectionHeading, SettingsContent } from './primitives'

interface PersonasSettingsProps {
  gateway?: ElidiaGateway | null
  onConfigSaved?: () => void
  query: string
}

const NO_PERSONA = 'none'

export function PersonasSettings({ gateway, onConfigSaved, query }: PersonasSettingsProps) {
  const [catalogue, setCatalogue] = useState<null | PersonaCatalogueResponse>(null)
  const [loadError, setLoadError] = useState<null | string>(null)
  const [busy, setBusy] = useState<string | null>(null)

  const load = useCallback(async () => {
    try {
      const next = await getPersonas()

      setCatalogue(next)
      setLoadError(null)
    } catch (err) {
      setLoadError(err instanceof Error ? err.message : String(err))
    }
  }, [])

  useEffect(() => {
    void load()
  }, [load])

  const selected = (catalogue?.selected || '').trim().toLowerCase()

  const choose = useCallback(
    async (name: string) => {
      if (!gateway) {
        notify({
          kind: 'warning',
          title: 'Gateway unavailable',
          message: 'Reconnect the gateway before choosing a persona.'
        })

        return
      }

      setBusy(name)

      try {
        await gateway.request('config.set', { key: 'personality', value: name || NO_PERSONA })
        setCatalogue(current => (current ? { ...current, selected: name } : current))
        notify({
          durationMs: 2_000,
          kind: 'success',
          message: name ? 'Persona applied' : 'Persona cleared'
        })
        onConfigSaved?.()
      } catch (err) {
        notifyError(err, 'Could not apply the persona')
      } finally {
        setBusy(null)
      }
    },
    [gateway, onConfigSaved]
  )

  const needle = query.trim().toLowerCase()

  const visible = useMemo(() => {
    const personas = catalogue?.personas ?? []

    if (!needle) {
      return personas
    }

    return personas.filter(persona => personaSearchText(persona).includes(needle))
  }, [catalogue, needle])

  const groups = useMemo(() => {
    const labels = new Map((catalogue?.categories ?? []).map(category => [category.id, category.label]))
    const byCategory = new Map<string, PersonaCatalogueEntry[]>()

    for (const persona of visible) {
      const bucket = byCategory.get(persona.category)

      if (bucket) {
        bucket.push(persona)
      } else {
        byCategory.set(persona.category, [persona])
      }
    }

    // The API already sorts categories; iterating the returned order keeps the
    // pane and the API in agreement instead of re-deriving a second ordering.
    return (catalogue?.categories ?? [])
      .map(category => ({
        id: category.id,
        label: labels.get(category.id) ?? category.label,
        personas: byCategory.get(category.id) ?? []
      }))
      .filter(group => group.personas.length > 0)
  }, [catalogue, visible])

  if (!catalogue) {
    return (
      <SettingsContent>
        <SectionHeading icon={Users} title="Personas" />
        <p className="text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          {loadError ? `Could not load the persona catalogue: ${loadError}` : 'Loading personas…'}
        </p>
      </SettingsContent>
    )
  }

  const activeLabel = selected ? (catalogue.personas.find(p => p.name === selected)?.title ?? selected) : 'None'

  return (
    <SettingsContent>
      <SectionHeading icon={Users} meta={activeLabel} title="Personas" />
      <p className="mb-3 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
        A persona shapes tone, rigour and the deliverables the assistant aims for. It does not grant or remove any
        capability — file, shell and web access stay exactly as configured elsewhere.
      </p>

      <div className="mb-4 flex flex-wrap items-center gap-1.5">
        <Button
          disabled={!selected || busy !== null}
          onClick={() => void choose('')}
          size="sm"
          type="button"
          variant={selected ? 'outline' : 'ghost'}
        >
          {!selected && <Check className="size-3.5" />}
          <span>No persona</span>
        </Button>
        <span className="text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
          {needle
            ? `${visible.length} of ${catalogue.personas.length} personas match`
            : `${catalogue.personas.length} personas`}
        </span>
      </div>

      {groups.length === 0 ? (
        <EmptyState description="Try a different word, or clear the search." title="No personas match" />
      ) : (
        groups.map(group => (
          <section className="mb-5" key={group.id}>
            <h3 className="mb-1.5 text-[0.68rem] font-semibold tracking-wide text-muted-foreground/70 uppercase">
              {group.label}
            </h3>
            <div className="space-y-1.5">
              {group.personas.map(persona => (
                <PersonaCard
                  active={persona.name === selected}
                  busy={busy === persona.name}
                  disabled={busy !== null}
                  key={persona.name}
                  onUse={() => void choose(persona.name)}
                  persona={persona}
                />
              ))}
            </div>
          </section>
        ))
      )}
    </SettingsContent>
  )
}

function personaSearchText(persona: PersonaCatalogueEntry): string {
  return [persona.title, persona.name, persona.description, persona.category, ...persona.inputs, ...persona.outputs]
    .join(' ')
    .toLowerCase()
}

function PersonaCard({
  active,
  busy,
  disabled,
  onUse,
  persona
}: {
  active: boolean
  busy: boolean
  disabled: boolean
  onUse: () => void
  persona: PersonaCatalogueEntry
}) {
  return (
    <div
      className={
        active
          ? 'rounded-lg border border-primary/40 bg-primary/5 px-3 py-2.5'
          : 'rounded-lg border border-border/40 px-3 py-2.5'
      }
    >
      <div className="flex items-start gap-3">
        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-center gap-1.5">
            <span className="text-[length:var(--conversation-text-font-size)] font-medium text-foreground">
              {persona.title}
            </span>
            {active && <Pill tone="primary">Active</Pill>}
            {!persona.builtin && <Pill>Custom</Pill>}
          </div>
          <p className="mt-0.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-secondary)">
            {persona.description}
          </p>
        </div>
        <Button
          disabled={disabled || active}
          onClick={onUse}
          size="sm"
          type="button"
          variant={active ? 'ghost' : 'outline'}
        >
          <span>{busy ? 'Applying…' : active ? 'In use' : 'Use persona'}</span>
        </Button>
      </div>

      {(persona.inputs.length > 0 || persona.outputs.length > 0) && (
        <dl className="mt-2 grid gap-1 text-[length:var(--conversation-caption-font-size)] sm:grid-cols-2">
          {persona.inputs.length > 0 && (
            <div className="flex gap-1.5">
              <dt className="shrink-0 text-(--ui-text-tertiary)">Works from</dt>
              <dd className="min-w-0 text-(--ui-text-secondary)">{persona.inputs.join(', ')}</dd>
            </div>
          )}
          {persona.outputs.length > 0 && (
            <div className="flex gap-1.5">
              <dt className="shrink-0 text-(--ui-text-tertiary)">Produces</dt>
              <dd className="min-w-0 text-(--ui-text-secondary)">{persona.outputs.join(', ')}</dd>
            </div>
          )}
        </dl>
      )}

      {persona.skills.length > 0 && (
        <div className="mt-2 flex flex-wrap items-center gap-1">
          <span className="mr-0.5 text-[length:var(--conversation-caption-font-size)] text-(--ui-text-tertiary)">
            Skills
          </span>
          {persona.skills.map(skill => {
            const installed = persona.skills_available.includes(skill)

            return (
              <span
                className={
                  installed
                    ? 'rounded-full border border-border/50 px-1.5 py-0.5 font-mono text-[0.65rem] text-(--ui-text-secondary)'
                    : 'rounded-full border border-dashed border-border/50 px-1.5 py-0.5 font-mono text-[0.65rem] text-muted-foreground/50'
                }
                key={skill}
                title={installed ? 'Installed' : 'Not installed on this machine'}
              >
                {skill}
              </span>
            )
          })}
        </div>
      )}
    </div>
  )
}
