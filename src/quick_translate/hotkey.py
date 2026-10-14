"""Global hotkey listener using pynput."""

from typing import Callable

from pynput import keyboard

from . import config, logger

log = logger.get("hotkey")


def start_listener(
    on_translate: Callable[[], None],
    on_swap: Callable[[], None],
) -> keyboard.GlobalHotKeys:
    """Start a global hotkey listener in a daemon thread."""
    hotkeys = keyboard.GlobalHotKeys({
        config.HOTKEY_TRANSLATE: _wrap("translate", on_translate),
        config.HOTKEY_SWAP_LANG: _wrap("swap_lang", on_swap),
    })
    hotkeys.daemon = True
    hotkeys.start()
    log.info(f"Listening — translate: {config.HOTKEY_TRANSLATE}  swap: {config.HOTKEY_SWAP_LANG}")
    return hotkeys


def _wrap(name: str, fn: Callable) -> Callable:
    def handler():
        log.info(f"Hotkey triggered: {name}")
        fn()
    return handler
