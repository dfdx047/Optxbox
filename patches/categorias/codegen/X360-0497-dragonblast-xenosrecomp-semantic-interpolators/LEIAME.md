# X360-0497 — XenosRecomp: mapeamento correto de interpoladores semânticos entre vertex e pixel shaders

- **Categoria:** `codegen` (Codegen (ReXGlue, XenonRecomp, XenosRecomp))
- **Camada / Base:** Renut / XenosRecomp
- **Status:** `validado`
- **Arquivo do patch:** [X360-0497-dragonblast-xenosrecomp-semantic-interpolators.patch](./X360-0497-dragonblast-xenosrecomp-semantic-interpolators.patch)

## O que corrige

Geometria/efeitos visuais ausentes ou corrompidos por descasamento de interpoladores semânticos no XenosRecomp.

**Arquivos alterados (1):** `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_recompiler.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball: Raging Blast 1/2

## De onde veio

- `DragonBlast/patches/renut/0223-xenosrecomp-semantic-interpolators.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/codegen/X360-0497-dragonblast-xenosrecomp-semantic-interpolators/X360-0497-dragonblast-xenosrecomp-semantic-interpolators.patch
git apply <caminho-do-Optxbox>/patches/categorias/codegen/X360-0497-dragonblast-xenosrecomp-semantic-interpolators/X360-0497-dragonblast-xenosrecomp-semantic-interpolators.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
