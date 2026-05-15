"""Simple translation layer for Arabic ↔ English.

The layer uses the existing OpenRouter client to call a translation model.  The
model name is obtained from ``ModelRouter`` under a new ``translation`` category.
If the configuration does not contain a ``translation`` entry, the router falls
back to the generic ``chat`` model.
"""

from typing import Literal

from api_manager.client import OpenRouterClient
from api_manager.router import ModelRouter

_client = OpenRouterClient()
_router = ModelRouter()


def _get_translation_model() -> str:
    # Attempt to fetch a dedicated translation model; otherwise reuse chat model.
    try:
        return _router.get_model("translation")
    except Exception:
        return _router.get_model("chat")


def translate(text: str, src: Literal["ar", "en"] = "ar", tgt: Literal["en", "ar"] = "en") -> str:
    """Translate *text* from *src* language to *tgt* language.

    The function sends a concise system prompt to the LLM asking for a direct
    translation without any additional explanation.  The response is returned as
    a plain string.
    """
    model = _get_translation_model()
    system_msg = f"Translate the following text from {src} to {tgt}. Return only the translated text."
    messages = [
        {"role": "system", "content": system_msg},
        {"role": "user", "content": text},
    ]
    resp = _client.chat_completion(model=model, messages=messages)
    try:
        return resp["choices"][0]["message"]["content"].strip()
    except Exception:
        # Fallback – return original text if parsing fails
        return text
