# X360-0233 — Revert turnip no isam

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0233-revert-turnip-no-isam.patch](./X360-0233-revert-turnip-no-isam.patch)

## O que corrige

**Arquivos alterados (1):** `src/ui/vulkan/vulkan_util.cpp`

## Onde funcionou

GPUs: Adreno 6xx; Drivers: Mesa Turnip *(evidência: DragonFury/CHANGELOG.md#L214)*

## Jogos

não documentado

## De onde veio

- **DragonFury**: `patches/0073-revert-turnip-no-isam.patch` (nº original `0073`, commit `e8a7813`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste (em 0.10.0 f5337cd depende de X360-0230; diverge em 465f9ef)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/vulkan/vulkan_util.cpp:10; erro: src/ui/vulkan/vulkan_util.cpp: patch não se aplica`).
  - Sequencial em `rexglue-sdk` 0.10.0 (`f5337cd`): **aplica limpo** após pré-requisitos da série 0.10.0.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0230` (`turnip-a6xx-no-isam-compute`)
- **Relação direta:** reverte `turnip-a6xx-no-isam-compute` (documentado em `DragonFury/docs/TURNIP_ADRENO6XX.md`: `isam` não era a causa e é mais rápido).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0233-revert-turnip-no-isam/X360-0233-revert-turnip-no-isam.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`obsoleto`

## Riscos

Patch marcado como **obsoleto** (revertido ou superado por correção posterior); não aplicar sem revisar a justificativa. Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
