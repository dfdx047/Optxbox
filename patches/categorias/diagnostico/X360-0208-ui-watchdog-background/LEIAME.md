# X360-0208 — the UI watchdog is quiet while the app is off screen

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0208-ui-watchdog-background.patch](./X360-0208-ui-watchdog-background.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0193: the UI watchdog is quiet while the app is off screen


> Dragon Burst 0193: the UI watchdog is quiet while the app is off screen
> 
> With the app in the background SDL holds the UI thread in its pause (SDL_HINT_ANDROID_BLOCK_ON_PAUSE), so the
> watchdog from 0192 (the PC's b5ef429) logged "the window hasn't answered for 5 s, 15 s, 30 s" on every Home.
> SetUIWatchdogBackground (called by the app with the background pause) holds the reports and starts the count of a
> stall again on return.

**Arquivos alterados (2):** `include/rex/ui/ui_watchdog.h`, `src/ui/ui_watchdog.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0193-ui-watchdog-background.patch` (nº original `0193`, commit `988b8af`, 2026-10-29)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/ui/ui_watchdog.h: Arquivo ou diretório inexistente; erro: src/ui/ui_watchdog.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0208-ui-watchdog-background/X360-0208-ui-watchdog-background.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
