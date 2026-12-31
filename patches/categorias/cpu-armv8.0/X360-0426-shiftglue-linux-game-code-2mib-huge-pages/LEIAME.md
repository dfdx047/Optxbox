# X360-0426 — perf(core): back linux game code with 2 MiB pages

- **Categoria:** `cpu-armv8.0` (CPU ARMv8.0 / NEON / PPC / Huge Pages)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0426-shiftglue-linux-game-code-2mib-huge-pages.patch](./X360-0426-shiftglue-linux-game-code-2mib-huge-pages.patch)

## O que corrige

**Resumo documentado no patch:** perf(core): back linux game code with 2 MiB pages


> The game and its runtime libraries are tens of MiB of code, and on the
> Steam Deck instruction fetches missed the TLB often on 4 KiB pages.
> At start, and after each plugin dlopen, ask the kernel to back the
> 2 MiB-aligned interior of every code segment beside the executable
> with huge pages (MADV_HUGEPAGE, then MADV_COLLAPSE per 2 MiB page).
> The consumer must link with -z max-page-size=0x200000 so file offsets
> agree with addresses modulo 2 MiB. The code_huge_pages cvar turns it
> off; it is a no-op off desktop Linux.
> 
> Tests: Deck race perf stat, iTLB walks 38-61 vs 153-166 a million
> instructions; 25+1+3 pages collapsed
>  include/rex/platform/huge_page_code.h |  14 +++
>  src/core/CMakeLists.txt...

**CVars definidas:** `code_huge_pages`

**Arquivos alterados (5):** `include/rex/platform/huge_page_code.h`, `src/core/CMakeLists.txt`, `src/core/dynlib_posix.cpp`, `src/core/huge_page_code.cpp`, `src/ui/windowed_app_main_sdl.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit c1f43af153)` (sem numeração, commit `c1f43af153`, Sun, 15 Nov 2026 05:18:02 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/CMakeLists.txt:12; erro: src/core/CMakeLists.txt: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0426-shiftglue-linux-game-code-2mib-huge-pages/X360-0426-shiftglue-linux-game-code-2mib-huge-pages.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0426-shiftglue-linux-game-code-2mib-huge-pages/X360-0426-shiftglue-linux-game-code-2mib-huge-pages.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `code_huge_pages`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Mudanças de arquitetura (`-march`), atomics/locks ou estado de ponto flutuante (FTZ) impactam estabilidade e desempenho global em todas as threads do guest.
