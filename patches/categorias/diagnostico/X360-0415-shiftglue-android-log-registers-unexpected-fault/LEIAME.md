# X360-0415 — feat(android): log the registers of an unexpected fault

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0415-shiftglue-android-log-registers-unexpected-fault.patch](./X360-0415-shiftglue-android-log-registers-unexpected-fault.patch)

## O que corrige

**Resumo documentado no patch:** feat(android): log the registers of an unexpected fault


> When a fault reaches the end of the exception handler on Android, log
> the signal, fault address and registers to logcat (tag rex-fault)
> before giving it to the previous handler. The system's tombstone is
> not always written once the default action ends the process, and the
> registers are what located the Mali vkCmdEndQuery crash.
> 
> Tests: S10 Ultra, a driver crash logged its registers under rex-fault
>  src/core/exception_handler_posix.cpp | 25 +++++++++++++++++++++++++
>  1 file changed, 25 insertions(+)

**Arquivos alterados (1):** `src/core/exception_handler_posix.cpp`

## Onde funcionou

GPUs: ARM Mali

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 10bc170439)` (sem numeração, commit `10bc170439`, Mon, 2 Nov 2026 01:43:52 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/exception_handler_posix.cpp:418; erro: src/core/exception_handler_posix.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0415-shiftglue-android-log-registers-unexpected-fault/X360-0415-shiftglue-android-log-registers-unexpected-fault.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0415-shiftglue-android-log-registers-unexpected-fault/X360-0415-shiftglue-android-log-registers-unexpected-fault.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
