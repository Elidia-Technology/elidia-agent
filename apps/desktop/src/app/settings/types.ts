import type { Dispatch, SetStateAction } from 'react'

import type { ElidiaGateway } from '@/elidia'
import type { IconComponent } from '@/lib/icons'
import type { EnvVarInfo } from '@/types/elidia'

export type SettingsView =
  | 'about'
  | 'development'
  | 'documents'
  | 'gateway'
  | 'keys'
  | 'marketplace'
  | 'mcp'
  | 'orchestration'
  | 'personas'
  | 'sessions'
  | `config:${string}`
export type SettingsQueryKey =
  | 'about'
  | 'config'
  | 'development'
  | 'documents'
  | 'gateway'
  | 'keys'
  | 'marketplace'
  | 'mcp'
  | 'orchestration'
  | 'personas'
  | 'sessions'
export type EnvPatch = Partial<Pick<EnvVarInfo, 'is_set' | 'redacted_value'>>

export interface SettingsPageProps {
  gateway?: ElidiaGateway | null
  onClose: () => void
  onConfigSaved?: () => void
  onMainModelChanged?: (provider: string, model: string) => void
}

export interface SearchProps {
  query: string
}

export interface ProviderGroup {
  name: string
  priority: number
  entries: [string, EnvVarInfo][]
  hasAnySet: boolean
}

export interface DesktopConfigSection {
  id: string
  label: string
  icon: IconComponent
  keys: string[]
}

export interface EnvRowProps {
  varKey: string
  info: EnvVarInfo
  edits: Record<string, string>
  revealed: Record<string, string>
  saving: string | null
  setEdits: Dispatch<SetStateAction<Record<string, string>>>
  onSave: (key: string) => void
  onClear: (key: string) => void
  onReveal: (key: string) => void
  compact?: boolean
}
