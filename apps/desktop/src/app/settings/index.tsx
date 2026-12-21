import { IconDownload, IconRefresh, IconUpload } from '@tabler/icons-react'
import { useEffect, useRef, useState } from 'react'

import { getElidiaConfigDefaults, getElidiaConfigRecord, saveElidiaConfig } from '@/elidia'
import { triggerHaptic } from '@/lib/haptics'
import {
  Activity,
  Archive,
  FolderOpen,
  Globe,
  Info,
  KeyRound,
  Package,
  SlidersHorizontal,
  Terminal,
  Users,
  Wrench
} from '@/lib/icons'
import { notifyError } from '@/store/notifications'

import { useRouteEnumParam } from '../hooks/use-route-enum-param'
import { OverlayIconButton } from '../overlays/overlay-chrome'
import { OverlaySearchInput } from '../overlays/overlay-search-input'
import { OverlayMain, OverlayNavItem, OverlaySidebar, OverlaySplitLayout } from '../overlays/overlay-split-layout'
import { OverlayView } from '../overlays/overlay-view'

import { AboutSettings } from './about-settings'
import { AppearanceSettings } from './appearance-settings'
import { ConfigSettings } from './config-settings'
import { ALL_SETTINGS_SECTION_ID, SEARCH_PLACEHOLDER, SECTIONS } from './constants'
import { DevelopmentSettings } from './development-settings'
import { GatewaySettings } from './gateway-settings'
import { HotFolderSettings } from './hot-folder-settings'
import { KeysSettings } from './keys-settings'
import { MarketplaceSettings } from './marketplace-settings'
import { McpSettings } from './mcp-settings'
import { OrchestrationSettings } from './orchestration-settings'
import { PersonasSettings } from './personas-settings'
import { SessionsSettings } from './sessions-settings'
import type { SettingsPageProps, SettingsQueryKey, SettingsView as SettingsViewId } from './types'

const SETTINGS_VIEWS: readonly SettingsViewId[] = [
  ...SECTIONS.map(s => `config:${s.id}` as SettingsViewId),
  `config:${ALL_SETTINGS_SECTION_ID}` as SettingsViewId,
  'gateway',
  'keys',
  'marketplace',
  'mcp',
  'orchestration',
  'personas',
  'documents',
  'sessions',
  'development',
  'about'
]

