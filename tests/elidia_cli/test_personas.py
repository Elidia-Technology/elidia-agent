"""Tests for the built-in persona catalogue (B11).

/personality shipped with an empty preset map, so it listed nothing until a user
hand-wrote config. These cover the things that matter: the built-ins are
well-formed for the consumer in cli.py, the professional catalogue exposes
honest input/output metadata without leaking prompts, and a user's own persona
is never silently replaced by a shipped one.
"""

import pytest

from elidia_cli.personas import (
    BUILTIN_PERSONALITIES,
    catalogue_categories,
    merge_personalities,
    persona_catalogue,
)

# The ten ported from backend/app/elidia/domain_personas.py. They must stay
# present: a persona that exists on the Portal but not in the CLI is a
# cross-surface inconsistency.
PORTAL_PERSONAS = {
    "legal", "medical", "creative", "business", "student",
    "engineering", "research_scientist", "writer", "trader", "musician",
}

# The professional set the v3 directive asked for. Names are the stable API —
# clients select a persona by name, so renaming one breaks them.
PROFESSIONAL_PERSONAS = {
    "accountant", "sales", "marketing_manager", "seo_specialist",
    "hr_manager", "customer_support", "project_manager", "data_analyst",
    "product_manager", "operations_manager",
}


class TestBuiltins:
    def test_keeps_the_portal_persona_set(self):
        """Same names as backend/app/elidia/domain_personas.py, so a persona
        behaves consistently across Portal and CLI."""
        assert PORTAL_PERSONAS <= set(BUILTIN_PERSONALITIES)

    def test_ships_the_professional_catalogue(self):
        assert PROFESSIONAL_PERSONAS <= set(BUILTIN_PERSONALITIES)

    @pytest.mark.parametrize("name", sorted(BUILTIN_PERSONALITIES))
    def test_each_has_the_fields_cli_reads(self, name):
        """_resolve_personality_prompt reads system_prompt/tone/style; the
        listing reads description. A missing system_prompt would set an empty
        overlay and silently do nothing."""
        persona = BUILTIN_PERSONALITIES[name]
        assert persona["system_prompt"].strip(), f"{name} has no system_prompt"
        assert persona["description"].strip(), f"{name} has no description"

    @pytest.mark.parametrize("name", sorted(BUILTIN_PERSONALITIES))
    def test_description_fits_the_fixed_width_listing(self, name):
        """/personality prints `{name:<12} - {description}`; long text wraps
        and breaks the column."""
        assert len(BUILTIN_PERSONALITIES[name]["description"]) <= 80

    @pytest.mark.parametrize("name", sorted(BUILTIN_PERSONALITIES))
    def test_key_is_typeable_as_a_command_argument(self, name):
        """The key is what the user types after /personality."""
        assert name == name.lower()
        assert " " not in name

    def test_resolves_through_the_cli_helper_shape(self):
        """Mirrors _resolve_personality_prompt so a shape change is caught here
        rather than at runtime."""
        def resolve(value):
            if isinstance(value, dict):
                parts = [value.get("system_prompt", "")]
                if value.get("tone"):
                    parts.append(f'Tone: {value["tone"]}')
                if value.get("style"):
                    parts.append(f'Style: {value["style"]}')
                return "\n".join(p for p in parts if p)
            return str(value)

        for name, persona in BUILTIN_PERSONALITIES.items():
            prompt = resolve(persona)
            assert prompt.strip(), f"{name} resolved to an empty prompt"
            assert "Tone:" in prompt or "tone" not in persona


class TestMerge:
    def test_returns_builtins_when_user_has_none(self):
        assert merge_personalities({}) == BUILTIN_PERSONALITIES
        assert merge_personalities(None) == BUILTIN_PERSONALITIES

    def test_user_entry_wins_on_a_name_collision(self):
        """Upgrading must not overwrite a persona the user wrote themselves."""
        merged = merge_personalities({"legal": "my own legal persona"})
        assert merged["legal"] == "my own legal persona"

    def test_user_additions_are_kept_alongside_builtins(self):
        merged = merge_personalities({"pirate": "Arr."})
        assert merged["pirate"] == "Arr."
        assert "legal" in merged

    def test_does_not_mutate_the_builtins(self):
        """A merged copy leaking back into the module would let one session's
        config bleed into the next."""
        before = dict(BUILTIN_PERSONALITIES)
        merge_personalities({"legal": "override", "new": "x"})
        assert BUILTIN_PERSONALITIES == before


