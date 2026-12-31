# X360-0445 — tu: Fix bindless descriptor invalidate sequence

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** Mesa Turnip (driver Vulkan Adreno)
- **Arquivo do patch:** [X360-0445-tu-fix-bindless-descriptor-invalidate.patch](./X360-0445-tu-fix-bindless-descriptor-invalidate.patch)

## O que corrige

**Resumo documentado no patch:** tu: Fix bindless descriptor invalidate sequence


> CTS for VK_EXT_descriptor_heap has a more demanding test which actually
> loads some data into the cache and then invalidates it. In order to pass
> we need to either write SP_*_BINDLESS_INVALIDATE or re-emit all the
> descriptors. Just writing SP_UPDATE_CNTL as if we're going to change it
> apparently isn't enough, and the fields don't even exist on a8xx. Keep
> emitting SP_UPDATE_CNTL before a8xx in case it actually does something,
> which is likely at least on a6xx since SP registers can't touch the
> HLSQ's shadow cache.
> 
> Cc: mesa-stable
> Part-of: <https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/45129>
> 
> Backport to 7a1fc756809 for XDroid360: same change, context adjusted.

**Arquivos alterados (1):** `src/freedreno/vulkan/tu_cmd_buffer.cc`

## Onde funcionou

GPUs: Adreno 6xx, Adreno 8xx; Drivers: Mesa Turnip

## Jogos

não documentado

## De onde veio

- **Xenaissance**: `tools/turnip/patches/0001-tu-fix-bindless-descriptor-invalidate.patch` (nº original `0001`, commit `a12558c1b`, 2026-11-18)

## Base

- **Camada alvo:** Mesa Turnip (driver Vulkan Adreno, `src/freedreno/vulkan/`); não se aplica ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/freedreno/vulkan/tu_cmd_buffer.cc: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-mesa>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0445-tu-fix-bindless-descriptor-invalidate/X360-0445-tu-fix-bindless-descriptor-invalidate.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0445-tu-fix-bindless-descriptor-invalidate/X360-0445-tu-fix-bindless-descriptor-invalidate.patch
```
Ordem: aplicar sobre a árvore Mesa Turnip antes de compilar `libvulkan_freedreno.so`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
