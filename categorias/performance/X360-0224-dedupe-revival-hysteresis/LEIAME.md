# X360-0224 — Dedupe revival hysteresis

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0224-dedupe-revival-hysteresis.patch](./X360-0224-dedupe-revival-hysteresis.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0064: quantas vezes um draw feito voltou a ler o destino depois de "sem leitor". Com 2, o
- destino nunca mais e dado como sem leitor: no RG Cube (17/10 17:23) 1EFC7000, a copia do
- ecra que o jogo usa para varias coisas por frame (uma delas o FXAA desligado), morria e
- revivia ~1,5 vezes por segundo, e cada revivencia e um draw a ler conteudo velho.

**Arquivos alterados (1):** `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57) *(evidência: DragonFury/CHANGELOG.md#L336, DragonFury/docs/ESTADO.md#L1094)*

## Jogos

não documentado

## De onde veio

- **DragonFury**: `patches/0064-dedupe-revival-hysteresis.patch` (nº original `0064`, commit `e5fbedc`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:7536; erro: src/graphics/vulkan/render_target_cache.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0224-dedupe-revival-hysteresis/X360-0224-dedupe-revival-hysteresis.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
