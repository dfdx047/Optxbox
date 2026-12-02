# X360-0196 — Codegen gapfill bctr and data scan

- **Categoria:** `codegen` (Codegen (ReXGlue / XenonRecomp / XenosRecomp))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0196-codegen-gapfill-bctr-and-data-scan.patch](./X360-0196-codegen-gapfill-bctr-and-data-scan.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Split a code region into function segments based on terminators (blr, non-switch bctr, tail calls).
- Check for terminators (blr, non-switch bctr for MSVC vcall/dispatch thunks, and tail calls)
- Build set of known callables, switch bctr sites, and existing function spans
- Split region on terminators (blr, non-switch bctr, tail calls), then check each segment
- Skip if this segment's start is inside another function or its inline jump-table span

**Arquivos alterados (3):** `src/codegen/phase_gapfill.cpp`, `src/codegen/phase_discover.cpp`, `src/codegen/builders/context.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (DS1) *(refs: DarkSoulsAndroid/README.md#L295)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0196-codegen-gapfill-bctr-and-data-scan.patch` (nº original `0196`, commit `40aaa52`, 2026-12-01)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0101, X360-0178`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/codegen/phase_discover.cpp:441; erro: src/codegen/phase_discover.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0101` (`codegen-data-fptr-scan`), `X360-0178` (`codegen-options-from-mgr-nx-deko`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0196-codegen-gapfill-bctr-and-data-scan/X360-0196-codegen-gapfill-bctr-and-data-scan.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0196-codegen-gapfill-bctr-and-data-scan/X360-0196-codegen-gapfill-bctr-and-data-scan.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0196`).

## Como verificar

Rodar o gerador de código (`rexglue` / `XenonRecomp` / `XenosRecomp`) e verificar compilação limpa sem funções/branches não resolvidos.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
