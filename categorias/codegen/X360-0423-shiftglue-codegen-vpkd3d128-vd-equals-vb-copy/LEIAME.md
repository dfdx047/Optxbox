# X360-0423 — fix(codegen): read vpkd3d128's source from a copy when vd is

- **Categoria:** `codegen` (Codegen (ReXGlue / XenonRecomp / XenosRecomp))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0423-shiftglue-codegen-vpkd3d128-vd-equals-vb-copy.patch](./X360-0423-shiftglue-codegen-vpkd3d128-vd-equals-vb-copy.patch)

## O que corrige

**Resumo documentado no patch:** fix(codegen): read vpkd3d128's source from a copy when vd is


> vb
> 
> FLOAT16_2, NORMSHORT4 and FLOAT16_4 store vD one halfword at a time
> while still reading vB. When the two are the same register, a later
> lane reads bytes an earlier lane already packed, sign bit included.
> The builder now copies vB first, only when the registers alias, so
> every other site generates the same code as before.
> 
> Found by fh2-recompiled (Gabrick75/fh2-recompiled, BSD-3 sdk/,
> 0f1bf07): Forza Horizon 2's FMOD mixer packs a register into itself
> at 57 sites.
> 
> Tests: Lavender Shift codegen differs at exactly 57 sites (each a copy
> and four lanes reading it, nothing else); Windows build runs to the
> attract screen; Odin 2 Portal build reaches free roam.
>  src/codegen/builders/vector.c...

**Arquivos alterados (1):** `src/codegen/builders/vector.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740)

## Jogos

Forza Horizon (Xbox 360)

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 68bc4da068)` (sem numeração, commit `68bc4da068`, Wed, 11 Nov 2026 22:21:01 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0423-shiftglue-codegen-vpkd3d128-vd-equals-vb-copy/X360-0423-shiftglue-codegen-vpkd3d128-vd-equals-vb-copy.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0423-shiftglue-codegen-vpkd3d128-vd-equals-vb-copy/X360-0423-shiftglue-codegen-vpkd3d128-vd-equals-vb-copy.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Rodar o gerador de código (`rexglue` / `XenonRecomp` / `XenosRecomp`) e verificar compilação limpa sem funções/branches não resolvidos.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
