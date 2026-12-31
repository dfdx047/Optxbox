# X360-0433 — perf(vulkan): allocate android texture memory at startup

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0433-shiftglue-vulkan-allocate-android-texture-memory.patch](./X360-0433-shiftglue-vulkan-allocate-android-texture-memory.patch)

## O que corrige

**Resumo documentado no patch:** perf(vulkan): allocate android texture memory at startup


> VMA's default pools grow texture memory in doubling blocks; on the Odin
> the 64 and 128 MB blocks were allocated during gameplay and each
> stalled the GPU thread about 10 ms while the driver cleared it.
> vulkan_texture_memory_prealloc_mb (256 on Android, 0 elsewhere) creates
> a pool of 64 MB blocks at startup that textures use when their memory
> types allow it; growth past it adds one 64 MB block at a time.
> 
> Tests: Odin lroff warm run, no texture allocations after startup, the
> gameplay start frame 57 -> 43 ms
>  include/rex/graphics/vulkan/texture_cache.h |  8 ++
>  src/graphics/vulkan/texture_cache.cpp       | 94 ++++++++++++++++++---
>  2 files changed, 92 insertions(+), 10 deletions(-)

**CVars definidas:** `vulkan_texture_memory_prealloc_mb`

**Arquivos alterados (2):** `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 95160cbc45)` (sem numeração, commit `95160cbc45`, Fri, 9 Oct 2026 21:41:43 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:61; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0433-shiftglue-vulkan-allocate-android-texture-memory/X360-0433-shiftglue-vulkan-allocate-android-texture-memory.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0433-shiftglue-vulkan-allocate-android-texture-memory/X360-0433-shiftglue-vulkan-allocate-android-texture-memory.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_texture_memory_prealloc_mb`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
