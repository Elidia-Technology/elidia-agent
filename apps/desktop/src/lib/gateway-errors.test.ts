import { GatewayTransportError, JsonRpcGatewayClient } from '@elidia/shared'
import { describe, expect, it } from 'vitest'

import {
  GATEWAY_SESSION_BUSY,
  gatewayErrorCode,
  isGatewayRpcError,
  isSessionBusyError,
  isUndeliveredError
} from './gateway-errors'

/**
 * 4010 — the live agent has no steer hook. A coded refusal that the composer
 * treats as an ordinary fall-back to the queue, so it must stay distinguishable
 * from 4009 (session busy, which is retried once the turn releases).
 */
const STEER_UNSUPPORTED_CODE = 4010

type Listener = (event: unknown) => void

/**
 * Minimal stand-in for the gateway WebSocket. Only the surface
 * `JsonRpcGatewayClient` actually uses is implemented, so the test drives the
 * real client code (including its frame parsing) rather than a mock of it.
 */
function fakeSocket() {
  const listeners = new Map<string, Listener[]>()
  const sent: string[] = []

  const socket = {
    addEventListener: (type: string, listener: Listener) => {
      listeners.set(type, [...(listeners.get(type) ?? []), listener])
    },
    close: () => undefined,
    readyState: WebSocket.OPEN,
    removeEventListener: (type: string, listener: Listener) => {
      listeners.set(
        type,
        (listeners.get(type) ?? []).filter(entry => entry !== listener)
      )
    },
    send: (payload: string) => {
      sent.push(payload)
    }
  }

  return {
    emit: (type: string, event: unknown = {}) => {
      for (const listener of listeners.get(type) ?? []) {
        listener(event)
      }
    },
    receive: (frame: unknown) => {
      for (const listener of listeners.get('message') ?? []) {
        listener({ data: JSON.stringify(frame) })
      }
    },
    sent,
    socket: socket as unknown as WebSocket
  }
}

async function connectedClient() {
  const fake = fakeSocket()

  const client = new JsonRpcGatewayClient({
    connectTimeoutMs: 0,
    createRequestId: () => 'id-1',
    requestTimeoutMs: 0,
    socketFactory: () => fake.socket
  })

  const connecting = client.connect('ws://127.0.0.1:1/ws')
  fake.emit('open')
  await connecting

  return { client, fake }
}

describe('gateway error codes', () => {
  it('carries the numeric code through a rejected RPC', async () => {
    const { client, fake } = await connectedClient()
    const pending = client.request('prompt.submit', { session_id: 's-1', text: 'hi' })

    expect(fake.sent).toHaveLength(1)
    expect(JSON.parse(fake.sent[0]!)).toMatchObject({ id: 'id-1', method: 'prompt.submit' })

    fake.receive({ error: { code: GATEWAY_SESSION_BUSY, message: 'session busy' }, id: 'id-1' })

    const err = await pending.then(
      () => {
        throw new Error('request should have been rejected')
      },
      (reason: unknown) => reason
    )

    expect(gatewayErrorCode(err)).toBe(GATEWAY_SESSION_BUSY)
    expect(isSessionBusyError(err)).toBe(true)
    expect((err as Error).message).toBe('session busy')
  })

  it('distinguishes a missing steer hook from a busy session', async () => {
    const { client, fake } = await connectedClient()
    const pending = client.request('session.steer', { session_id: 's-1', text: 'hi' })

    fake.receive({ error: { code: STEER_UNSUPPORTED_CODE, message: 'no steer hook' }, id: 'id-1' })

    const err = await pending.then(
      () => {
        throw new Error('request should have been rejected')
      },
      (reason: unknown) => reason
    )

    // A refusal is still provably undelivered (so it may be queued), but it is
    // not a busy session and must not be retried as one.
    expect(isGatewayRpcError(err)).toBe(true)
    expect(gatewayErrorCode(err)).toBe(STEER_UNSUPPORTED_CODE)
    expect(isSessionBusyError(err)).toBe(false)
  })

  it('resolves successful frames normally', async () => {
    const { client, fake } = await connectedClient()
    const pending = client.request<{ status: string }>('session.steer', { text: 'hi' })

    fake.receive({ id: 'id-1', result: { status: 'queued' } })

    await expect(pending).resolves.toEqual({ status: 'queued' })
  })

  it('treats plain errors and foreign values as uncoded', () => {
    expect(gatewayErrorCode(new Error('boom'))).toBeUndefined()
    expect(gatewayErrorCode('4009')).toBeUndefined()
    expect(gatewayErrorCode(undefined)).toBeUndefined()
    expect(isSessionBusyError(new Error('session busy'))).toBe(false)
    expect(isGatewayRpcError({ code: STEER_UNSUPPORTED_CODE })).toBe(false)
  })
})

