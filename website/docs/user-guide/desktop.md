---
sidebar_position: 3
title: "Desktop App"
description: "The native Elidia desktop app — a polished experience for chatting with Elidia, with streaming tool output, side-by-side previews, a file browser, voice, cron, profiles, skills, and settings. macOS, Windows, and Linux."
---

# Desktop App

The Elidia desktop app is a native app built around the **same** agent you get from the CLI and the gateway — same config, same API keys, same sessions, same skills, same memory. It is not a separate product or a lightweight clone; it uses the same Elidia Agent core and settings, and drives it through a modern & thoughtfully designed UI. If you have used `elidia` in a terminal, everything you set up there is already here, and anything you do here shows up there.

It runs on **macOS, Windows, and Linux**.

:::tip Which interface is which?
Elidia has several front ends that all talk to the same agent:

- **Desktop App** (this page) — a native application with a purpose-built UI for chat, configuration, and management.
- **CLI** (`elidia`) and **[TUI](./tui.md)** (`elidia --tui`) — terminal interfaces.
- **[Web Dashboard](./features/web-dashboard.md)** (`elidia dashboard`) — a browser admin panel; its optional **Chat** tab embeds the TUI through a pseudo-terminal.

Pick whichever fits the moment. They share state, so you can start a session in one and resume it in another.
:::

## Install

### With the Elidia Desktop installer on MacOS or Windows (recommended)

