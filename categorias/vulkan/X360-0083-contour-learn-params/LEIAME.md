# X360-0083 — Contour learn params

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0083-contour-learn-params.patch](./X360-0083-contour-learn-params.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0082: os parametros do quad servem tambem para aprender o destino no resolve seguinte (sem
- isto o resolve comparava com largura 0 e o destino nunca era aprendido; RP5 17/10 03:24).

**Arquivos alterados (1):** `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Driver Qualcomm do sistema *(evidência: Dragon-Burst/docs/ESTADO.md#L627)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L627)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0082-contour-learn-params.patch` (nº original `0082`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0082-contour-learn-params.patch` (nº original `0082`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0082-contour-learn-params.patch` (nº original `0082`, commit `9a7b31c`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0009, X360-0011, X360-0018, X360-0019, X360-0020 (+22)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:8006; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0032` (`depth-shortcut-format-fix`) (+17 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0083-contour-learn-params/X360-0083-contour-learn-params.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0083-contour-learn-params/X360-0083-contour-learn-params.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0082`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
