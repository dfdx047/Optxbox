# X360-0232 — Turnip a6xx resolve writes memory

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0232-turnip-a6xx-resolve-writes-memory.patch](./X360-0232-turnip-a6xx-resolve-writes-memory.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0072: no Turnip dos Adreno 6xx o resolve so para a textura deixava o HUD e os menus em
- falta (autoteste RP5 2026-10-18: com dbz3_direct_resolve_skip_memory=false a imagem fica
- completa); ali o resolve escreve sempre a memoria.

**Arquivos alterados (1):** `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx; Drivers: Mesa Turnip *(evidência: DragonFury/CHANGELOG.md#L222, DragonFury/docs/ESTADO.md#L1260)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L222, DragonFury/docs/ESTADO.md#L1260)*

## De onde veio

- **DragonFury**: `patches/0072-turnip-a6xx-resolve-writes-memory.patch` (nº original `0072`, commit `b674f02`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:1345; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0232-turnip-a6xx-resolve-writes-memory/X360-0232-turnip-a6xx-resolve-writes-memory.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
