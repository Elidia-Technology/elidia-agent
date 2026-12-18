"""Tests for SenseNova (SenseTime) provider support.

Values asserted here come from the official documentation
(https://platform.sensenova.ai/docs): the international OpenAI-compatible
endpoint ``https://token.sensenova.ai/v1`` (Mainland China:
``https://token.sensenova.cn/v1``), Bearer auth with
``SENSENOVA_API_KEY``, and ``/v1/chat/completions`` + ``GET /v1/models``.
"""

import pytest

from agent import models_dev
from elidia_cli.auth import (
    PROVIDER_REGISTRY,
    SENSENOVA_CN_BASE_URL,
    SENSENOVA_INTL_BASE_URL,
    resolve_api_key_provider_credentials,
    resolve_provider,
)
from elidia_cli.config import OPTIONAL_ENV_VARS


_OTHER_PROVIDER_KEYS = (
    "OPENAI_API_KEY", "OPENROUTER_API_KEY", "ANTHROPIC_API_KEY",
    "DEEPSEEK_API_KEY", "GOOGLE_API_KEY", "GEMINI_API_KEY",
    "DASHSCOPE_API_KEY", "XAI_API_KEY", "KIMI_API_KEY", "KIMI_CN_API_KEY",
    "MINIMAX_API_KEY", "MINIMAX_CN_API_KEY", "KILOCODE_API_KEY",
    "HF_TOKEN", "GLM_API_KEY", "ZAI_API_KEY", "XIAOMI_API_KEY",
    "TOKENHUB_API_KEY", "COPILOT_GITHUB_TOKEN", "GH_TOKEN",
    "GITHUB_TOKEN", "STEPFUN_API_KEY", "ARCEEAI_API_KEY", "GMI_API_KEY",
)


def _clear_provider_env(monkeypatch) -> None:
    for key in _OTHER_PROVIDER_KEYS + ("SENSENOVA_API_KEY", "SENSENOVA_BASE_URL"):
        monkeypatch.delenv(key, raising=False)


def _models_dev_entry(name: str, api: str) -> models_dev.ProviderInfo:
    return models_dev.ProviderInfo(
        id="sensenova",
        name=name,
        env=("SENSENOVA_API_KEY",),
        api=api,
        doc="https://platform.sensenova.cn/docs",
    )


# =============================================================================
# Auth provider registry
# =============================================================================


class TestSenseNovaRegistry:
    def test_registered(self):
        assert "sensenova" in PROVIDER_REGISTRY

    def test_name(self):
        assert PROVIDER_REGISTRY["sensenova"].name == "SenseNova (SenseTime)"

    def test_auth_type(self):
        assert PROVIDER_REGISTRY["sensenova"].auth_type == "api_key"

    def test_default_base_url_is_international(self):
        assert PROVIDER_REGISTRY["sensenova"].inference_base_url == "https://token.sensenova.ai/v1"

    def test_base_url_constants(self):
        assert SENSENOVA_INTL_BASE_URL == "https://token.sensenova.ai/v1"
        assert SENSENOVA_CN_BASE_URL == "https://token.sensenova.cn/v1"

    def test_api_key_env_vars(self):
        assert PROVIDER_REGISTRY["sensenova"].api_key_env_vars == ("SENSENOVA_API_KEY",)

    def test_base_url_env_var(self):
        assert PROVIDER_REGISTRY["sensenova"].base_url_env_var == "SENSENOVA_BASE_URL"


# =============================================================================
# Aliases
# =============================================================================


class TestSenseNovaAliases:
    @pytest.mark.parametrize(
        "alias",
        ["sensenova", "SenseNova", "sense-nova", "sensetime", "sensenova-ai"],
    )
    def test_alias_resolves(self, alias, monkeypatch):
        _clear_provider_env(monkeypatch)
        monkeypatch.setenv("SENSENOVA_API_KEY", "sn-test-12345")
        assert resolve_provider(alias) == "sensenova"

    def test_normalize_provider_providers_py(self):
        from elidia_cli.providers import normalize_provider
        assert normalize_provider("sense-nova") == "sensenova"
        assert normalize_provider("sensetime") == "sensenova"

    def test_normalize_provider_models_py(self):
        from elidia_cli.models import normalize_provider
        assert normalize_provider("sense-nova") == "sensenova"
        assert normalize_provider("sensenova-ai") == "sensenova"


# =============================================================================
# Credentials
# =============================================================================


