"""Read selected text — suporta Wayland (wl-paste) e X11 (xclip)."""

import os
import subprocess

from . import logger

log = logger.get("clipboard")

_IS_WAYLAND = "WAYLAND_DISPLAY" in os.environ


def get_selected_text() -> str | None:
    """Captura texto selecionado via PRIMARY selection.

    Usa wl-paste em Wayland, xclip em X11.
    """
    if _IS_WAYLAND:
        return _wayland_paste()
    return _x11_paste()


def _wayland_paste() -> str | None:
    log.debug("Using wl-paste (Wayland)")
    for args in (
        ["wl-paste", "--primary", "--no-newline"],
        ["wl-paste", "--no-newline"],
    ):
        try:
            result = subprocess.run(args, capture_output=True, text=True, timeout=2)
            text = result.stdout.strip()
            if text:
                log.info(f"Captured via wl-paste: {text[:80]!r}")
                return text
            log.debug(f"wl-paste ({args}) returned empty")
        except subprocess.TimeoutExpired:
            log.warning(f"wl-paste timeout: {args}")
        except FileNotFoundError:
            log.error("wl-paste not found — install: sudo apt install wl-clipboard")
            break
    log.warning("No text found in Wayland clipboard")
    return None


def _x11_paste() -> str | None:
    log.debug("Using xclip (X11)")
    for selection in ("primary", "clipboard"):
        try:
            result = subprocess.run(
                ["xclip", "-selection", selection, "-o"],
                capture_output=True, text=True, timeout=2,
            )
            text = result.stdout.strip()
            if text:
                log.info(f"Captured via xclip [{selection}]: {text[:80]!r}")
                return text
            log.debug(f"xclip [{selection}] returned empty")
        except subprocess.TimeoutExpired:
            log.warning(f"xclip timeout [{selection}]")
        except FileNotFoundError:
            log.error("xclip not found — install: sudo apt install xclip")
            break
    log.warning("No text found in X11 clipboard")
    return None
