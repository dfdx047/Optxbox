# X360-0091 — Glow composite on

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0091-glow-composite-on.patch](./X360-0091-glow-composite-on.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_bl_native_glow_composite`: Dragon Burst: faz a composicao do brilho do contorno na cena do Burst Limit (PS F59256F3F90DE9FF) por compute em vez do quad + resolves

**Notas técnicas presentes no código do patch:**
- 0090: ligado outra vez. Em todas as capturas (24 com o quad), depois do quad da composicao e
- dos resolves dele o render target de 1280 e sobrescrito por inteiro antes de alguem o carregar
- (Clear 4x de ecra inteiro, ou um quad opaco de ecra inteiro 29D1F5 / AA377C; pelo meio so
- draws opacos de ecra inteiro no alvo de 640). O HUD le a composicao pelas texturas 0E1F1000 /
- 0F7E9000, nao pelo render target. A imagem partida do 0086 era a marca do passo 4 apagada; a

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), Anbernic RG Cube (Mali-G57) *(evidência: Dragon-Burst/docs/ESTADO.md#L162, Dragon-Burst/docs/ESTADO.md#L656, Dragon-Burst/docs/ESTADO.md#L695)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L162, Dragon-Burst/docs/ESTADO.md#L656, Dragon-Burst/docs/ESTADO.md#L695)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0090-glow-composite-on.patch` (nº original `0090`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0090-glow-composite-on.patch` (nº original `0090`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0090-glow-composite-on.patch` (nº original `0090`, commit `b7db587`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+38)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:90; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+33 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0091-glow-composite-on/X360-0091-glow-composite-on.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0091-glow-composite-on/X360-0091-glow-composite-on.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0090`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_glow_composite`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
