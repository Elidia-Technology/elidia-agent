"""Tests for elidia_cli/orchestration.py — the unified run plan.

The plan is the single answer to "what will this run use?". These tests pin
each of the four resolutions it unifies (persona, skills, MCP/toolsets,
provider/model) plus the two properties the rest of the system depends on:

* the plan never carries a secret or a raw base URL into its public form;
* a misconfiguration is reported as a warning, not raised, so the UI can show
  what is wrong instead of failing to load.
"""

import pytest

from elidia_cli import orchestration


def _write_skill(root, name, *, category="demo", extra="", description=None):
    skill_dir = root / category / name
    skill_dir.mkdir(parents=True, exist_ok=True)
    (skill_dir / "SKILL.md").write_text(
        "---\n"
        f"name: {name}\n"
        f"description: {description or f'Description for {name}.'}\n"
        f"{extra}"
        "---\n\n"
        f"# {name}\n\nBody line.\n",
        encoding="utf-8",
    )
    return skill_dir


@pytest.fixture
def isolated_skills(tmp_path, monkeypatch):
    import tools.skills_tool as skills_tool

    root = tmp_path / "skills"
    root.mkdir()
    monkeypatch.setattr(skills_tool, "SKILLS_DIR", root)
    monkeypatch.setattr("agent.skill_utils.get_external_skills_dirs", lambda: [])
    monkeypatch.delenv("ELIDIA_TUI_SKILLS", raising=False)
    return root


class TestPromptHelpers:
    def test_prompt_text_strips_strings(self):
        assert orchestration.prompt_text("  hello  ") == "hello"

    def test_prompt_text_joins_lists(self):
        assert orchestration.prompt_text([" a ", "", "b"]) == "a\nb"

    def test_prompt_text_handles_none(self):
        assert orchestration.prompt_text(None) == ""

    def test_render_persona_prompt_from_dict(self):
        rendered = orchestration.render_persona_prompt(
            {"system_prompt": "Be careful.", "tone": "precise", "style": "show work"}
        )

        assert rendered == "Be careful.\nTone: precise\nStyle: show work"

    def test_render_persona_prompt_from_string(self):
        assert orchestration.render_persona_prompt("Be brief.") == "Be brief."


class TestResolvePersona:
    def test_explicit_config_prompt_wins_over_personality(self):
        persona = orchestration.resolve_persona(
            {
                "agent": {"system_prompt": "  Custom instructions.  "},
                "display": {"personality": "accountant"},
            }
        )

        assert persona["source"] == "config_prompt"
        assert persona["applied"] is True
        assert persona["prompt"] == "Custom instructions."

    def test_builtin_persona_resolves_with_metadata(self):
        persona = orchestration.resolve_persona({"display": {"personality": "Accountant"}})

        assert persona["resolved"] == "accountant"
        assert persona["source"] == "builtin"
        assert persona["title"] == "Accountant"
        assert persona["category"] == "finance"
        assert "double entry" in persona["prompt"]

    def test_user_dict_persona_is_user_source(self):
        persona = orchestration.resolve_persona(
            {
                "agent": {
                    "personalities": {
                        "tax": {
                            "title": "Tax specialist",
                            "description": "Tax",
                            "category": "finance",
                            "tone": "careful",
                            "system_prompt": "Apply the law as written.",
                        }
                    }
                },
                "display": {"personality": "tax"},
            }
        )

        assert persona["source"] == "user"
        assert persona["resolved"] == "tax"
        assert persona["prompt"] == "Apply the law as written.\nTone: careful"

    def test_user_string_persona_is_a_tone(self):
        persona = orchestration.resolve_persona(
            {
                "agent": {"personalities": {"helpful": "You are helpful."}},
                "display": {"personality": "helpful"},
            }
        )

        assert persona["source"] == "tone"
        assert persona["prompt"] == "You are helpful."

    def test_unknown_persona_is_not_applied(self):
        persona = orchestration.resolve_persona({"display": {"personality": "astronaut"}})

        assert persona["applied"] is False
        assert persona["source"] == "none"
        assert persona["resolved"] == ""

    def test_neutral_values_mean_no_persona(self):
        for value in ("none", "default", "neutral", ""):
            persona = orchestration.resolve_persona({"display": {"personality": value}})
            assert persona["applied"] is False, value

    def test_the_shipped_presets_come_from_the_cli_defaults(self):
        """The tone presets live in cli.py's in-memory defaults, not in the
        user's config file. Reading agent.personalities alone dropped them."""
        presets = orchestration._shipped_personalities()

        assert {"helpful", "concise", "pirate"} <= set(presets)

    def test_a_shipped_tone_preset_still_applies(self, monkeypatch):
        """Regression: the gateway used to resolve display.personality against
        cli.py's defaults. The first run-plan resolver merged only the config
        file, so `display.personality: pirate` silently stopped applying while
        `/personality pirate` kept working."""
        monkeypatch.setattr(
            orchestration,
            "_shipped_personalities",
            lambda: {"pirate": "Arrr! Ye be talkin' to Captain Elidia."},
        )

        persona = orchestration.resolve_persona({"display": {"personality": "pirate"}})

        assert persona["applied"] is True
        assert persona["source"] == "tone"
        assert persona["prompt"] == "Arrr! Ye be talkin' to Captain Elidia."

    def test_the_config_file_wins_over_a_shipped_preset(self, monkeypatch):
        monkeypatch.setattr(orchestration, "_shipped_personalities", lambda: {"pirate": "Shipped."})

        persona = orchestration.resolve_persona(
            {
                "agent": {"personalities": {"pirate": "Mine."}},
                "display": {"personality": "pirate"},
            }
        )

        assert persona["source"] == "tone"
        assert persona["prompt"] == "Mine."


