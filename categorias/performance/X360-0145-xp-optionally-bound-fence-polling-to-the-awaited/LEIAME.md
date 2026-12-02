# X360-0145 — Xp optionally bound fence polling to the awaited subm

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0145-xp-optionally-bound-fence-polling-to-the-awaited.patch](./X360-0145-xp-optionally-bound-fence-polling-to-the-awaited.patch)

## O que corrige

**CVars definidas:** `vulkan_bounded_fence_collection`

**Notas técnicas presentes no código do patch:**
- vulkan_bounded_fence_collection: a status poll of a still-pending fence
- blocks until it retires on Turnip/kgsl, so when awaiting a specific
- submission, don't poll the newer ones (which would wait for the whole
- queue to drain).

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Drivers: Mesa Turnip, KGSL (Adreno)

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0145-xp-optionally-bound-fence-polling-to-the-awaited-subm.patch` (nº original `0145`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0145-xp-optionally-bound-fence-polling-to-the-awaited-subm.patch` (nº original `0145`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0145-xp-optionally-bound-fence-polling-to-the-awaited-subm.patch` (nº original `0145`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+57)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:289; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+52 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0145-xp-optionally-bound-fence-polling-to-the-awaited/X360-0145-xp-optionally-bound-fence-polling-to-the-awaited.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0145-xp-optionally-bound-fence-polling-to-the-awaited/X360-0145-xp-optionally-bound-fence-polling-to-the-awaited.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0145`).

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_bounded_fence_collection`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
