"""Application configuration — loads from YAML, falls back to defaults."""

import os
from pathlib import Path

import yaml

CONFIG_DIR = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "quick-translate"
CONFIG_FILE = CONFIG_DIR / "config.yaml"

DEFAULTS = {
    "hotkeys": {
        "translate": "<alt>+x",
        "swap_lang": "<alt>+z",
    },
    "translation": {
        "source": "auto",
        "target": "pt",
    },
    "popup": {
        "timeout_ms": 10000,
        "bg": "#1e1e2e",
        "fg": "#cdd6f4",
        "font_family": "Sans",
        "font_size": 12,
        "max_width": 500,
        "padding": 12,
    },
}


def _deep_merge(base: dict, override: dict) -> dict:
    """Merge override into base, preserving nested keys."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def load() -> dict:
    """Load config from YAML file, merged with defaults."""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            user_cfg = yaml.safe_load(f) or {}
        return _deep_merge(DEFAULTS, user_cfg)
    return DEFAULTS.copy()


def init_config_file() -> None:
    """Create default config file if it doesn't exist."""
    if CONFIG_FILE.exists():
        return
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        yaml.dump(DEFAULTS, f, default_flow_style=False, allow_unicode=True)


# Singleton loaded at import time
_cfg = load()

# --- Hotkeys ---
HOTKEY_TRANSLATE = _cfg["hotkeys"]["translate"]
HOTKEY_SWAP_LANG = _cfg["hotkeys"]["swap_lang"]

# --- Translation ---
SOURCE_LANG = _cfg["translation"]["source"]
TARGET_LANG = _cfg["translation"]["target"]

# --- Popup ---
POPUP_TIMEOUT_MS = _cfg["popup"]["timeout_ms"]
POPUP_BG = _cfg["popup"]["bg"]
POPUP_FG = _cfg["popup"]["fg"]
POPUP_FONT = (_cfg["popup"]["font_family"], _cfg["popup"]["font_size"])
POPUP_MAX_WIDTH = _cfg["popup"]["max_width"]
POPUP_PADDING = _cfg["popup"]["padding"]
