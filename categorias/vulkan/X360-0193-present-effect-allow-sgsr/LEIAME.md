# X360-0193 — Zandatsu (Phase 5C): allow "sgsr" (Qualcomm SGSR1 Edge Direction, renut/0058) in present_effect c...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0193-present-effect-allow-sgsr.patch](./X360-0193-present-effect-allow-sgsr.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Phase 5C): allow "sgsr" (Qualcomm SGSR1 Edge Direction, renut/0058) in present_effect cvar.

**CVars / opções adicionadas pelo patch:**
- `present_effect`: Guest output effect: bilinear, sgsr

**Arquivos alterados (1):** `src/ui/presenter.cpp`

## Onde funcionou

Drivers: Driver Qualcomm do sistema

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0193-present-effect-allow-sgsr.patch` (nº original `0193`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0193-present-effect-allow-sgsr.patch` (nº original `0193`, commit `55d93c5`, 2026-11-22)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0193-present-effect-allow-sgsr/X360-0193-present-effect-allow-sgsr.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0193-present-effect-allow-sgsr/X360-0193-present-effect-allow-sgsr.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `present_effect`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
