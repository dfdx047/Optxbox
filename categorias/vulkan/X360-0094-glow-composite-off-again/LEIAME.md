# X360-0094 — Glow composite off again

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0094-glow-composite-off-again.patch](./X360-0094-glow-composite-off-again.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_bl_native_glow_composite`: Dragon Burst: faz a composicao do brilho do contorno na cena do Burst Limit (PS F59256F3F90DE9FF) por compute em vez do quad + resolves

**Notas técnicas presentes no código do patch:**
- 0093: volta a desligado por padrao. Autoteste de 17/10 12:51 (Galaxy S20 FE, SM8250, driver
- Qualcomm 0x801F6000, build 0090-0092): com a composicao ligada a imagem sai azul/laranja
- (66% dos pixels); sem ela, sem o passo 4 ou sem RT diretos fica certa. A reducao 640 nunca
- aprendeu ("ainda nao (2)") e o desfoque nunca ligou nesse aparelho. Ate se perceber porque,
- fica desligada (o ganho era ~1 ms).

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Driver Qualcomm do sistema *(evidência: Dragon-Burst/docs/ESTADO.md#L162, Dragon-Burst/docs/ESTADO.md#L656)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L162, Dragon-Burst/docs/ESTADO.md#L656)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0093-glow-composite-off-again.patch` (nº original `0093`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0093-glow-composite-off-again.patch` (nº original `0093`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0093-glow-composite-off-again.patch` (nº original `0093`, commit `e86258e`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+41)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:97; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+36 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0094-glow-composite-off-again/X360-0094-glow-composite-off-again.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0094-glow-composite-off-again/X360-0094-glow-composite-off-again.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0093`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_bl_native_glow_composite`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`obsoleto`

## Riscos

Patch marcado como **obsoleto** (revertido ou superado por correção posterior); não aplicar sem revisar a justificativa. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
