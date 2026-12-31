"""Guard: the committed personas reference page matches the generator output.

``website/scripts/generate-persona-docs.py`` renders every built-in persona from
``elidia_cli/personas/builtin/`` into
``website/docs/reference/personas-reference.md``. This test fails when a persona
module changes and the page was not regenerated, so the published catalogue
never drifts from the code.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "website" / "scripts" / "generate-persona-docs.py"
PAGE = REPO_ROOT / "website" / "docs" / "reference" / "personas-reference.md"


def _load_generator():
    spec = importlib.util.spec_from_file_location("generate_persona_docs", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_committed_personas_reference_matches_generator():
    mod = _load_generator()
    produced = mod.build_personas_reference(mod.BUILTIN_PERSONALITIES)
    assert PAGE.is_file(), "run `python website/scripts/generate-persona-docs.py`"
    assert PAGE.read_text(encoding="utf-8") == produced, (
        "personas-reference.md is out of date; run "
        "`python website/scripts/generate-persona-docs.py`"
    )


def test_personas_reference_lists_every_builtin_persona_and_category():
    mod = _load_generator()
    personas = mod.BUILTIN_PERSONALITIES
    categories = {spec["category"] for spec in personas.values()}
    produced = mod.build_personas_reference(personas)
    assert f"**{len(personas)} built-in personas** across **{len(categories)} categories**" in produced
    for key in personas:
        assert f"| `{key}` |" in produced
