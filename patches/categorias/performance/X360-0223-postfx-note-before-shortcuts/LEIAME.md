# X360-0223 — Postfx note before shortcuts

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0223-postfx-note-before-shortcuts.patch](./X360-0223-postfx-note-before-shortcuts.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (0062/0063): par resolve -> efeito (FXAA/DOF desligados, command_processor.cpp).
- Regista-se aqui, antes de qualquer atalho que acabe o Resolve mais cedo (rt_direct,
- dedupe...): no RG Cube (17/10 16:47) o resolve da entrada do FXAA era eliminado por eles, o
- efeito ficava sem par nesse frame e voltava a ser desenhado ("lido a serio"), num ciclo. A
- limpeza sai ja aqui, para os atalhos verem um resolve sem limpeza (e o poderem saltar).

**Arquivos alterados (1):** `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57) *(evidência: DragonFury/docs/ESTADO.md#L1082)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L1082)*

## De onde veio

- **DragonFury**: `patches/0063-postfx-note-before-shortcuts.patch` (nº original `0063`, commit `36db619`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:1234; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0223-postfx-note-before-shortcuts/X360-0223-postfx-note-before-shortcuts.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
