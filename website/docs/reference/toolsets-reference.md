---
sidebar_position: 4
title: "Toolsets Reference"
description: "Reference for Elidia core, composite, platform, and dynamic toolsets"
---

# Toolsets Reference

Toolsets are named bundles of tools that control what the agent can do. They're the primary mechanism for configuring tool availability per platform, per session, or per task.

## How Toolsets Work

Every tool belongs to exactly one toolset. When you enable a toolset, all tools in that bundle become available to the agent. Toolsets come in three kinds:

- **Core** — A single logical group of related tools (e.g., `file` bundles `read_file`, `write_file`, `patch`, `search_files`)
- **Composite** — Combines multiple core toolsets for a common scenario (e.g., `debugging` bundles file, terminal, and web tools)
- **Platform** — A complete tool configuration for a specific deployment context (e.g., `elidia-cli` is the default for interactive CLI sessions)

Elidia defines **60 toolsets** in `toolsets.py` — 35 core (including composite bundles) and 25 platform. Platform toolsets resolve at session start from the core definitions; 33 distinct toolset names have tools registered in the tool registry at runtime (including `browser-cdp` and plugin toolsets such as `spotify`).

## Configuring Toolsets

### Per-session (CLI)

```bash
elidia chat --toolsets web,file,terminal
elidia chat --toolsets debugging        # composite — expands to file + terminal + web
elidia chat --toolsets all              # everything
```

### Per-platform (config.yaml)

```yaml
toolsets:
  - elidia-cli          # default for CLI
  # - elidia-telegram   # override for Telegram gateway
```

### Interactive management

```bash
elidia tools                            # curses UI to enable/disable per platform
```

Or in-session:

```
/tools list
/tools disable browser
/tools enable homeassistant
```

## Core Toolsets

