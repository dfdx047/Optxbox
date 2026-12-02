# X360-0229 — Turnip a6xx cpu texture load

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0229-turnip-a6xx-cpu-texture-load.patch](./X360-0229-turnip-a6xx-cpu-texture-load.patch)

## O que corrige

**CVars definidas:** `dbz3_tex_cpu_load`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (0069): o intervalo tem paginas escritas pela GPU (resolves)? Nesse caso a
- memoria do guest no CPU nao tem os dados atuais.
- 0069: carga das texturas no CPU (Turnip dos Adreno 6xx), sem os compute shaders de carga.
- DBZ3-Android (0069): no Turnip dos Adreno 6xx o jogo saia sem texturas (cenario preto, sem HUD;
- RP5/SD865, 2026-10-18) e a geometria certa. As texturas lidas da memoria do guest passam a ser

**Arquivos alterados (3):** `include/rex/graphics/shared_memory.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx, Snapdragon 865; Drivers: Mesa Turnip *(evidência: DragonFury/CHANGELOG.md#L243, DragonFury/docs/ESTADO.md#L1232, DragonFury/docs/ESTADO.md#L1236)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L243, DragonFury/docs/ESTADO.md#L1232, DragonFury/docs/ESTADO.md#L1236)*

## De onde veio

- **DragonFury**: `patches/0069-turnip-a6xx-cpu-texture-load.patch` (nº original `0069`, commit `146d507`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/texture_cache.h:227; erro: include/rex/graphics/vulkan/texture_cache.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0229-turnip-a6xx-cpu-texture-load/X360-0229-turnip-a6xx-cpu-texture-load.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_tex_cpu_load`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
