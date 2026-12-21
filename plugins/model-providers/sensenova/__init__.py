"""SenseNova (SenseTime) provider profile.

Docs: https://platform.sensenova.ai/docs — OpenAI-compatible
``POST /v1/chat/completions`` and ``GET /v1/models`` on
``https://token.sensenova.ai/v1`` (Mainland China:
``https://token.sensenova.cn/v1``; override with ``SENSENOVA_BASE_URL``).
Auth is ``Authorization: Bearer $SENSENOVA_API_KEY``.

The bundled default is the international endpoint. The models.dev catalog
lists SenseNova under the China endpoint, so ``ELIDIA_OVERLAYS`` in
``elidia_cli/providers.py`` pins the same default here.
"""

from providers import register_provider
from providers.base import ProviderProfile

sensenova = ProviderProfile(
    name="sensenova",
    aliases=("sense-nova", "sensetime", "sensenova-ai"),
    display_name="SenseNova (SenseTime)",
    description="SenseNova API — OpenAI-compatible chat completions",
    signup_url="https://platform.sensenova.ai/",
    env_vars=("SENSENOVA_API_KEY",),
    base_url="https://token.sensenova.ai/v1",
    default_model="sensenova-6.9-flash",
    default_aux_model="sensenova-6.8-flash-lite",
    fallback_models=("sensenova-6.9-flash", "sensenova-6.8-flash-lite"),
    hostname="token.sensenova.ai",
)

register_provider(sensenova)
