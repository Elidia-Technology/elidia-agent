"""
Built-in persona catalogue and resolution.

A persona is an overlay on top of the agent: it shapes tone, rigour and the
deliverables it aims for, without granting or removing any capability. The
agent already has filesystem, shell and web access; a persona must not pretend
otherwise, and it must not silently reframe the session.

**Selection stays with the user.** The portal pairs its persona map with an LLM
classifier that picks one from the message; that is deliberately not ported.
``/personality`` and the desktop catalogue are explicit choices. Nothing here
inspects user text.

Layout
------
``builtin/`` holds one module per domain (legal, medical, business, finance,
marketing, technology, research, creative, education). Each module exports
``PERSONAS``; ``builtin/__init__.py`` assembles them and rejects duplicate
keys. Adding a profession is one new file plus one import.

Shape
-----
Each persona is a dict carrying the fields ``cli.py::_resolve_personality_prompt``
reads (``system_prompt``, ``tone``, ``style``), the ``description`` the
``/personality`` listing prints, and catalogue metadata (``title``,
``category``, ``inputs``, ``outputs``, ``skills``) for the desktop/web UI.
``skills`` names real installed skill packages as hints — it grants nothing by
itself.

User config wins: entries under ``agent.personalities`` override these by name.
"""

from __future__ import annotations

import logging
from typing import Any, Dict, Iterable, List, Optional

from elidia_cli.personas._base import catalogue_entry
from elidia_cli.personas.builtin import BUILTIN_PERSONALITIES, CATEGORY_LABELS, CATEGORY_ORDER

logger = logging.getLogger(__name__)

__all__ = [
    "BUILTIN_PERSONALITIES",
    "CATEGORY_LABELS",
    "CATEGORY_ORDER",
    "catalogue_categories",
    "merge_personalities",
    "persona_catalogue",
]


def merge_personalities(user_personalities: Dict[str, Any] | None) -> Dict[str, Any]:
    """Return the built-ins overlaid with the user's own entries.

    The user's config wins on a name collision — someone who has written their
    own "legal" persona keeps it, and an upgrade that ships a new built-in of
    the same name must not silently replace their work.
    """
    logger.debug(
        "Entered into merge_personalities: user_count=%d",
        len(user_personalities or {}),
    )
    merged: Dict[str, Any] = dict(BUILTIN_PERSONALITIES)
    if user_personalities:
        merged.update(user_personalities)
    return merged


def _category_rank(category: str) -> int:
    try:
        return CATEGORY_ORDER.index(category)
    except ValueError:
        return len(CATEGORY_ORDER)


def persona_catalogue(user_personalities: Dict[str, Any] | None = None) -> List[Dict[str, Any]]:
    """Prompt-free catalogue for the UI: built-ins plus the user's own.

    The ``system_prompt`` is deliberately excluded — a UI never needs to render
    it, and keeping it out of the payload means the catalogue cannot be used to
    read someone's custom prompt from another surface.

    A user entry that shares a built-in's name **replaces** that row, because it
    replaces the prompt ``merge_personalities`` resolves. Listing the built-in's
    title and description there would describe behaviour the name no longer
    produces.
    """
    logger.debug(
        "Entered into persona_catalogue: user_count=%d",
        len(user_personalities or {}),
    )

    rows: Dict[str, Dict[str, Any]] = {
        key: catalogue_entry(key, spec, builtin=True) for key, spec in BUILTIN_PERSONALITIES.items()
    }

    for key, spec in (user_personalities or {}).items():
        name = str(key or "").strip().lower()
        if not name:
            continue
        if isinstance(spec, dict):
            rows[name] = catalogue_entry(name, spec, builtin=False)
        else:
            rows[name] = catalogue_entry(
                name,
                {
                    "title": name.replace("_", " ").title(),
                    "description": str(spec or "").strip()[:80],
                    "category": "custom",
                },
                builtin=False,
            )

    entries = sorted(
        rows.values(), key=lambda item: (_category_rank(item["category"]), item["title"].lower(), item["name"])
    )

    return entries


def catalogue_categories(personas: Optional[Iterable[Dict[str, Any]]] = None) -> List[Dict[str, str]]:
    """Categories that actually have at least one persona, in display order."""
    present = {item["category"] for item in (personas if personas is not None else persona_catalogue())}
    return [
        {"id": category, "label": CATEGORY_LABELS.get(category, category.title())}
        for category in sorted(present, key=_category_rank)
    ]
