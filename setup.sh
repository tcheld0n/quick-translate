#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$ROOT_DIR/.venv"
PYTHON_BIN="$VENV_DIR/bin/python"
PIP_BIN="$VENV_DIR/bin/pip"

RUN_APP=1
DEBUG_MODE=0

for arg in "$@"; do
  case "$arg" in
    --no-run)
      RUN_APP=0
      ;;
    --debug)
      DEBUG_MODE=1
      ;;
    *)
      echo "Opcao invalida: $arg"
      echo "Uso: bash setup.sh [--no-run] [--debug]"
      exit 1
      ;;
  esac
done

if [[ ! -x "$PYTHON_BIN" ]]; then
  echo "[setup] Criando ambiente virtual em $VENV_DIR"
  python3 -m venv "$VENV_DIR"
fi

echo "[setup] Atualizando pip"
"$PYTHON_BIN" -m pip install --upgrade pip

echo "[setup] Instalando dependencias"
"$PIP_BIN" install -r "$ROOT_DIR/requirements.txt"

# Instala o pacote no proprio ambiente para garantir imports e entry-points.
echo "[setup] Instalando pacote em modo editavel"
"$PIP_BIN" install -e "$ROOT_DIR"

if [[ "$RUN_APP" -eq 1 ]]; then
  echo "[run] Iniciando QuickTranslate"
  if [[ "$DEBUG_MODE" -eq 1 ]]; then
    PYTHONPATH="$ROOT_DIR/src" "$PYTHON_BIN" -m quick_translate --debug
  else
    PYTHONPATH="$ROOT_DIR/src" "$PYTHON_BIN" -m quick_translate
  fi
else
  echo "[setup] Ambiente pronto. Execute: make run"
fi
