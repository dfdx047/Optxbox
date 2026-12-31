# X360-0096 — Draw copy to texture

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0096-draw-copy-to-texture.patch](./X360-0096-draw-copy-to-texture.patch)

## O que corrige

**CVars definidas:** `dbz3_direct_resolve_draw`

**Notas técnicas presentes no código do patch:**
- Os tamanhos do pos do Burst Limit (1280x720 e 640x360) exatos a esta percentagem.
- Dragon Burst (0095, dbz3_direct_resolve_draw): copia por desenho para uma textura 8888 sem
- STORAGE (no Mali todas, por causa da vista SNORM): um passe com a vista da textura como
- alvo de cor (0074) e um triangulo de ecra inteiro que le a origem texel a texel
- (texelFetch em gl_FragCoord). bgra: vista B8G8R8A8 (troca R/B, como o resolve). A origem e

**Arquivos alterados (3):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali *(evidência: Dragon-Burst/docs/ESTADO.md#L59, Dragon-Burst/docs/ESTADO.md#L102)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L59, Dragon-Burst/docs/ESTADO.md#L102)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0095-draw-copy-to-texture.patch` (nº original `0095`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0095-draw-copy-to-texture.patch` (nº original `0095`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0095-draw-copy-to-texture.patch` (nº original `0095`, commit `8255e50`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+58)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:186; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+53 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0096-draw-copy-to-texture/X360-0096-draw-copy-to-texture.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0096-draw-copy-to-texture/X360-0096-draw-copy-to-texture.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0095`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_direct_resolve_draw`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
