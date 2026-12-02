# X360-0266 — Volatile demote option

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0266-volatile-demote-option.patch](./X360-0266-volatile-demote-option.patch)

## O que corrige

**CVars definidas:** `gpu_volatile_demote_unchanged`

**Notas técnicas presentes no código do patch:**
- Consecutive volatile checks that found the page unchanged (see gpu_volatile_demote_unchanged).
- Stable again: back to write-watching (valid, re-protected) after this request.

**Arquivos alterados (2):** `include/rex/graphics/shared_memory.h`, `src/graphics/shared_memory.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0028-volatile-demote-option.patch` (nº original `0028`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/shared_memory.h:289; erro: include/rex/graphics/shared_memory.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0266-volatile-demote-option/X360-0266-volatile-demote-option.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_volatile_demote_unchanged`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
