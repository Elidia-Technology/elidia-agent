# Elidia Agent for VS Code

Chat with Elidia, and explain or fix the code you have selected, against your
own Elidia backend running on your machine.

## Requirements

The Elidia Agent CLI:

```bash
pip install elidia-agent-cli
```

The extension starts `elidia dashboard` on a free local port when a command
needs it, authenticates with a per-session token, and stops it when the window
closes. Nothing is sent anywhere except to the backend you are running.

## Commands

| Command | What it does |
|---|---|
| `Elidia: Open Chat` | Chat panel (`Ctrl+Alt+E` / `Cmd+Alt+E`) |
| `Elidia: Explain Selection` | Explains the selected code |
| `Elidia: Fix Selection` | Finds and fixes a problem in the selection |
| `Elidia: Select Model` | Switches the backend's model |
| `Elidia: List Toolsets` | Shows available toolsets in the output channel |
| `Elidia: Restart Backend` | Restarts the local backend |
| `Elidia: Show Log` | Opens the Elidia output channel |

Explain and Fix are also on the editor right-click menu when text is selected.

## Settings

| Setting | Default | Purpose |
|---|---|---|
| `elidia.backendPath` | `""` | Path to `elidia`. Empty searches PATH, then a Python with `elidia_cli`. |
| `elidia.backendPort` | `0` | `0` picks a free port. |
| `elidia.autoStartBackend` | `true` | Start the backend automatically when needed. |

## First launch

The backend builds its web UI the first time it starts, which can take a few
minutes. The status bar shows progress and the output channel shows what it is
doing.

## Licence

MIT — Elidia Technology Pvt Ltd. Derived from Hermes Agent.
