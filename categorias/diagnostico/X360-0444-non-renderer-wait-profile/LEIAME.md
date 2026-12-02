# X360-0444 — Non renderer wait profile

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ShiftGlue / Pinyon Shift (experimento)
- **Arquivo do patch:** [X360-0444-non-renderer-wait-profile.patch](./X360-0444-non-renderer-wait-profile.patch)

## O que corrige

**CVars definidas:** `profile_guest_object_waits`

**Notas técnicas presentes no código do patch:**
- One bucket per thread and call site; avoid logging every zero-time poll.

**Arquivos alterados (1):** `src/system/xobject.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `tools/experiments/non-renderer-wait-profile.patch` (sem numeração, commit `1dd29f03`, 2026-09-09)
- **pinyon-shift**: `tools/experiments/non-renderer-wait-profile.patch` (sem numeração, commit `1dd29f0`, 2026-09-09)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0444-non-renderer-wait-profile/X360-0444-non-renderer-wait-profile.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0444-non-renderer-wait-profile/X360-0444-non-renderer-wait-profile.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue / Pinyon Shift (experimento)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `profile_guest_object_waits`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
