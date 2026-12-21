const assert = require('node:assert/strict')
const fs = require('node:fs')
const os = require('node:os')
const path = require('node:path')
const test = require('node:test')

const {
  DEFAULT_EDITOR_SETTING,
  PRESETS,
  assertLaunchableArgs,
  buildEditorArgs,
  expandPath,
  isLaunchableBinary,
  listEditors,
  normalizeEditorSetting,
  resolveEditor
} = require('./external-editor.cjs')

test('normalizeEditorSetting falls back to auto and keeps explicit choices', () => {
  assert.deepEqual(normalizeEditorSetting(undefined), { command: null, id: 'auto', openOnClick: true })
  assert.deepEqual(normalizeEditorSetting({ id: 'nope' }), { command: null, id: 'auto', openOnClick: true })
  assert.deepEqual(normalizeEditorSetting({ command: '  /usr/bin/subl  ', id: 'custom', openOnClick: false }), {
    command: '/usr/bin/subl',
    id: 'custom',
    openOnClick: false
  })
  assert.deepEqual(normalizeEditorSetting(DEFAULT_EDITOR_SETTING), { command: null, id: 'auto', openOnClick: true })
})

test('expandPath resolves ~ and %VARS%', () => {
  const env = { HOME: '/home/ada', LOCALAPPDATA: 'C:\\Users\\ada\\AppData\\Local' }

  assert.equal(expandPath('~/bin/code', env), path.join('/home/ada', 'bin/code'))
  assert.equal(
    expandPath('%LOCALAPPDATA%\\Programs\\Microsoft VS Code\\Code.exe', env),
    'C:\\Users\\ada\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe'
  )
  assert.equal(expandPath('', env), null)
  assert.equal(expandPath(null, env), null)
})

test('Windows refuses .cmd/.bat shims and only accepts real executables', () => {
  assert.equal(isLaunchableBinary('C:\\Program Files\\Microsoft VS Code\\bin\\code.cmd', 'win32'), false)
  assert.equal(
    isLaunchableBinary('C:\\Users\\ada\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe', 'win32'),
    true
  )
  assert.equal(isLaunchableBinary('/usr/local/bin/code', 'darwin'), true)
  assert.equal(isLaunchableBinary('', 'darwin'), false)
})

test('listEditors reports only editors it can actually launch', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'elidia-editor-'))
  const fakeCode = path.join(dir, 'code')

  fs.writeFileSync(fakeCode, '#!/bin/sh\nexit 0\n', { mode: 0o755 })

  try {
    const editors = listEditors({
      env: { ...process.env, HOME: path.join(dir, 'home'), PATH: dir },
      isFile: candidate => candidate === fakeCode,
      platform: process.platform
    })

    const vscode = editors.find(editor => editor.id === 'vscode')
    const cursor = editors.find(editor => editor.id === 'cursor')

    assert.equal(vscode.found, true)
    assert.equal(vscode.command, fakeCode)
    assert.equal(vscode.source, 'path')
    assert.equal(cursor.found, false)
    assert.equal(cursor.command, null)
  } finally {
    fs.rmSync(dir, { force: true, recursive: true })
  }
})

test('resolveEditor honours an explicit choice and reports a missing custom editor', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'elidia-editor-'))
  const custom = path.join(dir, 'my-editor')

  fs.writeFileSync(custom, '#!/bin/sh\nexit 0\n', { mode: 0o755 })

  try {
    const context = {
      env: { HOME: dir, PATH: dir },
      isFile: candidate => candidate === custom,
      platform: process.platform
    }

    assert.equal(
      resolveEditor({ id: 'vscode' }, context),
      null,
      'an explicit editor that is not installed resolves to null'
    )
    assert.equal(resolveEditor({ id: 'custom', command: null }, context), null)
    assert.equal(resolveEditor({ id: 'custom', command: path.join(dir, 'missing') }, context), null)

    const resolvedCustom = resolveEditor({ id: 'custom', command: custom }, context)

    assert.equal(resolvedCustom.id, 'custom')
    assert.equal(resolvedCustom.command, custom)
  } finally {
    fs.rmSync(dir, { force: true, recursive: true })
  }
})

test('buildEditorArgs passes folder and file as separate arguments (no shell string)', () => {
  const folder = '/tmp/my project'
  const file = '/tmp/my project/a & b.ts'

  assert.deepEqual(buildEditorArgs({ buildArgs: PRESETS.vscode.buildArgs }, { cwd: folder, file }), [
    '-r',
    folder,
    file
  ])
  assert.deepEqual(buildEditorArgs({ buildArgs: PRESETS.sublime.buildArgs }, { cwd: folder, file }), [folder, file])
  assert.deepEqual(buildEditorArgs({ buildArgs: PRESETS.custom.buildArgs }, { cwd: null, file }), [
    path.dirname(file),
    file
  ])
})

test('buildEditorArgs rejects empty targets and NUL bytes', () => {
  assert.throws(
    () => buildEditorArgs({ buildArgs: PRESETS.vscode.buildArgs }, { cwd: '/tmp', file: '' }),
    /No file to open/
  )
  assert.throws(() => assertLaunchableArgs(['ok', 'bad\0arg']), /invalid argument/)
})
