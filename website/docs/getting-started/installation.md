---
sidebar_position: 2
title: "Installation"
description: "Install Elidia Agent on Linux, macOS, WSL2, native Windows, or Android via Termux"
---

# Installation

Get Elidia Agent up and running in under two minutes with the one-line installer.

## Quick Install

### Desktop App (macOS + Windows)

Prefer a native installer?

- **Desktop downloads:** [GitHub Releases](https://github.com/Elidia-Technology/elidia-agent/releases/latest)

Desktop builds ship signed/notarized macOS artifacts and Windows installers with checksum files.

### One-Line CLI Installer (Linux / macOS / WSL2)

For a git-based install that tracks `master` and gives you the latest changes immediately:

```bash
curl -fsSL https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/master/scripts/install.sh | bash
```

### Windows (native, PowerShell)

Native Windows runs Elidia without WSL — the CLI, gateway, TUI, and tools all work natively. (Both native and WSL2 installs coexist cleanly; see the feature note below for the one WSL2-only feature.) Found a bug? Please [file issues](https://github.com/Elidia-Technology/elidia-agent/issues).

Open PowerShell and run:

```powershell
Invoke-WebRequest -Uri https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/master/scripts/install.ps1 -OutFile install.ps1
.\install.ps1
```

The installer handles **everything**: `uv`, Python 3.11, Node.js 22, `ripgrep`, `ffmpeg`, **and a portable Git Bash** (PortableGit — a self-contained Git-for-Windows distribution that ships `bash.exe` and the full POSIX toolchain Elidia uses for shell commands; on 32-bit Windows the installer falls back to MinGit, which lacks bash and disables terminal-tool / agent-browser features).  It clones the repo under `%LOCALAPPDATA%\elidia\elidia-agent`, creates a virtualenv, and adds `elidia` to your **User PATH**.  Restart your terminal (or open a new PowerShell window) after the install so PATH picks up.

**How Git is handled:**
1. If `git` is already on your PATH, the installer uses your existing install.
2. Otherwise it downloads portable **PortableGit** (~50MB, from the official `git-for-windows` GitHub release) and unpacks it to `%LOCALAPPDATA%\elidia\git`.  No admin rights required.  Completely isolated — it won't interfere with any system Git install, broken or otherwise.  (On 32-bit Windows it falls back to MinGit because PortableGit ships only 64-bit and ARM64 assets; bash-dependent Elidia features won't work on 32-bit hosts.)

**Why not use winget?**  Earlier designs auto-installed Git via `winget install Git.Git`, but winget fails badly when a system Git install is in a partial or broken state (exactly when users need the installer to just work).  The portable Git approach sidesteps winget, the Windows installer registry, and any existing system Git entirely.  If the Elidia Git install itself ever breaks, `Remove-Item %LOCALAPPDATA%\elidia\git` and re-run the installer — no system impact, no uninstall drama.

The installer also sets `ELIDIA_GIT_BASH_PATH` to the located `bash.exe` so Elidia resolves it deterministically in fresh shells.

:::warning Antivirus blocks the install

If `pip install elidia-agent-cli` aborts with `THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE`, your antivirus replaced the download mid-transfer. Wheels **3.0.1–3.0.3** ran the `uv` installer through `Invoke-Expression` (`irm … | iex`), a pattern heuristics score as generic PowerShell malware — Kaspersky Premium reported `HEUR:Trojan.PowerShell.Generic`. **3.0.4** saves the installer to a file and runs it as a file, and CI fails the build if the piped form returns. Install the current release, **3.0.6**:

```powershell
python -m pip install --upgrade --no-cache-dir elidia-agent-cli
```

Still blocked? Your antivirus databases predate the vendor's lab verdict: on 2026-12-24 19:23 UTC Kaspersky Lab's malware analysis team reported that **no malicious software was found in the 3.0.4 wheel we submitted**, and that the 3.0.1/3.0.3 detections were false positives they will fix. That is a lab verdict on that one file, not a security certification of the product. Update the databases and retry; if it persists, report it at [opentip.kaspersky.com](https://opentip.kaspersky.com/) (**Submit to reanalyze**) or from the detection notification ([Kaspersky KB 1870](https://support.kaspersky.com/1870)).

:::

If you prefer WSL2, the Linux installer above works inside it; both native and WSL installs can coexist without conflict (native data lives under `%LOCALAPPDATA%\elidia`, WSL data lives under `~/.elidia`).

**Desktop installer (alternative):** A thin GUI installer is also available — download Elidia Desktop, run the `.exe`, and on first launch it calls `install.ps1` under the hood to provision Python (via `uv`), Node, PortableGit, and the rest of the dependencies. The desktop app and the PowerShell-installed CLI share the same install and data directories, so you can use either or both. See the [Windows (Native) guide](../user-guide/windows-native#desktop-installer-alternative) for details.

### Android / Termux

Elidia now ships a Termux-aware installer path too:

```bash
curl -fsSL https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/master/scripts/install.sh | bash
```

The installer detects Termux automatically and switches to a tested Android flow:
- uses Termux `pkg` for system dependencies (`git`, `python`, `nodejs`, `ripgrep`, `ffmpeg`, build tools)
- creates the virtualenv with `python -m venv`
- exports `ANDROID_API_LEVEL` automatically for Android wheel builds
- prefers the broad `.[termux-all]` extra and falls back to the smaller `.[termux]` extra (and finally a base install) if the first attempt fails to compile
- skips the untested browser / WhatsApp bootstrap by default

If you want the fully explicit path, follow the dedicated [Termux guide](./termux.md).

:::note Windows Feature Parity

Everything except the browser-based dashboard chat terminal runs natively on Windows:
- **CLI (`elidia chat`, `elidia setup`, `elidia gateway`, …)** — native, uses your default terminal
- **Gateway (Telegram, Discord, Slack, …)** — native, runs as a background PowerShell process
- **Cron scheduler** — native
- **Browser tool** — native (Chromium via Node.js)
- **MCP servers** — native (stdio and HTTP transports both supported)
- **Dashboard `/chat` terminal pane** — **WSL2 only** (uses a POSIX PTY; native Windows has no equivalent).  The rest of the dashboard (sessions, jobs, metrics) works natively — only the embedded PTY terminal tab is gated.

Set `ELIDIA_DISABLE_WINDOWS_UTF8=1` in your environment if you hit an encoding-related bug and want to fall back to the legacy cp1252 stdio path (useful for bisecting).
:::

### What the Installer Does

The installer handles everything automatically — all dependencies (Python, Node.js, ripgrep, ffmpeg), the repo clone, virtual environment, global `elidia` command setup, and LLM provider configuration. By the end, you're ready to chat.

#### Install Layout

Where the installer puts things depends on whether you're installing as a normal user or as root:

| Installer | Code lives at | `elidia` binary | Data directory |
|---|---|---|---|
| pip install | Python site-packages | `~/.local/bin/elidia` (console_scripts) | `~/.elidia/` |
| Per-user (git installer) | `~/.elidia/elidia-agent/` | `~/.local/bin/elidia` (symlink) | `~/.elidia/` |
| Root-mode (`sudo curl … \| sudo bash`) | `/usr/local/lib/elidia-agent/` | `/usr/local/bin/elidia` | `/root/.elidia/` (or `$ELIDIA_HOME`) |

The root-mode **FHS layout** (`/usr/local/lib/…`, `/usr/local/bin/elidia`) matches where other system-wide developer tools land on Linux. It's useful for shared-machine deployments where one system install should serve every user. Per-user config (auth, skills, sessions) still lives under each user's `~/.elidia/` or explicit `ELIDIA_HOME`.

### After Installation

Reload your shell and start chatting:

```bash
source ~/.bashrc   # or: source ~/.zshrc
elidia             # Start chatting!
```

To reconfigure individual settings later, use the dedicated commands:

```bash
elidia model          # Choose your LLM provider and model
elidia tools          # Configure which tools are enabled
elidia gateway setup  # Set up messaging platforms
elidia config set     # Set individual config values
elidia setup          # Or run the full setup wizard to configure everything at once
```

:::tip Fastest path: Elidia Portal
One subscription covers 300+ models plus the [Tool Gateway](/user-guide/features/tool-gateway) (web search, image generation, TTS, cloud browser). Skip the per-tool key juggling:

```bash
elidia setup --portal
```

That logs you in, sets Elidia as your provider, and turns on the Tool Gateway in one command.
:::

---

## Prerequisites

**pip install:** No prerequisites beyond Python 3.11+. Everything else is handled automatically.

**Git installer:** The only prerequisite is **Git**. The installer automatically handles everything else:

- **uv** (fast Python package manager)
- **Python 3.11** (via uv, no sudo needed)
- **Node.js v22** (for browser automation and WhatsApp bridge)
- **ripgrep** (fast file search)
- **ffmpeg** (audio format conversion for TTS)

:::info
You do **not** need to install Python, Node.js, ripgrep, or ffmpeg manually. The installer detects what's missing and installs it for you. Just make sure `git` is available (`git --version`).
:::

:::tip Nix users
If you use Nix (on NixOS, macOS, or Linux), there's a dedicated setup path with a Nix flake, declarative NixOS module, and optional container mode. See the **[Nix & NixOS Setup](./nix-setup.md)** guide.
:::

---

## Manual / Developer Installation

If you want to clone the repo and install from source — for contributing, running from a specific branch, or having full control over the virtual environment — see the [Development Setup](../developer-guide/contributing.md#development-setup) section in the Contributing guide.

---

## Non-Sudo / System Service User Installs

Running Elidia as a dedicated unprivileged user (e.g. a `elidia` systemd service account, or any user without `sudo` access) is supported. The only thing on the install path that genuinely needs root is Playwright's `--with-deps` step, which `apt`-installs shared libraries (`libnss3`, `libxkbcommon`, etc.) used by Chromium. The installer detects whether sudo is available and gracefully degrades when it isn't — it will install the Chromium binary into the service user's own Playwright cache and print the exact command an administrator needs to run separately.

**Recommended split (Debian/Ubuntu):**

1. **One time, as an admin user with sudo**, install the system libraries Chromium needs:
   ```bash
   sudo npx playwright install-deps chromium
   ```
   (You can run this from anywhere — `npx` will fetch Playwright on the fly.)

2. **As the unprivileged service user**, run the regular installer. It will detect the missing sudo, skip `--with-deps`, and install Chromium into the user's local Playwright cache:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/master/scripts/install.sh | bash
   ```

   If you want to skip the Playwright step entirely — for example because you're running headless and don't need browser automation — pass `--skip-browser`:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/Elidia-Technology/elidia-agent/master/scripts/install.sh | bash -s -- --skip-browser
   ```

3. **Make `elidia` available to the service user's shells.** The installer writes the launcher to `~/.local/bin/elidia`. System service accounts often have a minimal PATH that doesn't include `~/.local/bin`. Either add it to the user's environment, or symlink the launcher into a system location:
   ```bash
   # Option A — add to the service user's profile
   echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc

   # Option B — symlink system-wide (run as an admin)
   sudo ln -s /home/elidia/.elidia/elidia-agent/venv/bin/elidia /usr/local/bin/elidia
   ```

4. **Verify:** `elidia doctor` should now run cleanly. If you get `ModuleNotFoundError: No module named 'dotenv'`, you're invoking the repo source `elidia` file (`~/.elidia/elidia-agent/elidia`) with system Python instead of the venv launcher (`~/.elidia/elidia-agent/venv/bin/elidia`) — fix step 3.

The same pattern works on Arch (the installer uses pacman with the same sudo-detection logic), Fedora/RHEL, and openSUSE — those distros don't support `--with-deps` at all, so an administrator always installs the system libraries separately. The relevant `dnf`/`zypper` commands are printed by the installer.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `elidia: command not found` | Reload your shell (`source ~/.bashrc`) or check PATH |
| `API key not set` | Run `elidia model` to configure your provider, or `elidia config set OPENROUTER_API_KEY your_key` |
| Missing config after update | Run `elidia config check` then `elidia config migrate` |

For more diagnostics, run `elidia doctor` — it will tell you exactly what's missing and how to fix it.

## Install method auto-detection

Elidia auto-detects whether it was installed via `pip`, the git installer, Homebrew, or NixOS, and `elidia update` prints the matching update command for that path. There's no env var to set — the detection is based on the install layout (Python site-packages, `~/.elidia/elidia-agent/`, Homebrew prefix, or Nix store path). `elidia doctor` also surfaces the detected method under its environment summary.
