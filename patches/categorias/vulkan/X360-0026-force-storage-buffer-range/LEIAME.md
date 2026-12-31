# X360-0026 — Force storage buffer range

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0026-force-storage-buffer-range.patch](./X360-0026-force-storage-buffer-range.patch)

## O que corrige

**CVars definidas:** `dbz3_vk_max_storage_buffer_range_mb`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: forca o maxStorageBufferRange (em MB, 0 = o do driver). Com menos de
- 512 MB a memoria do guest (512 MB) e dividida em 2 ou 4 storage buffers e todos os
- acessos dos shaders passam por um switch; com 512 fica um so buffer, como no Turnip
- dos Adreno 7xx/8xx (2 GB). Teste dos glitches do Turnip nos Adreno 6xx (128 MB).

**Arquivos alterados (1):** `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

GPUs: Adreno 6xx, Adreno 7xx; Drivers: Mesa Turnip *(evidência: DragonFury/docs/ESTADO.md#L498)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L498)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0025-force-storage-buffer-range.patch` (nº original `0025`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0025-force-storage-buffer-range.patch` (nº original `0025`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0025-force-storage-buffer-range.patch` (nº original `0025`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0025-force-storage-buffer-range.patch` (nº original `0025`, commit `2ec86a4`, 2026-10-13)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0025`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/vulkan/vulkan_device.cpp:53; erro: src/ui/vulkan/vulkan_device.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0025` (`rb2-fixes-turnip-switches`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0026-force-storage-buffer-range/X360-0026-force-storage-buffer-range.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0026-force-storage-buffer-range/X360-0026-force-storage-buffer-range.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0025`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_vk_max_storage_buffer_range_mb`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
