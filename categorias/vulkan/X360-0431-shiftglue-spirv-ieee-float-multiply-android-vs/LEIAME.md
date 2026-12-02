# X360-0431 — perf(spirv): multiply as ieee floats in android vertex

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0431-shiftglue-spirv-ieee-float-multiply-android-vs.patch](./X360-0431-shiftglue-spirv-ieee-float-multiply-android-vs.patch)

## O que corrige

**Resumo documentado no patch:** perf(spirv): multiply as ieee floats in android vertex


> shaders
> 
> The Direct3D 9 rule (0 * anything = 0) costs a minimum, a compare and
> a select for every product, which was most of a typical FH1 vertex
> shader on the Adreno 740, and vertex shading is about 3 ms of the
> Odin's 14 ms replay. spirv_ieee_vertex_math (Android default) drops the
> rule in vertex shaders; products stay unfused so the depth prepass and
> the scene still compute the same positions.
> 
> Tests: Odin frame-600 replay 14.19 to 13.87 ms (two pairs), and it,
> free-roam-2000, race-4500, photo-1440 and title-400 replay
> byte-identical with and without the rule; shadows drive within noise
>  .../rex/graphics/pipeline/shader/spirv_translator.h |  2 ++
>  src/graphics/pipeline/shader/spirv_tran...

**CVars definidas:** `spirv_ieee_vertex_math`

**Arquivos alterados (3):** `include/rex/graphics/pipeline/shader/spirv_translator.h`, `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/pipeline/shader/spirv_translator_alu.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); GPUs: Adreno 740 *(evidência: RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L799)*

## Jogos

Forza Horizon (Xbox 360) *(refs: RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L799)*

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 884b0c5c89)` (sem numeração, commit `884b0c5c89`, Fri, 9 Oct 2026 19:03:34 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/shader/spirv_translator.h:806; erro: include/rex/graphics/pipeline/shader/spirv_translator.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0431-shiftglue-spirv-ieee-float-multiply-android-vs/X360-0431-shiftglue-spirv-ieee-float-multiply-android-vs.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0431-shiftglue-spirv-ieee-float-multiply-android-vs/X360-0431-shiftglue-spirv-ieee-float-multiply-android-vs.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `spirv_ieee_vertex_math`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
