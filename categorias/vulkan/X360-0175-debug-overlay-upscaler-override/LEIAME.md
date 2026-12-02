# X360-0175 — Debug overlay upscaler override

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0175-debug-overlay-upscaler-override.patch](./X360-0175-debug-overlay-upscaler-override.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SwordMan (0175): what the debug overlay shows as "Upscaler" when the app draws the frame itself (no presenter, e.g.
- the Renut renderer): empty = the presenter's settings (default).
- 0175 (SwordMan): an app that presents itself says what it does.

**Arquivos alterados (3):** `include/rex/perf/frame_rate.h`, `src/core/perf/frame_rate.cpp`, `src/ui/overlay/debug_overlay.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0175-debug-overlay-upscaler-override.patch` (nº original `0175`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0175-debug-overlay-upscaler-override.patch` (nº original `0175`, commit `06d8930`, 2026-10-23)
- **Dragon-Burst**: `patches/0175-debug-overlay-upscaler-override.patch` (nº original `0175`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0175-debug-overlay-upscaler-override/X360-0175-debug-overlay-upscaler-override.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0175-debug-overlay-upscaler-override/X360-0175-debug-overlay-upscaler-override.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
