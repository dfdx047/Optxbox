# X360-0122 — Xp keep write after write barriers on resolve dest te

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0122-xp-keep-write-after-write-barriers-on-resolve-de.patch](./X360-0122-xp-keep-write-after-write-barriers-on-resolve-de.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Not skipped when equal: write after write keeps the same masks and layout
- (XenDroid Plus b48e87ad1).
- Not skipped when equal: two passes writing the texture in a row still need
- the write-after-write dependency.

**Arquivos alterados (1):** `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0122-xp-keep-write-after-write-barriers-on-resolve-dest-te.patch` (nº original `0122`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0122-xp-keep-write-after-write-barriers-on-resolve-dest-te.patch` (nº original `0122`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0122-xp-keep-write-after-write-barriers-on-resolve-dest-te.patch` (nº original `0122`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0011, X360-0018, X360-0019, X360-0020, X360-0021 (+19)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:2295; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0044` (`resolve-early-transition`), `X360-0045` (`sample-transition-diagnostic`) (+14 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0122-xp-keep-write-after-write-barriers-on-resolve-de/X360-0122-xp-keep-write-after-write-barriers-on-resolve-de.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0122-xp-keep-write-after-write-barriers-on-resolve-de/X360-0122-xp-keep-write-after-write-barriers-on-resolve-de.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0122`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
