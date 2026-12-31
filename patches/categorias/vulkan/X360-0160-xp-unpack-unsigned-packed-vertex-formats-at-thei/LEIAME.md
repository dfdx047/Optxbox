# X360-0160 — Xp unpack unsigned packed vertex formats at their off

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0160-xp-unpack-unsigned-packed-vertex-formats-at-thei.patch](./X360-0160-xp-unpack-unsigned-packed-vertex-formats-at-thei.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Component 0 (and 2 of 16_16_16_16, in the second dword) is at bit 0.
- XenDroid Plus febfe5904: extracted at its offset, like the SPIR-V translator does (Y
- repeated X before).

**Arquivos alterados (1):** `src/graphics/pipeline/shader/interpreter.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0160-xp-unpack-unsigned-packed-vertex-formats-at-their-off.patch` (nº original `0160`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0160-xp-unpack-unsigned-packed-vertex-formats-at-their-off.patch` (nº original `0160`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0160-xp-unpack-unsigned-packed-vertex-formats-at-their-off.patch` (nº original `0160`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0160-xp-unpack-unsigned-packed-vertex-formats-at-thei/X360-0160-xp-unpack-unsigned-packed-vertex-formats-at-thei.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0160-xp-unpack-unsigned-packed-vertex-formats-at-thei/X360-0160-xp-unpack-unsigned-packed-vertex-formats-at-thei.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
