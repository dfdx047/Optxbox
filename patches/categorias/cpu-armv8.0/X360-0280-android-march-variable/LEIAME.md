# X360-0280 — Android march variable

- **Categoria:** `cpu-armv8.0` (CPU ARMv8.0 / NEON / PPC / Huge Pages)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0280-android-march-variable.patch](./X360-0280-android-march-variable.patch)

## O que corrige

**Arquivos alterados (2):** `CMakeLists.txt`, `cmake/rexglue_helpers.cmake`

## Onde funcionou

Aparelhos: Xiaomi Mi A3 (SD665 / Adreno 610); Drivers: Mesa Turnip

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0045-android-march-variable.patch` (nº original `0045`, commit `5654053`, 2026-11-14)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: cmake/rexglue_helpers.cmake:54; erro: cmake/rexglue_helpers.cmake: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0280-android-march-variable/X360-0280-android-march-variable.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Mudanças de arquitetura (`-march`), atomics/locks ou estado de ponto flutuante (FTZ) impactam estabilidade e desempenho global em todas as threads do guest.
