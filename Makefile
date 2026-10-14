SHELL := /usr/bin/env bash

.PHONY: setup run debug logs register unregister

setup:
	bash setup.sh --no-run

run:
	bash setup.sh

debug:
	bash setup.sh --debug

logs:
	tail -f ~/.local/share/quick-translate/quick-translate.log

register:
	bash register-shortcut.sh

unregister:
	bash register-shortcut.sh --remove
