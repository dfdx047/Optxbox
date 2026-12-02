# X360-0129 — Xp clamp the guest scissor to the framebuffer render 

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0129-xp-clamp-the-guest-scissor-to-the-framebuffer-re.patch](./X360-0129-xp-clamp-the-guest-scissor-to-the-framebuffer-re.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Keep the scissor inside the framebuffer (the render area): rendering
- outside it is undefined - a draw rectangle beyond the framebuffer extent
- was seen to cause VK_ERROR_DEVICE_LOST on Adreno (XenDroid Plus).

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

GPUs: Adreno

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0129-xp-clamp-the-guest-scissor-to-the-framebuffer-render-.patch` (nº original `0129`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0129-xp-clamp-the-guest-scissor-to-the-framebuffer-render-.patch` (nº original `0129`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0129-xp-clamp-the-guest-scissor-to-the-framebuffer-render-.patch` (nº original `0129`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+51)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:7945; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+46 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0129-xp-clamp-the-guest-scissor-to-the-framebuffer-re/X360-0129-xp-clamp-the-guest-scissor-to-the-framebuffer-re.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0129-xp-clamp-the-guest-scissor-to-the-framebuffer-re/X360-0129-xp-clamp-the-guest-scissor-to-the-framebuffer-re.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0129`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