| Toolset | Tools | Purpose |
|---------|-------|---------|
| `aiutils` | `aiutils_account`, `aiutils_corpus`, `aiutils_embed`, `aiutils_estimate`, `aiutils_files`, `aiutils_generate`, `aiutils_generation_get`, `aiutils_messages`, `aiutils_model_catalog`, `aiutils_model_for_task`, `aiutils_model_info`, `aiutils_open_tool`, `aiutils_quantum`, `aiutils_rag_collections`, `aiutils_rag_documents`, `aiutils_rag_ingest`, `aiutils_rag_search`, `aiutils_tool_execute`, `aiutils_tool_genres` | AiUtils Developer API tools — model discovery, generation (image/video/audio/3D), cost estimation, portal-tool execution, embeddings, a unified RAG knowledge base, the user's stored files, account, quantum circuits/annealing, and Anthropic-native messages. Opt-in; gated on `AIUTILS_API_KEY` + the `aiutils_sdk` package (`aiutils_quantum` and `aiutils_messages` need SDK 1.2.0). Billed calls fail closed when the DT balance is insufficient; catalog reads are unbilled. |
| `browser` | `browser_back`, `browser_cdp`, `browser_click`, `browser_console`, `browser_dialog`, `browser_get_images`, `browser_navigate`, `browser_press`, `browser_scroll`, `browser_snapshot`, `browser_type`, `browser_vision`, `web_search` | Core browser automation. Includes `web_search` as a fallback for quick lookups. `browser_cdp` and `browser_dialog` are gated at runtime — registered only when a CDP endpoint is reachable at session start (via `/browser connect`, `browser.cdp_url` config, Browserbase, or Camofox). `browser_dialog` works together with the `pending_dialogs` and `frame_tree` fields that `browser_snapshot` adds when a CDP supervisor is attached. |
| `clarify` | `clarify` | Ask the user a question when the agent needs clarification. |
| `code_execution` | `execute_code` | Run Python scripts that call Elidia tools programmatically. |
| `context_engine` | *(none at definition)* | Runtime tools exposed by the active context engine. The toolset itself is empty; a context-engine plugin registers its tools into it at runtime. |
| `cronjob` | `cronjob` | Schedule and manage recurring tasks. |
| `debugging` | composite (`file` + `terminal` + `web`) | Debug bundle — file, process/terminal, web extract/search. |
| `deep_research` | `research_state`, `research_gate`, `research_personas`, `research_deck`, `research_sources` | Substrate for the autonomous deep-research loop: durable run state (rounds, claims, sources, gaps) that survives interruption, a code-enforced sufficiency floor that outranks the model's own verdict, persona selection, source tracking, and deck analytics computed from the recorded state. The loop itself is agent behaviour taught by the `deep-research` skill. |
| `delegation` | `delegate_task` | Spawn isolated subagent instances for parallel work. |
| `discord` | `discord` | Core Discord text/embed/DM actions (gateway-only). Active on the `elidia-discord` toolset. |
| `discord_admin` | `discord_admin` | Discord moderation (bans, role changes, channel management). Active on the `elidia-discord` toolset; requires the bot to hold the relevant Discord permissions. |
| `feishu_doc` | `feishu_doc_read` | Read Feishu/Lark document content. Used by the Feishu document-comment intelligent-reply handler. |
| `feishu_drive` | `feishu_drive_add_comment`, `feishu_drive_list_comments`, `feishu_drive_list_comment_replies`, `feishu_drive_reply_comment` | Feishu/Lark drive comment operations. Scoped to the comment agent; not exposed on `elidia-cli` or other messaging toolsets. |
| `file` | `patch`, `read_file`, `search_files`, `write_file` | File reading, writing, searching, and editing. |
| `homeassistant` | `ha_call_service`, `ha_get_state`, `ha_list_entities`, `ha_list_services` | Smart home control via Home Assistant. Only available when `HASS_TOKEN` is set. |
| `computer_use` | `computer_use` | Background macOS desktop control via cua-driver — does not steal cursor/focus. Works with any tool-capable model. macOS only; requires `cua-driver` on `$PATH`. |
| `image_gen` | `image_generate` | Text-to-image generation via FAL.ai (with opt-in OpenAI / xAI backends). |
| `video_gen` | `video_generate` | Text-to-video and image-to-video via plugin-registered backends (xAI Grok-Imagine, FAL.ai Veo 3.1 / Pixverse v6 / Kling O3). Pass `image_url` to animate an image; omit it for text-to-video. |
| `kanban` | `kanban_block`, `kanban_comment`, `kanban_complete`, `kanban_create`, `kanban_heartbeat`, `kanban_link`, `kanban_list`, `kanban_show`, `kanban_unblock` | Multi-agent coordination tools. Registered for dispatcher-spawned task workers (`ELIDIA_KANBAN_TASK`) and for profiles that explicitly list the `kanban` toolset by name (the `all`/`*` wildcard does **not** enable it). Workers mark tasks done, block, heartbeat, comment, and create/link follow-up tasks; orchestrator profiles additionally get board-routing tools like list/unblock. |
| `memory` | `memory` | Persistent cross-session memory management. |
| `messaging` | `send_message` | Send messages to other platforms (Telegram, Discord, etc.) from within a session. |
| `moa` | `mixture_of_agents` | Multi-model consensus via Mixture of Agents. |
| `safe` | `image_generate`, `vision_analyze`, `web_extract`, `web_search` (via `includes`) | Read-only research + media generation. No file writes, no terminal, no code execution. |
| `search` | `web_search` | Web search only (without extract). |
| `session_search` | `session_search` | Search past conversation sessions. |
| `skills` | `skill_manage`, `skill_view`, `skills_list` | Skill CRUD and browsing. |
| `spotify` | `spotify_albums`, `spotify_devices`, `spotify_library`, `spotify_playback`, `spotify_playlists`, `spotify_queue`, `spotify_search` | Native Spotify control (playback, queue, search, playlists, albums, library). Registered by the bundled `spotify` plugin. |
| `terminal` | `process`, `terminal` | Shell command execution and background process management. |
| `todo` | `todo` | Task list management within a session. |
| `tts` | `text_to_speech` | Text-to-speech audio generation. |
| `vision` | `vision_analyze` | Image analysis via vision-capable models. |
| `video` | `video_analyze` | Video analysis and understanding tools (opt-in, not in the default toolset — add explicitly via `--toolsets`). |
| `web` | `web_extract`, `web_search` | Web search and page content extraction. |
| `x_search` | `x_search` | Search X (Twitter) posts and threads via xAI's built-in `x_search` Responses tool. Off by default; opt in via `elidia tools`. Schema only registered when xAI credentials (SuperGrok OAuth or `XAI_API_KEY`) are configured. |
| `yuanbao` | `yb_query_group_info`, `yb_query_group_members`, `yb_search_sticker`, `yb_send_dm`, `yb_send_sticker` | Yuanbao DM/group actions and sticker search. Registered only on `elidia-yuanbao`. |

## Platform Toolsets

Platform toolsets define the complete tool configuration for a deployment target. Most messaging platforms use the same set as `elidia-cli`:

