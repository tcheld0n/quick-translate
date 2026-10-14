# QuickTranslate — Arquitetura

## Visão Geral

```
┌─────────────────────────────────────────────────┐
│                    Linux Desktop                 │
│                                                  │
│  ┌──────────┐    ┌───────────┐    ┌───────────┐ │
│  │  Hotkey   │───▶│ Clipboard │───▶│Translator │ │
│  │ Listener  │    │  Reader   │    │  Engine   │ │
│  │ (pynput)  │    │  (xclip)  │    │(deep-trans│ │
│  └──────────┘    └───────────┘    └─────┬─────┘ │
│                                         │        │
│                                   ┌─────▼─────┐ │
│                                   │  Popup UI  │ │
│                                   │ (Tkinter)  │ │
│                                   └───────────┘ │
└─────────────────────────────────────────────────┘
```

## Componentes

### 1. Hotkey Listener (`hotkey.py`)
- Usa `pynput.keyboard` para escutar combinações globais
- Roda em thread separada
- Dispara callback ao detectar Ctrl+Shift+T

### 2. Clipboard Reader (`clipboard.py`)
- Executa `xclip -selection primary -o` para capturar texto selecionado
- Fallback para `xclip -selection clipboard -o`
- Retorna string ou None se vazio

### 3. Translator Engine (`translator.py`)
- Wrapper em torno de `deep-translator` (GoogleTranslator)
- Detecta idioma de origem automaticamente
- Default: traduz para PT-BR
- Toggle: se origem é PT, traduz para EN

### 4. Popup UI (`popup.py`)
- Janela Tkinter `overrideredirect(True)` — sem bordas/decorações
- Posicionada nas coordenadas do cursor do mouse
- Estilo: fundo escuro, texto claro, cantos arredondados (via frame)
- Fecha com: Esc, FocusOut, ou timeout de 10s
- Animação simples: fade-in via alteração de alpha

### 5. App Controller (`app.py`)
- Orquestra o fluxo: hotkey → clipboard → translate → popup
- Gerencia o ciclo de vida da aplicação
- Thread principal roda Tkinter mainloop
- Thread secundária roda hotkey listener

## Estrutura de Diretórios

```
quick-translate/
├── docs/
│   ├── PRD.md
│   └── ARCHITECTURE.md
├── src/
│   └── quick_translate/
│       ├── __init__.py
│       ├── __main__.py      # Entry point
│       ├── app.py            # Controller principal
│       ├── hotkey.py          # Listener de atalhos
│       ├── clipboard.py      # Leitura do clipboard/selection
│       ├── translator.py     # Motor de tradução
│       ├── popup.py           # UI do popup
│       └── config.py          # Configurações
├── requirements.txt
├── setup.py
└── Makefile
```

## Fluxo de Execução

```
1. Usuário inicia: python -m quick_translate
2. Tkinter mainloop inicia na thread principal
3. Hotkey listener inicia em thread daemon
4. Usuário seleciona texto em qualquer app
5. Usuário pressiona Ctrl+Shift+T
6. Callback dispara:
   a. Lê texto selecionado (xclip)
   b. Se vazio → ignora
   c. Traduz via GoogleTranslator
   d. Cria popup na posição do cursor
   e. Popup auto-fecha após 10s ou Esc
```

## Decisões Técnicas

| Decisão | Justificativa |
|---|---|
| Tkinter sobre GTK | Já incluso no Python, zero instalação extra |
| pynput sobre evdev | API mais simples, não requer root |
| xclip sobre pyperclip | Acessa `PRIMARY` selection (texto selecionado sem Ctrl+C) |
| deep-translator sobre googletrans | Mais estável e mantido ativamente |
| Thread sobre asyncio | Tkinter não é async-friendly, threads são mais simples |
