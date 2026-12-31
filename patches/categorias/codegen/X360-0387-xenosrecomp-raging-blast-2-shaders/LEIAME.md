# X360-0387 — Dragon Blast (2026-11-13): XenosRecomp on Raging Blast 2's shaders (13 of its 538 vertex shaders...

- **Categoria:** `codegen` (Codegen (ReXGlue / XenonRecomp / XenosRecomp))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0387-xenosrecomp-raging-blast-2-shaders.patch](./X360-0387-xenosrecomp-raging-blast-2-shaders.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-13): XenosRecomp on Raging Blast 2's shaders (13 of its 538 vertex shaders did not compile).


> Dragon Blast (2026-11-13): XenosRecomp on Raging Blast 2's shaders (13 of its 538 vertex shaders did not compile).
> 
> - A constant named like a swizzle ("z" in RB2's engine shaders) became "#define z g_C(n)" and broke every ".z":
>   such names (only x/y/z/w or r/g/b/a letters) get the prefix "c_".
> - Vertex shaders reading PSIZE (point sprites) had an input without [[vk::location]] (DXC: "partial explicit stage
>   input location assignment"): PointSize 0 is location 23 in the table the Renut's vertex layouts share (its enum
>   gets the name PointSize next to PSize). An input still missing from the table is reported instead of the assert,
>   which a Release build drops.

**Arquivos alterados (3):** `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_common.h`, `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_recompiler.cpp`, `app/src/renut_engine/gpu/render/vertex_format.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball: Raging Blast 2

## De onde veio

- **DragonBlast**: `patches/renut/0201-xenosrecomp-raging-blast-2-shaders.patch` (nº original `0201`, commit `07928db`, 2026-11-13)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_common.h: Arquivo ou diretório inexistente; erro: app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_recompiler.cpp: Ar`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0387-xenosrecomp-raging-blast-2-shaders/X360-0387-xenosrecomp-raging-blast-2-shaders.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/codegen/X360-0387-xenosrecomp-raging-blast-2-shaders/X360-0387-xenosrecomp-raging-blast-2-shaders.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0201`).

## Como verificar

Rodar o gerador de código (`rexglue` / `XenonRecomp` / `XenosRecomp`) e verificar compilação limpa sem funções/branches não resolvidos.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
