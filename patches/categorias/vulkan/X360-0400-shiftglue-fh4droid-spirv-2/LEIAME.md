# X360-0400 — Shiftglue fh4droid spirv 2

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0400-shiftglue-fh4droid-spirv-2.patch](./X360-0400-shiftglue-fh4droid-spirv-2.patch)

## O que corrige

**Arquivos alterados (40):** `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_color_from_depth_ms_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_color_from_depth_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_color_from_uint_ms_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_color_from_uint_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_depth_dms_from_color_ms_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_depth_dms_from_color_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_depth_dms_from_depth_ms_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_depth_dms_from_depth_ps.h` (+32 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-fh4droid-spirv-2.patch` (sem numeração, commit `e175e354`, 2026-11-09)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/graphics/shaders/vulkan_spirv/fh1_native_transfer_color_from_depth_ms_ps.h: Arquivo ou diretório inexistente; erro: src/graphics/shaders/vulkan_spirv/fh1_native_transfer_`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0400-shiftglue-fh4droid-spirv-2/X360-0400-shiftglue-fh4droid-spirv-2.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0400-shiftglue-fh4droid-spirv-2/X360-0400-shiftglue-fh4droid-spirv-2.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
