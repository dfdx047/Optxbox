# X360-0421 — fix(ui): stop the android ui thread spinning in sdl_waitevent

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0421-shiftglue-android-ui-thread-no-sdl-waitevent-spi.patch](./X360-0421-shiftglue-android-ui-thread-no-sdl-waitevent-spi.patch)

## O que corrige

**Resumo documentado no patch:** fix(ui): stop the android ui thread spinning in sdl_waitevent


> SDL's Android SDL_WaitEvent pumps with a new poll sentinel on every
> pass, and adding it posts a wake to the thread about to wait, so the UI
> thread spun at a full core with no events. Nothing polls in cycles
> here, so the sentinel is turned off on Android.
> 
> Tests: on a Snapdragon 8 Elite the UI thread went from 99 % of a core
> to 1 % at the title screen
>  src/ui/windowed_app_context_sdl.cpp | 7 +++++++
>  1 file changed, 7 insertions(+)

**Arquivos alterados (1):** `src/ui/windowed_app_context_sdl.cpp`

## Onde funcionou

GPUs: Snapdragon 8 Elite

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 26824c612a)` (sem numeração, commit `26824c612a`, Thu, 1 Oct 2026 12:29:13 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0421-shiftglue-android-ui-thread-no-sdl-waitevent-spi/X360-0421-shiftglue-android-ui-thread-no-sdl-waitevent-spi.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0421-shiftglue-android-ui-thread-no-sdl-waitevent-spi/X360-0421-shiftglue-android-ui-thread-no-sdl-waitevent-spi.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