[Download the Elidia Desktop installer](https://aiutils.io/desktop) from our website and run it.

### With the CLI installer on Linux, MacOS, or Windows

Add `--include-desktop` to the regular install script.

```bash
curl -fsSL https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/master/scripts/install.sh | bash -s -- --include-desktop
```

### With an existing Elidia installation

If you already have Elidia installed, simply run

```bash
elidia desktop
```

That uses your current config, keys, sessions, and skills.

## What's in the app

The desktop app is organized as a chat-first window with a left sidebar for navigation. It's built to allow managing multiple simultaneous agent conversations, configuring messaging providers, creating artifacts, browsing projects' folder structures, and working on multiple projects at once.

### Chat

The center of the app. You get:

- **Streaming responses** with live tool activity and structured tool-call summaries as the agent works.
- **The same conversation history** as every other Elidia surface — sessions started here resume in the CLI/TUI and vice versa.
- **Drag-and-drop files** anywhere in the chat area to attach them to your next message.
- **A right-hand preview rail** — render web pages, files, and tool outputs side by side while you keep chatting.

#### Sending a message while the agent is working

You don't have to wait for the current turn to finish before your next message exists. The [`display.busy_input_mode`](./cli.md#busy-input-mode) config key decides how a message typed mid-turn reaches the agent, and the desktop app defaults to **`steer`**:

| Mode | What happens |
| --- | --- |
| `"steer"` (desktop default) | The message is delivered into the running turn and read at the agent's next step. Nothing is interrupted and no work is lost — a message that arrives after the run's last tool call runs as a follow-up turn rather than being dropped. A message with an attachment can't ride on a steer, so it is queued instead. |
| `"interrupt"` (CLI/TUI default) | The running turn stops, and your message goes out as the next turn. |
| `"queue"` | The message waits in the composer and is sent once the turn settles. |

Delivery and execution are separate: in `steer` mode the message reaches the session immediately but the agent acts on it at its next step, so the composer confirms delivery rather than claiming the agent has already replied. If you press **Stop** while a steered message is still waiting to be read, the app puts that message back in the composer queue instead of dropping it — a message the app confirmed as delivered is never lost silently.

Chatting against an Elidia instance on another machine instead of the bundled local backend? See [Connecting to a remote backend](#connecting-to-a-remote-backend) below — and for the full picture of how the remote-hosted dashboard connection works (the `/api/ws` chat socket, the `--tui` requirement, session-token pinning, and WebSocket close-code triage), see [Web Dashboard → Connecting Elidia Desktop to a remote backend](./features/web-dashboard.md#connecting-elidia-desktop-to-a-remote-backend).

### File browser

Explore and preview the working directory without leaving the app — useful for following along as the agent reads, writes, and edits files. Set the initial project directory with `elidia desktop --cwd <path>` (or the `ELIDIA_DESKTOP_CWD` environment variable).

### Voice

Talk to Elidia and hear it back, the same [voice mode](./features/voice-mode.md) available elsewhere. On macOS the OS will prompt once for microphone access.

### Settings & onboarding

Manage providers, models, tools, and credentials from a real UI instead of editing YAML. First-run onboarding gets you to your first message in seconds. The settings panes cover providers/keys, model selection, toolset configuration, MCP servers, the gateway, and session management.

### Management panes

The app also surfaces the broader Elidia management surface so you don't have to drop to a terminal:

- **Skills** — browse, install, and manage [skills](./features/skills.md).
- **Cron** — view and manage [scheduled jobs](../reference/cli-commands.md#elidia-cron).
- **Profiles** — switch between [Elidia profiles](./profiles.md) (isolated config/skills/sessions).
- **Messaging** — set up gateway channels.
- **Agents** and **Command Center** — orchestration surfaces for multi-agent work.

## Updating

The app checks for updates in the background and offers a one-click update when one is ready.

The [manual update process](https://aiutils.io/elidia/getting-started/updating) also works with the GUI.

## CLI reference: `elidia desktop`

To launch via the CLI, simply run `elidia desktop`. By default it installs workspace Node dependencies, builds the current OS's unpacked Electron app, then launches that packaged artifact.

| Flag                 | Description                                                                               |
| -------------------- | ----------------------------------------------------------------------------------------- |
| `--skip-build`       | Skip npm install/package and launch the existing unpacked app from `apps/desktop/release` |
| `--force-build`      | Force a full rebuild even if the content stamp matches                                    |
| `--build-only`       | Build the desktop app but do not launch it (used by `elidia update`)                      |
| `--source`           | Launch via `electron .` against `apps/desktop/dist` instead of the packaged app           |
| `--cwd PATH`         | Initial project directory for desktop chat sessions (sets `ELIDIA_DESKTOP_CWD`)           |
| `--elidia-root PATH` | Override the Elidia source root the app uses (sets `ELIDIA_DESKTOP_ELIDIA_ROOT`)          |
| `--ignore-existing`  | Force the app to ignore any `elidia` CLI already on `PATH` during backend resolution      |
| `--fake-boot`        | Enable deterministic boot delays for validating the startup UI                            |

## How it works

The packaged app ships only the Electron shell. On first launch it installs the Elidia Agent runtime into `ELIDIA_HOME` (`~/.elidia`, or `%LOCALAPPDATA%\elidia` on Windows) — **the same layout a CLI install uses**, which is why the two are interchangeable. The React renderer talks to a `elidia dashboard --tui` backend over the standard gateway APIs and reuses the agent rather than reimplementing it. Install, backend-resolution, and self-update logic live in the Electron main process.

## Connecting to a remote backend

By default the app starts and manages its own **local** backend. You can instead point it at an Elidia backend running on another machine — a VPS, a home server, or a Mini behind Tailscale — under **Settings → Gateway → Remote gateway**. It asks for two things:

- **Remote URL** — the backend's dashboard URL, e.g. `http://<host>:9119`
- **Session token** — the backend's dashboard session token

The session token is the part that trips people up. **Elidia does not print it for you to copy** — by default the backend mints a fresh random token on every boot and injects it straight into the served HTML, so there is nothing in `config.yaml`, in `/gateway`, or in the logs to grab. For a remote connection you pin the token yourself on the backend, then paste that same value into the app.

The backend also has to be started with **`--tui`** (or `ELIDIA_DASHBOARD_TUI=1`). The desktop's chat runs over the dashboard's `/api/ws` + `/api/pty` WebSockets, and those endpoints are refused unless the embedded-chat surface is enabled. Without `--tui` the connection still passes the `/api/status` health check and the app reports "Remote Elidia backend is ready" — but chat never works because the WebSocket is closed immediately. A plain `elidia dashboard` or `elidia gateway` is not enough.

### On the backend (the remote machine)

```bash
# 1. Mint a stable token and store it in ~/.elidia/.env (secrets file, 0600).
#    Without ELIDIA_DASHBOARD_SESSION_TOKEN the token is random per boot and
#    uncopyable; setting it pins the value the desktop app will use.
TOKEN=$(openssl rand -base64 32)
echo "ELIDIA_DASHBOARD_SESSION_TOKEN=$TOKEN" >> ~/.elidia/.env
chmod 600 ~/.elidia/.env
echo "$TOKEN"   # copy this value into the desktop app

# 2. Run the dashboard bound to a reachable address.
#    --tui enables the embedded chat (the /api/ws + /api/pty WebSockets the
#    desktop drives) — without it the app connects but chat stays dead.
#    --insecure is required for any non-loopback bind and keeps the legacy
#    session-token auth path (a non-loopback bind WITHOUT --insecure engages
#    the OAuth gate, which ignores the session token).
elidia dashboard --tui --no-open --insecure --host 0.0.0.0 --port 9119
```

Running the dashboard as a systemd service? Give the unit `EnvironmentFile=%h/.elidia/.env` so the token is in the environment at boot.

:::warning
`--insecure` exposes a port that reads/writes your `.env` (API keys, secrets) and can run agent commands. Never expose it to the open internet — put it behind a VPN. [Tailscale](https://tailscale.com/) is the clean option: bind to the machine's tailscale IP (`--host <tailscale-ip>`) and use `http://<tailscale-ip>:9119` as the Remote URL so only your tailnet can reach it.
:::

### In the app

**Settings → Gateway → Remote gateway:**

1. **Remote URL** — `http://<backend-host>:9119` (path prefixes like `/elidia` work if you front it with a reverse proxy)
2. **Session token** — paste the `$TOKEN` value from step 1
3. **Test remote** — confirms the backend is reachable and the token is accepted
4. **Save and reconnect** — switches the desktop shell onto the remote backend

The token is stored encrypted in the app's local config; leave the field blank on a later edit to keep the saved one. You can also set it without the UI via the `ELIDIA_DESKTOP_REMOTE_URL` + `ELIDIA_DESKTOP_REMOTE_TOKEN` environment variables before launching the app (both must be set together; they override the in-app settings).

### Troubleshooting

- **Test fails with 401** — the token doesn't match the backend's `ELIDIA_DASHBOARD_SESSION_TOKEN`, or the backend is bound non-loopback *without* `--insecure` (OAuth gate is on, ignoring the token). Verify with `curl -s -H "X-Elidia-Session-Token: $TOKEN" http://<host>:9119/api/status` — that should return JSON, not a 401.
- **App says "Remote Elidia backend is ready" but chat does nothing** — the backend was started without `--tui` (or `ELIDIA_DASHBOARD_TUI=1`). The status probe passes, but the chat WebSocket (`/api/ws` / `/api/pty`) is refused. Restart the backend with `--tui`.
- **Connection refused / times out** — the backend bound to `127.0.0.1` (the default) or a firewall/VPN is blocking the port. Bind to `0.0.0.0` or the tailscale IP and open the port to your trusted network.
- **No token to copy** — expected. You mint it yourself; Elidia never surfaces the default ephemeral one.

For the same setup from the web-dashboard angle, see [Web Dashboard → Connecting Elidia Desktop to a remote backend](./features/web-dashboard.md#connecting-elidia-desktop-to-a-remote-backend); the env vars are catalogued under [Environment Variables → Web Dashboard & Elidia Desktop](../reference/environment-variables.md#web-dashboard--elidia-desktop).

## Troubleshooting

Boot logs land in `ELIDIA_HOME/logs/desktop.log` (it includes backend output and recent Python tracebacks) — check it first if the app reports a boot failure. You can also tail it from the CLI:

```bash
elidia logs gui -f
```

Common resets:

```bash
# Force a clean first-launch setup (macOS/Linux)
rm "$HOME/.elidia/elidia-agent/.elidia-bootstrap-complete"

# Rebuild a broken Python venv (macOS/Linux)
rm -rf "$HOME/.elidia/elidia-agent/venv"

# Reset a stuck macOS microphone prompt
tccutil reset Microphone com.aiutils.elidia
```

## Building from source

If you want to hack on the app itself, install workspace deps from the repo root once, then run the dev server from `apps/desktop`:

```bash
npm install          # from repo root — links apps/desktop, web, apps/shared
cd apps/desktop
npm run dev          # Vite renderer + Electron, which boots the Python backend
```

Point the app at a specific checkout, or sandbox it from your real config:

```bash
ELIDIA_DESKTOP_ELIDIA_ROOT=/path/to/clone npm run dev
ELIDIA_HOME=/tmp/throwaway npm run dev
npm run dev:fake-boot   # exercise the startup overlay with deterministic delays
```

Build installers:

```bash
npm run dist:mac     # DMG + zip
npm run dist:win     # NSIS + MSI
npm run dist:linux   # AppImage + deb + rpm
npm run pack         # unpacked app under release/ (no installer)
```

macOS/Windows signing and notarization run automatically when the relevant credentials are present in the environment (`CSC_LINK` / `CSC_KEY_PASSWORD` / `APPLE_*` for macOS, `WIN_CSC_*` for Windows).

## See also

- [CLI Guide](./cli.md) — the terminal interface
- [TUI](./tui.md) — the modern terminal UI the desktop backend reuses
- [Web Dashboard](./features/web-dashboard.md) — browser admin panel with an embedded chat tab
- [Configuration](./configuration.md) — config that the desktop app reads and writes
- [Windows (Native)](./windows-native.md) — native Windows install path
