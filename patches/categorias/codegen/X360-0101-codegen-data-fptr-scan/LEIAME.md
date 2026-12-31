# X360-0101 — Codegen data fptr scan

- **Categoria:** `codegen` (Codegen (ReXGlue / XenonRecomp / XenosRecomp))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0101-codegen-data-fptr-scan.patch](./X360-0101-codegen-data-fptr-scan.patch)

## O que corrige

**CVars definidas:** `scan_data_function_pointers`

**Notas técnicas presentes no código do patch:**
- Project SwordMan: ponteiros de funcao guardados em dados (.rdata/.data) que nenhum bl
- alcanca (callbacks, tabelas sem RTTI). So entram alvos com cara de inicio de funcao.
- =============================================================================
- Project SwordMan: data pointer scan. Words in non-executable sections that point
- into code and look like a function start (the word before is blr/bctr/b or zero

**Arquivos alterados (4):** `src/codegen/codegen_flags.cpp`, `src/codegen/codegen_flags.h`, `src/codegen/phase_discover.cpp`, `src/system/function_dispatcher.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls II, Dark Souls (DS1), Metal Gear Rising: Revengeance *(refs: DarkSoulsAndroid/README.md#L310, DarkSoulsAndroid/docs/ROADMAP_PORT.md#L22)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0101-codegen-data-fptr-scan.patch` (nº original `0101`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0101-codegen-data-fptr-scan.patch` (nº original `0101`, commit `3f4e54f`, 2026-10-19)
- **Dragon-Burst**: `patches/0101-codegen-data-fptr-scan.patch` (nº original `0101`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0101-codegen-data-fptr-scan/X360-0101-codegen-data-fptr-scan.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0101-codegen-data-fptr-scan/X360-0101-codegen-data-fptr-scan.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `scan_data_function_pointers`. Rodar o gerador de código (`rexglue` / `XenonRecomp` / `XenosRecomp`) e verificar compilação limpa sem funções/branches não resolvidos.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
