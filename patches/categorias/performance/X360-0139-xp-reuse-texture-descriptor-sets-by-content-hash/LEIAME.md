# X360-0139 — Xp reuse texture descriptor sets by content hash

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0139-xp-reuse-texture-descriptor-sets-by-content-hash.patch](./X360-0139-xp-reuse-texture-descriptor-sets-by-content-hash.patch)

## O que corrige

**CVars definidas:** `vulkan_cache_texture_descriptors`, `vulkan_texture_descriptor_set_frame_reuse`

**Notas técnicas presentes no código do patch:**
- Incremented whenever a texture (with its image views) or a sampler is
- destroyed, so a host object handle seen before can't be mistaken for the
- same object if its value comes back from a new creation (used for the
- texture descriptor set reuse in the Vulkan command processor).
- Shared by all texture cache instances, so a recreated cache never repeats

**Arquivos alterados (5):** `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/vulkan/command_processor.h`, `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0139-xp-reuse-texture-descriptor-sets-by-content-hash.patch` (nº original `0139`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0139-xp-reuse-texture-descriptor-sets-by-content-hash.patch` (nº original `0139`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0139-xp-reuse-texture-descriptor-sets-by-content-hash.patch` (nº original `0139`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0036, X360-0062, X360-0123, X360-0131 (+72)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:24; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0062` (`capture-texture-events`), `X360-0123` (`xp-keep-constant-0-1-swizzle-components-of-invalid-fe`), `X360-0131` (`xp-fix-base-map-selection-with-a-separate-mip-page`), `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0138` (`xp-bind-the-guest-dma-index-buffer-once-per-submissio`), `X360-0054` (`cvar-gpu-debug-log-draws`), `X360-0090` (`vulkan-below-1x`) (+67 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0139-xp-reuse-texture-descriptor-sets-by-content-hash/X360-0139-xp-reuse-texture-descriptor-sets-by-content-hash.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0139-xp-reuse-texture-descriptor-sets-by-content-hash/X360-0139-xp-reuse-texture-descriptor-sets-by-content-hash.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0139`).

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_cache_texture_descriptors`, `vulkan_texture_descriptor_set_frame_reuse`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
