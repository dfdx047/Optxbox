# X360-0085 — Bl native blur

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0085-bl-native-blur.patch](./X360-0085-bl-native-blur.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_skip_null_draws`: Salta draws que nao escrevem nada (sem cor, sem profundidade/stencil, sem memexport, fora de consultas de oclusao): os 24 pontos de cada frame do BL

**Notas técnicas presentes no código do patch:**
- bit 3: desfoque vertical
- Desfoque 640 vertical: VS 66B048, c254 = (-6, 0, 2, 0), c255 = (5, 1, 3, 4); UV 0,5..640,5.
- Desfoque 640 horizontal: VS 4212920, c254 = (2, 0, -6, 0), c255 = (5, 1, 3, 4).
- Pesos dos pares +-1..+-5 e a escala final c0 * c255.z (o PS faz este mul em fp32).
- desfoque 640 (PS 97906B6915CE1A5E, alvo 640x360), duas vezes: VS 66B048B2F9FEDDB4 na

**Arquivos alterados (3):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L646, Dragon-Burst/docs/ESTADO.md#L648)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0084-bl-native-blur.patch` (nº original `0084`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0084-bl-native-blur.patch` (nº original `0084`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0084-bl-native-blur.patch` (nº original `0084`, commit `e5be345`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+48)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:199; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+43 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0085-bl-native-blur/X360-0085-bl-native-blur.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0085-bl-native-blur/X360-0085-bl-native-blur.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0084`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_blur`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
