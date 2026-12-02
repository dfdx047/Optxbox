# X360-0261 — Startup fps overlay

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0261-startup-fps-overlay.patch](./X360-0261-startup-fps-overlay.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `gpu_plugin`: GPU emulation plugin to load at startup (e.g. 'xenos'); empty disables GPU emulation

**Notas técnicas presentes no código do patch:**
- Compact: only the guest frame rate ("60 fps"), in the top right corner.
- Compact mode (the startup flag): only the guest frame rate, e.g. "60 fps", from the guest
- frame times averaged over half a second (with frame generation this is the game's own rate).
- Top right: clear of the game's menus and of the test scripts' colour probes.

**Arquivos alterados (3):** `include/rex/ui/overlay/debug_overlay.h`, `src/ui/overlay/debug_overlay.cpp`, `src/ui/rex_app.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0023-startup-fps-overlay.patch` (nº original `0023`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f5337cd; diverge em 465f9ef)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/ui/overlay/debug_overlay.h:31; erro: include/rex/ui/overlay/debug_overlay.h: patch não se aplica`).
  - Standalone em `rexglue-sdk` 0.10.0 (`f5337cd`): **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0261-startup-fps-overlay/X360-0261-startup-fps-overlay.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `show_debug_overlay`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