export function SettingsView({ gateway, onClose, onConfigSaved, onMainModelChanged }: SettingsPageProps) {
  const [activeView, setActiveView] = useRouteEnumParam('tab', SETTINGS_VIEWS, 'config:model' as SettingsViewId)

  const [queries, setQueries] = useState<Record<SettingsQueryKey, string>>({
    about: '',
    config: '',
    development: '',
    documents: '',
    gateway: '',
    keys: '',
    marketplace: '',
    mcp: '',
    orchestration: '',
    personas: '',
    sessions: ''
  })

  const searchInputRef = useRef<HTMLInputElement>(null)
  const importInputRef = useRef<HTMLInputElement | null>(null)

  const queryKey: SettingsQueryKey = activeView.startsWith('config:') ? 'config' : (activeView as SettingsQueryKey)
  const query = queries[queryKey]

  const setQuery = (next: string) => {
    setQueries(c => ({ ...c, [queryKey]: next }))

    // The Appearance tab has no list to filter, so a search typed there would
    // silently do nothing. Send it to the full settings list instead.
    if (activeView === 'config:appearance' && next.trim()) {
      setActiveView(`config:${ALL_SETTINGS_SECTION_ID}` as SettingsViewId)
    }
  }

  // About and Gateway are single forms; a search box that filters nothing
  // reads as a broken control, so it is only shown where it does something.
  const searchableView = activeView !== 'about' && activeView !== 'gateway'

  const exportConfig = async () => {
    try {
      const cfg = await getElidiaConfigRecord()
      const blob = new Blob([JSON.stringify(cfg, null, 2)], { type: 'application/json' })
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = 'elidia-config.json'
      a.click()
      URL.revokeObjectURL(url)
      triggerHaptic('success')
    } catch (err) {
      notifyError(err, 'Export failed')
    }
  }

  const resetConfig = async () => {
    if (!window.confirm('Reset all settings to Elidia defaults?')) {
      return
    }

    try {
      await saveElidiaConfig(await getElidiaConfigDefaults())
      triggerHaptic('success')
      onConfigSaved?.()
    } catch (err) {
      notifyError(err, 'Reset failed')
    }
  }

  // OverlayView handles Esc; this just adds Cmd/Ctrl+P → focus search.
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'p') {
        e.preventDefault()
        searchInputRef.current?.focus()
        searchInputRef.current?.select()
      }
    }

    window.addEventListener('keydown', onKeyDown)

    return () => window.removeEventListener('keydown', onKeyDown)
  }, [])

  return (
    <OverlayView
      closeLabel="Close settings"
      headerContent={
        searchableView ? (
          <OverlaySearchInput
            containerClassName="w-[min(36rem,calc(100vw-32rem))] min-w-80"
            inputRef={searchInputRef}
            onChange={setQuery}
            placeholder={SEARCH_PLACEHOLDER[queryKey]}
            value={query}
          />
        ) : undefined
      }
      onClose={onClose}
    >
      <OverlaySplitLayout>
        <OverlaySidebar>
          {SECTIONS.map(s => {
            const view = `config:${s.id}` as SettingsViewId

            return (
              <OverlayNavItem
                active={activeView === view && !queries.config.trim()}
                icon={s.icon}
                key={s.id}
                label={s.label}
                onClick={() => setActiveView(view)}
              />
            )
          })}
          <OverlayNavItem
            active={activeView === `config:${ALL_SETTINGS_SECTION_ID}` && !queries.config.trim()}
            icon={SlidersHorizontal}
            label="All settings"
            onClick={() => setActiveView(`config:${ALL_SETTINGS_SECTION_ID}` as SettingsViewId)}
          />
          <div className="my-2 h-px bg-border/30" />
          <OverlayNavItem
            active={activeView === 'gateway'}
            icon={Globe}
            label="Gateway"
            onClick={() => setActiveView('gateway')}
          />
          <OverlayNavItem
            active={activeView === 'keys'}
            icon={KeyRound}
            label="API Keys"
            onClick={() => setActiveView('keys')}
          />
          <OverlayNavItem
            active={activeView === 'marketplace'}
            icon={Package}
            label="Marketplace"
            onClick={() => setActiveView('marketplace')}
          />
          <OverlayNavItem
            active={activeView === 'mcp'}
            icon={Wrench}
            label="MCP"
            onClick={() => setActiveView('mcp')}
          />
          <OverlayNavItem
            active={activeView === 'orchestration'}
            icon={Activity}
            label="Run plan"
            onClick={() => setActiveView('orchestration')}
          />
          <OverlayNavItem
            active={activeView === 'personas'}
            icon={Users}
            label="Personas"
            onClick={() => setActiveView('personas')}
          />
          <OverlayNavItem
            active={activeView === 'documents'}
            icon={FolderOpen}
            label="Documents"
            onClick={() => setActiveView('documents')}
          />
          <OverlayNavItem
            active={activeView === 'sessions'}
            icon={Archive}
            label="Archived Chats"
            onClick={() => setActiveView('sessions')}
          />
          <OverlayNavItem
            active={activeView === 'development'}
            icon={Terminal}
            label="Development"
            onClick={() => setActiveView('development')}
          />
          <div className="my-2 h-px bg-border/30" />
          <OverlayNavItem
            active={activeView === 'about'}
            icon={Info}
            label="About"
            onClick={() => setActiveView('about')}
          />
          <div className="mt-auto flex items-center gap-1 pt-2">
            <OverlayIconButton onClick={() => void exportConfig()} title="Export config">
              <IconDownload className="size-3.5" />
            </OverlayIconButton>
            <OverlayIconButton
              onClick={() => {
                triggerHaptic('open')
                importInputRef.current?.click()
              }}
              title="Import config"
            >
              <IconUpload className="size-3.5" />
            </OverlayIconButton>
            <OverlayIconButton
              className="hover:text-destructive"
              onClick={() => {
                triggerHaptic('warning')
                void resetConfig()
              }}
              title="Reset to defaults"
            >
              <IconRefresh className="size-3.5" />
            </OverlayIconButton>
          </div>
        </OverlaySidebar>

        <OverlayMain className="p-0">
          {activeView === 'config:appearance' ? (
            <AppearanceSettings />
          ) : activeView === 'about' ? (
            <AboutSettings />
          ) : activeView === 'gateway' ? (
            <GatewaySettings />
          ) : activeView.startsWith('config:') ? (
            <ConfigSettings
              activeSectionId={activeView.slice('config:'.length)}
              importInputRef={importInputRef}
              onConfigSaved={onConfigSaved}
              onMainModelChanged={onMainModelChanged}
              query={queries.config}
            />
          ) : activeView === 'keys' ? (
            <KeysSettings query={queries.keys} />
          ) : activeView === 'marketplace' ? (
            <MarketplaceSettings
              gateway={gateway}
              onConfigSaved={onConfigSaved}
              query={queries.marketplace}
            />
          ) : activeView === 'mcp' ? (
            <McpSettings gateway={gateway} onConfigSaved={onConfigSaved} query={queries.mcp} />
          ) : activeView === 'orchestration' ? (
            <OrchestrationSettings query={queries.orchestration} />
          ) : activeView === 'personas' ? (
            <PersonasSettings gateway={gateway} onConfigSaved={onConfigSaved} query={queries.personas} />
          ) : activeView === 'documents' ? (
            <HotFolderSettings query={queries.documents} />
          ) : activeView === 'development' ? (
            <DevelopmentSettings query={queries.development} />
          ) : (
            <SessionsSettings query={queries.sessions} />
          )}
        </OverlayMain>
      </OverlaySplitLayout>
    </OverlayView>
  )
}

export { SettingsView as SettingsPage }