class TestResolveSkills:
    def test_parse_env_accepts_commas_and_newlines(self, monkeypatch):
        monkeypatch.setenv("ELIDIA_TUI_SKILLS", "alpha, beta\nalpha,, gamma")

        assert orchestration.parse_preloaded_skill_env() == ["alpha", "beta", "gamma"]

    def test_preloaded_reports_loaded_and_missing(self, isolated_skills):
        _write_skill(isolated_skills, "demo-skill")

        skills = orchestration.resolve_skills(
            {},
            {"resolved": ""},
            startup_skills=["demo-skill", "no-such-skill"],
        )

        assert {"identifier": "demo-skill", "status": "loaded"} in skills["preloaded"]
        assert {"identifier": "no-such-skill", "status": "missing"} in skills["preloaded"]
        assert "demo-skill" in skills["prompt"]
        assert skills["installed_count"] == 1
        assert skills["ready_count"] == 1
        assert skills["setup_needed_count"] == 0

    def test_a_read_only_plan_does_not_bump_skill_usage(self, isolated_skills):
        """The dashboard asks for the plan on every visit. A GET must not write:
        bumping there inflated Curator lifecycle counters for every open."""
        from tools.skill_usage import load_usage

        _write_skill(isolated_skills, "demo-skill")
        before = load_usage()

        orchestration.resolve_skills(
            {}, {"resolved": ""}, startup_skills=["demo-skill"], bump_usage=False
        )

        assert load_usage() == before

    def test_a_starting_run_still_bumps_skill_usage(self, isolated_skills):
        from tools.skill_usage import load_usage

        _write_skill(isolated_skills, "demo-skill")
        before = load_usage()

        orchestration.resolve_skills({}, {"resolved": ""}, startup_skills=["demo-skill"])

        assert load_usage() != before

    def test_persona_recommendations_are_truthful(self, isolated_skills, monkeypatch):
        _write_skill(isolated_skills, "excel-author")
        _write_skill(
            isolated_skills,
            "needs-key",
            extra=(
                "required_environment_variables:\n"
                "  - name: ORCH_TEST_KEY\n"
                "    prompt: Enter it\n"
            ),
        )
        # The persona names one installed, one setup_needed and one missing skill.
        monkeypatch.setattr(
            orchestration, "_persona_skill_names", lambda _p, _c: ["excel-author", "needs-key", "absent"]
        )
        skills = orchestration.resolve_skills({}, {"resolved": "accountant"})

        rows = {row["name"]: row for row in skills["persona_recommended"]}
        assert rows["excel-author"]["installed"] is True
        assert rows["excel-author"]["status"] == "ready"
        assert rows["needs-key"]["status"] == "setup_needed"
        assert rows["needs-key"]["missing_count"] == 1
        assert rows["absent"]["installed"] is False
        assert rows["absent"]["status"] == "not_installed"

    def test_accountant_recommends_installed_and_missing_rows(self, isolated_skills):
        skills = orchestration.resolve_skills({}, {"resolved": "accountant"})

        names = {row["name"] for row in skills["persona_recommended"]}
        assert {"excel-author", "3-statement-model", "ocr-and-documents"} <= names


