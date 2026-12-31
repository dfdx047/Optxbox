# X360-0448 — XenonRecomp

- **Categoria:** `codegen` (Codegen (ReXGlue / XenonRecomp / XenosRecomp))
- **Camada:** XenonRecomp / XenonAnalyse
- **Arquivo do patch:** [X360-0448-xenonrecomp.patch](./X360-0448-xenonrecomp.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SearchBlock takes an absolute address; passing the relative lBase never matched,
- so every revisit pushed a duplicate block and the analysis never terminated.
- A zero-sized result would never advance base and loop forever; skip the word instead.
- The guest bounds-checks and scales the index with 32-bit ops (cmplwi/rlwinm), so the upper
- half of the register may be garbage (e.g. -1 + 1 = 0x1_00000000); switch on the low word only.

**Arquivos alterados (5):** `XenonAnalyse/function.cpp`, `XenonRecomp/main.cpp`, `XenonRecomp/recompiler.cpp`, `XenonUtils/ppc_context.h`, `XenonUtils/xex.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **MojoDroid**: `patches/XenonRecomp.patch` (sem numeração, commit `4db00ab`, 2026-10-26)

## Base

- **Camada alvo:** `XenonRecomp` / `XenonAnalyse`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: XenonAnalyse/function.cpp: Arquivo ou diretório inexistente; erro: XenonRecomp/main.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0448-xenonrecomp/X360-0448-xenonrecomp.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0448-xenonrecomp/X360-0448-xenonrecomp.patch
```
Ordem: aplicar sobre a árvore correspondente (XenonRecomp / XenonAnalyse); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Rodar o gerador de código (`rexglue` / `XenonRecomp` / `XenosRecomp`) e verificar compilação limpa sem funções/branches não resolvidos.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
