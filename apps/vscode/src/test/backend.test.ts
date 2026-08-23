/**
 * Tests for the V2 backend client.
 *
 * These cover the transport that replaced V1's daemon socket. They deliberately
 * do NOT import `extension.ts`, which requires the `vscode` module and is only
 * loadable inside a real VS Code host.
 */
import assert from 'node:assert/strict'
import * as http from 'node:http'
import test from 'node:test'

import { ElidiaBackend, SESSION_HEADER, pickPort, resolveBackend } from '../backend'

test('pickPort returns a port that is actually free', async () => {
  const port = await pickPort()
  assert.ok(port > 0 && port < 65536)

  // If it were still bound, this listen would throw EADDRINUSE.
  const server = http.createServer()
  await new Promise<void>((resolve, reject) => {
    server.once('error', reject)
    server.listen(port, '127.0.0.1', resolve)
  })
  await new Promise<void>(resolve => server.close(() => resolve()))
})

test('a configured path is used verbatim', async () => {
  const resolved = await resolveBackend('/opt/custom/elidia', ['dashboard'])
  assert.equal(resolved?.command, '/opt/custom/elidia')
  assert.deepEqual(resolved?.args, ['dashboard'])
})

test('resolveBackend returns null rather than guessing', async () => {
  // With no configured path, resolution depends on the host. The contract that
  // matters is that it never invents a command: a backend that cannot run
  // produces a ModuleNotFoundError at spawn time, which reads as a broken
  // extension rather than a missing install.
  const resolved = await resolveBackend('', ['dashboard'])
  if (resolved !== null) {
    assert.ok(resolved.command.length > 0)
    assert.ok(resolved.label.length > 0)
  }
})

/** A stand-in for the dashboard that records what it was sent. */
function fakeDashboard(handler: (req: http.IncomingMessage, body: string) => [number, unknown]) {
  const seen: Array<{ path: string; token: string; method: string }> = []
  const server = http.createServer((req, res) => {
    const chunks: Buffer[] = []
    req.on('data', c => chunks.push(c))
    req.on('end', () => {
      seen.push({
        path: req.url ?? '',
        token: String(req.headers[SESSION_HEADER.toLowerCase()] ?? ''),
        method: req.method ?? ''
      })
      const [status, payload] = handler(req, Buffer.concat(chunks).toString())
      res.writeHead(status, { 'Content-Type': 'application/json' })
      res.end(JSON.stringify(payload))
    })
  })
  return { server, seen }
}

async function withServer<T>(
  server: http.Server,
  run: (port: number) => Promise<T>
): Promise<T> {
  const port = await pickPort()
  await new Promise<void>(resolve => server.listen(port, '127.0.0.1', resolve))
  try {
    return await run(port)
  } finally {
    await new Promise<void>(resolve => server.close(() => resolve()))
  }
}

/** Point a backend instance at an already-running server. */
function attach(backend: ElidiaBackend, port: number, token: string) {
  ;(backend as unknown as { port: number; token: string }).port = port
  ;(backend as unknown as { port: number; token: string }).token = token
}

test('requests carry the session token header', async () => {
  const { server, seen } = fakeDashboard(() => [200, { ok: true }])
  await withServer(server, async port => {
    const backend = new ElidiaBackend(() => {})
    attach(backend, port, 'test-token-123')
    await backend.request('GET', '/api/status')
  })
  assert.equal(seen[0].token, 'test-token-123')
  assert.equal(seen[0].path, '/api/status')
})

test('a 401 is reported as a token problem, not a generic failure', async () => {
  const { server } = fakeDashboard(() => [401, { detail: 'Unauthorized' }])
  await withServer(server, async port => {
    const backend = new ElidiaBackend(() => {})
    attach(backend, port, 'wrong')
    await assert.rejects(
      () => backend.request('GET', '/api/status'),
      /rejected the session token/
    )
  })
})

test('an error status surfaces the body so the cause is visible', async () => {
  const { server } = fakeDashboard(() => [500, { detail: 'boom in the backend' }])
  await withServer(server, async port => {
    const backend = new ElidiaBackend(() => {})
    attach(backend, port, 't')
    await assert.rejects(() => backend.request('GET', '/api/status'), /boom in the backend/)
  })
})

test('a POST body round-trips as JSON', async () => {
  let received = ''
  const { server } = fakeDashboard((_req, body) => {
    received = body
    return [200, { id: 'sess-1' }]
  })
  const result = await withServer(server, async port => {
    const backend = new ElidiaBackend(() => {})
    attach(backend, port, 't')
    return backend.request('POST', '/api/sessions', { content: 'hello' })
  })
  assert.deepEqual(JSON.parse(received), { content: 'hello' })
  assert.equal(result.id, 'sess-1')
})

test('an empty response body is not a parse error', async () => {
  const server = http.createServer((_req, res) => {
    res.writeHead(200)
    res.end()
  })
  const result = await withServer(server, async port => {
    const backend = new ElidiaBackend(() => {})
    attach(backend, port, 't')
    return backend.request('GET', '/api/status')
  })
  assert.equal(result, null)
})

test('a bad backendPath explains the misconfiguration', { timeout: 90_000 }, async () => {
  const backend = new ElidiaBackend(() => {})
  await assert.rejects(
    () => backend.start('/definitely/not/a/real/elidia/binary-xyz', 0),
    (err: Error) => {
      // A spawn failure arrives as an 'error' EVENT, not a throw from spawn().
      // Before this was handled, the raw `Error: spawn /path ENOENT` reached the
      // user as a stack trace — for the failure most likely to be a simple
      // misconfiguration. It must name the setting instead.
      assert.match(err.message, /Could not start the Elidia backend/)
      assert.match(err.message, /elidia\.backendPath/)
      return true
    }
  )
})