class TestResolveMcpAndToolsets:
    def test_enabled_and_disabled_servers_are_split(self):
        mcp = orchestration.resolve_mcp(
            {
                "mcp_servers": {
                    "zeta": {"enabled": True},
                    "alpha": {"enabled": False},
                    "implicit": {"url": "https://example.invalid/mcp"},
                    "bad": "not-a-dict",
                }
            }
        )

        assert mcp["enabled"] == ["implicit", "zeta"]
        assert mcp["disabled"] == ["alpha"]
        assert mcp["configured"] == 3

    def test_toolsets_honour_the_tui_env(self, monkeypatch):
        monkeypatch.setenv("ELIDIA_TUI_TOOLSETS", "web, terminal, ,memory")

        assert orchestration.resolve_toolsets(None, notify=False) == ["web", "terminal", "memory"]

    def test_toolsets_do_not_print_without_notify(self, monkeypatch, capsys):
        monkeypatch.setenv("ELIDIA_TUI_TOOLSETS", "web, nope")

        assert orchestration.resolve_toolsets(None, notify=False) == ["web"]
        assert capsys.readouterr().err == ""

    def test_toolsets_notify_keeps_the_gateway_notice(self, monkeypatch, capsys):
        monkeypatch.setenv("ELIDIA_TUI_TOOLSETS", "web, nope")

        assert orchestration.resolve_toolsets(None, notify=True) == ["web"]
        assert "nope" in capsys.readouterr().err

    def test_invalid_env_falls_back_to_configured_toolsets(self, monkeypatch, capsys):
        import sys
        import types

        import elidia_cli.config as config_mod

        monkeypatch.setenv("ELIDIA_TUI_TOOLSETS", "mcp-off")
        monkeypatch.setitem(
            sys.modules,
            "elidia_cli.plugins",
            types.SimpleNamespace(discover_plugins=lambda: None),
        )

        monkeypatch.setattr(
            config_mod,
            "read_raw_config",
            lambda: {"mcp_servers": {"mcp-off": {"enabled": False}}},
        )
        monkeypatch.setattr(
            config_mod, "load_config", lambda: {"platform_toolsets": {"cli": ["memory"]}}
        )

        resolved = orchestration.resolve_toolsets(None, notify=True)

        # The fallback adds non-configurable platform toolsets, so assert on
        # the configured one and on the disabled MCP name rather than an exact
        # list (which depends on which tool modules this process has imported).
        assert "memory" in resolved
        assert "mcp-off" not in resolved
        err = capsys.readouterr().err
        assert "ignoring disabled MCP servers" in err
        assert "mcp-off" in err


class TestProvider:
    def test_resolve_model_env_wins(self, monkeypatch):
        monkeypatch.setenv("ELIDIA_MODEL", "elidia/test-model")

        assert orchestration.resolve_model({"model": {"default": "ignored"}}) == "elidia/test-model"

    def test_resolve_model_reads_config_default(self, monkeypatch):
        monkeypatch.delenv("ELIDIA_MODEL", raising=False)
        monkeypatch.delenv("ELIDIA_INFERENCE_MODEL", raising=False)

        assert orchestration.resolve_model({"model": {"default": " elidia/x "}}) == "elidia/x"
        assert orchestration.resolve_model({}) == "anthropic/claude-sonnet-4"

    def test_startup_runtime_honours_tui_provider(self, monkeypatch):
        monkeypatch.setenv("ELIDIA_MODEL", "elidia/elidia-test")
        monkeypatch.setenv("ELIDIA_TUI_PROVIDER", "elidia")

        assert orchestration.resolve_startup_runtime({}) == ("elidia/elidia-test", "elidia")

    def test_auxiliary_uses_configured_compression_model(self):
        aux = orchestration.resolve_auxiliary(
            {"auxiliary": {"compression": {"provider": "openrouter", "model": "openrouter/x"}}},
            provider="sensenova",
        )

        assert aux == {"provider": "openrouter", "model": "openrouter/x", "task": "compression"}

    def test_auxiliary_falls_back_to_provider_default(self):
        aux = orchestration.resolve_auxiliary({"auxiliary": {}}, provider="sensenova")

        assert aux["provider"] == "sensenova"
        assert aux["model"] == "sensenova-6.8-flash-lite"


