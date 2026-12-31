# X360-0399 — Shiftglue fh4droid spirv 1

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0399-shiftglue-fh4droid-spirv-1.patch](./X360-0399-shiftglue-fh4droid-spirv-1.patch)

## O que corrige

**Arquivos alterados (20):** `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_color_cs.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_color_ms_cs.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_depth_cs.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_depth_ms_cs.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_uint_cs.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_uint_ms_cs.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_memory_color_cs.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_memory_color_ms_cs.h` (+12 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-fh4droid-spirv-1.patch` (sem numeração, commit `e175e354`, 2026-11-09)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_color_cs.h: Arquivo ou diretório inexistente; erro: src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_colo`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0399-shiftglue-fh4droid-spirv-1/X360-0399-shiftglue-fh4droid-spirv-1.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0399-shiftglue-fh4droid-spirv-1/X360-0399-shiftglue-fh4droid-spirv-1.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
