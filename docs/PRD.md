# QuickTranslate — PRD

## Visão Geral

Aplicação desktop Linux minimalista que traduz texto selecionado em qualquer
aplicação ao pressionar um atalho de teclado. Um popup flutuante sem bordas
exibe a tradução instantaneamente, posicionado próximo ao cursor do mouse.

## Problema

Não existe uma alternativa simples e leve ao DeepL Desktop para Linux.
Copiar texto → abrir navegador → colar no Google Translate interrompe o fluxo
de leitura.

## Solução

Daemon Python rodando em background que:
1. Escuta hotkey global (Ctrl+Shift+T)
2. Captura texto selecionado via `xclip`
3. Traduz usando Google Translate (gratuito, sem API key)
4. Exibe popup mínimo (sem borda, sem taskbar) próximo ao cursor
5. Fecha com Esc, clique fora ou timeout de 10s

## Requisitos Funcionais

| ID  | Requisito                                              | Prioridade |
|-----|--------------------------------------------------------|------------|
| F1  | Hotkey global configurável (default: Ctrl+Shift+T)     | Must       |
| F2  | Captura texto selecionado (clipboard selection)         | Must       |
| F3  | Tradução EN→PT-BR (default)                            | Must       |
| F4  | Popup mínimo sem bordas posicionado no cursor           | Must       |
| F5  | Fechar popup com Esc / clique fora / timeout            | Must       |
| F6  | Copiar tradução para clipboard com Ctrl+C               | Should     |
| F7  | Trocar direção da tradução (PT→EN) via hotkey           | Should     |
| F8  | Indicador de loading enquanto traduz                    | Should     |
| F9  | Autostart com o sistema (systemd user service)          | Could      |
| F10 | Configuração via arquivo YAML                           | Could      |

## Requisitos Não-Funcionais

- Latência: popup deve aparecer em < 1s para textos curtos (< 100 palavras)
- Memória: < 30MB RSS em idle
- Zero dependências de API key
- Funcionar em X11 (Wayland como stretch goal)

## Público-Alvo

Desenvolvedores e estudantes Linux que leem conteúdo em inglês diariamente.

## Métricas de Sucesso

- Funcional em 1 sessão de desenvolvimento
- Uso diário sem crashes por 1 semana
