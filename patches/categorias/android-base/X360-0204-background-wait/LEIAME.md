# X360-0204 — guest waits for the app while it is in the background

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0204-background-wait.patch](./X360-0204-background-wait.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0189: guest waits for the app while it is in the background


> Dragon Burst 0189: guest waits for the app while it is in the background
> 
> The app (Android) sets rex_background_wait, defined in the runtime next to rex_vdswap_hook (the xenos plugin is loaded
> at run time). It waits while the game is off screen and says whether it waited. Called by the vsync worker before
> each round (when it waited, the vblanks are counted again from then on, so the time spent stopped is not fired as a
> burst of interrupts), by the command processor's idle loop instead of its 5 ms waits and before a WAIT_REG_MEM wait
> (the vblank or the game it waits for does not come while stopped), and at the start of KeDelayExecutionThread and
> NtYieldExecution, so guest threads that poll...

**Arquivos alterados (4):** `src/graphics/command_processor.cpp`, `src/graphics/graphics_system.cpp`, `src/kernel/xboxkrnl/xboxkrnl_threading.cpp`, `src/kernel/xboxkrnl/xboxkrnl_video.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0189-background-wait.patch` (nº original `0189`, commit `cfdffa4`, 2026-10-29)
- **DragonFury**: `patches/0079-background-wait.patch` (nº original `0079`, commit `68e330b`, 2026-10-30)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0079-background-wait.patch (5215 B): diff diferente (-3 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0056, X360-0105, X360-0106, X360-0109 (+9)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/command_processor.cpp:107; erro: src/graphics/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0056` (`gpu-startup-diagnostics`), `X360-0105` (`gpu-freeze-replay`), `X360-0106` (`freeze-replay-in-waits`), `X360-0109` (`freeze-record-flattened-frame`), `X360-0111` (`freeze-hold-frame-skip-ps-setter`), `X360-0117` (`freeze-replay-restore-state`), `X360-0118` (`freeze-replay-frame-start-state`), `X360-0143` (`xp-publish-the-ring-read-pointer-every-rb-blksz-dword`), `X360-0146` (`xp-optional-wait-reg-mem-re-check-backoff-200-us-cap`) (+4 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0204-background-wait/X360-0204-background-wait.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0204-background-wait/X360-0204-background-wait.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0189`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
