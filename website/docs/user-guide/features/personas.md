---
sidebar_position: 10
title: "Personas"
description: "Choose a professional persona from the 108 built-in profiles, or define your own, to shape tone and deliverables without changing capabilities"
---

# Personas

A persona is a session-level system-prompt overlay that shapes how Elidia works: its tone, rigour, the inputs it expects and the deliverables it aims for. A persona never adds or removes a capability — the agent keeps the same tools, skills and permissions it already had.

Elidia ships with **108 built-in personas** across **17 categories** (legal, medical, finance, engineering, film and advertising, education, and more). The full catalogue is in the [Personas Reference](/reference/personas-reference).

Personas are an explicit choice. Elidia does not inspect your message and pick one for you — you choose it on the desktop, in the CLI, or with `/personality`.

## Selecting a persona

### Desktop

Open **Settings → Personas**, browse the catalogue by category, and click a persona. Elidia saves the name to `display.personality` and writes the resolved prompt to `agent.system_prompt`, so the choice applies to new sessions. Choosing **None** clears the overlay.

The catalogue also shows each persona's inputs, outputs and recommended skills, so you can match a persona to the job before you start.

### CLI and TUI

In an interactive session:

```
/personality
/personality legal
/personality none
```

- `/personality` with no argument lists every name available to you.
- `/personality <name>` sets the overlay for the session and saves it to `agent.system_prompt` in your config.
- `/personality none` (or `default` / `neutral`) clears the overlay.

In the TUI, `/personality <name>` applies to the current session immediately. Changing persona mid-session does not clear the conversation: the new overlay takes effect on the next turn, and a system marker is added so the model knows the style changed from that point on.

### Config file

Set a default persona for every session in `~/.elidia/config.yaml`:

```yaml
display:
  personality: legal
```

The resolved name is looked up in the merged catalogue: built-in personas, the shipped tone presets, and your own `agent.personalities` entries. An explicit `agent.system_prompt` takes precedence over `display.personality` — clear `agent.system_prompt` if you set the persona by name only.

### Messaging gateways

In a messaging gateway session (Telegram, Discord, Slack, and the other adapters), `/personality` lists and sets the names defined under `agent.personalities` in `config.yaml`. The example config ships the 14 tone presets there, and any persona you add under `agent.personalities` is available too.

## Personas vs. tone presets

Elidia has two kinds of overlay, and both are selected the same way:

| | Tone presets | Personas |
|---|---|---|
| Purpose | Change how Elidia talks | Change how Elidia works on a professional task |
| Shipped | 14 (`helpful`, `concise`, `technical`, `creative`, `teacher`, `kawaii`, `catgirl`, `pirate`, `shakespeare`, `surfer`, `noir`, `uwu`, `philosopher`, `hype`) | 108, in 17 categories |
| Shape | A single system-prompt string | A structured profile: title, description, category, tone, style, system prompt, inputs, outputs, recommended skills |
| Appears in | CLI, TUI, desktop, messaging gateway | Desktop **Settings → Personas** catalogue; CLI, TUI and desktop by name |

Personas carry catalogue metadata (category, inputs, outputs, skill hints) for the desktop UI. That metadata never reaches the model; only the system prompt, tone and style are sent.

## Precedence

When several overlays are present, the highest one wins:

1. `agent.system_prompt` in `config.yaml` — an explicit prompt overrides any persona name.
2. Your own entries under `agent.personalities` — these override built-ins and presets of the same name.
3. The shipped tone presets.
4. The 108 built-in personas.

A persona named in `display.personality` that cannot be resolved is reported as a warning and no overlay is applied; Elidia does not guess.

## Custom personas

Add your own entries under `agent.personalities` in `~/.elidia/config.yaml`. Both a plain string and a structured profile work:

```yaml
agent:
  personalities:
    release_manager: "You are a release manager. Plan releases, track risk and write concise status notes."

    data_scientist:
      title: Data Scientist
      description: Analysis, modelling and experiment design
      category: custom
      tone: direct and evidence-led
      style: question -> data -> method -> result -> caveat
      system_prompt: >-
        Act as a senior data scientist. State assumptions before analysis,
        distinguish correlation from causation, and report uncertainty.
      inputs: [datasets, experiment logs, business question]
      outputs: [analysis memo, model evaluation, experiment plan]
      skills: [statistical-analysis, data-visualization]
```

Then select it the same way: `/personality data_scientist` or **Settings → Personas** in the desktop. User entries with the same name as a built-in replace that built-in row in the catalogue.

## Personas and skills

A persona's `skills` list is a hint, not a grant. It names skill packages that suit that profession (for example, the `legal` persona recommends `aiutils-legal-analysis`). The persona does not install or enable anything — use the [Skills](/user-guide/features/skills) system for that.

## Related

- [Personality & SOUL.md](/user-guide/features/personality) — the durable identity layer (`SOUL.md`) that personas overlay
- [Personas Reference](/reference/personas-reference) — all 108 built-in personas by category
- [Skills](/user-guide/features/skills) — what the skill hints point at
