"""Logging setup for QuickTranslate."""

import logging
import sys
from pathlib import Path

LOG_DIR = Path.home() / ".local" / "share" / "quick-translate"
LOG_FILE = LOG_DIR / "quick-translate.log"


def setup(debug: bool = False) -> logging.Logger:
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    level = logging.DEBUG if debug else logging.INFO
    fmt = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    datefmt = "%H:%M:%S"

    logging.basicConfig(
        level=level,
        format=fmt,
        datefmt=datefmt,
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
        ],
    )

    log = logging.getLogger("quick-translate")
    log.info(f"Log file: {LOG_FILE}")
    return log


def get(name: str) -> logging.Logger:
    return logging.getLogger(f"quick-translate.{name}")
