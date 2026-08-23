/**
 * Elidia Agent for VS Code (V2).
 *
 * V1 drove a daemon over a Unix socket. V2 has no daemon, so this owns the
 * backend lifecycle itself — see backend.ts. The three V1 daemon commands
 * (start/stop/toggle) are gone; `elidia.restartBackend` replaces them.
 *
 * `elidia.ragSearch` and `elidia.workflowRun` from V1 are deliberately NOT
 * registered: the V2 dashboard exposes no route behind them, and a command that
 * fails on click is worse than one that is not in the palette.
 */
import * as vscode from 'vscode'

import { BackendUnavailableError, ElidiaBackend } from './backend'
import { renderChatHtml } from './chatView'

let backend: ElidiaBackend | null = null
let output: vscode.OutputChannel
let status: vscode.StatusBarItem

function config() {
  return vscode.workspace.getConfiguration('elidia')
}

async function ensureBackend(): Promise<ElidiaBackend> {
  if (!backend) backend = new ElidiaBackend(line => output.appendLine(line))
  if (backend.running) return backend

  if (!config().get<boolean>('autoStartBackend', true)) {
    throw new BackendUnavailableError(
      'The Elidia backend is not running and auto-start is disabled ' +
      '(`elidia.autoStartBackend`).'
    )
  }

  status.text = '$(sync~spin) Elidia: starting'
  status.show()
  try {
    await backend.start(
      config().get<string>('backendPath', '') || '',
      config().get<number>('backendPort', 0) || 0
    )
    status.text = '$(check) Elidia'
  } catch (err) {
    status.text = '$(error) Elidia'
    throw err
  }
  return backend
}

/** Surface a failure as a message with a way out, never a bare stack trace. */
async function reportError(err: unknown): Promise<void> {
  const message = err instanceof Error ? err.message : String(err)
  output.appendLine(`error: ${message}`)
  const choice = await vscode.window.showErrorMessage(`Elidia: ${message}`, 'Show Log')
  if (choice === 'Show Log') output.show(true)
}

function selectionContext(): { text: string; language: string; file: string } | null {
  const editor = vscode.window.activeTextEditor
  if (!editor || editor.selection.isEmpty) return null
  return {
    text: editor.document.getText(editor.selection),
    language: editor.document.languageId,
    file: vscode.workspace.asRelativePath(editor.document.uri)
  }
}

/** Send a prompt and show the reply in the chat panel. */
async function ask(prompt: string, title: string): Promise<void> {
  const client = await ensureBackend()
  const panel = openChatPanel()
  panel.webview.postMessage({ type: 'pending', title, prompt })

  const session = await client.request('POST', '/api/sessions', {})
  const sessionId = session?.id ?? session?.session_id
  if (!sessionId) throw new Error('The backend did not return a session id.')

  const reply = await client.request('POST', `/api/sessions/${sessionId}/messages`, {
    content: prompt
  })
  panel.webview.postMessage({ type: 'reply', content: reply })
}

let chatPanel: vscode.WebviewPanel | null = null

function openChatPanel(): vscode.WebviewPanel {
  if (chatPanel) {
    chatPanel.reveal(vscode.ViewColumn.Beside)
    return chatPanel
  }
  chatPanel = vscode.window.createWebviewPanel(
    'elidia.chat',
    'Elidia Agent',
    vscode.ViewColumn.Beside,
    { enableScripts: true, retainContextWhenHidden: true }
  )
  chatPanel.webview.html = renderChatHtml(chatPanel.webview.cspSource)
  chatPanel.webview.onDidReceiveMessage(async message => {
    if (message?.type === 'send' && typeof message.text === 'string' && message.text.trim()) {
      try {
        await ask(message.text.trim(), 'Chat')
      } catch (err) {
        await reportError(err)
      }
    }
  })
  chatPanel.onDidDispose(() => {
    chatPanel = null
  })
  return chatPanel
}

export function activate(context: vscode.ExtensionContext): void {
  output = vscode.window.createOutputChannel('Elidia Agent')
  status = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Right, 100)
  status.command = 'elidia.chat'
  status.tooltip = 'Elidia Agent'
  context.subscriptions.push(output, status)

  const register = (id: string, run: () => Promise<void>) =>
    context.subscriptions.push(
      vscode.commands.registerCommand(id, async () => {
        try {
          await run()
        } catch (err) {
          await reportError(err)
        }
      })
    )

  register('elidia.chat', async () => {
    await ensureBackend()
    openChatPanel()
  })

  register('elidia.explain', async () => {
    const selection = selectionContext()
    if (!selection) {
      vscode.window.showInformationMessage('Elidia: select some code first.')
      return
    }
    await ask(
      `Explain this ${selection.language} from ${selection.file}:\n\n` +
        '```' + selection.language + '\n' + selection.text + '\n```',
      'Explain'
    )
  })

  register('elidia.fix', async () => {
    const selection = selectionContext()
    if (!selection) {
      vscode.window.showInformationMessage('Elidia: select some code first.')
      return
    }
    await ask(
      `Find and fix the problem in this ${selection.language} from ${selection.file}. ` +
        'Show the corrected code and say what was wrong:\n\n' +
        '```' + selection.language + '\n' + selection.text + '\n```',
      'Fix'
    )
  })

  register('elidia.selectModel', async () => {
    const client = await ensureBackend()
    const options = await client.request('GET', '/api/model/options')
    const items: string[] = Array.isArray(options)
      ? options.map(String)
      : Array.isArray(options?.models)
        ? options.models.map((m: any) => String(m?.id ?? m?.name ?? m))
        : []
    if (!items.length) {
      vscode.window.showInformationMessage('Elidia: the backend reported no models.')
      return
    }
    const picked = await vscode.window.showQuickPick(items, { placeHolder: 'Select a model' })
    if (!picked) return
    await client.request('POST', '/api/model/set', { model: picked })
    vscode.window.showInformationMessage(`Elidia: model set to ${picked}.`)
  })

  register('elidia.listTools', async () => {
    const client = await ensureBackend()
    const toolsets = await client.request('GET', '/api/tools/toolsets')
    output.appendLine(JSON.stringify(toolsets, null, 2))
    output.show(true)
  })

  register('elidia.restartBackend', async () => {
    backend?.stop()
    backend = null
    await ensureBackend()
    vscode.window.showInformationMessage('Elidia: backend restarted.')
  })

  register('elidia.showLog', async () => {
    output.show(true)
  })
}

export function deactivate(): void {
  // The backend is our child process; leaving it running would leak a server
  // and a port every time the window closes.
  backend?.stop()
  backend = null
}
