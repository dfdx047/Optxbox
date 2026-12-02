# X360-0088 — Undo stale clear composite off

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0088-undo-stale-clear-composite-off.patch](./X360-0088-undo-stale-clear-composite-off.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_bl_native_glow_composite`: Dragon Burst: faz a composicao do brilho do contorno na cena do Burst Limit (PS F59256F3F90DE9FF) por compute em vez do quad + resolves

**Notas técnicas presentes no código do patch:**
- 0087: desligado por omissao. No RP5 (17/10 04:58) com o passo 4 a imagem final ficava so com o
- brilho desfocado: o quad da composicao tambem deixa a imagem no render target de 1280, que o
- passe seguinte (HUD) carrega; saltado, esse render target fica com outra imagem.
- 0087: o 0086 apagava aqui a marca do passo 4 ("render target sem a imagem") e assim o passe
- seguinte que carrega esse render target ja nao banía o passe desenhado na textura: no RP5

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/ESTADO.md#L162, Dragon-Burst/docs/ESTADO.md#L656, Dragon-Burst/docs/ESTADO.md#L678)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L162, Dragon-Burst/docs/ESTADO.md#L656, Dragon-Burst/docs/ESTADO.md#L678)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0087-undo-stale-clear-composite-off.patch` (nº original `0087`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0087-undo-stale-clear-composite-off.patch` (nº original `0087`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0087-undo-stale-clear-composite-off.patch` (nº original `0087`, commit `be5984b`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+51)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:90; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+46 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0088-undo-stale-clear-composite-off/X360-0088-undo-stale-clear-composite-off.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0088-undo-stale-clear-composite-off/X360-0088-undo-stale-clear-composite-off.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0087`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_glow_composite`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`obsoleto`

## Riscos

Patch marcado como **obsoleto** (revertido ou superado por correção posterior); não aplicar sem revisar a justificativa. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
