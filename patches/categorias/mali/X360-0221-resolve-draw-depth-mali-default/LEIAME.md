# X360-0221 — Resolve draw depth mali default

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0221-resolve-draw-depth-mali-default.patch](./X360-0221-resolve-draw-depth-mali-default.patch)

## O que corrige

**CVars definidas:** `dbz3_resolve_draw`, `dbz3_resolve_draw_any_gpu`

**Notas técnicas presentes no código do patch:**
- Variantes: 0 cor unorm, 1 cor uint, 2 profundidade -> R32F, 3 profundidade -> 8888 (0061).
- 0061: pode ser o alvo de cor do resolve por desenho (8888 ou k_24_8 em R32F).
- 0061: as texturas ficam como "carregadas" (sem isto recarregavam da memoria e o autoteste
- media as cargas, 17/10 15:25).
- Igual as variantes 4/5 do compute (Dbz3StoreSource).

**Arquivos alterados (4):** `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57); GPUs: ARM Mali *(evidência: DragonFury/CHANGELOG.md#L372, DragonFury/CHANGELOG.md#L389, DragonFury/docs/ESTADO.md#L1021)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L372, DragonFury/CHANGELOG.md#L389, DragonFury/docs/ESTADO.md#L1021)*

## De onde veio

- **DragonFury**: `patches/0061-resolve-draw-depth-mali-default.patch` (nº original `0061`, commit `671d4c7`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:860; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0221-resolve-draw-depth-mali-default/X360-0221-resolve-draw-depth-mali-default.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_resolve_draw`, `dbz3_resolve_draw_any_gpu`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
