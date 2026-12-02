# X360-0142 — Xp memoize texture lookups by key and image views per

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0142-xp-memoize-texture-lookups-by-key-and-image-view.patch](./X360-0142-xp-memoize-texture-lookups-by-key-and-image-view.patch)

## O que corrige

**CVars definidas:** `texture_lookup_memo`

**Notas técnicas presentes no código do patch:**
- FindOrCreateTexture's memo in front of textures_ (texture_lookup_memo),
- direct-mapped by the key. An entry is dropped with its texture.
- GetView's memo (texture_lookup_memo): the arguments of the last call
- that returned a view, and the view.
- texture_lookup_memo: a direct-mapped memo by key in front of textures_

**Arquivos alterados (4):** `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0142-xp-memoize-texture-lookups-by-key-and-image-views-per.patch` (nº original `0142`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0142-xp-memoize-texture-lookups-by-key-and-image-views-per.patch` (nº original `0142`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0142-xp-memoize-texture-lookups-by-key-and-image-views-per.patch` (nº original `0142`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0036, X360-0062, X360-0123, X360-0131 (+27)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/texture/cache.cpp:669; erro: src/graphics/pipeline/texture/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0062` (`capture-texture-events`), `X360-0123` (`xp-keep-constant-0-1-swizzle-components-of-invalid-fe`), `X360-0131` (`xp-fix-base-map-selection-with-a-separate-mip-page`), `X360-0139` (`xp-reuse-texture-descriptor-sets-by-content-hash`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0050` (`vulkan-texture-replacement`), `X360-0072` (`render-into-texture`) (+22 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0142-xp-memoize-texture-lookups-by-key-and-image-view/X360-0142-xp-memoize-texture-lookups-by-key-and-image-view.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0142-xp-memoize-texture-lookups-by-key-and-image-view/X360-0142-xp-memoize-texture-lookups-by-key-and-image-view.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0142`).

## Como verificar

Verificar a presença e o efeito das CVars: `texture_lookup_memo`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
