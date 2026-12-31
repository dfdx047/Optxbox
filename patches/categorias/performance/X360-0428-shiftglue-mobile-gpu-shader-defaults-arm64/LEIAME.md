# X360-0428 — perf(gpu): use the mobile gpu shader defaults on linux arm64

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0428-shiftglue-mobile-gpu-shader-defaults-arm64.patch](./X360-0428-shiftglue-mobile-gpu-shader-defaults-arm64.patch)

## O que corrige

**Resumo documentado no patch:** perf(gpu): use the mobile gpu shader defaults on linux arm64


> Linux on ARM handhelds runs the same Adreno GPUs as Android, but the
> five Android-only defaults (bindless textures, IEEE vertex math, fast
> pixel math, texture-sign specialization and the shared-memory texel
> buffer) were off there. On an Odin 2 Portal under ArmadaOS (Turnip,
> Adreno 740) a free-roam drive at SMOOTH 60 needed 20.4 ms of GPU a
> frame and missed 60 fps on 99.8 % of frames; with the five on it was
> 16.4 ms with 0.1 % slow frames, at the same spot. Desktop GPUs keep
> their defaults: bindless and the texel buffer measured no gain there.
> 
> Tests: route A/B on the Odin 2 Portal (Armada, Game Mode), 3 runs, no
> stalls or device loss
>  .../pipeline/shader/spirv_translator.cpp      | 21 +++...

**CVars / opções adicionadas pelo patch:**
- `vulkan_bindless_textures`: Bind textures and samplers from one long-lived descriptor set indexed by per-draw indices instead of per-draw descriptor sets and pushes, on devices with Vulkan 1.2 descriptor indexing (RECORDER_PER_DRAW_BACKLOG PD-4)
- `vulkan_shared_memory_texel_buffer`: Read shared memory (vertex fetches) through one R32_UINT uniform texel buffer over all 512 MB on devices whose storage buffer range is smaller, instead of a switch over several storage buffer bindings

**Arquivos alterados (1):** `src/graphics/pipeline/shader/spirv_translator.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); GPUs: Adreno 740, Adreno 830; Drivers: Mesa Turnip *(evidência: RoadToHorizons/docs/ANDROID_60FPS_BACKLOG.md#L53, RoadToHorizons/docs/ANDROID_60FPS_BACKLOG.md#L73, RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L216)*

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 41cb287e90)` (sem numeração, commit `41cb287e90`, Mon, 16 Nov 2026 18:35:52 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/shader/spirv_translator.cpp:29; erro: src/graphics/pipeline/shader/spirv_translator.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0428-shiftglue-mobile-gpu-shader-defaults-arm64/X360-0428-shiftglue-mobile-gpu-shader-defaults-arm64.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0428-shiftglue-mobile-gpu-shader-defaults-arm64/X360-0428-shiftglue-mobile-gpu-shader-defaults-arm64.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_bindless_textures`, `spirv_ieee_vertex_math`, `spirv_fast_pixel_math`, `spirv_specialize_texture_signs`, `vulkan_shared_memory_texel_buffer`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
