# X360-0051 — Vulkan draw overrides

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0051-vulkan-draw-overrides.patch](./X360-0051-vulkan-draw-overrides.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst: overrides por pixel shader pedidos pelo jogo (Burst Limit: desligar
- a profundidade de campo, o brilho, o motion blur e o filtro suave, como no PC).
- Dragon Burst (rex::graphics::SetHideHudDraws, modo foto do Burst Limit): sem o que
- e desenhado por cima da cena com o teste de profundidade ligado mas sempre a
- passar - o HUD.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L62, Dragon-Burst/docs/COMPATIBILIDADE.md#L63, Dragon-Burst/docs/ESTADO.md#L177)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0050-vulkan-draw-overrides.patch` (nº original `0050`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0050-vulkan-draw-overrides.patch` (nº original `0050`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0050-vulkan-draw-overrides.patch` (nº original `0050`, commit `cb17b08`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0051-vulkan-draw-overrides/X360-0051-vulkan-draw-overrides.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0051-vulkan-draw-overrides/X360-0051-vulkan-draw-overrides.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
