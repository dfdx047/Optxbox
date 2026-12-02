# X360-0146 — Xp optional wait reg mem re check backoff 200 us cap

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0146-xp-optional-wait-reg-mem-re-check-backoff-200-us.patch](./X360-0146-xp-optional-wait-reg-mem-re-check-backoff-200-us.patch)

## O que corrige

**CVars definidas:** `wait_reg_mem_backoff`, `wait_reg_mem_backoff_max_us`

**Notas técnicas presentes no código do patch:**
- Sleep before the next re-check with wait_reg_mem_backoff.
- Most of these waits are met by the guest CPU long before the
- guest's poll interval runs out - re-check early and often, then
- settle on the guest interval for genuinely long waits (vblank
- counters), or on wait_reg_mem_backoff_max_us.

**Arquivos alterados (1):** `src/graphics/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0146-xp-optional-wait-reg-mem-re-check-backoff-200-us-cap.patch` (nº original `0146`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0146-xp-optional-wait-reg-mem-re-check-backoff-200-us-cap.patch` (nº original `0146`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0146-xp-optional-wait-reg-mem-re-check-backoff-200-us-cap.patch` (nº original `0146`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0056, X360-0105, X360-0106, X360-0109 (+4)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/command_processor.cpp:44; erro: src/graphics/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0056` (`gpu-startup-diagnostics`), `X360-0105` (`gpu-freeze-replay`), `X360-0106` (`freeze-replay-in-waits`), `X360-0109` (`freeze-record-flattened-frame`), `X360-0111` (`freeze-hold-frame-skip-ps-setter`), `X360-0117` (`freeze-replay-restore-state`), `X360-0118` (`freeze-replay-frame-start-state`), `X360-0143` (`xp-publish-the-ring-read-pointer-every-rb-blksz-dword`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0146-xp-optional-wait-reg-mem-re-check-backoff-200-us/X360-0146-xp-optional-wait-reg-mem-re-check-backoff-200-us.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0146-xp-optional-wait-reg-mem-re-check-backoff-200-us/X360-0146-xp-optional-wait-reg-mem-re-check-backoff-200-us.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0146`).

## Como verificar

Verificar a presença e o efeito das CVars: `wait_reg_mem_backoff`, `wait_reg_mem_backoff_max_us`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
