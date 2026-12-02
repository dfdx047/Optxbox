# X360-0214 — Resolve dedupe null draws

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0214-resolve-dedupe-null-draws.patch](./X360-0214-resolve-dedupe-null-draws.patch)

## O que corrige

**CVars definidas:** `dbz3_skip_null_draws`, `dbz3_resolve_dedupe`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (Dragon Burst 0068/0069): resolves repetidos ou sem leitor (definido em
- render_target_cache.cpp).
- As texturas que um draw (feito ou saltado) amostra.
- Draw saltado por uma otimizacao: um destino que so draws assim leem deixa de ser resolvido.
- O presenter le a imagem final (conta como leitura).

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L413, DragonFury/CHANGELOG.md#L414, DragonFury/docs/ESTADO.md#L913)*

## De onde veio

- **DragonFury**: `patches/0051-resolve-dedupe-null-draws.patch` (nº original `0051`, commit `f60f59d`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:96; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0214-resolve-dedupe-null-draws/X360-0214-resolve-dedupe-null-draws.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_skip_null_draws`, `dbz3_resolve_dedupe`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
