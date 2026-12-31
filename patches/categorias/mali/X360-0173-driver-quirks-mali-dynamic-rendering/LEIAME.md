# X360-0173 — Driver quirks mali dynamic rendering

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0173-driver-quirks-mali-dynamic-rendering.patch](./X360-0173-driver-quirks-mali-dynamic-rendering.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_require_fragment_stores_and_atomics`: Deprecated and ignored for parity; fragmentStoresAndAtomics is always required for Vulkan GPU emulation

**Notas técnicas presentes no código do patch:**
- Project SwordMan (0173): regras por driver do banco de dados do ARMSX2
- (GSGPUDriverProfile.cpp). Mali (driver da Arm) antes do r52: dynamic rendering quebrado.
- 0173: banco de bugs de driver do ARMSX2.

**Arquivos alterados (1):** `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

GPUs: ARM Mali; Drivers: Mesa Turnip

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0173-driver-quirks-mali-dynamic-rendering.patch` (nº original `0173`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0173-driver-quirks-mali-dynamic-rendering.patch` (nº original `0173`, commit `30682e1`, 2026-10-23)
- **Dragon-Burst**: `patches/0173-driver-quirks-mali-dynamic-rendering.patch` (nº original `0173`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0173-driver-quirks-mali-dynamic-rendering/X360-0173-driver-quirks-mali-dynamic-rendering.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0173-driver-quirks-mali-dynamic-rendering/X360-0173-driver-quirks-mali-dynamic-rendering.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_driver_quirks`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
