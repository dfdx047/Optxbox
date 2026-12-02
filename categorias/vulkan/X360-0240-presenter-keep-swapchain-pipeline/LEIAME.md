# X360-0240 — Presenter keep swapchain pipeline

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0240-presenter-keep-swapchain-pipeline.patch](./X360-0240-presenter-keep-swapchain-pipeline.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Remember which render pass format this pipeline was built for. Nothing else ever
- assigned swapchain_format, so it stayed VK_FORMAT_UNDEFINED, never matched the
- render pass format above, and every frame waited for the GPU, destroyed this
- pipeline and recompiled it (84% of the UI thread on Adreno, whose shader compiler

**Arquivos alterados (1):** `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

GPUs: Adreno

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0002-presenter-keep-swapchain-pipeline.patch` (nº original `0002`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0240-presenter-keep-swapchain-pipeline/X360-0240-presenter-keep-swapchain-pipeline.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0240-presenter-keep-swapchain-pipeline/X360-0240-presenter-keep-swapchain-pipeline.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
