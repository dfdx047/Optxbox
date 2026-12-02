# X360-0154 — Xp avoid geometry shaders for point sprites and quad 

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0154-xp-avoid-geometry-shaders-for-point-sprites-and.patch](./X360-0154-xp-avoid-geometry-shaders-for-point-sprites-and.patch)

## O que corrige

**CVars definidas:** `vulkan_avoid_geometry_shaders`

**Notas técnicas presentes no código do patch:**
- XenDroid (base) vulkan_avoid_geometry_shaders.
- vulkan_avoid_geometry_shaders: point sprites and quad lists without the geometry shader on
- the Adreno tilers. The CPU quad path splits along the q0-q2 diagonal as a triangle list, the
- geometry shader along q1-q3 - the same pixels for planar convex quads (UI, sprites).

**Arquivos alterados (1):** `src/graphics/vulkan/primitive_processor.cpp`

## Onde funcionou

GPUs: Adreno *(evidência: ProjectSwordMan/docs/renut-port-analysis.md#L302)*

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/renut-port-analysis.md#L302)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0154-xp-avoid-geometry-shaders-for-point-sprites-and-quad-.patch` (nº original `0154`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0154-xp-avoid-geometry-shaders-for-point-sprites-and-quad-.patch` (nº original `0154`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0154-xp-avoid-geometry-shaders-for-point-sprites-and-quad-.patch` (nº original `0154`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0154-xp-avoid-geometry-shaders-for-point-sprites-and/X360-0154-xp-avoid-geometry-shaders-for-point-sprites-and.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0154-xp-avoid-geometry-shaders-for-point-sprites-and/X360-0154-xp-avoid-geometry-shaders-for-point-sprites-and.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_avoid_geometry_shaders`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
