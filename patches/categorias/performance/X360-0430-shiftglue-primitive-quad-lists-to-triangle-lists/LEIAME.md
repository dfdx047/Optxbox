# X360-0430 — perf(primitive): convert quad lists to triangle lists on

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0430-shiftglue-primitive-quad-lists-to-triangle-lists.patch](./X360-0430-shiftglue-primitive-quad-lists-to-triangle-lists.patch)

## O que corrige

**Resumo documentado no patch:** perf(primitive): convert quad lists to triangle lists on


> android
> 
> Quad lists otherwise expand in a geometry shader, which Adreno runs
> slowly: 77 of FH1's 220 driving pipelines carry one, mostly for quads.
> Android now defaults force_convert_quad_lists_to_triangle_lists on.
> 
> Tests: Odin 2 Portal (Adreno 740, Turnip Gen8 V37), drive with shadows,
> interleaved A/B: GPU 25.2/25.23 ms -> 23.75/24.26 ms; frame 600 replay
> differs by a mean of 0.06/1023 in the front buffer, visually identical
>  src/graphics/primitive_processor.cpp | 6 +++++-
>  1 file changed, 5 insertions(+), 1 deletion(-)

**CVars / opções adicionadas pelo patch:**
- `force_convert_quad_lists_to_triangle_lists`: Force convert quad lists to triangle lists

**Arquivos alterados (1):** `src/graphics/primitive_processor.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); GPUs: Adreno 740; Drivers: Mesa Turnip Gen8 V37, Mesa Turnip *(evidência: RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L1028, RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L1066, RoadToHorizons/docs/NATIVE_PORT_BACKLOG.md#L284)*

## Jogos

Forza Horizon (Xbox 360) *(refs: RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L1028, RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L1066, RoadToHorizons/docs/NATIVE_PORT_BACKLOG.md#L284)*

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 0e9c70d45a)` (sem numeração, commit `0e9c70d45a`, Fri, 9 Oct 2026 11:30:42 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0430-shiftglue-primitive-quad-lists-to-triangle-lists/X360-0430-shiftglue-primitive-quad-lists-to-triangle-lists.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0430-shiftglue-primitive-quad-lists-to-triangle-lists/X360-0430-shiftglue-primitive-quad-lists-to-triangle-lists.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `force_convert_quad_lists_to_triangle_lists`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
