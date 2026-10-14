"""Main application controller."""

import threading
import tkinter as tk

from . import logger
from .clipboard import get_selected_text
from .config import HOTKEY_TRANSLATE, HOTKEY_SWAP_LANG, init_config_file
from .hotkey import start_listener
from .popup import TranslationPopup
from .translator import translate, swap_languages, get_direction

log = logger.get("app")


class App:
    """Orchestrates hotkey → clipboard → translate → popup flow."""

    def __init__(self, debug: bool = False) -> None:
        logger.setup(debug=debug)
        init_config_file()
        self._root = tk.Tk()
        self._root.withdraw()
        self._popup = TranslationPopup(self._root)
        log.debug("App initialized")

    def _on_translate(self) -> None:
        self._root.after(0, self._handle_translate)

    def _on_swap(self) -> None:
        self._root.after(0, self._handle_swap)

    def _handle_translate(self) -> None:
        text = get_selected_text()
        if not text:
            log.warning("Hotkey fired but no text was selected")
            return

        self._popup.show_loading()

        thread = threading.Thread(
            target=self._translate_async,
            args=(text,),
            daemon=True,
        )
        thread.start()

    def _handle_swap(self) -> None:
        swap_languages()
        self._popup.show(f"Direção: {get_direction()}")

    def _translate_async(self, text: str) -> None:
        try:
            result = translate(text)
            self._root.after(0, self._popup.show, result)
        except Exception as e:
            log.error(f"Translation failed: {e}", exc_info=True)
            self._root.after(0, self._popup.show, f"Erro: {e}")

    def run(self, debug: bool = False) -> None:
        log.info(f"QuickTranslate starting — direction: {get_direction()}")
        log.info(f"  translate:  {HOTKEY_TRANSLATE}")
        log.info(f"  swap lang:  {HOTKEY_SWAP_LANG}")
        log.info(f"  log file:   {logger.LOG_FILE}")

        start_listener(self._on_translate, self._on_swap)
        self._root.mainloop()
