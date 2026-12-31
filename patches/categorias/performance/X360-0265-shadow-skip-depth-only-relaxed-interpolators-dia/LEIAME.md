# X360-0265 — Shadow skip depth only relaxed interpolators diag

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0265-shadow-skip-depth-only-relaxed-interpolators-dia.patch](./X360-0265-shadow-skip-depth-only-relaxed-interpolators-dia.patch)

## O que corrige

**CVars definidas:** `gpu_relaxed_interpolators`

**Notas técnicas presentes no código do patch:**
- A shadow map pass writes float-24 depth and no colour. Without that check, with the game's
- 1x MSAA display mode, square 512 glow passes of the menus were skipped too (they accumulate:
- the picture blew out).

**Arquivos alterados (2):** `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0027-shadow-skip-depth-only-relaxed-interpolators-diag.patch` (nº original `0027`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:4709; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0265-shadow-skip-depth-only-relaxed-interpolators-dia/X360-0265-shadow-skip-depth-only-relaxed-interpolators-dia.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_relaxed_interpolators`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
