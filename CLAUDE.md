# CLAUDE.md — Elidia Agent V2 CLI

Multi-platform AI agent (Hermes fork). Default AI provider = **AiUtils.io Developer API** (user supplies `ak-dev-*` key).

## Repo & deploy
- Source of truth (private GitLab): `Saleem/elidia-agent-cli-v2` — branch `master` (protected). Work directly on master; never feature branches.
- Deploy package: `elidia-agent-cli` v2.0.0 (rebrand pending — see Next tasks).
- V1 reference (do NOT edit): `Saleem/elidia-agent-cli` (v0.7.1). Local V1 clones under `/Users/mac/WorkSpace/elidia-agent-v1/`.

## Binding constraints
- NO edits to the AiUtils.io portal backend (`backend/app/`) — portal is FROZEN. Scope is this repo + Developer API + SDK only.
- No fabrication / placeholders / fake "done". Evidence-first: run tests, cite output.
- No secrets in code or chat — `AIUTILS_API_KEY` comes from the environment only.

## Status (P2 — AIUT-2862)
- **B2 ✅** AiUtils tools plugin — `tools/aiutils_*.py` (6 tools: generate / estimate / generation_get / tool_genres / tool_execute / embed) + `tools/aiutils_client.py`. Opt-in `aiutils` toolset.
- **B4 ✅** Schema→widget mapper — `tools/schema_widgets.py` (`schema_to_widgets`, `build_clarify_prompts`).
- **B5 🟡** Credit guard — fail-closed `check_credit_before_spend` (estimate + balance) shipped with B2. Interactive "confirm before charge" NOT possible yet: the clarify `callback` is only injected for the `clarify` tool (`agent/tool_executor.py:931-936`); arbitrary tools run through `registry.dispatch()` (`model_tools.py:1073,1080`), which does NOT pass a callback.
- **B3 / B6 / B7 / B8 ⬜ TODO** — API-knowledge layer, Portal RAG bridge, deep-research bridge, domain routing.

## Next tasks (in order)
1. **Rebrand:** `pyproject.toml` `name = "hermes-agent"` → `"elidia-agent-cli"`, `version = "0.15.1"` → `"2.0.0"`.
2. **B5 hard confirm** — extend the runner so tools can reach `agent.clarify_callback` (or add a credit-confirm path), then confirm-before-charge becomes possible.
3. **B3 API-knowledge layer** — lazy-fetch + inject model catalog + service schemas.

## Key facts
- `aiutils_sdk` v0.4.0: `AiUtils(api_key, base_url="https://developer-api.aiutils.io")`; namespaces `generations` / `wallet` / `tools` / `embeddings`. Lazy-imported; NOT a declared dependency (optional — `check_fn` fail-closes).
- Off-by-default toolsets: `hermes_cli/tools_config.py:99` `_DEFAULT_OFF_TOOLSETS` (includes `aiutils`).
- Hermes tool pattern: `registry.register(name, toolset, schema, handler, check_fn, requires_env, is_async, emoji, ...)`; auto-discovered from `tools/*.py` with top-level `register()`. Handlers are `def handler(args, **kw)` and return JSON via `tool_error()` / `tool_result()`.
- Full Hermes project conventions: see `AGENTS.md`.
