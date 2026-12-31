# X360-0209 — off screen, a guest wait that times out waits for the app

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0209-background-wait-after-timeout.patch](./X360-0209-background-wait-after-timeout.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0194: off screen, a guest wait that times out waits for the app


> Dragon Burst 0194: off screen, a guest wait that times out waits for the app
> 
> 0189 stops the guest threads that poll with KeDelayExecutionThread or NtYieldExecution; some poll with timed
> waits instead: in some runs a guest thread (the frame handshake, sub_822A2E50, in NtSignalAndWaitForSingleObjectEx)
> woke ~920 times a second with the game off screen (RP5 Renut 2.9% instead of 1.6% of a core, Xenia too). Now
> KeWaitForSingleObject, NtWaitForSingleObjectEx, KeWaitForMultipleObjects, NtWaitForMultipleObjectsEx and
> NtSignalAndWaitForSingleObjectEx call rex_background_wait when the wait ran out of time (X_STATUS_TIMEOUT); a wait
> that something signalled returns at once as before. In the foregr...

**Arquivos alterados (1):** `src/kernel/xboxkrnl/xboxkrnl_threading.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650)

## Jogos

Dragon Ball Z: Burst Limit, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **Dragon-Burst**: `patches/0194-background-wait-after-timeout.patch` (nº original `0194`, commit `988b8af`, 2026-10-29)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0209-background-wait-after-timeout/X360-0209-background-wait-after-timeout.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0209-background-wait-after-timeout/X360-0209-background-wait-after-timeout.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
