# X360-0435 — fix(vulkan): end a disabled occlusion query only once

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0435-shiftglue-vulkan-end-disabled-occlusion-query-on.patch](./X360-0435-shiftglue-vulkan-end-disabled-occlusion-query-on.patch)

## O que corrige

**Resumo documentado no patch:** fix(vulkan): end a disabled occlusion query only once


> DisableHostOcclusionQueries recorded vkCmdEndQuery and then called
> EndSubmission while active_occlusion_query_ was still valid, so the
> submission end recorded a second vkCmdEndQuery for a query that was no
> longer active (VUID-vkCmdEndQuery-None-01923). Adreno, AMD and NVIDIA
> ignored it; Arm's Mali r44p1 driver dereferenced null in vkCmdEndQuery
> in about half the races on a Galaxy Tab S10 Ultra. Clear the state
> before the submission ends.
> 
> Tests: S10 Ultra race route 13 of 13 finished (about half crashed
> before); Odin 2 Portal race route 3 of 3
>  src/graphics/vulkan/command_processor.cpp | 8 ++++++--
>  1 file changed, 6 insertions(+), 2 deletions(-)

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); GPUs: Adreno, ARM Mali

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 88990216d6)` (sem numeração, commit `88990216d6`, Mon, 2 Nov 2026 01:43:51 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:7994; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0435-shiftglue-vulkan-end-disabled-occlusion-query-on/X360-0435-shiftglue-vulkan-end-disabled-occlusion-query-on.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0435-shiftglue-vulkan-end-disabled-occlusion-query-on/X360-0435-shiftglue-vulkan-end-disabled-occlusion-query-on.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
