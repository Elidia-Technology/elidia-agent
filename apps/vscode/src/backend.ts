/**
 * Elidia backend client for VS Code.
 *
 * V1's extension talked to a daemon over a Unix socket (`elidia-daemon-<sha>.sock`,
 * newline-delimited JSON). V2 has no daemon: the desktop app spawns
 *
 *   elidia dashboard --no-open --host 127.0.0.1 --port <free>
 *
 * with a session token in the child's environment, and talks to it over local
 * HTTP. This client does the same thing, so the extension and the desktop share
 * one transport instead of maintaining two.
 *
 * Contract verified against elidia_cli/web_server.py:
 *   - token comes from ELIDIA_DASHBOARD_SESSION_TOKEN in the child env
 *   - requests authenticate with the X-Elidia-Session-Token header
 *   - GET /api/status is the readiness probe
 */
import { spawn, ChildProcess, execFile } from 'node:child_process'
import * as crypto from 'node:crypto'
import * as http from 'node:http'
import * as net from 'node:net'

export const SESSION_HEADER = 'X-Elidia-Session-Token'

/** Ask the OS for a free port by binding one and releasing it. */
export function pickPort(): Promise<number> {
  return new Promise((resolve, reject) => {
    const server = net.createServer()
    server.unref()
    server.on('error', reject)
    server.listen(0, '127.0.0.1', () => {
      const address = server.address()
      if (address && typeof address === 'object') {
        const { port } = address
        server.close(() => resolve(port))
      } else {
        server.close(() => reject(new Error('could not determine a free port')))
      }
    })
  })
}

/** True when `python -c "import elidia_cli"` exits 0. */
function pythonHasElidia(python: string): Promise<boolean> {
  return new Promise(resolve => {
    execFile(python, ['-c', 'import elidia_cli'], { timeout: 5000 }, err => resolve(!err))
  })
}

function commandExists(command: string): Promise<boolean> {
  return new Promise(resolve => {
    const probe = process.platform === 'win32' ? 'where' : 'which'
    execFile(probe, [command], { timeout: 5000 }, err => resolve(!err))
  })
}

/**
 * True when this candidate can actually serve `elidia dashboard`.
 *
 * Existence is not enough. On a machine with the V1 CLI installed, `elidia` is
 * on PATH but is a different program: it answers
 *
 *   Error: No such option '--no-open'
 *
 * and exits 2, so the spawn "succeeds" and then the readiness probe times out
 * against a process that already died. Verified on a real machine where
 * `elidia --version` reported v0.6.12 while the V2 backend lived behind
 * `python3 -m elidia_cli.main`.
 *
 * Same lesson the desktop resolver already learned (electron/backend-probes.cjs):
 * check the rung before standing on it.
 */
function servesDashboard(command: string, prefixArgs: string[]): Promise<boolean> {
  return new Promise(resolve => {
    execFile(
      command,
      [...prefixArgs, 'dashboard', '--help'],
      { timeout: 20_000 },
      (err, stdout) => resolve(!err && /--no-open/.test(String(stdout)))
    )
  })
}

export interface ResolvedBackend {
  command: string
  args: string[]
  label: string
}

/**
 * Find something that can run `elidia dashboard`.
 *
 * Deliberately mirrors the desktop's probe ladder rather than inventing a
 * second one, and returns null instead of guessing: a backend that cannot
 * actually run produces a confusing ModuleNotFoundError at spawn time, which
 * reads as a broken extension rather than a missing install.
 */
export async function resolveBackend(
  configuredPath: string,
  dashboardArgs: string[]
): Promise<ResolvedBackend | null> {
  if (configuredPath) {
    return { command: configuredPath, args: dashboardArgs, label: `configured (${configuredPath})` }
  }
  if (await commandExists('elidia') && await servesDashboard('elidia', [])) {
    return { command: 'elidia', args: dashboardArgs, label: 'elidia on PATH' }
  }
  for (const python of ['python3', 'python']) {
    if (
      await commandExists(python) &&
      await pythonHasElidia(python) &&
      await servesDashboard(python, ['-m', 'elidia_cli.main'])
    ) {
      return {
        command: python,
        args: ['-m', 'elidia_cli.main', ...dashboardArgs],
        label: `${python} -m elidia_cli`
      }
    }
  }
  return null
}

export class BackendUnavailableError extends Error {}

export class ElidiaBackend {
  private child: ChildProcess | null = null
  private spawnError: Error | null = null
  private lastOutput = ''
  private port = 0
  private token = ''
  private readonly log: (line: string) => void

  constructor(log: (line: string) => void) {
    this.log = log
  }

  get running(): boolean {
    return this.child !== null && !this.child.killed
  }

  get baseUrl(): string {
    return `http://127.0.0.1:${this.port}`
  }

