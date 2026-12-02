# X360-0380 — Dragon Fury renut/0207: every vertex fetch from memory (vfetchMemory, vfetchBound, vfetchMemoryCl...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0380-vfetch-wrapped-index-clamp.patch](./X360-0380-vfetch-wrapped-index-clamp.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury renut/0207: every vertex fetch from memory (vfetchMemory, vfetchBound, vfetchMemoryClamped) stays inside


> Dragon Fury renut/0207: every vertex fetch from memory (vfetchMemory, vfetchBound, vfetchMemoryClamped) stays inside
> the draw's fetch data. A negative index wrapped the 32-bit byte offset and the load went 4 GB past the upload ring: on
> the Poco X6 Pro (Mali-G615) at 1080p nothing is mapped there and the GPU was lost (VK_ERROR_DEVICE_LOST, device fault
> TRANSLATION_FAULT) at the end of most Budokai 3 fights. Fetches inside the copy read the same bytes as before.

**Arquivos alterados (1):** `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_common.h`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6); GPUs: Adreno, Mali-G615 MC6, Samsung Xclipse

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/renut/0207-vfetch-wrapped-index-clamp.patch` (nº original `0207`, commit `5596475`, 2026-11-28)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_common.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0380-vfetch-wrapped-index-clamp/X360-0380-vfetch-wrapped-index-clamp.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0380-vfetch-wrapped-index-clamp/X360-0380-vfetch-wrapped-index-clamp.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0207`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
