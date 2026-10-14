# QuickTranslate

Tradutor instantâneo para Linux. Selecione texto em qualquer app, pressione `Alt+X` e veja a tradução num popup mínimo.

Funciona em **Wayland** (GNOME) e **X11**, mas **cada um usa um modo de execução diferente**.

## Qual é a minha sessão?

```bash
echo $XDG_SESSION_TYPE   # "wayland" ou "x11"
```

| Sessão | Modo | Quem captura o `Alt+X` | Como iniciar |
|---|---|---|---|
| `wayland` | one-shot (`--once`) | GNOME (atalho personalizado) | `make setup` + `make register` |
| `x11` | daemon | o próprio app (`pynput`) | `make run` |

> **Não use `make run` no Wayland.** O daemon sobe e loga `Listening — translate: <alt>+x`,
> mas o Wayland não entrega as teclas de outros apps ao `pynput`, então o atalho
> nunca dispara (nenhum `Hotkey triggered` aparece no log).

## Requisitos

```bash
# Wayland (GNOME)
sudo apt install wl-clipboard xclip python3-tk

# X11
sudo apt install xclip python3-tk
```

> No Wayland o `xclip` também é necessário: o `Ctrl+C` do popup copia a tradução com ele.

## Setup — Wayland (GNOME)

```bash
# 1. Cria o .venv e instala as dependências (não inicia o app)
make setup

# 2. Registra Alt+X como atalho global no GNOME
make register
```

Pronto. A cada `Alt+X` o GNOME executa
`.venv/bin/python -m quick_translate --once`, que lê a seleção, traduz, mostra o
popup e encerra. Nenhum processo fica rodando em segundo plano.

Confirme que o atalho foi registrado:

```bash
gsettings get org.gnome.settings-daemon.plugins.media-keys custom-keybindings
# deve conter '/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/quick-translate/'
```

> O atalho guarda o caminho absoluto do `.venv`. Se mover ou renomear a pasta do
> projeto (ou recriar o `.venv`), rode `make register` de novo.

## Setup — X11

```bash
# Cria o .venv, instala as dependências e inicia o daemon
make run
```

O daemon precisa ficar rodando para o atalho funcionar. Para iniciá-lo com a
sessão, adicione `<projeto>/.venv/bin/python -m quick_translate` aos aplicativos
de inicialização.

## Atalhos

| Atalho | Ação | Modo |
|---|---|---|
| `Alt+X` | Traduzir texto selecionado | ambos |
| `Alt+Z` | Inverter direção da tradução | só daemon (X11) |
| `Esc` ou clique fora | Fechar popup | ambos |
| `Ctrl+C` ou clique no popup | Copiar tradução e fechar | ambos |

A direção de tradução (AUTO→PT por padrão) é configurável no YAML abaixo.

## Configuração

Editável em `~/.config/quick-translate/config.yaml` (criado na primeira execução do daemon):

```yaml
hotkeys:
  translate: <alt>+x
  swap_lang: <alt>+z
translation:
  source: auto
  target: pt
popup:
  timeout_ms: 10000
  bg: '#1e1e2e'
  fg: '#cdd6f4'
  font_family: Sans
  font_size: 12
  max_width: 500
  padding: 12
```

> Os campos `hotkeys` são usados apenas no modo daemon (X11). No Wayland, o
> atalho é o definido em `register-shortcut.sh` (`<Alt>x`); para trocá-lo, edite
> `BINDING` no script e rode `make register` novamente.

## Debug

Log salvo em `~/.local/share/quick-translate/quick-translate.log`.

```bash
# Acompanhar log em tempo real
make logs
```

**Wayland** — selecione um texto e rode o mesmo comando que o atalho executa:

```bash
.venv/bin/python -m quick_translate --once --debug
```

**X11** — inicia o daemon com logs verbosos:

```bash
make debug
```

## Problemas comuns

**`Alt+X` não faz nada (Wayland)**

1. Verifique se há um daemon antigo rodando — ele não funciona no Wayland e
   deve ser encerrado:
   ```bash
   pgrep -af quick_translate
   pkill -f "python -m quick_translate$"
   ```
2. Verifique se o atalho está registrado (comando `gsettings` em
   [Setup — Wayland](#setup--wayland-gnome)). Se a lista estiver vazia (`@as []`),
   rode `make register`.
3. Verifique se `Alt+X` não conflita com outro atalho do GNOME
   (Configurações → Teclado → Atalhos de teclado).
4. Rode o modo one-shot manualmente (seção [Debug](#debug)) e veja o log.

**Log mostra `No text selected`**

Nada estava selecionado (seleção PRIMARY) nem copiado. Selecione o texto antes
de apertar o atalho.

**Log mostra `Google tentativa N/3 falhou: ... too many requests`**

O Google está limitando as requisições. O app cai automaticamente para o
MyMemory, que tem qualidade inferior, não detecta idioma (com `source: auto`
assume inglês) e recusa textos acima de ~500 caracteres. Aguarde alguns minutos
para o Google voltar a responder.

## Remover atalho do GNOME

```bash
make unregister
```
