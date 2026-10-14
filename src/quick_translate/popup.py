"""Minimal floating popup for displaying translations."""

import subprocess
import tkinter as tk
from typing import Callable

from . import config, logger

log = logger.get("popup")


class TranslationPopup:
    """Borderless popup window that shows translated text near the cursor."""

    def __init__(self, root: tk.Tk, on_dismiss: "Callable[[], None] | None" = None):
        self._root = root
        self._window: tk.Toplevel | None = None
        self._timeout_id: str | None = None
        self._current_text: str = ""
        # Chamado sempre que um popup visível é fechado — o modo one-shot usa
        # isso para encerrar o mainloop. Sem ele o timeout fecha a janela mas
        # deixa o processo vivo para sempre.
        self._on_dismiss = on_dismiss

    def show(self, text: str) -> None:
        """Display translation text in a popup at the current mouse position."""
        self.dismiss()
        self._current_text = text

        x = self._root.winfo_pointerx() + 10
        y = self._root.winfo_pointery() + 10
        log.debug(f"Cursor position: x={x}, y={y}")

        win = tk.Toplevel(self._root)
        win.overrideredirect(True)
        win.attributes("-topmost", True)
        win.configure(bg=config.POPUP_BG)

        try:
            win.attributes("-alpha", 0.95)
        except tk.TclError:
            pass

        label = tk.Label(
            win,
            text=text,
            font=config.POPUP_FONT,
            fg=config.POPUP_FG,
            bg=config.POPUP_BG,
            wraplength=config.POPUP_MAX_WIDTH,
            justify=tk.LEFT,
            padx=config.POPUP_PADDING,
            pady=config.POPUP_PADDING,
        )
        label.pack()

        win.update_idletasks()
        w = win.winfo_reqwidth()
        h = win.winfo_reqheight()
        screen_w = win.winfo_screenwidth()
        screen_h = win.winfo_screenheight()

        if x + w > screen_w:
            x = screen_w - w - 10
        if y + h > screen_h:
            y = y - h - 20

        win.geometry(f"+{x}+{y}")
        log.info(f"Popup shown at ({x},{y}) size={w}x{h}: {text[:60]!r}")

        win.bind("<Escape>", lambda e: self.dismiss())
        win.bind("<Control-c>", lambda e: self._copy_to_clipboard())
        label.bind("<Button-1>", lambda e: self._copy_to_clipboard())

        # Delay FocusOut binding — avoids immediate dismiss when the window
        # manager briefly sends FocusOut right after the popup steals focus.
        win.after(300, lambda: win.bind("<FocusOut>", lambda e: self.dismiss()))

        win.focus_force()

        self._window = win
        self._timeout_id = self._root.after(
            config.POPUP_TIMEOUT_MS, self.dismiss
        )

    def show_loading(self) -> None:
        """Show a loading indicator."""
        self.show("Traduzindo...")

    def _copy_to_clipboard(self) -> None:
        """Copy current translation to clipboard and dismiss."""
        if self._current_text and self._current_text != "Traduzindo...":
            subprocess.run(
                ["xclip", "-selection", "clipboard"],
                input=self._current_text.encode(),
                timeout=2,
            )
            log.info("Translation copied to clipboard")
        self.dismiss()

    def dismiss(self) -> None:
        """Close the popup if open."""
        if self._timeout_id:
            self._root.after_cancel(self._timeout_id)
            self._timeout_id = None
        was_open = self._window is not None
        if self._window:
            log.debug("Popup dismissed")
            self._window.destroy()
            self._window = None
        if was_open and self._on_dismiss:
            self._on_dismiss()
