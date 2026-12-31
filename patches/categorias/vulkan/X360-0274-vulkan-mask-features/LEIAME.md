# X360-0274 — Vulkan mask features

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0274-vulkan-mask-features.patch](./X360-0274-vulkan-mask-features.patch)

## O que corrige

**CVars definidas:** `vulkan_mask_features`

**Notas técnicas presentes no código do patch:**
- S3TC. vulkan_mask_features=textureCompressionBC takes the decompression fallbacks (as
- on Mali / PowerVR, which have no BC formats).

**Arquivos alterados (3):** `include/rex/ui/flags.h`, `src/graphics/vulkan/texture_cache.cpp`, `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

GPUs: ARM Mali

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0036-vulkan-mask-features.patch` (nº original `0036`, commit `13747e9`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:2587; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0274-vulkan-mask-features/X360-0274-vulkan-mask-features.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_mask_features`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
