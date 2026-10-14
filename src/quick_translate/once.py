"""Modo de disparo único — chamado pelo GNOME custom shortcut.

Fluxo: lê clipboard → traduz → exibe popup → encerra.
Não requer daemon, funciona em qualquer janela no Wayland.
"""

import tkinter as tk

from . import logger
from .clipboard import get_selected_text
from .popup import TranslationPopup
from .translator import translate

log = logger.get("once")


def run_once() -> None:
    log.info("Mode: one-shot")

    text = get_selected_text()
    if not text:
        log.warning("No text selected — nothing to translate")
        return

    try:
        result = translate(text)
    except Exception as e:
        log.error(f"Translation failed: {e}", exc_info=True)
        result = f"Erro: {e}"

    root = tk.Tk()
    root.withdraw()

    # on_dismiss encerra o mainloop por qualquer caminho de fechamento
    # (Esc, clique, FocusOut ou timeout) — sem isso o processo sobrevive.
    popup = TranslationPopup(root, on_dismiss=root.quit)
    popup.show(result)

    root.mainloop()
    root.destroy()
    log.info("Done")
