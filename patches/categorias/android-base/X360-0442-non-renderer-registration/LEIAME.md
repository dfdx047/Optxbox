# X360-0442 — Non renderer registration

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ShiftGlue / Pinyon Shift (experimento)
- **Arquivo do patch:** [X360-0442-non-renderer-registration.patch](./X360-0442-non-renderer-registration.patch)

## O que corrige

**Arquivos alterados (1):** `cmake/PinyonShiftRexGlue.cmake`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `tools/experiments/non-renderer-registration.patch` (sem numeração, commit `d40fa009`, 2026-09-09)
- **pinyon-shift**: `tools/experiments/non-renderer-registration.patch` (sem numeração, commit `d40fa00`, 2026-09-09)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: cmake/PinyonShiftRexGlue.cmake: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0442-non-renderer-registration/X360-0442-non-renderer-registration.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0442-non-renderer-registration/X360-0442-non-renderer-registration.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue / Pinyon Shift (experimento)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
