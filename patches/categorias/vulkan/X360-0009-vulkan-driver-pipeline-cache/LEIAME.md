# X360-0009 — Vulkan driver pipeline cache

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0009-vulkan-driver-pipeline-cache.patch](./X360-0009-vulkan-driver-pipeline-cache.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: cache de pipelines do proprio driver (VkPipelineCache) guardada
- em disco. Sem ela, cada pipeline era compilado do zero pelo driver em cada
- arranque (10-30 ms no Adreno), o que dava os travoes nas transformacoes e nos
- poderes. O driver valida o cabecalho dos dados (fabricante, GPU, versao do
- driver), por isso um ficheiro de outro aparelho ou driver e simplesmente

**Arquivos alterados (3):** `include/rex/ui/vulkan/functions/device_1_0.inc`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L76)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L76)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0008-vulkan-driver-pipeline-cache.patch` (nº original `0008`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0008-vulkan-driver-pipeline-cache.patch` (nº original `0008`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0008-vulkan-driver-pipeline-cache.patch` (nº original `0008`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0008-vulkan-driver-pipeline-cache.patch` (nº original `0008`, commit `8b3faa7`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0008-vulkan-driver-pipeline-cache.patch (11215 B): diff diferente (-6 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0009-vulkan-driver-pipeline-cache/X360-0009-vulkan-driver-pipeline-cache.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0009-vulkan-driver-pipeline-cache/X360-0009-vulkan-driver-pipeline-cache.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
