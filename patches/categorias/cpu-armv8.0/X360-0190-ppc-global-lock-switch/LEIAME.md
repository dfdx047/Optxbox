# X360-0190 — Zandatsu (12/11, POCO X6 Pro): swordman_ppc_global_lock = false tira o mutex global das zonas mfm...

- **Categoria:** `cpu-armv8.0` (CPU ARMv8.0 / NEON / PPC / Huge Pages)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0190-ppc-global-lock-switch.patch](./X360-0190-ppc-global-lock-switch.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (12/11, POCO X6 Pro): swordman_ppc_global_lock = false tira o mutex global das zonas mfmsr/mtmsrd do codigo


> Zandatsu (12/11, POCO X6 Pro): swordman_ppc_global_lock = false tira o mutex global das zonas mfmsr/mtmsrd do codigo
> do jogo (como o disable_global_lock do Xenia Canary). Elas envolvem lwarx/stwcx, que ja sao CAS atomicos. O mutex
> (partilhado por todas as threads e pelo kernel HLE) era ~8% da CPU do jogo.

**CVars / opções adicionadas pelo patch:**
- `ignore_thread_priorities`: Ignores game-specified thread priorities

**Arquivos alterados (2):** `resources/templates/codegen/pch_h.inja`, `src/system/xthread.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6) *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L233)*

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L233)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0190-ppc-global-lock-switch.patch` (nº original `0190`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0190-ppc-global-lock-switch.patch` (nº original `0190`, commit `2094260`, 2026-11-12)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0190-ppc-global-lock-switch/X360-0190-ppc-global-lock-switch.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0190-ppc-global-lock-switch/X360-0190-ppc-global-lock-switch.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_ppc_global_lock`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Mudanças de arquitetura (`-march`), atomics/locks ou estado de ponto flutuante (FTZ) impactam estabilidade e desempenho global em todas as threads do guest.
