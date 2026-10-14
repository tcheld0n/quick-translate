# QuickTranslate — Sprints

## Sprint 1: Core funcional (MVP)
**Objetivo:** Selecionar texto → hotkey → popup com tradução

- [ ] Setup do projeto (estrutura, venv, dependências)
- [ ] `clipboard.py` — captura texto selecionado via xclip
- [ ] `translator.py` — tradução EN→PT-BR via deep-translator
- [ ] `popup.py` — popup mínimo sem bordas com texto traduzido
- [ ] `hotkey.py` — listener global Ctrl+Shift+T
- [ ] `app.py` — orquestração do fluxo completo
- [ ] `__main__.py` — entry point

**Entregável:** `python -m quick_translate` funciona end-to-end.

---

## Sprint 2: Polish e UX
**Objetivo:** Experiência fluida para uso diário

- [ ] Loading indicator (texto "Traduzindo..." enquanto aguarda)
- [ ] Auto-dismiss com timeout configurável
- [ ] Fechar com Esc e clique fora
- [ ] Copiar tradução com Ctrl+C no popup
- [ ] Posicionamento inteligente (não sair da tela)
- [ ] Toggle PT↔EN via Ctrl+Shift+Y

---

## Sprint 3: Produção
**Objetivo:** Rodar como serviço sem fricção

- [ ] Arquivo de configuração YAML (hotkey, idiomas, timeout)
- [ ] Systemd user service para autostart
- [ ] Makefile com install/uninstall
- [ ] Tray icon opcional (system tray com pystray)
- [ ] Logging para debug
