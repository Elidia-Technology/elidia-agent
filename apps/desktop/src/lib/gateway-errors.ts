import { GatewayRpcError, GatewayTransportError } from '@elidia/shared'

/** `prompt.submit` while the session still has a turn in flight. */
export const GATEWAY_SESSION_BUSY = 4009

export const gatewayErrorCode = (err: unknown): number | undefined => {
  const code = err instanceof GatewayRpcError ? err.code : undefined

  return typeof code === 'number' ? code : undefined
}

/**
 * The gateway answered and refused the request, so nothing was executed and the
 * text can safely be delivered another way. This covers every refusal code —
 * including 4010 "the live agent has no steer hook", which the composer treats
 * as a plain fall-back to the queue rather than a distinct state.
 */
export const isGatewayRpcError = (err: unknown): boolean => err instanceof GatewayRpcError

/**
 * The gateway rejected a prompt because the session was still running. Nothing
 * was executed, so the request is safe to retry once the turn releases.
 */
export const isSessionBusyError = (err: unknown): boolean => gatewayErrorCode(err) === GATEWAY_SESSION_BUSY

/**
 * The request never left the client, so nothing was delivered and nothing was
 * executed — re-sending it later is safe. A timeout is deliberately *not* in
 * this group: the frame did reach the gateway, which may already have acted on
 * it, so falling back to a second delivery could send the message twice.
 */
export const isUndeliveredError = (err: unknown): boolean =>
  err instanceof GatewayTransportError && (err.reason === 'not-connected' || err.reason === 'send-failed')
