# X360-0161 — Xp skip the ownership transfers a rectangle draw over

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0161-xp-skip-the-ownership-transfers-a-rectangle-draw.patch](./X360-0161-xp-skip-the-ownership-transfers-a-rectangle-draw.patch)

## O que corrige

**CVars definidas:** `skip_overwritten_transfers`, `skip_overwritten_transfers_cutout`

**Notas técnicas presentes no código do patch:**
- XenDroid Plus vulkan_depth_4x_as_1x: for the current draw only, it renders into the EDRAM of a
- 4x MSAA surface as the 1x surface twice as wide and tall that the same tiles hold (the 2x2
- samples of a pixel are laid out like 2x2 pixels), with the surface info rewritten to that 1x
- surface - the draw's scale and its estimated extent (in the guest's 4x pixels) double.
- XenDroid Plus skip_overwritten_transfers: for the current draw only, whether its pixel shader

**Arquivos alterados (6):** `include/rex/graphics/pipeline/render_target/cache.h`, `include/rex/graphics/util/draw_extent_estimator.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/util/draw_extent_estimator.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0161-xp-skip-the-ownership-transfers-a-rectangle-draw-over.patch` (nº original `0161`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0161-xp-skip-the-ownership-transfers-a-rectangle-draw-over.patch` (nº original `0161`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0161-xp-skip-the-ownership-transfers-a-rectangle-draw-over.patch` (nº original `0161`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0033, X360-0034, X360-0039 (+85)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/render_target/cache.cpp:59; erro: src/graphics/pipeline/render_target/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0033` (`rt-direct-elide-restores`), `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0047` (`restore-identity-check`), `X360-0031` (`rt-direct-transfer-log`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0048` (`effects-toggles-defaults`), `X360-0073` (`selftest-switches-rit-diagnostics`) (+80 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0161-xp-skip-the-ownership-transfers-a-rectangle-draw/X360-0161-xp-skip-the-ownership-transfers-a-rectangle-draw.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0161-xp-skip-the-ownership-transfers-a-rectangle-draw/X360-0161-xp-skip-the-ownership-transfers-a-rectangle-draw.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0161`).

## Como verificar

Verificar a presença e o efeito das CVars: `skip_overwritten_transfers`, `skip_overwritten_transfers_cutout`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
