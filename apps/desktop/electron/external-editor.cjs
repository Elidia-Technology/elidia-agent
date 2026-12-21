// External code editor integration (Phase 3 of the v3 upgrade).
//
// The right-side file tree can hand a file to the user's editor of choice.
// Everything here is deliberately dependency-free and side-effect free so the
// main process can unit test it without Electron, and so no handler ever
// builds a shell string: the editor is always launched through `spawn` with an
// argument array, which keeps paths with spaces/quotes/`&` inert.
//
// Launch flags per editor are the ones the vendor documents for its own CLI:
//   - VS Code / Cursor / VSCodium: `-r` reuses the last focused window so
//     clicking file after file does not spray new windows, and the folder is
//     passed first so the project window is what the file lands in.
//   - Sublime Text: `subl <folder> <file>`.
//   - Custom: `<folder> <file>` — the only shape that works across arbitrary
//     editors, and it is what the Settings pane tells the user.

const fs = require('node:fs')
const path = require('node:path')

const EDITOR_SETTING_IDS = ['auto', 'vscode', 'cursor', 'vscodium', 'sublime', 'custom']
const PRESET_ORDER = ['vscode', 'cursor', 'vscodium', 'sublime']

const DEFAULT_EDITOR_SETTING = Object.freeze({ id: 'auto', command: null, openOnClick: true })

const PRESETS = {
  vscode: {
    id: 'vscode',
    label: 'Visual Studio Code',
    pathCommands: ['code'],
    appPaths: {
      darwin: [
        '/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code',
        '~/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code'
      ],
      linux: [],
      win32: ['%LOCALAPPDATA%\\Programs\\Microsoft VS Code\\Code.exe', '%PROGRAMFILES%\\Microsoft VS Code\\Code.exe']
    },
    buildArgs: (folder, file) => (folder ? ['-r', folder, file] : ['-r', file])
  },
  cursor: {
    id: 'cursor',
    label: 'Cursor',
    pathCommands: ['cursor'],
    appPaths: {
      darwin: ['/Applications/Cursor.app/Contents/Resources/app/bin/cursor'],
      linux: [],
      win32: ['%LOCALAPPDATA%\\Programs\\cursor\\Cursor.exe', '%LOCALAPPDATA%\\Programs\\Cursor\\Cursor.exe']
    },
    buildArgs: (folder, file) => (folder ? ['-r', folder, file] : ['-r', file])
  },
  vscodium: {
    id: 'vscodium',
    label: 'VSCodium',
    pathCommands: ['codium'],
    appPaths: {
      darwin: ['/Applications/VSCodium.app/Contents/Resources/app/bin/codium'],
      linux: [],
      win32: ['%PROGRAMFILES%\\VSCodium\\VSCodium.exe']
    },
    buildArgs: (folder, file) => (folder ? ['-r', folder, file] : ['-r', file])
  },
  sublime: {
    id: 'sublime',
    label: 'Sublime Text',
    pathCommands: ['subl'],
    appPaths: {
      darwin: ['/Applications/Sublime Text.app/Contents/SharedSupport/bin/subl'],
      linux: [],
      win32: ['%PROGRAMFILES%\\Sublime Text\\sublime_text.exe']
    },
    buildArgs: (folder, file) => (folder ? [folder, file] : [file])
  },
  custom: {
    id: 'custom',
    label: 'Custom editor',
    pathCommands: [],
    appPaths: { darwin: [], linux: [], win32: [] },
    buildArgs: (folder, file) => (folder ? [folder, file] : [file])
  }
}

function fileExistsSync(filePath) {
  try {
    return fs.statSync(filePath).isFile()
  } catch {
    return false
  }
}

// `%VAR%` (Windows) and `~` expansion. Missing variables collapse to '' so the
// candidate is simply skipped instead of resolving against the cwd.
function expandPath(raw, env) {
  if (typeof raw !== 'string' || !raw.trim()) {
    return null
  }

  let value = raw.trim()

  if (value.startsWith('~')) {
    const home = env.HOME || env.USERPROFILE || ''
    value = home ? path.join(home, value.slice(1)) : ''
  }

  value = value.replace(/%([^%]+)%/g, (_match, name) => String(env[name] || ''))

  return value || null
}

// Windows cannot execve a `.cmd`/`.bat` shim without going through cmd.exe, and
// going through cmd.exe would mean re-introducing shell quoting. Only real
// executables are accepted there; the GUI binaries (`Code.exe`, `Cursor.exe`)
// accept the same CLI flags as their `.cmd` wrappers.
function isLaunchableBinary(filePath, platform) {
  if (!filePath) {
    return false
  }

  return platform === 'win32' ? /\.exe$/i.test(filePath) : true
}

