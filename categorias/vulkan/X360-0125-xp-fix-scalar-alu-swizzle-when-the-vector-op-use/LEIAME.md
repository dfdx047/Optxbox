# X360-0125 — Xp fix scalar alu swizzle when the vector op uses sou

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-use.patch](./X360-0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-use.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- For single-source two-component scalar operations, `b` is the
- [(0 + src3_swizzle[0:1]) & 3] component (X - red), or the
- [(2 + src3_swizzle[4:5]) & 3] component (Z - blue) if the vector operation
- uses source 3.
- 1 - one single-component (W) or two-component (WX, or WZ if the vector

**Arquivos alterados (3):** `include/rex/graphics/format/ucode.h`, `src/graphics/pipeline/shader/interpreter.cpp`, `src/graphics/pipeline/shader/translator.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-uses-sou.patch` (nº original `0125`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-uses-sou.patch` (nº original `0125`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-uses-sou.patch` (nº original `0125`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-use/X360-0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-use.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-use/X360-0125-xp-fix-scalar-alu-swizzle-when-the-vector-op-use.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
