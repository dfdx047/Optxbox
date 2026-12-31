# X360-0441 — Non renderer io profile

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ShiftGlue / Pinyon Shift (experimento)
- **Arquivo do patch:** [X360-0441-non-renderer-io-profile.patch](./X360-0441-non-renderer-io-profile.patch)

## O que corrige

**CVars definidas:** `profile_guest_file_reads`

**Arquivos alterados (1):** `src/kernel/xboxkrnl/xboxkrnl_io.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `tools/experiments/non-renderer-io-profile.patch` (sem numeração, commit `733da570`, 2026-09-09)
- **pinyon-shift**: `tools/experiments/non-renderer-io-profile.patch` (sem numeração, commit `733da57`, 2026-09-09)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/kernel/xboxkrnl/xboxkrnl_io.cpp:267; erro: src/kernel/xboxkrnl/xboxkrnl_io.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0441-non-renderer-io-profile/X360-0441-non-renderer-io-profile.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0441-non-renderer-io-profile/X360-0441-non-renderer-io-profile.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue / Pinyon Shift (experimento)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `profile_guest_file_reads`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
