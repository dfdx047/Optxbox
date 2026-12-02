# X360-0207 — what the PC SDK (Burst Limit Recompiled v7.3, rexglue-sdk burstlimit 3c41e4b) added since this po...

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0207-pc-v7-3-sdk-merge.patch](./X360-0207-pc-v7-3-sdk-merge.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0192: what the PC SDK (Burst Limit Recompiled v7.3, rexglue-sdk burstlimit 3c41e4b) added since this port's base (465f9ef) that applies to Android


> Dragon Burst 0192: what the PC SDK (Burst Limit Recompiled v7.3, rexglue-sdk burstlimit 3c41e4b) added since this port's base (465f9ef) that applies to Android
> 
> From the PC, adapted where this SDK differs:
> - e6fabfb: the VSync worker no longer fires vblanks forever when the guest clock reads a tick lower than before (an
>   interrupt storm), and after a long stall catches up 8 vblanks, not the whole backlog; input_poll_on_read (default
>   on): the controllers are read when the game asks for them (up to a frame less input delay); the latency probe
>   (latency_log, debug; present= is the frames shown here).
> - 9dbb755 (Android variant): the VSync worker sleeps to 0.2 ms before each vblank with n...

**CVars / opções adicionadas pelo patch:**
- `texture_folder`: Texture dump folder (empty = <executable folder>/textures)

**Arquivos alterados (26):** `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/pipeline/texture/replacement.h`, `include/rex/input/sdl/sdl_input_driver.h`, `include/rex/perf/frame_rate.h`, `include/rex/system/xam/user_profile.h`, `include/rex/ui/presenter.h`, `src/core/perf/frame_rate.cpp`, `src/graphics/command_processor.cpp` (+18 arquivos)

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L508, Dragon-Burst/docs/renut/PROGRESSO.md#L509)*

## De onde veio

- **Dragon-Burst**: `patches/0192-pc-v7.3-sdk-merge.patch` (nº original `0192`, commit `988b8af`, 2026-10-29)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/perf/frame_rate.h:39; erro: include/rex/perf/frame_rate.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0207-pc-v7-3-sdk-merge/X360-0207-pc-v7-3-sdk-merge.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `latency_log`, `texture_replace_alpha`, `input_test_pads`, `hid_generic_mapping`, `input_poll_on_read`, `gpu_state`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
