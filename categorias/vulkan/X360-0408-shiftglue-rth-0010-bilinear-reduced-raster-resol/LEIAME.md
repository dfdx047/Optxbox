# X360-0408 — Shiftglue rth 0010 bilinear reduced raster resolves

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0408-shiftglue-rth-0010-bilinear-reduced-raster-resol.patch](./X360-0408-shiftglue-rth-0010-bilinear-reduced-raster-resol.patch)

## O que corrige

**CVars definidas:** `fh1_resolve_raster_filter`

**Notas técnicas presentes no código do patch:**
- A reduced raster expanded into the guest layout: float color read
- bilinearly (not the nearest host pixel), between the host pixels the
- resolve's own rectangle reads, so the bloom chain's small HDR targets do
- not turn into blocks.
- the guest layout from its first host pixel), raster percent code 23:29,

**Arquivos alterados (5):** `src/graphics/shaders/fh1_native_edram.hlsli`, `src/graphics/shaders/fh1_native_resolve_memory.cs.hlsl`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_image_color_filter_cs.h`, `src/graphics/shaders/vulkan_spirv/fh1_native_resolve_memory_color_filter_cs.h`, `src/graphics/vulkan/fh1_native_executor.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-rth-0010-bilinear-reduced-raster-resolves.patch` (sem numeração, commit `4e618ebe`, 2026-11-24)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/graphics/shaders/fh1_native_edram.hlsli: Arquivo ou diretório inexistente; erro: src/graphics/shaders/fh1_native_resolve_memory.cs.hlsl: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0408-shiftglue-rth-0010-bilinear-reduced-raster-resol/X360-0408-shiftglue-rth-0010-bilinear-reduced-raster-resol.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0408-shiftglue-rth-0010-bilinear-reduced-raster-resol/X360-0408-shiftglue-rth-0010-bilinear-reduced-raster-resol.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `fh1_resolve_raster_filter`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
