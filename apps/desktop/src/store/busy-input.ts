import { atom } from 'nanostores'

/**
 * How a message typed while a turn is running reaches the agent.
 *
 * The runtime separates *delivery* (the message arriving at the session) from
 * *execution* (when the agent acts on it). The desktop therefore does not have
 * to make the user wait for the running turn to finish before their message
 * exists — it only has to pick the right delivery channel:
 *
 * - `steer`     — `session.steer`: injected into the running turn and read at
 *                 its next step. No interrupt, no lost work. The default.
 * - `interrupt` — `session.interrupt`, then the message is delivered as the
 *                 next turn the moment the runtime releases.
 * - `queue`     — hold the message in the composer queue and send it when the
 *                 turn settles (the legacy behaviour, kept as an explicit
 *                 choice and as the fallback when the other two are refused).
 */
export type BusyInputMode = 'interrupt' | 'queue' | 'steer'

/**
 * Desktop default. `steer` is the only mode that both delivers immediately and
 * never interrupts: the agent finishes what it is doing and reads the message
 * at its next step. The CLI/TUI default is `interrupt`, so an explicit
 * `display.busy_input_mode` value always wins over this.
 */
export const DEFAULT_BUSY_INPUT_MODE: BusyInputMode = 'steer'

export const $busyInputMode = atom<BusyInputMode>(DEFAULT_BUSY_INPUT_MODE)

/** Normalize a raw config value; anything unrecognised falls back to the default. */
export const resolveBusyInputMode = (raw: unknown): BusyInputMode =>
  raw === 'queue' || raw === 'steer' || raw === 'interrupt' ? raw : DEFAULT_BUSY_INPUT_MODE

export interface BusyDeliveryInput {
  mode: BusyInputMode
  /** Attachments cannot ride on a steer — those turns are queued instead. */
  hasAttachments: boolean
  /** Without a session id there is nothing to address: queue locally. */
  hasSession: boolean
}

export type BusyDelivery = { action: 'interrupt' } | { action: 'queue' } | { action: 'steer' }

/**
 * Decide the delivery channel for a message typed while a turn is running.
 * Pure so the policy can be tested without a gateway or a composer.
 */
export const planBusyDelivery = ({ mode, hasAttachments, hasSession }: BusyDeliveryInput): BusyDelivery => {
  if (!hasSession) {
    return { action: 'queue' }
  }

  if (mode === 'interrupt') {
    return { action: 'interrupt' }
  }

  if (mode === 'steer' && !hasAttachments) {
    return { action: 'steer' }
  }

  return { action: 'queue' }
}

/**
 * Text of a steer the gateway reports as discarded, or `null`.
 *
 * A steer only lives in the agent's pending slot, which a hard interrupt
 * clears. `session.interrupt` therefore returns the text it was about to drop
 * (`pending_steer`) and the composer puts it back in the queue instead of
 * losing a message the user was told had been delivered.
 */
export const recoveredSteerText = (recovered: unknown): string | null =>
  typeof recovered === 'string' && recovered.trim() ? recovered : null

/**
 * Single-flight latch for a busy-mode delivery.
 *
 * Delivering while a turn runs is an in-flight RPC and the draft stays in the
 * composer until the gateway acknowledges it, so an impatient second Enter (or
 * a double click) would send the same text twice — and the agent concatenates
 * steers, so the model would read the message twice. The second press is
 * dropped; the draft is untouched, so nothing is lost.
 */
export interface DeliveryLatch {
  /** `true` when this caller now owns the delivery; `false` while one is in flight. */
  tryAcquire: () => boolean
  release: () => void
}

export const createDeliveryLatch = (): DeliveryLatch => {
  let held = false

  return {
    tryAcquire: () => {
      if (held) {
        return false
      }

      held = true

      return true
    },
    release: () => {
      held = false
    }
  }
}

/** Acknowledgement shown in the composer after a message is delivered mid-turn. */
export const BUSY_DELIVERY_NOTICES = {
  interruptSent: 'Stopped the current turn — your message goes out as soon as it releases.',
  steerFallback: 'The running turn could not take the message mid-step — queued instead.',
  steerSent: 'Delivered to the running turn — it will be read at the next step.',
  steerRestored: 'Stopped the turn before it read your message — it is back in the queue.',
  steerUnconfirmed:
    'The running turn has not confirmed the message yet. Your draft is kept — send it again if it does not appear.'
} as const
