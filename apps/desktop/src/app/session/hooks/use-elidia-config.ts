import { type MutableRefObject, useCallback, useState } from 'react'

import { getElidiaConfig, getElidiaConfigDefaults, getPersonas } from '@/elidia'
import { BUILTIN_PERSONALITIES, normalizePersonalityValue, personalityNamesFromConfig } from '@/lib/chat-runtime'
import { $busyInputMode, resolveBusyInputMode } from '@/store/busy-input'
import {
  $currentCwd,
  setAvailablePersonalities,
  setCurrentCwd,
  setCurrentFastMode,
  setCurrentPersonality,
  setCurrentReasoningEffort,
  setCurrentServiceTier,
  setIntroPersonality
} from '@/store/session'

const DEFAULT_VOICE_SECONDS = 120
const FAST_TIERS = new Set(['fast', 'priority', 'on'])

function recordingLimit(value: unknown) {
  return typeof value === 'number' && Number.isFinite(value) && value > 0 ? value : DEFAULT_VOICE_SECONDS
}

/**
 * `config.get {key:'full'}` returns config.yaml as written — no DEFAULT_CONFIG
 * merge — so a key the user never set is genuinely absent. The web server's
 * `/api/config` cannot answer that question: it deep-merges the framework
 * defaults, which is why the busy-input mode is resolved from this payload.
 */
interface RawConfigResponse {
  config?: { display?: { busy_input_mode?: unknown } }
}

interface ElidiaConfigOptions {
  activeSessionIdRef: MutableRefObject<string | null>
  refreshProjectBranch: (cwd: string) => Promise<void>
  requestGateway: <T = unknown>(method: string, params?: Record<string, unknown>) => Promise<T>
}

export function useElidiaConfig({
  activeSessionIdRef,
  refreshProjectBranch,
  requestGateway
}: ElidiaConfigOptions) {
  const [voiceMaxRecordingSeconds, setVoiceMaxRecordingSeconds] = useState(DEFAULT_VOICE_SECONDS)
  const [sttEnabled, setSttEnabled] = useState(true)

  const refreshElidiaConfig = useCallback(async () => {
    try {
      // The persona catalogue is the source of truth for selectable personas:
      // the professional built-ins live server-side, so a hardcoded list here
      // would silently omit them from the composer.
      const [config, defaults, catalogue, rawConfig] = await Promise.all([
        getElidiaConfig(),
        getElidiaConfigDefaults().catch(() => ({})),
        getPersonas().catch(() => null),
        requestGateway<RawConfigResponse>('config.get', { key: 'full' }).catch(() => null)
      ])

      const personality = normalizePersonalityValue(
        typeof config.display?.personality === 'string' ? config.display.personality : ''
      )

      setIntroPersonality(personality)
      // Active sessions keep their per-session value; standalone falls back to config.
      setCurrentPersonality(prev => (activeSessionIdRef.current ? prev || personality : personality))
      setAvailablePersonalities([
        ...new Set([
          'none',
          ...BUILTIN_PERSONALITIES,
          ...personalityNamesFromConfig(defaults),
          ...personalityNamesFromConfig(config),
          ...(catalogue?.personas ?? []).map(persona => persona.name)
        ])
      ])

      const cwd = (config.terminal?.cwd ?? '').trim()

      if (cwd && cwd !== '.') {
        setCurrentCwd(prev => prev || cwd)
        void refreshProjectBranch($currentCwd.get() || cwd)
      }

      const reasoning = (config.agent?.reasoning_effort ?? '').trim()
      const tier = (config.agent?.service_tier ?? '').trim()

      setCurrentReasoningEffort(prev => (activeSessionIdRef.current ? prev : reasoning))
      setCurrentServiceTier(prev => (activeSessionIdRef.current ? prev : tier))
      setCurrentFastMode(prev => (activeSessionIdRef.current ? prev : FAST_TIERS.has(tier.toLowerCase())))

      setVoiceMaxRecordingSeconds(recordingLimit(config.voice?.max_recording_seconds))
      setSttEnabled(config.stt?.enabled !== false)

      // Same key the CLI/TUI honours (`display.busy_input_mode`), read from the
      // RAW config so "unset" stays observable: absent, unrecognised or
      // unreadable falls back to the desktop default (`steer`). Taking the
      // value from `/api/config` instead would always yield the framework
      // default (`interrupt`) and make a follow-up typed mid-turn cancel the
      // running turn. A failed raw read keeps the last-good mode rather than
      // overwriting it with a guess.
      if (rawConfig) {
        $busyInputMode.set(resolveBusyInputMode(rawConfig.config?.display?.busy_input_mode))
      }
    } catch {
      // Config is nice-to-have; chat still works without it.
    }
  }, [activeSessionIdRef, refreshProjectBranch, requestGateway])

  return { refreshElidiaConfig, sttEnabled, voiceMaxRecordingSeconds }
}
