# X360-0360 — Burst Limit (28/10): point sprites sem shaderInt64 (swordman_renut_point_ubo; ligado sozinho quan...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0360-point-sprite-ubo-no-int64.patch](./X360-0360-point-sprite-ubo-no-int64.patch)

## O que corrige

**Resumo documentado no patch:** Burst Limit (28/10): point sprites sem shaderInt64 (swordman_renut_point_ubo; ligado sozinho quando o driver nao o tem).


> Burst Limit (28/10): point sprites sem shaderInt64 (swordman_renut_point_ubo; ligado sozinho quando o driver nao o tem).
> - Nos shaders do Renut so dois usam inteiros de 64 bits: o point_sprite_gs (le o SharedConstants pelo endereco no push
>   constant) e o bc_decode_cs (so criado sem BC nativo). Nenhum dos 150 shaders do jogo (SPIR-V sem OpCapability Int64).
> - point_sprite_ubo_gs.hlsl: o mesmo shader a ler o SharedConstants do UBO do set 7, como os shaders do jogo e como a
>   variante do deko3d ja fazia (com o Y invertido do Vulkan). video.cpp escolhe-o com SetPointSpriteUbo (a cola da app
>   chama-o antes de criar o device), tambem no caminho dos sets compactos.
> - plume: getDeviceAddress us...

**Arquivos alterados (4):** `app/src/renut_engine/gpu/shaders/host/point_sprite_gs.hlsl`, `app/src/renut_engine/gpu/backend/video.cpp`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/gpu/shaders/host/point_sprite_ubo_gs.hlsl`

## Onde funcionou

GPUs: Adreno 650; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: Dragon-Burst/docs/renut/PROGRESSO.md#L243, Dragon-Burst/docs/renut/PROGRESSO.md#L261)*

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L243, Dragon-Burst/docs/renut/PROGRESSO.md#L261)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0108-point-sprite-ubo-no-int64.patch` (nº original `0108`, commit `6e874b5`, 2026-10-28)
- **DragonBlast**: `patches/renut/0108-point-sprite-ubo-no-int64.patch` (nº original `0108`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0108-point-sprite-ubo-no-int64.patch` (nº original `0108`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/shaders/host/point_sprite_gs.hlsl: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexisten`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0360-point-sprite-ubo-no-int64/X360-0360-point-sprite-ubo-no-int64.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0360-point-sprite-ubo-no-int64/X360-0360-point-sprite-ubo-no-int64.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0108`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
