# X360-0004 — Bionic no robust mutex

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0004-bionic-no-robust-mutex.patch](./X360-0004-bionic-no-robust-mutex.patch)

## O que corrige

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/PROGRESSO.md#L264)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0003-bionic-no-robust-mutex.patch` (nº original `0003`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0003-bionic-no-robust-mutex.patch` (nº original `0003`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0003-bionic-no-robust-mutex.patch` (nº original `0003`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0003-bionic-no-robust-mutex.patch` (nº original `0003`, commit `08be51c`, 2026-10-11)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0003-bionic-no-robust-mutex.patch (1223 B): diff diferente (-2 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0004-bionic-no-robust-mutex/X360-0004-bionic-no-robust-mutex.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0004-bionic-no-robust-mutex/X360-0004-bionic-no-robust-mutex.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
