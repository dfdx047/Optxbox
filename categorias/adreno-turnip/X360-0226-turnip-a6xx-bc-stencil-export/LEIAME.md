# X360-0226 — Turnip a6xx bc stencil export

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0226-turnip-a6xx-bc-stencil-export.patch](./X360-0226-turnip-a6xx-bc-stencil-export.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- O KGSL pode dar a submissao que falhou como concluida: mostra tambem a ultima concluida.
- 0066: no Turnip dos Adreno 6xx as texturas BC (DXT) com mips empacotados travavam a GPU no
- ecra titulo (RP5, 18/10, Turnip R6/R8/Rutabaga): no modo seguro descomprimem-se sempre.
- 0066: Turnip (ou derivado, ex. Rutabaga) num Adreno 6xx, visto pelo nome antes de escolher
- as extensoes ("Turnip Adreno (TM) 650"; o driver da Qualcomm chama-se so "Adreno (TM) 650").

**Arquivos alterados (3):** `include/rex/graphics/vulkan/dbz3_gpulog.h`, `src/graphics/vulkan/texture_cache.cpp`, `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx; Drivers: Turnip R6/R8, Driver Qualcomm do sistema, KGSL (Adreno) *(evidência: DragonFury/CHANGELOG.md#L273, DragonFury/docs/ESTADO.md#L1187)*

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/CHANGELOG.md#L273, DragonFury/docs/ESTADO.md#L1187)*

## De onde veio

- **DragonFury**: `patches/0066-turnip-a6xx-bc-stencil-export.patch` (nº original `0066`, commit `de92b13`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/dbz3_gpulog.h: Arquivo ou diretório inexistente; erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:3405`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0226-turnip-a6xx-bc-stencil-export/X360-0226-turnip-a6xx-bc-stencil-export.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
