"""Entry point: python -m quick_translate

Modos de execução:
  python -m quick_translate          # daemon (X11 only)
  python -m quick_translate --once   # disparo único (Wayland/GNOME shortcut)
  python -m quick_translate --debug  # daemon com logs verbosos
  python -m quick_translate --once --debug
"""

import sys

from . import logger


def main() -> None:
    args = sys.argv[1:]
    debug = "--debug" in args
    once = "--once" in args

    logger.setup(debug=debug)

    if once:
        from .once import run_once
        run_once()
    else:
        from .app import App
        App(debug=debug).run()


if __name__ == "__main__":
    main()
