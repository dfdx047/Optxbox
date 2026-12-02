# X360-0361 — Burst Limit (28/10, tarde): o Renut no driver da Qualcomm do Adreno 650, sem Turnip (4 descriptor...

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0361-qualcomm-driver-four-descriptor-sets.patch](./X360-0361-qualcomm-driver-four-descriptor-sets.patch)

## O que corrige

**Resumo documentado no patch:** Burst Limit (28/10, tarde): o Renut no driver da Qualcomm do Adreno 650, sem Turnip (4 descriptor sets).


> Burst Limit (28/10, tarde): o Renut no driver da Qualcomm do Adreno 650, sem Turnip (4 descriptor sets).
> - Esse driver liga so os 4 descriptor sets que diz (maxBoundDescriptorSets 4); o Turnip diz 4 mas liga 8, e o layout
>   compacto da Mali (renut/0020) ainda usa 5 (texturas, samplers, 3 de constantes). vkCreatePipelineLayout caia dentro
>   do driver no BuildDrawLayout.
> - SetDrawSetsMerged: com o driver da Qualcomm (nome "Adreno ..." sem Turnip/PurpleVK) e menos de 5 sets, os samplers
>   juntam-se a tabela de texturas num so set (set 0: texturas na binding 0, samplers na binding 1, descritor
>   kTextureDescriptorCount + slot) e as constantes vao para 1-3. VideoState::draw_set e esse set, esc...

**Arquivos alterados (7):** `app/src/renut_engine/gpu/backend/video.cpp`, `app/src/renut_engine/gpu/backend/video.h`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/pipeline.cpp`, `app/src/renut_engine/gpu/render/pipeline.h`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

GPUs: Adreno 650, Adreno 6xx, ARM Mali; Drivers: Mesa Turnip, Driver Qualcomm do sistema, Driver Vulkan do sistema *(evidência: Dragon-Burst/docs/renut/PROGRESSO.md#L303)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L303)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0109-qualcomm-driver-four-descriptor-sets.patch` (nº original `0109`, commit `91870e1`, 2026-10-28)
- **DragonBlast**: `patches/renut/0109-qualcomm-driver-four-descriptor-sets.patch` (nº original `0109`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0109-qualcomm-driver-four-descriptor-sets.patch` (nº original `0109`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/video.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0361-qualcomm-driver-four-descriptor-sets/X360-0361-qualcomm-driver-four-descriptor-sets.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0361-qualcomm-driver-four-descriptor-sets/X360-0361-qualcomm-driver-four-descriptor-sets.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0109`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
