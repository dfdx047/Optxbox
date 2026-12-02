# X360-0230 — Turnip a6xx no isam compute

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0230-turnip-a6xx-no-isam-compute.patch](./X360-0230-turnip-a6xx-no-isam-compute.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (0070): no Turnip dos Adreno 6xx os buffers so de leitura (NonWritable) sao
- lidos com isam (pelo descritor de textura do buffer), e as leituras de vetores (uvec4/uvec2
- dos shaders de carga de texturas, resolves...) saiam erradas: texturas vindas de resolves
- as riscas ou vazias (HUD/menus, RP5 2026-10-18). Coherent no lugar de NonWritable obriga o
- ir3 a usar ldib, como nos buffers que tambem sao escritos.

**Arquivos alterados (1):** `src/ui/vulkan/vulkan_util.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx; Drivers: Mesa Turnip *(evidência: DragonFury/CHANGELOG.md#L232, DragonFury/docs/ESTADO.md#L1247)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L232, DragonFury/docs/ESTADO.md#L1247)*

## De onde veio

- **DragonFury**: `patches/0070-turnip-a6xx-no-isam-compute.patch` (nº original `0070`, commit `88476f0`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).
- **Conflito / obsolescência:** revertido posteriormente por `revert-turnip-no-isam` (`DragonFury/docs/TURNIP_ADRENO6XX.md`).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0230-turnip-a6xx-no-isam-compute/X360-0230-turnip-a6xx-no-isam-compute.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0230-turnip-a6xx-no-isam-compute/X360-0230-turnip-a6xx-no-isam-compute.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