class TestSenseNovaCredentials:
    def test_credentials_use_international_endpoint(self, monkeypatch):
        _clear_provider_env(monkeypatch)
        monkeypatch.setenv("SENSENOVA_API_KEY", "sn-test-12345")
        creds = resolve_api_key_provider_credentials("sensenova")
        assert creds["api_key"] == "sn-test-12345"
        assert creds["base_url"] == "https://token.sensenova.ai/v1"

    def test_base_url_override_selects_china_region(self, monkeypatch):
        _clear_provider_env(monkeypatch)
        monkeypatch.setenv("SENSENOVA_API_KEY", "sn-test-12345")
        monkeypatch.setenv("SENSENOVA_BASE_URL", "https://token.sensenova.cn/v1/")
        creds = resolve_api_key_provider_credentials("sensenova")
        assert creds["base_url"] == "https://token.sensenova.cn/v1"


# =============================================================================
# ProviderDef resolution (models.dev + overlay)
# =============================================================================


class TestSenseNovaProviderDef:
    def test_overlay_overrides_models_dev_china_endpoint(self, monkeypatch):
        monkeypatch.setattr(
            models_dev,
            "get_provider_info",
            lambda provider_id: _models_dev_entry(
                "SenseNova (China)", "https://token.sensenova.cn/v1"
            ),
        )
        from elidia_cli.providers import get_provider

        pdef = get_provider("sensenova")
        assert pdef is not None
        assert pdef.source == "models.dev"
        assert pdef.transport == "openai_chat"
        assert pdef.base_url == "https://token.sensenova.ai/v1"
        assert pdef.base_url_env_var == "SENSENOVA_BASE_URL"
        assert pdef.api_key_env_vars == ("SENSENOVA_API_KEY",)
        # models.dev calls it "SenseNova (China)"; the overlay's name wins
        # because the default endpoint is the international one.
        assert pdef.name == "SenseNova (SenseTime)"

    def test_overlay_alone_when_models_dev_missing(self, monkeypatch):
        monkeypatch.setattr(models_dev, "get_provider_info", lambda provider_id: None)
        from elidia_cli.providers import get_provider

        pdef = get_provider("sensenova")
        assert pdef is not None
        assert pdef.source == "elidia"
        assert pdef.base_url == "https://token.sensenova.ai/v1"
        assert pdef.name == "SenseNova (SenseTime)"

    def test_label(self):
        from elidia_cli.providers import get_label
        assert get_label("sensenova") == "SenseNova (SenseTime)"
        assert get_label("sense-nova") == "SenseNova (SenseTime)"


# =============================================================================
# Bundled plugin profile
# =============================================================================


class TestSenseNovaPluginProfile:
    def test_profile_registered(self):
        from providers import get_provider_profile

        profile = get_provider_profile("sensenova")
        assert profile is not None
        assert profile.name == "sensenova"
        assert profile.display_name == "SenseNova (SenseTime)"
        assert profile.env_vars == ("SENSENOVA_API_KEY",)
        assert profile.base_url == "https://token.sensenova.ai/v1"
        assert profile.default_model == "sensenova-6.9-flash"
        assert profile.fallback_models == (
            "sensenova-6.9-flash",
            "sensenova-6.8-flash-lite",
        )
        assert profile.default_aux_model == "sensenova-6.8-flash-lite"

    def test_aliases_declared(self):
        from providers import get_provider_profile

        profile = get_provider_profile("sensenova")
        assert "sense-nova" in profile.aliases
        assert "sensetime" in profile.aliases


# =============================================================================
# Model metadata wiring
# =============================================================================


class TestSenseNovaModelMetadata:
    @pytest.mark.parametrize(
        "base_url",
        [
            "https://token.sensenova.ai/v1",
            "https://token.sensenova.cn/v1",
        ],
    )
    def test_base_url_infers_provider(self, base_url):
        from agent.model_metadata import _infer_provider_from_url
        assert _infer_provider_from_url(base_url) == "sensenova"

    def test_provider_prefix_stripped(self):
        from agent.model_metadata import _PROVIDER_PREFIXES
        assert "sensenova" in _PROVIDER_PREFIXES

    def test_canonical_provider_listed(self):
        from elidia_cli.models import CANONICAL_PROVIDERS
        slugs = {entry.slug for entry in CANONICAL_PROVIDERS}
        assert "sensenova" in slugs


# =============================================================================
# Env vars exposed to the Keys page / /api/env
# =============================================================================


class TestSenseNovaEnvVars:
    def test_api_key_entry(self):
        entry = OPTIONAL_ENV_VARS["SENSENOVA_API_KEY"]
        assert entry["password"] is True
        assert entry["category"] == "provider"
        assert entry["url"] == "https://platform.sensenova.ai/"

    def test_base_url_entry(self):
        entry = OPTIONAL_ENV_VARS["SENSENOVA_BASE_URL"]
        assert entry["password"] is False
        assert "token.sensenova.ai" in entry["description"]
        assert "token.sensenova.cn" in entry["description"]
