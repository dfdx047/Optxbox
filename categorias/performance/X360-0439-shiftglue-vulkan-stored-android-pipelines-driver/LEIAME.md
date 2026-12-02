# X360-0439 — perf(vulkan): create stored android pipelines from the driver

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0439-shiftglue-vulkan-stored-android-pipelines-driver.patch](./X360-0439-shiftglue-vulkan-stored-android-pipelines-driver.patch)

## O que corrige

**Resumo documentado no patch:** perf(vulkan): create stored android pipelines from the driver


> cache
> 
> Android stuttered at gameplay start on pipelines the previous launch
> had already built:
> 
> - the pipeline and shader storage files open with "a+b", which starts
>   at end of file on bionic, so their headers never read and no stored
>   pipeline was recreated. Seek to the start before reading.
> - pipelines specialized for texture signs (the Android default) were
>   never stored. Store them beside the others with their signs and
>   create them at startup.
> - the driver's pipeline cache loaded after the startup creations, and
>   transfer, resolve and image compute pipelines did not use it.
> 
> On the Odin the 322 stored pipelines now come from the driver cache in
> 86 ms instead of 1.7 s, and a warm...

**Arquivos alterados (6):** `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/pipeline_cache.h`, `include/rex/ui/vulkan/util.h`, `src/graphics/vulkan/fh1_native_executor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/ui/vulkan/vulkan_util.cpp`

## Onde funcionou

não documentado

## Jogos

Forza Horizon (Xbox 360)

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 1b278fdc8b)` (sem numeração, commit `1b278fdc8b`, Fri, 9 Oct 2026 21:01:11 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/graphics/vulkan/fh1_native_executor.cpp: Arquivo ou diretório inexistente; erro: falha no patch: src/graphics/vulkan/pipeline_cache.cpp:18`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0439-shiftglue-vulkan-stored-android-pipelines-driver/X360-0439-shiftglue-vulkan-stored-android-pipelines-driver.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0439-shiftglue-vulkan-stored-android-pipelines-driver/X360-0439-shiftglue-vulkan-stored-android-pipelines-driver.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
