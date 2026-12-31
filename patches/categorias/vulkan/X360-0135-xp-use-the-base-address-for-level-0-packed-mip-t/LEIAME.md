# X360-0135 — Xp use the base address for level 0 packed mip tails

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0135-xp-use-the-base-address-for-level-0-packed-mip-t.patch](./X360-0135-xp-use-the-base-address-for-level-0-packed-mip-t.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- If level 0 is already the packed tail, D3D leaves mip_address at 0 - the
- rest of the tail is stored at the base address too.

**Arquivos alterados (1):** `src/graphics/pipeline/texture/util.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0135-xp-use-the-base-address-for-level-0-packed-mip-tails.patch` (nº original `0135`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0135-xp-use-the-base-address-for-level-0-packed-mip-tails.patch` (nº original `0135`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0135-xp-use-the-base-address-for-level-0-packed-mip-tails.patch` (nº original `0135`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0135-xp-use-the-base-address-for-level-0-packed-mip-t/X360-0135-xp-use-the-base-address-for-level-0-packed-mip-t.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0135-xp-use-the-base-address-for-level-0-packed-mip-t/X360-0135-xp-use-the-base-address-for-level-0-packed-mip-t.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
