# X360-0440 — fix(vulkan): write pixel textures into sets on adreno

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0440-shiftglue-vulkan-write-pixel-textures-sets-adren.patch](./X360-0440-shiftglue-vulkan-write-pixel-textures-sets-adren.patch)

## O que corrige

**Resumo documentado no patch:** fix(vulkan): write pixel textures into sets on adreno


> On the Odin 2 Portal (Adreno 740) textures pushed with
> VK_KHR_push_descriptor read as null in some FH1 draws: the shadow mask
> samples its shadow map as an empty texture, so every pixel is shadowed,
> the exposure overshoots, the sky clips to white and paint, foliage and
> gauges lose their shading. A frame replay pinned it there: the shadow
> map's guest bytes and host image match desktop, the draw's output
> equals a null fetch, and only vulkan_push_texture_descriptors=false
> brings the frame back to desktop's. Writing one write per binding,
> pushing every draw and avoiding null descriptors did not help, so
> Qualcomm GPUs use descriptor sets.
> 
> Tests: Odin frame-600 replay front buffer within 12.8 o...

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); GPUs: Adreno 740; Drivers: Driver Qualcomm do sistema

## Jogos

Forza Horizon (Xbox 360)

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit fa09596c7d)` (sem numeração, commit `fa09596c7d`, Wed, 7 Oct 2026 23:37:48 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:1212; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0440-shiftglue-vulkan-write-pixel-textures-sets-adren/X360-0440-shiftglue-vulkan-write-pixel-textures-sets-adren.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0440-shiftglue-vulkan-write-pixel-textures-sets-adren/X360-0440-shiftglue-vulkan-write-pixel-textures-sets-adren.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
