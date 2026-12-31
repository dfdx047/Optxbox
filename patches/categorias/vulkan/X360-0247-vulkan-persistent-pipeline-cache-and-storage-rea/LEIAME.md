# X360-0247 — Vulkan persistent pipeline cache and storage read fix

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0247-vulkan-persistent-pipeline-cache-and-storage-rea.patch](./X360-0247-vulkan-persistent-pipeline-cache-and-storage-rea.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Persistent driver pipeline cache (VkPipelineCache), saved next to the shader storage so a later
- launch does not recompile every pipeline from scratch.
- "a+" is positioned at the END for reading by Android's libc (glibc starts at the beginning), so
- without this the stored pipelines were never read back and the storage was rebuilt every launch.

**Arquivos alterados (3):** `include/rex/graphics/vulkan/pipeline_cache.h`, `include/rex/ui/vulkan/functions/device_1_0.inc`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0009-vulkan-persistent-pipeline-cache-and-storage-read-fix.patch` (nº original `0009`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0247-vulkan-persistent-pipeline-cache-and-storage-rea/X360-0247-vulkan-persistent-pipeline-cache-and-storage-rea.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0247-vulkan-persistent-pipeline-cache-and-storage-rea/X360-0247-vulkan-persistent-pipeline-cache-and-storage-rea.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
