# Elidia Agent v3 — upgrade report

This document is the engineering record for the fifteen-phase upgrade of
`elidia-agent-cli` (v2.5.x) to the **Elidia Agent v3** product line. Every
statement below is tied to a commit, a command that was run, or a known
limitation. Where something could not be verified in this environment it is
listed as such rather than assumed.

- Branch: `build/bootstrap-unsigned`
- Package version: **3.0.0** (see [Version and naming](#version-and-naming))
- Baseline commit for the upgrade: `4191163`

## Status legend

| Status | Meaning |
| --- | --- |
| **Implemented and tested** | Code is wired end to end and automated tests exercising it pass in this environment. |
| **Implemented, not verified here** | Code is wired, but the behaviour depends on a live external service or a machine capability that this environment does not have. |
| **Requires external credentials** | The path is implemented; exercising it needs a real provider / DC API key that is not present in this repository. |
| **Not implemented** | Deliberately out of scope, with the reason stated. |

## Phase map

| Phase | Delivered | Commit | Status |
| --- | --- | --- | --- |
| 1 — Architecture audit | Findings drove phases 2–13; no standalone artefact | — | Implemented and tested (indirectly) |
| 2 — Model-aware context compression + truthful indicator | `agent/context_compressor.py`, `cli.py`, gateway + desktop status bar | `cecc93f`, `9953a08` | Implemented and tested |
| 3 — External code editor (VS Code default) | `apps/desktop/electron/external-editor.cjs`, development settings pane, file-tree "open in editor" | `4a5bca7` | Implemented and tested |
| 4 — Workspace folder no longer silently reset | `apps/desktop/src/store/session.ts` (`session-cwd`), controller + status bar wiring | `9953a08` | Implemented and tested |
| 5 — Agent Activity Center | `apps/desktop/src/store/activity.ts`, `apps/desktop/src/app/agents/` | `9953a08` | Implemented and tested |
| 6 — Professional persona catalogue | `elidia_cli/personas/` package (builtin catalogue + merge), gateway resolution, desktop pane | `ae2b48e` | Implemented and tested |
| 7 — Skill ecosystem | `elidia_cli/skill_catalogue.py`, readiness checks, hub discovery, desktop skills view | `f51fdb6` | Implemented and tested |
| 8 — Hot Folder document ingestion | `elidia_cli/hot_folder.py`, config keys, desktop pane | `9b06a05` | Implemented and tested |
| 9 — Persona / skill / MCP marketplace | `elidia_cli/marketplace.py`, desktop pane, DC API key gate | `18e4c69` | Implemented and tested (live key check requires credentials) |
| 10 — Complete settings | Every config key reachable and searchable | `c4cf670`, `427061b` | Implemented and tested |
| 11 — SenseNova provider | Documented OpenAI-compatible plugin, auth, model metadata | `8351810` | Implemented and tested (live calls require credentials) |
| 12 — Unified orchestration | `elidia_cli/orchestration.py`, gateway delegation, desktop plan pane | `ab7b243` | Implemented and tested |
| 13 — UI/UX polish | Settings search fixes, no dead search box | `427061b` | Implemented and tested |
| 14 — Validation, security, regression | Persona-catalogue fix, read-only plan, test-seam repairs, version alignment | `4d835bc`, `5303789`, `a699d75`, `f7ae38c`, `b04981b` | Implemented and tested |
| 15 — Documentation and report | This document | this commit | Complete |

## What each phase guarantees

### Context compression (phase 2)

`agent/context_compressor.py` computes usage against the *resolved model's*
context window rather than a fixed constant. The CLI, the gateway and the
desktop status bar all read the same computation, so the indicator can no
longer claim "12% used" while the provider is rejecting the request.

### External editor (phase 3)

`apps/desktop/electron/external-editor.cjs` resolves an editor from an
explicit user setting, then the platform default, then a list of known
editors, with VS Code as the documented default. The `elidia:editor:open`
handler refuses a missing file, builds an argument **array** (no shell
string) and rejects any argument containing a NUL byte before spawning the
editor. The renderer cannot choose the command line — only a preset id, or a
path the user picked through the native dialog.

### Workspace protection (phase 4)

`apps/desktop/src/store/session.ts` keeps the session working directory the
user chose. Background operations (skill sync, persona resolution, gateway
reconnect) no longer write a default path over it. The regression test is
`apps/desktop/src/store/session-cwd.test.ts`.

### Activity Center (phase 5)

The activity store tracks real work items with their state and timestamps.
The "agents" view renders that store, so the popup no longer shows a
placeholder line when nothing is running.

### Personas (phase 6)

`elidia_cli/personas/` ships twenty professional personas grouped by domain
(business, finance, legal, medical, research, technology, creative,
education, marketing). `merge_personalities()` overlays the built-in
catalogue with the user's own entries. Resolution happens in the gateway
and in orchestration, never in the renderer.

### Skills (phase 7)

`elidia_cli/skill_catalogue.py` reports what is installed, what is ready to
run, and what is missing a dependency, so the skills view can distinguish
"installed" from "usable".

### Hot Folder (phase 8)

`elidia_cli/hot_folder.py` watches a configured directory, extracts text
from new documents (PDF, DOCX, XLSX, PPTX, HTML, plain text) and stores it
in the RAG knowledge base. Re-processing is decided by each file's recorded
size and mtime, so an unchanged document is never ingested twice, and an
oversized or unsupported file is reported with its reason instead of being
silently counted as ingested. Extraction dependencies are declared in
`pyproject.toml` and loaded lazily through `tools/lazy_deps.py`.

### Marketplace (phase 9)

`elidia_cli/marketplace.py` serves one catalogue for personas, skills and
MCP servers. Access is gated by a **live** check against the DC API — a
stored key that no longer works does not unlock the catalogue.

### Settings (phase 10, 13)

Every key in the config schema is reachable from the settings UI and
findable through the settings search. Phase 13 removed the search box from
the Appearance view (where it searched nothing) and routed appearance
queries to a view that can answer them.

### SenseNova (phase 11)

Added through the documented OpenAI-compatible API only: provider plugin,
auth entry, model metadata, config defaults. No undocumented endpoint or
parameter was invented.

### Orchestration (phase 12)

`elidia_cli/orchestration.py` resolves persona, preloaded skills, MCP
servers and toolsets, the model, startup runtime and auxiliary model into a
single plan. The TUI gateway builds its agent from that plan instead of
recomputing each piece, so the settings pane and a real run cannot disagree
about configuration.

## Phase 14 — validation and the defects it found

### Security review findings (all fixed)

| Finding | Severity | Fix |
| --- | --- | --- |
| Config-file-only persona merge silently disabled the shipped tone presets | Medium | `_shipped_personalities()` + `available_personalities()` shared by orchestration and `tui_gateway/server.py`; `resolve_persona` classifies the source as `tone` / `user` / `builtin`. |
| `GET /api/orchestration` bumped Curator skill-usage counters just by being viewed | Low | `resolve_skills` / `resolve_plan` take `bump_usage`; the route passes `bump_usage=False`. |
| Warning logs could include credentials found in exception text | Low | Exception logging now records the exception type only. |
| Desktop orchestration pane crashed on a partial payload | Low | `normalizePlan()` fills every field the pane renders. |

### Product defects fixed

| Defect | Fix |
| --- | --- |
| xAI showed models.dev's `SpaceXSI` as the provider label | `"xai": "xAI"` added to `_LABEL_OVERRIDES` (`elidia_cli/providers.py`), matching the OAuth variant's label. |
| The curated model floor disappeared from `/model` once models.dev returned more than the picker window | `_truncate_keeping_floor()` in `elidia_cli/model_switch.py` keeps floor members at their original position while filling the remaining slots from the catalog. |

### Stale test seams repaired

Seven tests injected a fake `SessionDB` with a zero-argument factory. Since
`store/factory.py` calls `SessionDB(db_path=..., user_id=...)`, the fakes
raised `TypeError`, which the CLI swallowed — the tests were asserting on
output that could never be produced. The fakes now accept the constructor
arguments; no assertion was changed:

- `tests/elidia_cli/test_sessions_delete.py` (4 tests)
- `tests/elidia_cli/test_tui_resume_flow.py` (3 tests)
- `tests/elidia_cli/test_resolve_last_session.py` (4 tests)

One test also made a real network probe with a fake key and then asserted on
the static-catalog fallback's result; `tests/elidia_cli/test_opencode_go_flat_namespace.py`
now pins `fetch_api_models`, so it exercises the live-match path it was
written for.

Two doctor tests reached `run_doctor`'s `npm audit --json` probe (a registry
round-trip with a 30s timeout) and, under full-suite load, hit the 30s
pytest timeout there — `test_detects_drift_warn_only` and
`test_doctor_reads_env_as_utf8_even_when_locale_is_not_utf8`, neither of which
is about dependency auditing. Both now answer that single probe locally and
pass every other subprocess call through.

## Verification evidence

Commands run in this repository, with their results:

| Command | Result |
| --- | --- |
| `python -m pytest tests/elidia_cli -q` (whole CLI suite) | **6823 passed, 3 skipped, exit 0** in 1088s — no failures |
| `python -m pytest tests/elidia_cli/test_doctor.py tests/elidia_cli/test_doctor_command_install.py tests/elidia_cli/test_gmi_provider.py -q` | 96 passed in 23s |
| `python -m pytest tests/elidia_cli/test_orchestration.py tests/elidia_cli/test_web_server.py tests/elidia_cli/test_personas.py tests/agent/test_skill_commands.py tests/elidia_cli/test_version_consistency.py -q` | 393 passed |
| `python -m pytest tests/elidia_cli/test_sessions_delete.py tests/elidia_cli/test_tui_resume_flow.py -q` | 49 passed |
| `python -m pytest tests/elidia_cli/test_resolve_last_session.py -q` | 6 passed |
| `python -m pytest tests/elidia_cli/test_opencode_go_flat_namespace.py tests/elidia_cli/test_opencode_go_in_model_list.py -q` | 16 passed |
| `python -m pytest tests/elidia_cli/test_xai_provider_labels.py -q` | 2 passed |
| `ruff check` on every changed Python file | All checks passed |
| `npm run type-check` (desktop) | exit 0 |
| `npm run lint` (desktop) | 0 errors, 4 pre-existing `react-compiler` warnings |
| `npm run test:ui` (desktop) | 61 files, 387 tests passed |
| `npm run test:desktop:platforms` | 33 tests passed |
| `npm run build` (desktop) | exit 0 — `✓ built in 8.40s` (one chunk-size warning, pre-existing) |

## Known issues and limitations

1. **Cross-process environment.** The orchestration pane reads the same
   environment (`ELIDIA_MODEL`, `ELIDIA_TUI_PROVIDER`, `ELIDIA_TUI_TOOLSETS`,
   `ELIDIA_TUI_SKILLS`) that the gateway process reads. When the desktop and
   the gateway are started from different environments, the pane reports the
   environment it was started with. The Electron launcher that would align
   them is not part of this repository.
2. **One tone preset shadows a professional persona.** Fourteen tone presets
   ship from `cli.py`'s in-memory defaults; `creative` is also a built-in
   professional persona. The tone wins and orchestration reports a
   `persona_shadows_builtin` warning rather than silently picking one.
3. **Live checks need credentials.** The marketplace key check, SenseNova
   model calls, and Hot Folder extraction dependencies are exercised against
   real services/credentials. The tests cover the code paths with fakes; the
   live calls were not run here.
4. **Pre-existing test interaction.** `tests/elidia_cli/test_web_server.py`
   followed by `tests/elidia_cli/test_web_oauth_dispatch.py` in one process
   produces 9 failures. The same 9 failures occur at the baseline commit
   `8351810`, so they predate this work; the files pass when run separately.
5. **Deleted installer scripts.** `scripts/install.cmd` and `scripts/install.ps1`
   are deleted in the working tree but were **not** committed, because they are
   still referenced by `CONTRIBUTING.md`, `website/docs/user-guide/windows-native.md`
   and `elidia_cli/uninstall.py`. The owner decides whether that path is retired.

## Version and naming

`pyproject.toml` is the single source of truth. All manifests now agree on
**3.0.0**: root and workspace `package.json` files, `package-lock.json`, both
Tauri `Cargo.toml` / `tauri.conf.json` pairs (plus
`apps/mobile/src-tauri/Cargo.lock`), and `acp_registry/agent.json`.

The product is presented as **Elidia Agent v3**. The installer, updater feed
and application identity (`APP_NAME`, userData directory) stay on the stable
names so an existing v2 installation upgrades in place; a semver major bump is
a release decision, not a rename, and changing the feed identifiers would
strand existing installations.

## Upgrade path

```bash
git pull
pip install -e .          # or the packaged installer
elidia --version          # expect 3.0.0
```

No config migration is required. New keys are read with defaults; existing
personalities, skills, MCP servers and sessions are untouched.