function findOnPath(command, { env, platform, isFile }) {
  if (!command) {
    return null
  }

  const delimiter = platform === 'win32' ? ';' : ':'
  const entries = String(env.PATH || '')
    .split(delimiter)
    .filter(Boolean)
  const extensions =
    platform === 'win32'
      ? [
          '',
          ...String(env.PATHEXT || '.COM;.EXE;.BAT;.CMD')
            .split(';')
            .filter(Boolean)
        ]
      : ['']

  for (const entry of entries) {
    for (const extension of extensions) {
      const candidate = path.join(entry, `${command}${extension}`)

      if (isFile(candidate)) {
        return candidate
      }
    }
  }

  return null
}

function defaultContext(overrides = {}) {
  return {
    platform: process.platform,
    env: process.env,
    isFile: fileExistsSync,
    ...overrides
  }
}

function resolvePresetCommand(preset, context) {
  const ctx = defaultContext(context)
  const appPaths = preset.appPaths?.[ctx.platform] || []

  for (const raw of appPaths) {
    const expanded = expandPath(raw, ctx.env)

    if (expanded && ctx.isFile(expanded) && isLaunchableBinary(expanded, ctx.platform)) {
      return { command: expanded, source: 'install' }
    }
  }

  for (const name of preset.pathCommands) {
    const found = findOnPath(name, ctx)

    if (found && isLaunchableBinary(found, ctx.platform)) {
      return { command: found, source: 'path' }
    }
  }

  return null
}

// Every editor the app knows how to launch, with the resolution result so the
// Settings pane can show "Detected" / "Not installed" truthfully.
function listEditors(context) {
  return PRESET_ORDER.map(id => {
    const preset = PRESETS[id]
    const resolved = resolvePresetCommand(preset, context)

    return {
      id,
      label: preset.label,
      command: resolved ? resolved.command : null,
      found: Boolean(resolved),
      source: resolved ? resolved.source : null
    }
  })
}

function normalizeEditorSetting(raw) {
  const id = typeof raw?.id === 'string' && EDITOR_SETTING_IDS.includes(raw.id) ? raw.id : DEFAULT_EDITOR_SETTING.id
  const command = typeof raw?.command === 'string' && raw.command.trim() ? raw.command.trim() : null

  return {
    id,
    command,
    openOnClick: raw?.openOnClick !== false
  }
}

// Resolves the configured editor to a concrete executable + arg builder.
// Returns null when nothing usable exists, which is what lets the renderer
// raise the "no code editor found" alert instead of failing silently.
function resolveEditor(setting, context) {
  const normalized = normalizeEditorSetting(setting)
  const ctx = defaultContext(context)

  if (normalized.id === 'custom') {
    if (!normalized.command) {
      return null
    }

    const absolute = path.resolve(normalized.command)

    if (!ctx.isFile(absolute) || !isLaunchableBinary(absolute, ctx.platform)) {
      return null
    }

    return {
      id: 'custom',
      label: PRESETS.custom.label,
      command: absolute,
      source: 'custom',
      buildArgs: PRESETS.custom.buildArgs
    }
  }

  const order = normalized.id === 'auto' ? PRESET_ORDER : [normalized.id]

  for (const id of order) {
    const preset = PRESETS[id]

    if (!preset) {
      continue
    }

    const resolved = resolvePresetCommand(preset, ctx)

    if (resolved) {
      return {
        id,
        label: preset.label,
        command: resolved.command,
        source: resolved.source,
        buildArgs: preset.buildArgs
      }
    }
  }

  return null
}

// Argument arrays are handed to spawn() directly, so the only value that could
// truncate an argument at the OS boundary is a NUL byte.
function assertLaunchableArgs(args) {
  for (const arg of args) {
    if (typeof arg !== 'string' || arg.includes('\0')) {
      throw new Error('Refusing to launch the editor with an invalid argument')
    }
  }

  return args
}

function buildEditorArgs(editor, { cwd, file }) {
  if (!editor || typeof file !== 'string' || !file.trim()) {
    throw new Error('No file to open')
  }

  const target = path.resolve(file.trim())
  const folder = typeof cwd === 'string' && cwd.trim() ? path.resolve(cwd.trim()) : path.dirname(target)

  return assertLaunchableArgs(editor.buildArgs(folder, target))
}

module.exports = {
  DEFAULT_EDITOR_SETTING,
  EDITOR_SETTING_IDS,
  PRESETS,
  PRESET_ORDER,
  assertLaunchableArgs,
  buildEditorArgs,
  expandPath,
  isLaunchableBinary,
  listEditors,
  normalizeEditorSetting,
  resolveEditor,
  resolvePresetCommand
}
