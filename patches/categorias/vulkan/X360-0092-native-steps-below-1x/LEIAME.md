# X360-0092 — Native steps below 1x

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0092-native-steps-below-1x.patch](./X360-0092-native-steps-below-1x.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst: the rectangle size in guest pixels (aligned to 8 like width_div_8 /
- height_div_8). The same as the host size at 1x; below 1x (draw_resolution_percent) the
- host rectangle is that percent of it - the native-renderer steps find the destination
- textures (keyed by guest size) with it.
- Dragon Burst: os passos do render nativo que substituem passes do jogo por computes ou

**Arquivos alterados (7):** `include/rex/graphics/util/draw.h`, `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/util/draw.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57); GPUs: Mali-G57; Drivers: Mesa Turnip *(evidência: ProjectSwordMan/CLAUDE.md#L69, Dragon-Burst/CHANGELOG.md#L406, Dragon-Burst/CHANGELOG.md#L437)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: ProjectSwordMan/CLAUDE.md#L69, Dragon-Burst/CHANGELOG.md#L406, Dragon-Burst/CHANGELOG.md#L437)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0091-native-steps-below-1x.patch` (nº original `0091`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0091-native-steps-below-1x.patch` (nº original `0091`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0091-native-steps-below-1x.patch` (nº original `0091`, commit `360e367`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+58)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:167; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+53 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0092-native-steps-below-1x/X360-0092-native-steps-below-1x.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0092-native-steps-below-1x/X360-0092-native-steps-below-1x.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0091`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
