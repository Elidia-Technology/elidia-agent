#!/usr/bin/env python3
"""Generate the personas reference page from the built-in persona catalogue.

Reads ``elidia_cli/personas/builtin/`` through the same ``BUILTIN_PERSONALITIES``
map the CLI and desktop use, and writes
``website/docs/reference/personas-reference.md`` grouped by category.

Run from the repository root:

    python website/scripts/generate-persona-docs.py

The page is guarded by ``tests/website/test_generate_persona_docs.py`` so a
persona change that forgets to regenerate fails the suite.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parent.parent.parent
OUT = REPO / "website" / "docs" / "reference" / "personas-reference.md"

# Allow running as a plain script without an installed package.
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from elidia_cli.personas import BUILTIN_PERSONALITIES, CATEGORY_LABELS, CATEGORY_ORDER  # noqa: E402


def _cell(value: Any) -> str:
    """Make a value safe for a Markdown table cell (escape pipes, collapse newlines)."""
    text = ", ".join(str(v) for v in value) if isinstance(value, (list, tuple)) else str(value or "")
    text = " ".join(text.split())
    return text.replace("|", "\\|")


def _category_rank(category: str) -> int:
    try:
        return CATEGORY_ORDER.index(category)
    except ValueError:
        return len(CATEGORY_ORDER)


def build_personas_reference(personas: dict[str, dict[str, Any]]) -> str:
    by_category: dict[str, list[tuple[str, dict[str, Any]]]] = {}
    for key, spec in personas.items():
        by_category.setdefault(str(spec.get("category") or "general"), []).append((key, spec))

    categories = sorted(by_category, key=_category_rank)
    lines: list[str] = [
        "---",
        "sidebar_position: 10",
        'title: "Personas Reference"',
        f'description: "All {len(personas)} built-in personas in Elidia Agent, grouped by {len(categories)} categories"',
        "---",
        "",
        "{/* This page is auto-generated from elidia_cli/personas/builtin/ by website/scripts/generate-persona-docs.py. Edit the persona modules, not this page. */}",
        "",
        "# Personas Reference",
        "",
        f"Elidia Agent ships with **{len(personas)} built-in personas** across **{len(categories)} categories**. "
        "A persona is a session-level system-prompt overlay: it shapes tone, rigour and the deliverables the agent "
        "aims for, without adding or removing any capability. Personas are an explicit choice — Elidia never picks "
        "one by inspecting your message.",
        "",
        "See [Personas](/user-guide/features/personas) for how to select a persona on the desktop and in the CLI, "
        "how personas differ from the shipped tone presets, and how to define your own.",
        "",
        "| Category | Personas |",
        "|----------|----------|",
    ]
    for category in categories:
        label = CATEGORY_LABELS.get(category, category.replace("_", " ").title())
        anchor = label.lower().replace(" & ", "--").replace(" ", "-")
        lines.append(f"| [{label}](#{anchor}) | {len(by_category[category])} |")
    lines.append("")

    for category in categories:
        label = CATEGORY_LABELS.get(category, category.replace("_", " ").title())
        entries = sorted(by_category[category], key=lambda e: (str(e[1].get("title") or e[0]).lower(), e[0]))
        lines.append(f"## {label}")
        lines.append("")
        lines.append(f"`{category}` — {len(entries)} personas")
        lines.append("")
        lines.append("| Persona | Title | Description | Inputs | Outputs | Skills |")
        lines.append("|---------|-------|-------------|--------|---------|--------|")
        for key, spec in entries:
            lines.append(
                "| `{key}` | {title} | {desc} | {inputs} | {outputs} | {skills} |".format(
                    key=key,
                    title=_cell(spec.get("title")),
                    desc=_cell(spec.get("description")),
                    inputs=_cell(spec.get("inputs")),
                    outputs=_cell(spec.get("outputs")),
                    skills=_cell(spec.get("skills")),
                )
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    content = build_personas_reference(BUILTIN_PERSONALITIES)
    OUT.write_text(content, encoding="utf-8")
    print(f"Wrote {OUT} ({len(BUILTIN_PERSONALITIES)} personas)")


if __name__ == "__main__":
    main()
