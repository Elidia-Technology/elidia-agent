import { useEffect, useState } from 'react'

import type { UsageStats } from '@/types/elidia'

export function formatK(value: number): string {
  if (!Number.isFinite(value) || value <= 0) {
    return '0'
  }

  if (value >= 1_000_000) {
    return `${(value / 1_000_000).toFixed(1)}M`
  }

  if (value >= 1_000) {
    return `${(value / 1_000).toFixed(1)}k`
  }

  return `${Math.round(value)}`
}

export function formatDuration(elapsedMs: number): string {
  const totalSeconds = Math.max(0, Math.floor(elapsedMs / 1000))
  const seconds = totalSeconds % 60
  const minutes = Math.floor(totalSeconds / 60) % 60
  const hours = Math.floor(totalSeconds / 3600)
  const ss = String(seconds).padStart(2, '0')
  const mm = String(minutes).padStart(2, '0')

  return hours > 0 ? `${hours}:${mm}:${ss}` : `${minutes}:${ss}`
}

export function compactPath(path: string, max = 44): string {
  const trimmed = path.trim()

  if (trimmed.length <= max) {
    return trimmed
  }

  const segments = trimmed.split('/').filter(Boolean)

  if (segments.length < 2) {
    return `…${trimmed.slice(-(max - 1))}`
  }

  const tail = segments.slice(-2).join('/')

  return tail.length + 2 >= max ? `…${tail.slice(-(max - 1))}` : `…/${tail}`
}

export function contextBar(percent: number | undefined, width = 10): string {
  const bounded = Math.max(0, Math.min(100, percent ?? 0))
  const filled = Math.round((bounded / 100) * width)

  return `${'█'.repeat(filled)}${'░'.repeat(width - filled)}`
}

export function usageContextLabel(usage: UsageStats): string {
  if (usage.context_max) {
    // A leading "~" means the number is Elidia's rough estimate, not a
    // provider-reported prompt count.  Showing both as identical made the
    // over-counting estimate look authoritative.
    const approx = usage.context_estimated ? '~' : ''

    return `${approx}${formatK(usage.context_used ?? 0)}/${formatK(usage.context_max)}`
  }

  return usage.total > 0 ? `${formatK(usage.total)} tok` : ''
}

export function contextBarLabel(usage: UsageStats): string {
  if (!usage.context_max) {
    return ''
  }

  const pct = Math.max(0, Math.min(100, Math.round(usage.context_percent ?? 0)))
  const approx = usage.context_estimated ? '~' : ''

  const thresholdPct =
    typeof usage.context_threshold_percent === 'number' && usage.context_threshold_percent > 0
      ? ` · auto ${Math.round(usage.context_threshold_percent)}%`
      : ''

  return `[${contextBar(usage.context_percent)}] ${approx}${pct}%${thresholdPct}`
}

/**
 * Human-readable summary for the context item's tooltip.
 *
 * Status surfaces must not imply "0%" means "empty" right after a
 * compression: the window is genuinely unknown until the next response
 * reports its prompt size.
 */
export function contextTooltip(usage: UsageStats): string {
  if (!usage.context_max) {
    return 'Context usage — model window unknown'
  }

  const parts = [
    `Context: ${formatK(usage.context_used ?? 0)} of ${formatK(usage.context_max)} tokens`,
    usage.context_estimated ? 'estimated from the last preflight (not provider-reported)' : 'provider-reported'
  ]

  if (typeof usage.context_threshold === 'number' && usage.context_threshold > 0) {
    const thresholdPct =
      typeof usage.context_threshold_percent === 'number'
        ? ` (${Math.round(usage.context_threshold_percent)}%)`
        : ''

    parts.push(`auto-compression at ${formatK(usage.context_threshold)}${thresholdPct}`)
  }

  if (usage.compressions && usage.compressions > 0) {
    const when =
      typeof usage.last_compression_at === 'number' && usage.last_compression_at > 0
        ? `, last ${new Date(usage.last_compression_at * 1000).toLocaleTimeString()}`
        : ''

    parts.push(`${usage.compressions} compression${usage.compressions === 1 ? '' : 's'}${when}`)
  }

  if (usage.context_used === 0 && usage.compressions && usage.compressions > 0) {
    parts.push('window is being re-measured after compression')
  }

  return parts.join(' · ')
}

export function LiveDuration({ since }: { since: number | null | undefined }) {
  const [now, setNow] = useState(() => Date.now())

  useEffect(() => {
    if (!since) {
      return
    }

    const tick = () => setNow(Date.now())
    tick()
    const timer = window.setInterval(tick, 1000)

    return () => window.clearInterval(timer)
  }, [since])

  return since ? formatDuration(now - since) : null
}
