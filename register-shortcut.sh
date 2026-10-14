#!/usr/bin/env bash
# Registra Alt+X como atalho global no GNOME (funciona em Wayland).
# Uso: bash register-shortcut.sh [--remove]

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_BIN="$ROOT_DIR/.venv/bin/python"
COMMAND="$PYTHON_BIN -m quick_translate --once"
NAME="QuickTranslate"
BINDING="<Alt>x"

SCHEMA="org.gnome.settings-daemon.plugins.media-keys"
KEY="custom-keybindings"
CUSTOM_PATH="/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/quick-translate/"

if [[ "${1:-}" == "--remove" ]]; then
  echo "Removendo atalho do GNOME..."
  CURRENT=$(gsettings get $SCHEMA $KEY)
  NEW=$(echo "$CURRENT" | sed "s|, '$CUSTOM_PATH'||;s|'$CUSTOM_PATH', ||;s|\\['$CUSTOM_PATH'\\]|\\[\\]|")
  gsettings set $SCHEMA $KEY "$NEW"
  echo "Atalho removido."
  exit 0
fi

echo "Registrando atalho GNOME: $BINDING → $COMMAND"

# Adiciona o path ao array de custom keybindings
CURRENT=$(gsettings get $SCHEMA $KEY)
if echo "$CURRENT" | grep -q "$CUSTOM_PATH"; then
  echo "Path já registrado, atualizando..."
else
  if [[ "$CURRENT" == "@as []" ]] || [[ "$CURRENT" == "[]" ]]; then
    NEW="['$CUSTOM_PATH']"
  else
    NEW=$(echo "$CURRENT" | sed "s|]|, '$CUSTOM_PATH']|")
  fi
  gsettings set $SCHEMA $KEY "$NEW"
fi

# Define o atalho
gsettings set "${SCHEMA}.custom-keybinding:${CUSTOM_PATH}" name    "$NAME"
gsettings set "${SCHEMA}.custom-keybinding:${CUSTOM_PATH}" command  "$COMMAND"
gsettings set "${SCHEMA}.custom-keybinding:${CUSTOM_PATH}" binding  "$BINDING"

echo ""
echo "Atalho registrado com sucesso!"
echo "  Tecla:   $BINDING"
echo "  Comando: $COMMAND"
echo ""
echo "Para remover: bash register-shortcut.sh --remove"
