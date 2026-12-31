# X360-0236 — Scale 2x without sparse

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0236-scale-2x-without-sparse.patch](./X360-0236-scale-2x-without-sparse.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (0076): o buffer dos resolves com escala cobre os 512 MB do guest x escala^2.
- Sem buffers esparsos (driver da Qualcomm, Turnip, Mali) tem de ser alocado inteiro: a 3x sao
- 4.6 GB e a criacao falhava ("Failed to create a scaled resolve buffer with 4608 MB"), o jogo
- fechava ao abrir (Honor Magic 7 Pro / 8 Elite, 18/10). Ai a escala fica em 2x (2 GB).

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

GPUs: ARM Mali; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: DragonFury/CHANGELOG.md#L140)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L140)*

## De onde veio

- **DragonFury**: `patches/0076-scale-2x-without-sparse.patch` (nº original `0076`, commit `161d1e1`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0037` (`mali-no-vertex-stores`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0236-scale-2x-without-sparse/X360-0236-scale-2x-without-sparse.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0236-scale-2x-without-sparse/X360-0236-scale-2x-without-sparse.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