class TestCatalogue:
    """The UI-facing view: metadata only, never the prompt."""

    def test_every_persona_declares_inputs_and_outputs(self):
        """A professional persona without stated inputs or deliverables is just
        a tone preset; the catalogue promises more than that."""
        for name, persona in BUILTIN_PERSONALITIES.items():
            assert persona["inputs"], f"{name} declares no inputs"
            assert persona["outputs"], f"{name} declares no outputs"
            assert persona["title"].strip(), f"{name} has no title"
            assert persona["category"].strip(), f"{name} has no category"

    def test_catalogue_never_exposes_the_system_prompt(self):
        for entry in persona_catalogue():
            assert "system_prompt" not in entry

    def test_catalogue_covers_every_builtin(self):
        names = {entry["name"] for entry in persona_catalogue()}
        assert names == set(BUILTIN_PERSONALITIES)

    def test_every_persona_skill_is_a_real_skill_name(self):
        """`skills` names real installed skill packages as hints. A name that
        matches no SKILL.md is a broken reference the UI would show as real."""
        from pathlib import Path

        from agent.skill_utils import is_excluded_skill_path, parse_frontmatter

        repo_root = Path(__file__).resolve().parents[2]
        names = set()
        for base in ("skills", "optional-skills"):
            for skill_md in (repo_root / base).rglob("SKILL.md"):
                if is_excluded_skill_path(skill_md):
                    continue
                frontmatter, _body = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
                if frontmatter.get("name"):
                    names.add(str(frontmatter["name"]))

        assert names, "no skills found under skills/ or optional-skills/"
        for persona_name, persona in BUILTIN_PERSONALITIES.items():
            for skill in persona.get("skills") or []:
                assert skill in names, (
                    f"persona {persona_name!r} lists skill {skill!r}, "
                    "which matches no SKILL.md frontmatter name"
                )

    def test_user_personas_appear_as_custom(self):
        catalogue = persona_catalogue({"pirate": {"description": "Arr."}})
        row = next(entry for entry in catalogue if entry["name"] == "pirate")
        assert row["builtin"] is False
        assert row["category"] == "custom"

    def test_user_override_of_a_builtin_does_not_duplicate_its_row(self):
        """Selecting the name resolves to the user's prompt; the catalogue must
        list it once *and* describe the prompt that actually applies."""
        catalogue = persona_catalogue({"legal": {"description": "my own legal persona"}})
        rows = [entry for entry in catalogue if entry["name"] == "legal"]
        assert len(rows) == 1
        assert rows[0]["builtin"] is False
        assert rows[0]["category"] == "custom"

    def test_personality_preset_never_replaces_a_builtin_row(self):
        """Bare strings are /personality presets, not personas. A preset named
        like a built-in must leave the catalogue untouched."""
        catalogue = persona_catalogue({"creative": "You are a creative assistant."})
        rows = [entry for entry in catalogue if entry["name"] == "creative"]
        assert len(rows) == 1
        assert rows[0]["builtin"] is True
        assert rows[0]["title"] == "Creative Director"
        assert len(catalogue) == len(BUILTIN_PERSONALITIES)

    def test_categories_are_ordered_and_non_empty(self):
        catalogue = persona_catalogue()
        categories = [entry["id"] for entry in catalogue_categories(catalogue)]
        assert categories
        assert len(categories) == len(set(categories))
        present = {entry["category"] for entry in catalogue}
        assert set(categories) == present


class TestSelectionStaysWithTheUser:
    """The portal pairs its persona map with an LLM classifier that picks one
    from the message. That is deliberately not ported: /personality is an
    explicit choice, and nothing here inspects user text."""

    def test_module_exposes_no_classifier(self):
        import elidia_cli.personas as personas

        exported = {n for n in dir(personas) if not n.startswith("_")}
        for banned in ("classify", "detect", "infer_persona", "PERSONA_CLASSIFIER_PROMPT"):
            assert banned not in exported

    def test_module_imports_no_regex_engine(self):
        import ast
        import inspect

        import elidia_cli.personas as personas

        tree = ast.parse(inspect.getsource(personas))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        assert "re" not in imported
