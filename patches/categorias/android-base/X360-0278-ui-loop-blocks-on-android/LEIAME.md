# X360-0278 — Ui loop blocks on android

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0278-ui-loop-blocks-on-android.patch](./X360-0278-ui-loop-blocks-on-android.patch)

## O que corrige

**CVars definidas:** `ui_loop_event_log`

**Notas técnicas presentes no código do patch:**
- Dragon Blast (0043): diagnostic for the UI thread's SDL loop (see RunMainMessageLoop).
- Dragon Blast (0043): on Android the loop never blocked and held a core at 100% (2026-11-13, Poco X6 Pro: 96% of
- a mid core, mostly clock_gettime under SDL_UpdateJoysticks). SDL 3.5's SDL_WaitEventTimeoutNS pumps before each
- wait, the pump takes the poll sentinel out of the queue and adds it again at the end, and on Android every
- added event posts a lifecycle WAKE - so the wait that follows returns at once, and so on. The sentinel only

**Arquivos alterados (1):** `src/ui/windowed_app_context_sdl.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6)

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0043-ui-loop-blocks-on-android.patch` (nº original `0043`, commit `b458075`, 2026-11-13)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0278-ui-loop-blocks-on-android/X360-0278-ui-loop-blocks-on-android.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0278-ui-loop-blocks-on-android/X360-0278-ui-loop-blocks-on-android.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `ui_loop_event_log`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