  /** Spawn the backend and wait until /api/status answers. */
  async start(configuredPath: string, configuredPort: number): Promise<void> {
    if (this.running) return

    this.port = configuredPort > 0 ? configuredPort : await pickPort()
    this.token = crypto.randomBytes(32).toString('base64url')

    const args = [
      'dashboard',
      '--no-open',
      '--host', '127.0.0.1',
      '--port', String(this.port)
    ]
    const backend = await resolveBackend(configuredPath, args)
    if (!backend) {
      throw new BackendUnavailableError(
        'No Elidia backend found. Install it with `pip install elidia-agent-cli`, ' +
        'or set `elidia.backendPath` to the executable.'
      )
    }

    this.log(`starting backend via ${backend.label} on port ${this.port}`)
    this.child = spawn(backend.command, backend.args, {
      env: { ...process.env, ELIDIA_DASHBOARD_SESSION_TOKEN: this.token },
      stdio: ['ignore', 'pipe', 'pipe']
    })
    const record = (d: unknown) => {
      const text = String(d).trimEnd()
      if (text) {
        this.lastOutput = text.split('\n').pop() ?? text
        this.log(text)
      }
    }
    this.child.stdout?.on('data', record)
    this.child.stderr?.on('data', record)
    this.child.on('exit', code => {
      this.log(`backend exited with code ${code}`)
      this.child = null
    })

    // A spawn failure (ENOENT for a bad elidia.backendPath, EACCES for a
    // non-executable file) arrives as an 'error' event, NOT as a throw from
    // spawn(). Without this the raw `Error: spawn /path ENOENT` propagated to
    // the user as a stack trace — for the one failure most likely to be a
    // simple misconfiguration.
    this.spawnError = null
    this.child.on('error', err => {
      this.spawnError = err
      this.child = null
    })

    await this.waitUntilReady()
  }

  /**
   * Wait for /api/status.
   *
   * The default is generous because a first launch is not just a server start:
   * `elidia dashboard` builds the web UI (`tsc -b && vite build`) before it
   * listens, which takes minutes on a cold cache. A 60s timeout reported
   * "did not become ready" while the backend was working correctly — a false
   * failure at exactly the moment a new user forms their first impression.
   */
  private async waitUntilReady(timeoutMs = 600_000): Promise<void> {
    const deadline = Date.now() + timeoutMs
    let lastError = ''
    while (Date.now() < deadline) {
      if (this.spawnError) {
        const detail = (this.spawnError as NodeJS.ErrnoException).code === 'ENOENT'
          ? 'No such file. Check `elidia.backendPath`, or clear it to search PATH.'
          : this.spawnError.message
        throw new BackendUnavailableError(`Could not start the Elidia backend. ${detail}`)
      }
      if (!this.child) {
        throw new BackendUnavailableError(
          `The Elidia backend exited during startup. ${lastError}`.trim()
        )
      }
      try {
        await this.request('GET', '/api/status')
        this.log('backend is ready')
        return
      } catch (err) {
        lastError = err instanceof Error ? err.message : String(err)
        await new Promise(r => setTimeout(r, 400))
      }
    }
    throw new BackendUnavailableError(
      `The Elidia backend did not become ready within ${Math.round(timeoutMs / 1000)}s. ` +
      `Last thing it reported: ${this.lastOutput || '(nothing)'}. ${lastError}`.trim()
    )
  }

  stop(): void {
    if (this.child && !this.child.killed) {
      this.log('stopping backend')
      this.child.kill('SIGTERM')
    }
    this.child = null
  }

  /** Authenticated JSON request against the local backend. */
  request(method: string, path: string, body?: unknown): Promise<any> {
    return new Promise((resolve, reject) => {
      const payload = body === undefined ? undefined : JSON.stringify(body)
      const headers: Record<string, string> = { [SESSION_HEADER]: this.token }
      if (payload !== undefined) {
        headers['Content-Type'] = 'application/json'
        headers['Content-Length'] = String(Buffer.byteLength(payload))
      }

      const req = http.request(
        { host: '127.0.0.1', port: this.port, path, method, headers, timeout: 120_000 },
        res => {
          const chunks: Buffer[] = []
          res.on('data', c => chunks.push(c))
          res.on('end', () => {
            const text = Buffer.concat(chunks).toString('utf8')
            const status = res.statusCode ?? 0
            if (status === 401) {
              reject(new Error('The Elidia backend rejected the session token.'))
              return
            }
            if (status < 200 || status >= 300) {
              reject(new Error(`HTTP ${status} from ${path}: ${text.slice(0, 300)}`))
              return
            }
            if (!text) {
              resolve(null)
              return
            }
            try {
              resolve(JSON.parse(text))
            } catch {
              resolve(text)
            }
          })
        }
      )
      req.on('timeout', () => req.destroy(new Error(`Request to ${path} timed out`)))
      req.on('error', reject)
      if (payload !== undefined) req.write(payload)
      req.end()
    })
  }
}
