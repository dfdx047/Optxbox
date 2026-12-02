# X360-0133 — Xp fix linear 96bpp mip row pitch

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0133-xp-fix-linear-96bpp-mip-row-pitch.patch](./X360-0133-xp-fix-linear-96bpp-mip-row-pitch.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Linear texture rows are aligned to max(256 / block size, 32) blocks, for both
- the base and the mips (for the base, Direct3D 9 writes the aligned pitch to
- the fetch constant).
- Linear texture row blocks are aligned to max(256 / block size, 32).
- Aligning the row in blocks rather than in bytes matters for 96bpp

**Arquivos alterados (2):** `include/rex/graphics/pipeline/texture/util.h`, `src/graphics/pipeline/texture/util.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0133-xp-fix-linear-96bpp-mip-row-pitch.patch` (nº original `0133`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0133-xp-fix-linear-96bpp-mip-row-pitch.patch` (nº original `0133`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0133-xp-fix-linear-96bpp-mip-row-pitch.patch` (nº original `0133`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0133-xp-fix-linear-96bpp-mip-row-pitch/X360-0133-xp-fix-linear-96bpp-mip-row-pitch.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0133-xp-fix-linear-96bpp-mip-row-pitch/X360-0133-xp-fix-linear-96bpp-mip-row-pitch.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
