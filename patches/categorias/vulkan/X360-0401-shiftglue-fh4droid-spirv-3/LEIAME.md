# X360-0401 — Shiftglue fh4droid spirv 3

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0401-shiftglue-fh4droid-spirv-3.patch](./X360-0401-shiftglue-fh4droid-spirv-3.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Generated from ../texture_transcode_bc_astc.cs.glsl with glslc (see the build line there).

**Arquivos alterados (23):** `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_stencil_from_depth_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_stencil_from_uint_ms_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_stencil_from_uint_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_stencil_from_words_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_uint_dms_from_color_ms_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_uint_dms_from_color_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_uint_dms_from_depth_ms_ps.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_transfer_uint_dms_from_depth_ps.h` (+15 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-fh4droid-spirv-3.patch` (sem numeração, commit `001eebc2`, 2026-11-21)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/graphics/shaders/vulkan_spirv/fh1_native_transfer_stencil_from_depth_ps.h: Arquivo ou diretório inexistente; erro: src/graphics/shaders/vulkan_spirv/fh1_native_transfer_s`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0401-shiftglue-fh4droid-spirv-3/X360-0401-shiftglue-fh4droid-spirv-3.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0401-shiftglue-fh4droid-spirv-3/X360-0401-shiftglue-fh4droid-spirv-3.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
