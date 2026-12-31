# X360-0130 — Xp enable vk ext device fault and log the fault on de

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0130-xp-enable-vk-ext-device-fault-and-log-the-fault.patch](./X360-0130-xp-enable-vk-ext-device-fault-and-log-the-fault.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Driver-side fault description after VK_ERROR_DEVICE_LOST. Only true if
- the deviceFault feature is enabled and vkGetDeviceFaultInfoEXT loaded.
- Queries VK_EXT_device_fault for the driver's fault info after
- VK_ERROR_DEVICE_LOST and logs it. Safe to call from multiple device loss
- observers - logs at most once. No-op without the extension.

**Arquivos alterados (4):** `include/rex/ui/vulkan/device.h`, `src/graphics/vulkan/command_processor.cpp`, `src/ui/vulkan/vulkan_device.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0130-xp-enable-vk-ext-device-fault-and-log-the-fault-on-de.patch` (nº original `0130`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0130-xp-enable-vk-ext-device-fault-and-log-the-fault-on-de.patch` (nº original `0130`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0130-xp-enable-vk-ext-device-fault-and-log-the-fault-on-de.patch` (nº original `0130`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0130-xp-enable-vk-ext-device-fault-and-log-the-fault/X360-0130-xp-enable-vk-ext-device-fault-and-log-the-fault.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0130-xp-enable-vk-ext-device-fault-and-log-the-fault/X360-0130-xp-enable-vk-ext-device-fault-and-log-the-fault.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
