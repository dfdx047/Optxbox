# X360-0203 — a host GPU loss no longer aborts the process

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0203-gpu-loss-handler.patch](./X360-0203-gpu-loss-handler.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0188: a host GPU loss no longer aborts the process


> Dragon Burst 0188: a host GPU loss no longer aborts the process
> 
> GraphicsSystem::OnHostGpuLossFromAnyThread called rex::FatalError (std::abort). With a handler set by the
> app (SetHostGpuLossHandler) the command processor just stops submitting (device_lost_, as before), the
> loss is logged and flushed and the app takes over (Android: back to the launcher with a notice).
> Without a handler nothing changes. gpu_test_loss_s = N simulates a loss N s after the guest GPU starts.

**CVars / opções adicionadas pelo patch:**
- `swap_post_effect`: Anti-aliasing of the final image: none, fxaa, fxaa_extreme

**Arquivos alterados (2):** `include/rex/graphics/graphics_system.h`, `src/graphics/graphics_system.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0188-gpu-loss-handler.patch` (nº original `0188`, commit `6244a54`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0203-gpu-loss-handler/X360-0203-gpu-loss-handler.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0203-gpu-loss-handler/X360-0203-gpu-loss-handler.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_test_loss_s`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
