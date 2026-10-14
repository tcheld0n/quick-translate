"""Translation engine using deep-translator."""

import time

from deep_translator import GoogleTranslator, MyMemoryTranslator

from . import config, logger

log = logger.get("translator")

_source = config.SOURCE_LANG
_target = config.TARGET_LANG

# O endpoint translate.google.com/m responde HTTP 200 mesmo quando falha:
# ele injeta uma página de erro dentro da div.result-container, que é
# justamente de onde o deep-translator extrai a tradução. Sem esta sentinela
# o texto do erro chega ao popup como se fosse uma tradução válida.
_ERROR_MARKERS = (
    "Error 500",
    "That’s an error",
    "That's an error",
    "af-error",
)

# 3 tentativas no Google (~2.1s no pior caso) antes de cair no fallback.
_RETRY_DELAYS = (0.0, 0.6, 1.5)

# MyMemory não aceita "auto" nem códigos de 2 letras — exige locale completo.
_MYMEMORY_LANGS = {
    "auto": "en-GB",
    "en": "en-GB",
    "pt": "pt-BR",
    "es": "es-ES",
    "fr": "fr-FR",
    "de": "de-DE",
}


class TranslationError(RuntimeError):
    """Tradução falhou após esgotar retries e fallback."""


def _looks_like_error_page(result: str) -> bool:
    return any(marker in result for marker in _ERROR_MARKERS)


def _google(text: str) -> str:
    result = GoogleTranslator(source=_source, target=_target).translate(text)
    if not result:
        raise TranslationError("resposta vazia")
    if _looks_like_error_page(result):
        raise TranslationError("página de erro do Google (throttling)")
    return result


def _mymemory(text: str) -> str:
    src = _MYMEMORY_LANGS.get(_source, _source)
    tgt = _MYMEMORY_LANGS.get(_target, _target)
    result = MyMemoryTranslator(source=src, target=tgt).translate(text)
    if not result:
        raise TranslationError("resposta vazia")
    return result


def translate(text: str) -> str:
    """Translate text. Auto-detects source language.

    Tenta o Google com retry; se todas falharem, cai no MyMemory.
    Levanta TranslationError se nenhum provedor responder.
    """
    log.info(f"Translating ({_source}→{_target}): {text[:60]!r}")

    last_error: Exception | None = None
    for attempt, delay in enumerate(_RETRY_DELAYS, start=1):
        if delay:
            time.sleep(delay)
        try:
            result = _google(text)
            if attempt > 1:
                log.info(f"Google OK na tentativa {attempt}")
            log.info(f"Result: {result[:60]!r}")
            return result
        except Exception as e:
            last_error = e
            log.warning(f"Google tentativa {attempt}/{len(_RETRY_DELAYS)} falhou: {e}")

    log.info("Google indisponível — caindo para MyMemory")
    try:
        result = _mymemory(text)
        log.info(f"Result (MyMemory): {result[:60]!r}")
        return result
    except Exception as e:
        # Edge case pendente: MyMemory recusa textos acima de ~500 chars e
        # não detecta idioma — com source=auto assume inglês.
        log.error(f"MyMemory também falhou: {e}")
        raise TranslationError(f"tradução indisponível ({last_error})") from last_error


def swap_languages() -> tuple[str, str]:
    """Toggle between source↔target. Returns (new_source, new_target)."""
    global _source, _target
    if _source == "auto":
        _source = _target
        _target = "en"
    else:
        _source, _target = _target, _source
    log.info(f"Language swapped → {get_direction()}")
    return _source, _target


def get_direction() -> str:
    src = _source.upper() if _source != "auto" else "AUTO"
    return f"{src} → {_target.upper()}"
