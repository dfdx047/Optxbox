# X360-0157 — Xp optional mid frame and after drain submissions

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0157-xp-optional-mid-frame-and-after-drain-submission.patch](./X360-0157-xp-optional-mid-frame-and-after-drain-submission.patch)

## O que corrige

**CVars definidas:** `vulkan_mid_frame_submission_draws`, `vulkan_drained_submission_draws`

**Notas técnicas presentes no código do patch:**
- vulkan_drained_submission_draws: the GPU now waits for the next submission.
- Draws recorded into the currently open submission (vulkan_mid_frame_submission_draws).
- The first submission after the GPU was last awaited until it had nothing left to do
- (vulkan_drained_submission_draws).
- XenDroid Plus 0e8dea51a / 562405fec.

**Arquivos alterados (2):** `include/rex/graphics/vulkan/command_processor.h`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DarkSoulsAndroid/PROGRESS.md#L69, DarkSoulsAndroid/PROGRESS.md#L70, DarkSoulsAndroid/README.md#L69)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0157-xp-optional-mid-frame-and-after-drain-submissions.patch` (nº original `0157`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0157-xp-optional-mid-frame-and-after-drain-submissions.patch` (nº original `0157`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0157-xp-optional-mid-frame-and-after-drain-submissions.patch` (nº original `0157`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0034, X360-0035, X360-0138, X360-0139, X360-0141 (+59)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:6546; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0138` (`xp-bind-the-guest-dma-index-buffer-once-per-submissio`), `X360-0139` (`xp-reuse-texture-descriptor-sets-by-content-hash`), `X360-0141` (`xp-cache-sampler-parameters-and-handles-across-draws`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`) (+54 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0157-xp-optional-mid-frame-and-after-drain-submission/X360-0157-xp-optional-mid-frame-and-after-drain-submission.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0157-xp-optional-mid-frame-and-after-drain-submission/X360-0157-xp-optional-mid-frame-and-after-drain-submission.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0157`).

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_mid_frame_submission_draws`, `vulkan_drained_submission_draws`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
