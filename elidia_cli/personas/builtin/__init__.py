"""Built-in persona modules, assembled into one registry.

Each module owns one domain and exports ``PERSONAS`` — a dict of
``name -> persona dict``. Adding a profession means adding it to the module for
its domain (or creating a new domain module and importing it here); nothing
else in the codebase needs to change.

Duplicate keys are rejected at import time: a collision between two modules
would silently make one persona unreachable depending on import order.
"""

from __future__ import annotations

from typing import Any, Dict, List

from elidia_cli.personas.builtin import (
    advertising,
    ai,
    astrology,
    audio,
    business,
    career,
    creative,
    education,
    electronics,
    engineering,
    filmmaking,
    finance,
    gaming,
    legal,
    marketing,
    medical,
    research,
    security,
    space,
    system,
    technology,
)

_MODULES = (
    legal,
    ai,
    medical,
    business,
    finance,
    marketing,
    technology,
    research,
    creative,
    education,
    filmmaking,
    advertising,
    audio,
    career,
    engineering,
    gaming,
    electronics,
    space,
    astrology,
    system,
    security,
)

# Display order for the desktop/web catalogue. Unknown categories sort last.
CATEGORY_ORDER: List[str] = [
    "finance",
    "business",
    "operations",
    "marketing",
    "legal",
    "medical",
    "research",
    "space",
    "astrology",
    "technology",
    "system",
    "security",
    "creative",
    "media",
    "gaming",
    "education",
    "support",
    "general",
    "custom",
]

CATEGORY_LABELS: Dict[str, str] = {
    "finance": "Finance & Accounting",
    "business": "Business & Product",
    "operations": "Operations & People",
    "marketing": "Marketing & Growth",
    "legal": "Legal",
    "medical": "Medical & Clinical",
    "research": "Research",
    "space": "Space & Astronomy",
    "astrology": "Astrology & Historical Systems",
    "technology": "Engineering & Data",
    "system": "Systems & IT",
    "security": "Security & Forensics",
    "creative": "Creative & Media",
    "media": "Film & Advertising",
    "gaming": "Game Development",
    "education": "Education",
    "support": "Customer Support",
    "general": "General",
    "custom": "Your personas",
}


def _assemble() -> Dict[str, Dict[str, Any]]:
    assembled: Dict[str, Dict[str, Any]] = {}
    origin: Dict[str, str] = {}

    for module in _MODULES:
        for key, spec in module.PERSONAS.items():
            if key in assembled:
                raise ValueError(
                    f"persona {key!r} is defined in both "
                    f"{origin[key]} and {module.__name__}"
                )
            assembled[key] = spec
            origin[key] = module.__name__

    return assembled


BUILTIN_PERSONALITIES: Dict[str, Dict[str, Any]] = _assemble()