describe('gateway transport failures', () => {
  const rejection = (pending: Promise<unknown>) =>
    pending.then(
      () => {
        throw new Error('request should have been rejected')
      },
      (reason: unknown) => reason
    )

  it('marks a request sent while disconnected as undelivered', async () => {
    const client = new JsonRpcGatewayClient({ connectTimeoutMs: 0, requestTimeoutMs: 0 })
    const err = await rejection(client.request('session.steer', { text: 'hi' }))

    expect(err).toBeInstanceOf(GatewayTransportError)
    expect((err as GatewayTransportError).reason).toBe('not-connected')
    expect((err as GatewayTransportError).method).toBe('session.steer')
    // Nothing reached the gateway, so retrying cannot double-deliver.
    expect(isUndeliveredError(err)).toBe(true)
    // …and it is not an RPC refusal, so callers must not read a code from it.
    expect(isGatewayRpcError(err)).toBe(false)
    expect(gatewayErrorCode(err)).toBeUndefined()
  })

  it('marks a frame whose send threw as undelivered', async () => {
    const fake = fakeSocket()
    const socket = fake.socket as unknown as { send: (payload: string) => void }

    socket.send = () => {
      throw new Error('socket is closing')
    }

    const client = new JsonRpcGatewayClient({
      connectTimeoutMs: 0,
      createRequestId: () => 'id-1',
      requestTimeoutMs: 0,
      socketFactory: () => fake.socket
    })

    const connecting = client.connect('ws://127.0.0.1:1/ws')
    fake.emit('open')
    await connecting

    const err = await rejection(client.request('session.steer', { text: 'hi' }))

    expect((err as GatewayTransportError).reason).toBe('send-failed')
    expect((err as GatewayTransportError).message).toBe('socket is closing')
    expect(isUndeliveredError(err)).toBe(true)
  })

  it('does NOT mark a timeout as undelivered — the frame did reach the gateway', async () => {
    const fake = fakeSocket()

    const client = new JsonRpcGatewayClient({
      connectTimeoutMs: 0,
      createRequestId: () => 'id-1',
      requestTimeoutMs: 5,
      socketFactory: () => fake.socket
    })

    const connecting = client.connect('ws://127.0.0.1:1/ws')
    fake.emit('open')
    await connecting

    const err = await rejection(client.request('session.steer', { text: 'hi' }))

    expect((err as GatewayTransportError).reason).toBe('timeout')
    expect(fake.sent).toHaveLength(1)
    expect(isUndeliveredError(err)).toBe(false)
  })

  it('does not treat an RPC refusal as a transport failure', async () => {
    const { client, fake } = await connectedClient()
    const pending = client.request('session.steer', { text: 'hi' })

    fake.receive({ error: { code: STEER_UNSUPPORTED_CODE, message: 'no steer hook' }, id: 'id-1' })

    const err = await rejection(pending)

    expect(isGatewayRpcError(err)).toBe(true)
    expect(isUndeliveredError(err)).toBe(false)
    expect(err).not.toBeInstanceOf(GatewayTransportError)
  })
})
