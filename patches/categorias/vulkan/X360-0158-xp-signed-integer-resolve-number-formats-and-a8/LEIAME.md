# X360-0158 — Xp signed integer resolve number formats and a8 alpha

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0158-xp-signed-integer-resolve-number-formats-and-a8.patch](./X360-0158-xp-signed-integer-resolve-number-formats-and-a8.patch)

## O que corrige

**CVars definidas:** `accurate_resolve_number_formats`, `resolve_copy_dest_number_packing`, `resolve_a8_selects_alpha`

**Notas técnicas presentes no código do patch:**
- resolve_a8_selects_alpha: kFull8bpp for k_8 with the red/blue swap (unscaled only; the
- accurate kFull8bpp itself with accurate_resolve_number_formats).
- `wrap = false` can be used if it's known that the resulting tile indices
- can't exceed 11 bits, and the modulo operator doesn't need to be performed to
- access the data in the render targets that are located in both ends of the

**Arquivos alterados (22):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/shaders/edram.xesli`, `src/graphics/shaders/resolve.xesli`, `src/graphics/shaders/resolve_full_128bpp.xesli`, `src/graphics/shaders/resolve_full_128bpp_accurate.cs.xesl`, `src/graphics/shaders/resolve_full_16bpp.xesli`, `src/graphics/shaders/resolve_full_16bpp_accurate.cs.xesl`, `src/graphics/shaders/resolve_full_32bpp.xesli` (+14 arquivos)

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0158-xp-signed-integer-resolve-number-formats-and-a8-alpha.patch` (nº original `0158`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0158-xp-signed-integer-resolve-number-formats-and-a8-alpha.patch` (nº original `0158`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0158-xp-signed-integer-resolve-number-formats-and-a8-alpha.patch` (nº original `0158`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+40)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:41; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+35 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0158-xp-signed-integer-resolve-number-formats-and-a8/X360-0158-xp-signed-integer-resolve-number-formats-and-a8.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0158-xp-signed-integer-resolve-number-formats-and-a8/X360-0158-xp-signed-integer-resolve-number-formats-and-a8.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0158`).

## Como verificar

Verificar a presença e o efeito das CVars: `accurate_resolve_number_formats`, `resolve_copy_dest_number_packing`, `resolve_a8_selects_alpha`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
