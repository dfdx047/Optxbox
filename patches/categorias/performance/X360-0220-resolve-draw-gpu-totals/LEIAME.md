# X360-0220 — Resolve draw gpu totals

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0220-resolve-draw-gpu-totals.patch](./X360-0220-resolve-draw-gpu-totals.patch)

## O que corrige

**CVars definidas:** `dbz3_resolve_draw`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (0060, dbz3_resolve_draw): passe avulso com uma so vista de cor (a textura
- de um resolve), so com dynamic rendering. Fecha o passe atual; fecha-se com EndRenderPass.
- 0060 (dbz3_resolve_draw): a copia do resolve como um desenho de ecra inteiro na textura
- (passe de fragmentos) em vez de compute. Nos Mali o compute a meio do frame obriga a GPU a
- esvaziar os fragmentos antes (e o passe seguinte a esperar por ele).

**Arquivos alterados (6):** `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/perf/frame_rate.h`, `src/core/perf/frame_rate.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57); GPUs: ARM Mali *(evidência: DragonFury/CHANGELOG.md#L370, DragonFury/CHANGELOG.md#L381, DragonFury/CHANGELOG.md#L389)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L370, DragonFury/CHANGELOG.md#L381, DragonFury/CHANGELOG.md#L389)*

## De onde veio

- **DragonFury**: `patches/0060-resolve-draw-gpu-totals.patch` (nº original `0060`, commit `80e88e0`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:211; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0220-resolve-draw-gpu-totals/X360-0220-resolve-draw-gpu-totals.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_resolve_draw`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
