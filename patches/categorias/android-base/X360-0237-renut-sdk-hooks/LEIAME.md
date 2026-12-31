# X360-0237 — DBZ3-Android 0077: what the Renut renderer needs from the SDK (from the Dragon Burst SDK 0100/017...

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0237-renut-sdk-hooks.patch](./X360-0237-renut-sdk-hooks.patch)

## O que corrige

**Resumo documentado no patch:** DBZ3-Android 0077: what the Renut renderer needs from the SDK (from the Dragon Burst SDK 0100/0175/0185)


> DBZ3-Android 0077: what the Renut renderer needs from the SDK (from the Dragon Burst SDK 0100/0175/0185)
> 
> rex_vdswap_hook, rex::graphics::GetGuestVblankRate, rex::perf::RecordGpuFrame/RecordMainThreadFrame,
> PresentStats::shown and the debug overlay's upscaler override.

**Arquivos alterados (5):** `include/rex/perf/frame_rate.h`, `src/core/perf/frame_rate.cpp`, `src/ui/overlay/debug_overlay.cpp`, `src/kernel/xboxkrnl/xboxkrnl_video.cpp`, `include/rex/graphics/frame_pacing.h`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DragonFury**: `patches/0077-renut-sdk-hooks.patch` (nº original `0077`, commit `89ef2e4`, 2026-10-30)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/perf/frame_rate.h:45; erro: include/rex/perf/frame_rate.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0237-renut-sdk-hooks/X360-0237-renut-sdk-hooks.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
