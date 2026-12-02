# X360-0436 — fix(vulkan): read the pipeline's pending flag before its

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0436-shiftglue-vulkan-pipeline-pending-flag-order.patch](./X360-0436-shiftglue-vulkan-pipeline-pending-flag-order.patch)

## O que corrige

**Resumo documentado no patch:** fix(vulkan): read the pipeline's pending flag before its


> handle
> 
> A creation worker stores the built pipeline and then clears the
> placeholder flag. The draw-side lookups read the handle first and the
> flag second, so a build that finished between the two loads looked like
> a null pipeline that was not pending, and the draw failed once with
> "IssueDraw failed at pipeline_lookup" (1 in 14 FH1 race runs at 2x on
> an RTX 4080). Load the flag first: a cleared flag then guarantees the
> pipeline is visible.
> 
> Tests: FH1 race route at 2x/4x MSAA uncapped, no draw failures
>  src/graphics/vulkan/pipeline_cache.cpp | 13 ++++++++++---
>  1 file changed, 10 insertions(+), 3 deletions(-)

**Arquivos alterados (1):** `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Forza Horizon (Xbox 360)

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit bc5d04a096)` (sem numeração, commit `bc5d04a096`, Thu, 12 Nov 2026 17:14:47 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/pipeline_cache.cpp:1911; erro: src/graphics/vulkan/pipeline_cache.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0436-shiftglue-vulkan-pipeline-pending-flag-order/X360-0436-shiftglue-vulkan-pipeline-pending-flag-order.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0436-shiftglue-vulkan-pipeline-pending-flag-order/X360-0436-shiftglue-vulkan-pipeline-pending-flag-order.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
