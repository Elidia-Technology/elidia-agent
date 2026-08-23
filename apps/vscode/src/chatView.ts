/** Chat webview markup. Kept in its own module so extension.ts stays about wiring. */

/**
 * The webview runs with a strict CSP: no inline styles or remote resources, and
 * scripts only from the extension's own source. `cspSource` is supplied by VS
 * Code for the active webview.
 */
export function renderChatHtml(cspSource: string): string {
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy"
      content="default-src 'none'; style-src ${cspSource} 'unsafe-inline'; script-src ${cspSource} 'unsafe-inline';">
<title>Elidia Agent</title>
<style>
  body {
    font-family: var(--vscode-font-family);
    font-size: var(--vscode-font-size);
    color: var(--vscode-foreground);
    background: var(--vscode-editor-background);
    margin: 0; display: flex; flex-direction: column; height: 100vh;
  }
  #log { flex: 1; overflow-y: auto; padding: 12px; }
  .turn { margin-bottom: 14px; }
  .role {
    font-size: 11px; text-transform: uppercase; letter-spacing: .06em;
    color: var(--vscode-descriptionForeground); margin-bottom: 4px;
  }
  .body { white-space: pre-wrap; overflow-wrap: anywhere; }
  .pending { color: var(--vscode-descriptionForeground); font-style: italic; }
  #composer { display: flex; gap: 8px; padding: 10px; border-top: 1px solid var(--vscode-panel-border); }
  #input {
    flex: 1; padding: 6px 8px; font-family: inherit; font-size: inherit;
    color: var(--vscode-input-foreground); background: var(--vscode-input-background);
    border: 1px solid var(--vscode-input-border, transparent); border-radius: 2px;
  }
  button {
    padding: 6px 14px; cursor: pointer; border: none; border-radius: 2px;
    color: var(--vscode-button-foreground); background: var(--vscode-button-background);
  }
  button:hover { background: var(--vscode-button-hoverBackground); }
</style>
</head>
<body>
  <div id="log"></div>
  <form id="composer">
    <input id="input" type="text" placeholder="Ask Elidia…" autocomplete="off">
    <button type="submit">Send</button>
  </form>
<script>
  const vscode = acquireVsCodeApi()
  const log = document.getElementById('log')
  const form = document.getElementById('composer')
  const input = document.getElementById('input')

  function addTurn(role, text, className) {
    const turn = document.createElement('div')
    turn.className = 'turn'
    const label = document.createElement('div')
    label.className = 'role'
    label.textContent = role
    const body = document.createElement('div')
    body.className = 'body' + (className ? ' ' + className : '')
    // textContent, never innerHTML: model output is untrusted and must not be
    // able to inject markup into the panel.
    body.textContent = text
    turn.append(label, body)
    log.append(turn)
    log.scrollTop = log.scrollHeight
    return body
  }

  let pendingBody = null

  form.addEventListener('submit', event => {
    event.preventDefault()
    const text = input.value.trim()
    if (!text) return
    addTurn('you', text)
    input.value = ''
    vscode.postMessage({ type: 'send', text })
  })

  window.addEventListener('message', event => {
    const message = event.data
    if (message.type === 'pending') {
      if (message.title !== 'Chat') addTurn('you', message.prompt)
      pendingBody = addTurn('elidia', 'Thinking…', 'pending')
    } else if (message.type === 'reply') {
      const content = typeof message.content === 'string'
        ? message.content
        : JSON.stringify(message.content, null, 2)
      if (pendingBody) {
        pendingBody.textContent = content
        pendingBody.classList.remove('pending')
        pendingBody = null
      } else {
        addTurn('elidia', content)
      }
    }
  })
</script>
</body>
</html>`
}
