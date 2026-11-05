---
name: humanizer
description: "Humanize AI-written text with `blader/humanizer` — make machine-written prose read more naturally by reducing AI-typical phrasing, repetition, and over-formality, while preserving meaning, facts, and the author's voice. Use when the user wants to reduce the AI-sounding quality of a piece of writing they wrote with AI. Off-by-default: enable by installing `humanizer`."
version: 1.0.0
author: Elidia Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [Writing, Humanizer, Style, Content, Editing]
    homepage: https://github.com/blader/humanizer
    related_skills: []
prerequisites:
  commands: [python3, pip]
---

# Humanizer

**blader/humanizer** — a Python library (~64k stars, MIT) that rewrites
AI-generated text so it reads more like it was written by a human: it softens
AI-typical idioms, breaks mechanical sentence structures, and restores natural
rhythm and variety — without changing the facts, meaning, or the author's
intent.

## When to Use

Use this skill when the user asks to make AI-written content feel less
"AI-sounding" — blog posts, emails, reports, descriptions, marketing copy,
academic-style writing — while keeping the substance intact.

## Prerequisites

```bash
pip install humanizer
```

Confirm it is available before use:

```bash
python3 -c "import humanizer; print(humanizer.__version__)"
```

## Core usage

```python
from humanizer import humanize

original = "As an AI language model, I am ..."
rewritten = humanize(original)
print(rewritten)
```

- Pass the text; get back a humanized version.
- Process in paragraphs for long documents so structure is preserved.
- Review the output — humanization is stylistic, never a licence to change
  facts or fabricate content.

## Scope notes

- **Meaning preservation:** humanization must not alter facts, dates, names,
  numbers, quotations, or the author's argument. Always keep the substance; if a
  pass changes meaning, revert that pass.
- **No fabrication:** this is a style transform, not a content generator. Never
  use it to invent content that was not there.
- **Author's voice:** retain the intended register and tone; do not flatten a
  deliberately formal or technical piece into casual prose.
- **Off-by-default:** the user must install the library first; the skill only
  documents and guides its use. It is an Elidia skill only — no portal/DC
  integration, no hosted service.

## Related

- Elidia's writing/generation tools — for the content itself before humanizing.