class TestResolvePlan:
    def test_plan_uses_supplied_runtime_without_secrets(self):
        runtime = {
            "provider": "sensenova",
            "base_url": "https://user:secret@token.sensenova.ai/v1",
            "api_key": "sk-should-not-leak",
            "api_mode": "openai_chat",
            "source": "models.dev",
        }

        plan = orchestration.resolve_plan(
            {"display": {"personality": "accountant"}},
            runtime=runtime,
            startup_skills=[],
        )

        assert plan["persona"]["resolved"] == "accountant"
        assert plan["provider"]["provider"] == "sensenova"
        assert plan["provider"]["base_url_host"] == "token.sensenova.ai"
        assert plan["provider"]["credential_present"] is True
        assert plan["_runtime"]["api_key"] == "sk-should-not-leak"

    def test_plan_reports_missing_credentials_as_a_warning(self):
        plan = orchestration.resolve_plan({}, runtime={"provider": "sensenova"}, startup_skills=[])

        codes = {warning["code"] for warning in plan["warnings"]}
        assert "no_provider_credentials" in codes

    def test_provider_failure_is_reported_not_raised(self, monkeypatch):
        import elidia_cli.runtime_provider as runtime_provider

        def boom(**_kwargs):
            raise RuntimeError("key=sk-leaky user=123")

        monkeypatch.setattr(runtime_provider, "resolve_runtime_provider", boom)

        plan = orchestration.resolve_plan({}, startup_skills=[])

        assert plan["provider"]["error"] == "RuntimeError"
        messages = " ".join(w["message"] for w in plan["warnings"])
        assert "sk-leaky" not in messages
        assert "provider_unresolved" in {w["code"] for w in plan["warnings"]}

    def test_unknown_persona_and_missing_skills_warn(self):
        plan = orchestration.resolve_plan(
            {"display": {"personality": "astronaut"}},
            runtime={"provider": "sensenova", "api_key": "x"},
            startup_skills=["no-such-skill"],
        )

        codes = {warning["code"] for warning in plan["warnings"]}
        assert {"unknown_persona", "missing_skills"} <= codes

    def test_tone_shadowing_a_builtin_is_reported(self):
        plan = orchestration.resolve_plan(
            {
                "agent": {"personalities": {"creative": "You are a creative assistant."}},
                "display": {"personality": "creative"},
            },
            runtime={"provider": "sensenova", "api_key": "x"},
            startup_skills=[],
        )

        codes = {warning["code"] for warning in plan["warnings"]}
        assert "persona_shadows_builtin" in codes

    def test_a_shipped_preset_shadowing_a_builtin_is_reported(self):
        """`creative` ships as a tone preset and is also a professional persona.
        The tone wins, and the plan must say so even when the user never wrote
        the entry themselves."""
        plan = orchestration.resolve_plan(
            {"display": {"personality": "creative"}},
            runtime={"provider": "sensenova", "api_key": "x"},
            startup_skills=[],
        )

        codes = {warning["code"] for warning in plan["warnings"]}
        assert "persona_shadows_builtin" in codes
        assert plan["persona"]["source"] == "tone"


class TestPublicPlan:
    def test_public_plan_strips_runtime_prompts_and_keys(self):
        plan = orchestration.resolve_plan(
            {"display": {"personality": "accountant"}},
            runtime={
                "provider": "sensenova",
                "base_url": "https://token.sensenova.ai/v1",
                "api_key": "sk-secret",
            },
            startup_skills=[],
        )

        public = orchestration.public_plan(plan)

        assert "_runtime" not in public
        assert "prompt" not in public["persona"]
        assert "prompt" not in public["skills"]
        assert "sk-secret" not in repr(public)
        assert public["persona"]["resolved"] == "accountant"
        assert public["provider"]["base_url_host"] == "token.sensenova.ai"

    def test_public_plan_removes_nested_api_keys(self):
        plan = {"provider": {"provider": "x", "aux": {"api_key": "sk", "model": "m"}}}

        public = orchestration.public_plan(plan)

        assert public == {"provider": {"provider": "x", "aux": {"model": "m"}}}
