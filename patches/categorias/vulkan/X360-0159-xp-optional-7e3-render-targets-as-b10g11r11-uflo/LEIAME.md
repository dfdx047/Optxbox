# X360-0159 — Xp optional 7e3 render targets as b10g11r11 ufloat

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0159-xp-optional-7e3-render-targets-as-b10g11r11-uflo.patch](./X360-0159-xp-optional-7e3-render-targets-as-b10g11r11-uflo.patch)

## O que corrige

**CVars definidas:** `render_target_7e3_as_r11g11b10`

**Notas técnicas presentes no código do patch:**
- render_target_7e3_as_r11g11b10, if the format is usable.
- XenDroid Plus 77c446b04.
- render_target_7e3_as_r11g11b10: B10G11R11_UFLOAT needs to be a blendable sampled color

**Arquivos alterados (2):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0159-xp-optional-7e3-render-targets-as-b10g11r11-ufloat.patch` (nº original `0159`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0159-xp-optional-7e3-render-targets-as-b10g11r11-ufloat.patch` (nº original `0159`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0159-xp-optional-7e3-render-targets-as-b10g11r11-ufloat.patch` (nº original `0159`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+39)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:50; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0079` (`rit-render-pass-dc-pairs-mask-robust`), `X360-0081` (`bl-native-contour`) (+34 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0159-xp-optional-7e3-render-targets-as-b10g11r11-uflo/X360-0159-xp-optional-7e3-render-targets-as-b10g11r11-uflo.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0159-xp-optional-7e3-render-targets-as-b10g11r11-uflo/X360-0159-xp-optional-7e3-render-targets-as-b10g11r11-uflo.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0159`).

## Como verificar

Verificar a presença e o efeito das CVars: `render_target_7e3_as_r11g11b10`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
