# X360-0152 — Xp load 32 64 bit textures with coalesced untiling

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0152-xp-load-32-64-bit-textures-with-coalesced-untili.patch](./X360-0152-xp-load-32-64-bit-textures-with-coalesced-untili.patch)

## O que corrige

**CVars definidas:** `vulkan_texture_load_coalesced`

**Notas técnicas presentes no código do patch:**
- vulkan_texture_load_coalesced variants (32bpb, 64bpb, depth, 10:11:11 / 11:11:10).
- 2-bit (xenos::Endian) and 3-bit (xenos::Endian128).
- Can also swap two packed 16-bit values.
- ColorFormat packing, according to the Direct3D 11.3 functional specification.
- Signed fraction uses the positive endpoint, then keeps the destination

**Arquivos alterados (27):** `include/rex/graphics/vulkan/texture_cache.h`, `scripts/shaders/compile_shader_spirv.py`, `src/graphics/shaders/endian.xesli`, `src/graphics/shaders/pixel_formats.xesli`, `src/graphics/shaders/texture_address.xesli`, `src/graphics/shaders/texture_load.xesli`, `src/graphics/shaders/texture_load_32bpb.xesli`, `src/graphics/shaders/texture_load_32bpb_64bpb.xesli` (+19 arquivos)

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0152-xp-load-32-64-bit-textures-with-coalesced-untiling.patch` (nº original `0152`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0152-xp-load-32-64-bit-textures-with-coalesced-untiling.patch` (nº original `0152`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0152-xp-load-32-64-bit-textures-with-coalesced-untiling.patch` (nº original `0152`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0029, X360-0039, X360-0050, X360-0072 (+24)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:52; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0050` (`vulkan-texture-replacement`), `X360-0072` (`render-into-texture`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0075` (`rit-non-storage-textures`), `X360-0081` (`bl-native-contour`), `X360-0090` (`vulkan-below-1x`), `X360-0092` (`native-steps-below-1x`) (+19 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0152-xp-load-32-64-bit-textures-with-coalesced-untili/X360-0152-xp-load-32-64-bit-textures-with-coalesced-untili.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0152-xp-load-32-64-bit-textures-with-coalesced-untili/X360-0152-xp-load-32-64-bit-textures-with-coalesced-untili.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0152`).

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_texture_load_coalesced`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
