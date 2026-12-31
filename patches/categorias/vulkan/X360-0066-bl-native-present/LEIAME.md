# X360-0066 — Bl native present

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0066-bl-native-present.patch](./X360-0066-bl-native-present.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing

**Notas técnicas presentes no código do patch:**
- Dragon Burst (render nativo, dbz3_bl_native_present): o Burst Limit acaba cada frame de
- luta a copiar a imagem pronta (0E1F1000, resolvida depois do HUD) para o render target
- com um quad (VS 4666C5A9092B03DD, PS EC9B52789DD888F2: tex * cor de VS c5) e a resolve-la
- para o frontbuffer. Com a cor branca a copia e identidade: salta-se o quad e o resolve
- e o presenter le direto a textura da imagem pronta (o fetch constant do quad).

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L56, Dragon-Burst/docs/ESTADO.md#L207, Dragon-Burst/docs/ESTADO.md#L579)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0065-bl-native-present.patch` (nº original `0065`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0065-bl-native-present.patch` (nº original `0065`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0065-bl-native-present.patch` (nº original `0065`, commit `1d928cf`, 2026-10-15)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+23)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:134; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+18 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0066-bl-native-present/X360-0066-bl-native-present.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0066-bl-native-present/X360-0066-bl-native-present.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0065`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_present`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
