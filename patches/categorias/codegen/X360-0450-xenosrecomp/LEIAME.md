# X360-0450 — Xenosrecomp

- **Categoria:** `codegen` (Codegen (ReXGlue / XenonRecomp / XenosRecomp))
- **Camada:** Dependência Xbox 360 (XenosRecomp / libmspack)
- **Arquivo do patch:** [X360-0450-xenosrecomp.patch](./X360-0450-xenosrecomp.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Let xcrun select the installed Metal toolchain. Passing
- "-sdk macosx" bypasses the separately downloaded MobileAsset
- toolchain in recent Xcode releases even though `xcrun metal` finds
- it correctly.
- XENOS_RECOMP_MERGE_PREDICATES=1: consecutive predicated instructions

**Arquivos alterados (27):** `XenosRecomp/CMakeLists.txt`, `XenosRecomp/air_compiler.cpp`, `XenosRecomp/dxc_compiler.cpp`, `XenosRecomp/main.cpp`, `XenosRecomp/pch.h`, `XenosRecomp/shader_common.h`, `XenosRecomp/shader_recompiler.cpp`, `XenosRecomp/shader_recompiler.h` (+19 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **LibertyRecompAndroid**: `cmake/dependency-patches/xenosrecomp.patch` (sem numeração, commit `33b192a2`, 2026-10-10)

## Base

- **Camada alvo:** Dependência externa Xbox 360 (`XenosRecomp` ou `libmspack`); não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: XenosRecomp/CMakeLists.txt: Arquivo ou diretório inexistente; erro: XenosRecomp/air_compiler.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0450-xenosrecomp/X360-0450-xenosrecomp.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0450-xenosrecomp/X360-0450-xenosrecomp.patch
```
Ordem: aplicar sobre a árvore correspondente (Dependência Xbox 360 (XenosRecomp / libmspack)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Rodar o gerador de código (`rexglue` / `XenonRecomp` / `XenosRecomp`) e verificar compilação limpa sem funções/branches não resolvidos.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
