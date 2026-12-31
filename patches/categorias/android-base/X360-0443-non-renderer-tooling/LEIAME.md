# X360-0443 — Non renderer tooling

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ShiftGlue / Pinyon Shift (experimento)
- **Arquivo do patch:** [X360-0443-non-renderer-tooling.patch](./X360-0443-non-renderer-tooling.patch)

## O que corrige

**Arquivos alterados (3):** `tools/launch-preview.ps1`, `tools/start-fh1-discovery.ps1`, `tools/record-fh1-discovery.py`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `tools/experiments/non-renderer-tooling.patch` (sem numeração, commit `1dd29f03`, 2026-09-09)
- **pinyon-shift**: `tools/experiments/non-renderer-tooling.patch` (sem numeração, commit `1dd29f0`, 2026-09-09)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: tools/launch-preview.ps1: Arquivo ou diretório inexistente; erro: tools/start-fh1-discovery.ps1: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0443-non-renderer-tooling/X360-0443-non-renderer-tooling.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0443-non-renderer-tooling/X360-0443-non-renderer-tooling.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue / Pinyon Shift (experimento)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
