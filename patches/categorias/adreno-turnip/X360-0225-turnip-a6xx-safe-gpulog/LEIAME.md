# X360-0225 — Turnip a6xx safe gpulog

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0225-turnip-a6xx-safe-gpulog.patch](./X360-0225-turnip-a6xx-safe-gpulog.patch)

## O que corrige

**CVars definidas:** `dbz3_turnip_a6xx_safe`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (0065): registo das ultimas operacoes de GPU gravadas (passes, resolves, cargas
- de texturas, queries, submissoes) com a submissao em que foram parar. Quando a GPU cai
- (VK_ERROR_DEVICE_LOST) o log mostra o que estava nas submissoes que nao acabaram, para se
- saber que comando a travou sem acesso ao aparelho.
- So na thread do command processor: estado global simples, sem locks.

**Arquivos alterados (6):** `include/rex/graphics/vulkan/dbz3_gpulog.h`, `include/rex/ui/vulkan/device.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/texture_cache.cpp`, `src/ui/vulkan/vulkan_device.cpp`, `src/ui/vulkan/vulkan_instance.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 650, Adreno 6xx, Snapdragon 865; Drivers: Mesa Turnip *(evidência: DragonFury/CHANGELOG.md#L283, DragonFury/docs/ESTADO.md#L1148, DragonFury/docs/ESTADO.md#L1167)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L283, DragonFury/docs/ESTADO.md#L1148, DragonFury/docs/ESTADO.md#L1167)*

## De onde veio

- **DragonFury**: `patches/0065-turnip-a6xx-safe-gpulog.patch` (nº original `0065`, commit `1f377e6`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:10; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0225-turnip-a6xx-safe-gpulog/X360-0225-turnip-a6xx-safe-gpulog.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_turnip_a6xx_safe`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
