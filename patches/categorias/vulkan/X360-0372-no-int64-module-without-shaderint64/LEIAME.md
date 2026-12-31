# X360-0372 — Dragon Burst renut 0120: no 64-bit point sprite module on a driver without shaderInt64

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0372-no-int64-module-without-shaderint64.patch](./X360-0372-no-int64-module-without-shaderint64.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst renut 0120: no 64-bit point sprite module on a driver without shaderInt64


> Dragon Burst renut 0120: no 64-bit point sprite module on a driver without shaderInt64
> 
> The Galaxy M54 (Mali-G68) has neither shaderInt64 nor BC textures. The Renut now starts there with the BC textures
> decoded on the CPU (src/renut_glue.cpp), and nothing on that path may hand the driver a module declaring Int64:
> point_sprite_gs was created before being replaced by point_sprite_ubo_gs. It is created only when it is used.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: Dragon-Burst/docs/renut/PROGRESSO.md#L662)*

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L662)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0120-no-int64-module-without-shaderint64.patch` (nº original `0120`, commit `d3602fe`, 2026-10-30)
- **DragonBlast**: `patches/renut/0120-no-int64-module-without-shaderint64.patch` (nº original `0120`, commit `07928db`, 2026-11-13)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0372-no-int64-module-without-shaderint64/X360-0372-no-int64-module-without-shaderint64.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0372-no-int64-module-without-shaderint64/X360-0372-no-int64-module-without-shaderint64.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0120`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
