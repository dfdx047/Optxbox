# X360-0414 — fix(android): deliver queued apcs to their thread

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0414-shiftglue-android-deliver-queued-apcs.patch](./X360-0414-shiftglue-android-deliver-queued-apcs.patch)

## O que corrige

**Resumo documentado no patch:** fix(android): deliver queued apcs to their thread


> Android queued user callbacks with sigqueue(tid, ...), but sigqueue
> takes a process id, so the signal never reached the thread (ESRCH):
> every APC the guest queued, an overlapped read's completion routine
> among them, was dropped. Bionic has pthread_sigqueue from API 29,
> below the supported minimum, so Android uses it as Linux does.
> 
> Tests: Android arm64 emulator; no delivery failures during a session
> (EINVAL remains only for threads already exiting at shutdown);
> fh1-buy-car passes three consecutive runs on --gpu_backend=null
>  src/core/threading_posix.cpp | 8 +++-----
>  1 file changed, 3 insertions(+), 5 deletions(-)

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

não documentado

## Jogos

Forza Horizon (Xbox 360)

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit d5110a5d95)` (sem numeração, commit `d5110a5d95`, Thu, 1 Oct 2026 01:59:50 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0414-shiftglue-android-deliver-queued-apcs/X360-0414-shiftglue-android-deliver-queued-apcs.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0414-shiftglue-android-deliver-queued-apcs/X360-0414-shiftglue-android-deliver-queued-apcs.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
