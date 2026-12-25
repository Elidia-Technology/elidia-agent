import { GatewayRpcError } from '@elidia/shared'
import { describe, expect, it } from 'vitest'

import { GATEWAY_SESSION_BUSY } from './gateway-errors'
import { SUBMIT_BUSY_RETRY_DELAYS_MS, submitWhenSessionReleases } from './retry-on-busy'

/** 4010 — the live agent has no steer hook. A coded refusal, not a busy session. */
const STEER_UNSUPPORTED_CODE = 4010

const busy = () => new GatewayRpcError('session busy', { code: GATEWAY_SESSION_BUSY })

describe('submitWhenSessionReleases', () => {
  it('returns the first success without sleeping', async () => {
    const sleeps: number[] = []

    const result = await submitWhenSessionReleases(async () => 'ok', {
      sleep: async ms => {
        sleeps.push(ms)
      }
    })

    expect(result).toBe('ok')
    expect(sleeps).toEqual([])
  })

  it('retries a busy session until the runtime releases it', async () => {
    const sleeps: number[] = []
    let attempts = 0

    const result = await submitWhenSessionReleases(
      async () => {
        attempts += 1

        if (attempts < 3) {
          throw busy()
        }

        return 'delivered'
      },
      {
        sleep: async ms => {
          sleeps.push(ms)
        }
      }
    )

    expect(result).toBe('delivered')
    expect(attempts).toBe(3)
    expect(sleeps).toEqual(SUBMIT_BUSY_RETRY_DELAYS_MS.slice(0, 2))
  })

  it('gives up once the bounded schedule is exhausted', async () => {
    let attempts = 0

    await expect(
      submitWhenSessionReleases(
        async () => {
          attempts += 1
          throw busy()
        },
        { sleep: async () => undefined }
      )
    ).rejects.toBeInstanceOf(GatewayRpcError)

    expect(attempts).toBe(SUBMIT_BUSY_RETRY_DELAYS_MS.length + 1)
  })

  it('does not retry any other gateway error', async () => {
    let attempts = 0

    await expect(
      submitWhenSessionReleases(
        async () => {
          attempts += 1
          throw new GatewayRpcError('no steer hook', { code: STEER_UNSUPPORTED_CODE })
        },
        { sleep: async () => undefined }
      )
    ).rejects.toMatchObject({ code: STEER_UNSUPPORTED_CODE })

    expect(attempts).toBe(1)
  })

  it('does not retry a transport error', async () => {
    let attempts = 0

    await expect(
      submitWhenSessionReleases(
        async () => {
          attempts += 1
          throw new Error('gateway not connected')
        },
        { sleep: async () => undefined }
      )
    ).rejects.toThrow('gateway not connected')

    expect(attempts).toBe(1)
  })
})
