# X360-0067 — Bl native linear depth

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0067-bl-native-linear-depth.patch](./X360-0067-bl-native-linear-depth.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing

**Notas técnicas presentes no código do patch:**
- Dragon Burst: render nativo, passo 2 - o quad da profundidade linear pode ser saltado
- (destino ja conhecido, texturas com imageStore, profundidade num so render target)?
- Dragon Burst: render nativo, passo 2 (profundidade linear por compute).
- Dragon Burst: render nativo, passo 2 (definido em render_target_cache.cpp).
- Dragon Burst: render nativo, passo 2 - profundidade linear (ver dbz3_native_ld em

**Arquivos alterados (4):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L208, Dragon-Burst/docs/ESTADO.md#L209, Dragon-Burst/docs/ESTADO.md#L589)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0066-bl-native-linear-depth.patch` (nº original `0066`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0066-bl-native-linear-depth.patch` (nº original `0066`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0066-bl-native-linear-depth.patch` (nº original `0066`, commit `2b7e497`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0001 (+36)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:814; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`) (+31 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0067-bl-native-linear-depth/X360-0067-bl-native-linear-depth.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0067-bl-native-linear-depth/X360-0067-bl-native-linear-depth.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0066`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_linear_depth`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
