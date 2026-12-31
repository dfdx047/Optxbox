# X360-0068 — Bl native linear depth fix

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0068-bl-native-linear-depth-fix.patch](./X360-0068-bl-native-linear-depth-fix.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst: profundidade linear (render nativo, passo 2), R32_SFLOAT direto.

**Arquivos alterados (2):** `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L209)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0067-bl-native-linear-depth-fix.patch` (nº original `0067`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0067-bl-native-linear-depth-fix.patch` (nº original `0067`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0067-bl-native-linear-depth-fix.patch` (nº original `0067`, commit `2b7e497`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0009, X360-0011, X360-0018, X360-0019, X360-0020 (+15)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:7138; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0032` (`depth-shortcut-format-fix`) (+10 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0068-bl-native-linear-depth-fix/X360-0068-bl-native-linear-depth-fix.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0068-bl-native-linear-depth-fix/X360-0068-bl-native-linear-depth-fix.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0067`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