| Toolset | Differences from `elidia-cli` |
|---------|-------------------------------|
| `elidia-cli` | Full toolset — the default for interactive CLI sessions. Includes file, terminal, web, browser, memory, skills, vision, image_gen, todo, tts, delegation, code_execution, cronjob, session_search, clarify, and `safe` (read-only) bundles plus the standard messaging tools. |
| `elidia-acp` | Drops `clarify`, `cronjob`, `image_generate`, `send_message`, `text_to_speech`, and all four Home Assistant tools. Focused on coding tasks in IDE context. |
| `elidia-api-server` | Drops `clarify`, `send_message`, and `text_to_speech`. Keeps everything else — suitable for programmatic access where user interaction isn't possible. |
| `elidia-cron` | Same as `elidia-cli`. |
| `elidia-telegram` | Same as `elidia-cli`. |
| `elidia-discord` | Adds `discord` and `discord_admin` on top of `elidia-cli`. |
| `elidia-slack` | Same as `elidia-cli`. |
| `elidia-whatsapp` | Same as `elidia-cli`. |
| `elidia-signal` | Same as `elidia-cli`. |
| `elidia-matrix` | Same as `elidia-cli`. |
| `elidia-mattermost` | Same as `elidia-cli`. |
| `elidia-email` | Same as `elidia-cli`. |
| `elidia-sms` | Same as `elidia-cli`. |
| `elidia-bluebubbles` | Same as `elidia-cli`. |
| `elidia-dingtalk` | Same as `elidia-cli`. |
| `elidia-feishu` | Adds the five `feishu_doc_*` / `feishu_drive_*` tools (only used by the document-comment handler, not the regular chat adapter). |
| `elidia-qqbot` | Same as `elidia-cli`. |
| `elidia-wecom` | Same as `elidia-cli`. |
| `elidia-wecom-callback` | Same as `elidia-cli`. |
| `elidia-weixin` | Same as `elidia-cli`. |
| `elidia-yuanbao` | Adds the five `yb_*` tools (DM/group/sticker) on top of `elidia-cli`. |
| `elidia-homeassistant` | Same as `elidia-cli` (the Home Assistant tools are already present by default and activate when `HASS_TOKEN` is set). |
| `elidia-web-portal` | The portal web UI — a research-capable agent with portal tool recommendation and knowledge. No terminal, file operations, code execution, browser, cron, or home automation. Includes `web_search`, `web_extract`, `vision_analyze`, `image_generate`, `video_generate`, `generate_3d`, `list_media_models`, the five `deep_research` tools, `skills_list`, `skill_view`, `todo`, `memory`, `session_search`, `delegate_task`, `text_to_speech`, `clarify`, and the four portal tools (`portal_tool_catalog`, `portal_tool_open`, `portal_rag_search`, `portal_deck_publish`) — 24 tools in all. |
| `elidia-webhook` | Same as `elidia-cli`. |
| `elidia-gateway` | Internal gateway orchestrator toolset — union of every `elidia-<platform>` toolset; used when the gateway needs to accept any message source. |

## Dynamic Toolsets

### MCP server toolsets

Each configured MCP server generates a `mcp-<server>` toolset at runtime. For example, if you configure a `github` MCP server, a `mcp-github` toolset is created containing all tools that server exposes.

```yaml
# config.yaml
mcp_servers:
  github:
    command: npx
    args: ["-y", "@modelcontextprotocol/server-github"]
```

This creates a `mcp-github` toolset you can reference in `--toolsets` or platform configs.

### Plugin toolsets

Plugins can register their own toolsets via `ctx.register_tool()` during plugin initialization. These appear alongside built-in toolsets and can be enabled/disabled the same way.

### Custom toolsets

Define custom toolsets in `config.yaml` to create project-specific bundles:

```yaml
toolsets:
  - elidia-cli
custom_toolsets:
  data-science:
    - file
    - terminal
    - code_execution
    - web
    - vision
```

### Wildcards

- `all` or `*` — expands to every registered toolset (built-in + dynamic + plugin)

A handful of tools have an additional availability check on top of toolset membership and are **not** turned on by `all`/`*` alone:

- **Capability-gated** tools (browser, `computer_use`, `code_execution`, Feishu, Home Assistant, cronjob) appear only when their backend/credential prerequisite is configured.
- **Workflow-gated** tools — the `kanban` toolset — are deliberately opt-in. `all`/`*` does **not** enable kanban; you must list `kanban` explicitly (or be a dispatcher-spawned worker with `ELIDIA_KANBAN_TASK` set). Kanban tools mutate shared board state, so they stay off by default even under `all`.

## Relationship to `elidia tools`

The `elidia tools` command provides a curses-based UI for toggling individual tools on or off per platform. This operates at the tool level (finer than toolsets) and persists to `config.yaml`. Disabled tools are filtered out even if their toolset is enabled.

See also: [Tools Reference](./tools-reference.md) for the complete list of individual tools and their parameters.
