# X360-0395 — Dragon Blast (2026-11-14): vertex input locations for 16-attribute GPUs (Adreno 610, Mi A3 with T...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0395-vertex-locations-16.patch](./X360-0395-vertex-locations-16.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-14): vertex input locations for 16-attribute GPUs (Adreno 610, Mi A3 with Turnip).


> Dragon Blast (2026-11-14): vertex input locations for 16-attribute GPUs (Adreno 610, Mi A3 with Turnip).
> Every input Raging Blast 2's shaders read moves below location 16 (TexCoord 4-7 to 1-4, PointSize to 7); the
> ones it never reads take 16-23. SetMaxVertexInputLocations drops elements and zero streams above the device limit.
> Needs the shaders translated again (tools/renut/shaders.sh).

**Arquivos alterados (3):** `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_common.h`, `app/src/renut_engine/gpu/render/vertex_format.h`, `app/src/renut_engine/gpu/render/vertex_format.cpp`

## Onde funcionou

Aparelhos: Xiaomi Mi A3 (SD665 / Adreno 610); GPUs: Adreno 610, Adreno 6xx; Drivers: Turnip R6/R8 *(evidência: DragonBlast/docs/ROADMAP.md#L115)*

## Jogos

Dragon Ball: Raging Blast 2 *(refs: DragonBlast/docs/ROADMAP.md#L115)*

## De onde veio

- **DragonBlast**: `patches/renut/0209-vertex-locations-16.patch` (nº original `0209`, commit `5654053`, 2026-11-14)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_common.h: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/vertex_format.h: Arquivo ou diretório i`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0395-vertex-locations-16/X360-0395-vertex-locations-16.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0395-vertex-locations-16/X360-0395-vertex-locations-16.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0209`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
