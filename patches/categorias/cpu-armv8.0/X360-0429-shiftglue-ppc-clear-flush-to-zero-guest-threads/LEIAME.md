# X360-0429 — fix(ppc): clear flush-to-zero host code leaves on guest

- **Categoria:** `cpu-armv8.0` (CPU ARMv8.0 / NEON / PPC / Huge Pages)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0429-shiftglue-ppc-clear-flush-to-zero-guest-threads.patch](./X360-0429-shiftglue-ppc-clear-flush-to-zero-guest-threads.patch)

## O que corrige

**Resumo documentado no patch:** fix(ppc): clear flush-to-zero host code leaves on guest


> threads
> 
> Fixed FP mode (on by default on ARM64) trusts the cached control word
> and never reads the register. Host code that runs on a guest thread,
> such as a driver or a library behind an import, can turn flush-to-zero
> on and leave it, and the scalar FPU would then flush denormals for the
> rest of the session. The kernel's wait, delay and event calls now
> check the register in fixed mode, clear the flush bits and log where
> they were found (the first 20 times, then at powers of two).
> 
> After fh2-recompiled (Gabrick75/fh2-recompiled, BSD-3 sdk/, 862ae81),
> where the leak made car parts flicker in the chase cameras on Android.
> 
> Tests: Lavender Shift on Windows with --ppc_fixed_fp_mode=true and o...

**Arquivos alterados (3):** `include/rex/ppc/context.h`, `src/kernel/xboxkrnl/xboxkrnl_threading.cpp`, `src/system/xthread.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740)

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit db56b44ece)` (sem numeração, commit `db56b44ece`, Wed, 11 Nov 2026 22:21:01 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/ppc/context.h:153; erro: include/rex/ppc/context.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0429-shiftglue-ppc-clear-flush-to-zero-guest-threads/X360-0429-shiftglue-ppc-clear-flush-to-zero-guest-threads.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0429-shiftglue-ppc-clear-flush-to-zero-guest-threads/X360-0429-shiftglue-ppc-clear-flush-to-zero-guest-threads.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Mudanças de arquitetura (`-march`), atomics/locks ou estado de ponto flutuante (FTZ) impactam estabilidade e desempenho global em todas as threads do guest.
