# X360-0176 — Input read hook

- **Categoria:** `entrada` (Entrada (toque, gamepad, vibração, teclado))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0176-input-read-hook.patch](./X360-0176-input-read-hook.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0176 (SwordMan): the controller read hook (read_hook.h).

**Arquivos alterados (2):** `src/input/input_system.cpp`, `include/rex/input/read_hook.h`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0176-input-read-hook.patch` (nº original `0176`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0176-input-read-hook.patch` (nº original `0176`, commit `ca23510`, 2026-10-23)
- **Dragon-Burst**: `patches/0176-input-read-hook.patch` (nº original `0176`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0176-input-read-hook/X360-0176-input-read-hook.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0176-input-read-hook/X360-0176-input-read-hook.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
