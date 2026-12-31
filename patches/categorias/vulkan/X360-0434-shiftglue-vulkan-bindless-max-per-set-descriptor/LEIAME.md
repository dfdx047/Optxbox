# X360-0434 — fix(vulkan): fit the bindless set into maxPerSetDescriptors

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0434-shiftglue-vulkan-bindless-max-per-set-descriptor.patch](./X360-0434-shiftglue-vulkan-bindless-max-per-set-descriptor.patch)

## O que corrige

**Resumo documentado no patch:** fix(vulkan): fit the bindless set into maxPerSetDescriptors


> Mali-G720 (Tab S10 Ultra) reports 500,000 update-after-bind samplers
> and a per-set limit of the same 500,000. The views plus that many
> samplers went over the set limit; the layout was still created and the
> driver crashed in vkCmdDrawIndexed about 20 s into a race. Read
> maxPerSetDescriptors (maintenance3) and shrink the sampler binding so
> the whole set fits.
> 
> Tests: S10 Ultra race route twice, no crash, 7 captures correct
>  include/rex/ui/vulkan/device.h        |  3 +++
>  src/graphics/vulkan/texture_cache.cpp | 13 +++++++++++++
>  src/ui/vulkan/vulkan_device.cpp       |  9 +++++++++
>  3 files changed, 25 insertions(+)

**Arquivos alterados (3):** `include/rex/ui/vulkan/device.h`, `src/graphics/vulkan/texture_cache.cpp`, `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

GPUs: Mali-G720

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 38f0255380)` (sem numeração, commit `38f0255380`, Sun, 1 Nov 2026 18:46:29 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/ui/vulkan/device.h:206; erro: include/rex/ui/vulkan/device.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0434-shiftglue-vulkan-bindless-max-per-set-descriptor/X360-0434-shiftglue-vulkan-bindless-max-per-set-descriptor.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0434-shiftglue-vulkan-bindless-max-per-set-descriptor/X360-0434-shiftglue-vulkan-bindless-max-per-set-descriptor.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
