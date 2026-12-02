# X360-0227 — Turnip a6xx texture signs

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0227-turnip-a6xx-texture-signs.patch](./X360-0227-turnip-a6xx-texture-signs.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0067: no Turnip dos Adreno 6xx a captura nao le os resolves de volta (a GPU caiu durante uma
- captura no RP5, 18/10 17:18; cada leitura espera pela GPU a meio do frame).
- 0067: no Turnip dos Adreno 6xx os sinais das texturas como specialization constants saiam
- errados (captura do RP5 de 18/10 17:18: superficies escuras e so os brancos a ficar, como
- texturas unsigned convertidas como signed, 2x-1). Nesses aparelhos fica o caminho original

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx; Drivers: Mesa Turnip, Driver Vulkan do sistema *(evidência: DragonFury/CHANGELOG.md#L264, DragonFury/docs/ESTADO.md#L1212)*

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/CHANGELOG.md#L264, DragonFury/docs/ESTADO.md#L1212)*

## De onde veio

- **DragonFury**: `patches/0067-turnip-a6xx-texture-signs.patch` (nº original `0067`, commit `610deda`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:6104; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0227-turnip-a6xx-texture-signs/X360-0227-turnip-a6xx-texture-signs.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
