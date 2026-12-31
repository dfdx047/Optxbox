# X360-0258 — Pass read page bitmap

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0258-pass-read-page-bitmap.patch](./X360-0258-pass-read-page-bitmap.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 4 KB pages of shared memory the draws of the current pass have read: one bit per page, and the
- indices of the non-zero words (cleared when the next pass begins). Exact for page-granular
- uploads, constant time per page, and no overflow (a range list used to be scanned per upload).

**Arquivos alterados (2):** `include/rex/graphics/vulkan/command_processor.h`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0020-pass-read-page-bitmap.patch` (nº original `0020`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:930; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0258-pass-read-page-bitmap/X360-0258-pass-read-page-bitmap.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
