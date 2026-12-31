# X360-0268 — Vblank hold

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0268-vblank-hold.patch](./X360-0268-vblank-hold.patch)

## O que corrige

**CVars definidas:** `gpu_vblank_hold_us`

**Notas técnicas presentes no código do patch:**
- Grid origin in steady_clock ticks; atomic because a held vblank rebases it (gpu_vblank_hold_us).
- True while the command processor executes ring commands and is not sleeping in a wait: a vblank
- due now finds the frame unfinished (gpu_vblank_hold_us holds it until the frame is ready).
- Only with no swap cap or a 60 cap: under a 30 cap the frame normally spans the intermediate
- vblank, and holding that one would push the cap's own vblank a whole interval later.

**Arquivos alterados (3):** `include/rex/graphics/graphics_system.h`, `src/graphics/command_processor.cpp`, `src/graphics/graphics_system.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0030-vblank-hold.patch` (nº original `0030`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/graphics_system.h:132; erro: include/rex/graphics/graphics_system.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0268-vblank-hold/X360-0268-vblank-hold.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_vblank_hold_us`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
