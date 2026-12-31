# X360-0210 — off screen, an alertable wait stops between its 1 ms slices

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0210-background-alertable-slices.patch](./X360-0210-background-alertable-slices.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0195: off screen, an alertable wait stops between its 1 ms slices


> Dragon Burst 0195: off screen, an alertable wait stops between its 1 ms slices
> 
> An alertable wait (rex::thread::Wait, SignalAndWait and WaitMultiple with is_alertable) checks for queued user
> callbacks (APCs) every kAlertablePollSlice (1 ms). The Burst Limit's render thread (820EA188) waits alertable in the
> frame handshake (sub_822A2E50 -> NtSignalAndWaitForSingleObjectEx) and never comes back to the guest while the
> game is off screen, so it woke ~930 times a second inside the wait (Cube Xenia: 1.4-1.7% of a core instead of
> 0.5%). A slice that ran out now calls rex_background_wait (SDK 0189; weak here, for tools that link the core without
> the runtime) and the wait checks its object again....

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **Dragon-Burst**: `patches/0195-background-alertable-slices.patch` (nº original `0195`, commit `988b8af`, 2026-10-29)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0210-background-alertable-slices/X360-0210-background-alertable-slices.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0210-background-alertable-slices/X360-0210-background-alertable-slices.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
