import { isSessionBusyError } from '@/lib/gateway-errors'

/**
 * `session.interrupt` is acknowledged before the agent has finished unwinding,
 * so a prompt delivered right after a mid-turn send can still arrive while the
 * runtime reports the session busy (4009). Nothing ran in that case, which
 * makes a short bounded retry safe — and it is what keeps a follow-up message
 * from turning into an error bubble that the user has to send again by hand.
 */
export const SUBMIT_BUSY_RETRY_DELAYS_MS = [120, 240, 480, 900, 1500, 2000]

const wait = (ms: number) => new Promise<void>(resolve => setTimeout(resolve, ms))

export interface RetryOnBusyOptions {
  /** Injected so tests do not wait on real timers. */
  sleep?: (ms: number) => Promise<void>
}

/**
 * Run `submit`, retrying only on the gateway's "session busy" rejection.
 *
 * Any other failure is rethrown immediately: a busy session means the request
 * was never executed, so a retry cannot double-charge or duplicate a turn —
 * every other error is either permanent or already acted on by the gateway.
 */
export async function submitWhenSessionReleases<T>(
  submit: () => Promise<T>,
  options: RetryOnBusyOptions = {}
): Promise<T> {
  const sleep = options.sleep ?? wait

  for (let attempt = 0; ; attempt += 1) {
    try {
      return await submit()
    } catch (err) {
      const delay = SUBMIT_BUSY_RETRY_DELAYS_MS[attempt]

      if (delay === undefined || !isSessionBusyError(err)) {
        throw err
      }

      await sleep(delay)
    }
  }
}
