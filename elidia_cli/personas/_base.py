"""Persona definition helper and validation shared by every built-in persona.

A persona is a small, self-contained module: one file under ``builtin/`` holding
a single ``PERSONA`` constant. Keeping them separate means adding a profession
is one new file plus one import, not an edit to a 500-line dict — and it makes
each prompt reviewable on its own.

The dict shape stays compatible with the two consumers that already exist:

* ``cli.py::_resolve_personality_prompt`` reads ``system_prompt``, ``tone`` and
  ``style``;
* ``/personality`` prints ``description`` in a fixed-width listing.

Everything else (``title``, ``category``, ``inputs``, ``outputs``, ``skills``)
is catalogue metadata for the desktop/web UI. It never reaches the model, so a
persona cannot smuggle behaviour in through a UI field.
"""

from __future__ import annotations

import logging
import re
from typing import Any, Dict, Iterable, List

logger = logging.getLogger(__name__)

# `/personality` prints `{name:<12} - {description}`; a longer description wraps
# and breaks the column.
MAX_DESCRIPTION_LEN = 80

# Keys are typed after /personality, so they stay short and typeable.
_KEY_RE = re.compile(r"^[a-z][a-z0-9_]{0,31}$")

REQUIRED_STRINGS = ("title", "description", "category", "tone", "system_prompt")


def persona(
    *,
    key: str,
    title: str,
    description: str,
    category: str,
    tone: str,
    system_prompt: str,
    style: str = "",
    inputs: Iterable[str] = (),
    outputs: Iterable[str] = (),
    skills: Iterable[str] = (),
) -> Dict[str, Any]:
    """Build one persona dict, rejecting anything the consumers cannot use.

    Validation is deliberately strict and runs at import time: a malformed
    persona should fail a test run, not silently ship as an empty overlay.
    """
    logger.debug("Entered into persona: key=%s", key)

    if not _KEY_RE.match(key or ""):
        raise ValueError(f"persona key {key!r} must be lowercase letters, digits or underscores")

    if not str(description or "").strip():
        raise ValueError(f"persona {key!r} has no description")

    if len(description) > MAX_DESCRIPTION_LEN:
        raise ValueError(
            f"persona {key!r} description is {len(description)} chars (max {MAX_DESCRIPTION_LEN})"
        )

    if not str(system_prompt or "").strip():
        raise ValueError(f"persona {key!r} has no system_prompt")

    for field in REQUIRED_STRINGS:
        value = locals()[field]
        if not str(value or "").strip():
            raise ValueError(f"persona {key!r} has no {field}")

    entry: Dict[str, Any] = {
        "description": description,
        "system_prompt": system_prompt,
        "tone": tone,
        "title": title,
        "category": category,
        "inputs": _clean_list(inputs),
        "outputs": _clean_list(outputs),
        "skills": _clean_list(skills),
    }

    if style:
        entry["style"] = style

    return entry


def _clean_list(values: Iterable[str]) -> List[str]:
    """Deduplicate while preserving author order; drop blanks."""
    seen = set()
    cleaned: List[str] = []

    for value in values:
        text = str(value or "").strip()

        if text and text not in seen:
            seen.add(text)
            cleaned.append(text)

    return cleaned


def catalogue_entry(key: str, spec: Dict[str, Any], *, builtin: bool = True) -> Dict[str, Any]:
    """Public, prompt-free view of a persona for the UI and the HTTP API."""
    return {
        "name": key,
        "title": str(spec.get("title") or key.replace("_", " ").title()),
        "description": str(spec.get("description") or ""),
        "category": str(spec.get("category") or ("custom" if not builtin else "general")),
        "tone": str(spec.get("tone") or ""),
        "style": str(spec.get("style") or ""),
        "inputs": list(spec.get("inputs") or []),
        "outputs": list(spec.get("outputs") or []),
        "skills": list(spec.get("skills") or []),
        "builtin": builtin,
    }
