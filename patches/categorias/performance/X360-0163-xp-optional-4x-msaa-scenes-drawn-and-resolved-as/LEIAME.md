# X360-0163 — Xp optional 4x msaa scenes drawn and resolved as 2x

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as.patch](./X360-0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as.patch)

## O que corrige

**CVars definidas:** `msaa_4x_as_2x`

**Notas técnicas presentes no código do patch:**
- msaa_4x_as_2x (XenDroid Plus 44b2f6fef): the guest's 4x MSAA surface info of a resolve
- rewritten to 2x like the draws of its surface (IssueCopy restores it).
- msaa_4x_as_2x: records the 1x surfaces of a draw or resolve, or for a 4x one, returns whether
- it must stay 4x - a used surface of it is also used as 1x (its samples read as pixels), or
- drawn with one that is. used_render_targets: bit 0 - depth, 1 + i - color i.

**Arquivos alterados (2):** `include/rex/graphics/vulkan/command_processor.h`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as-2x.patch` (nº original `0163`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as-2x.patch` (nº original `0163`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as-2x.patch` (nº original `0163`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0034, X360-0035, X360-0138, X360-0139, X360-0141 (+62)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:291; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0138` (`xp-bind-the-guest-dma-index-buffer-once-per-submissio`), `X360-0139` (`xp-reuse-texture-descriptor-sets-by-content-hash`), `X360-0141` (`xp-cache-sampler-parameters-and-handles-across-draws`), `X360-0157` (`xp-optional-mid-frame-and-after-drain-submissions`), `X360-0162` (`xp-draw-4x-depth-only-and-simple-passes-into-the-1x-s`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`) (+57 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as/X360-0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as/X360-0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0163`).

## Como verificar

Verificar a presença e o efeito das CVars: `msaa_4x_as_2x`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
