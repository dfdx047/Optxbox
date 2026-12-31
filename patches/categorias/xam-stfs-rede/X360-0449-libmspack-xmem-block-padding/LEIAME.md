# X360-0449 — Libmspack xmem block padding

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** Dependência Xbox 360 (XenosRecomp / libmspack)
- **Arquivo do patch:** [X360-0449-libmspack-xmem-block-padding.patch](./X360-0449-libmspack-xmem-block-padding.patch)

## O que corrige

**Arquivos alterados (2):** `libmspack/mspack/lzx.h`, `libmspack/mspack/lzxd.c`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **LibertyRecompAndroid**: `cmake/dependency-patches/libmspack-xmem-block-padding.patch` (sem numeração, commit `1922957d`, 2026-09-23)

## Base

- **Camada alvo:** Dependência externa Xbox 360 (`XenosRecomp` ou `libmspack`); não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: libmspack/mspack/lzx.h: Arquivo ou diretório inexistente; erro: libmspack/mspack/lzxd.c: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0449-libmspack-xmem-block-padding/X360-0449-libmspack-xmem-block-padding.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0449-libmspack-xmem-block-padding/X360-0449-libmspack-xmem-block-padding.patch
```
Ordem: aplicar sobre a árvore correspondente (Dependência Xbox 360 (XenosRecomp / libmspack)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
