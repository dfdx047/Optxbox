# X360-0118 — Freeze replay frame start state

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0118-freeze-replay-frame-start-state.patch](./X360-0118-freeze-replay-frame-start-state.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0118: o estado com que este frame comecou (guardado no swap anterior).
- 0118: estado da GPU no inicio do frame seguinte (o que a gravacao vai comecar agora).
- 0118: o frame gravado comeca do estado em que foi gravado (sem isto partia do estado do frame
- real seguinte: "Resolve region is empty" / "Failed in backend" a cada repeticao e, no Turnip,
- VK_ERROR_DEVICE_LOST - RP5 e Cube, 21/10).

**Arquivos alterados (2):** `include/rex/graphics/command_processor.h`, `src/graphics/command_processor.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Mesa Turnip

## Jogos

não documentado

## De onde veio

- **DarkSoulsAndroid**: `patches/0118-freeze-replay-frame-start-state.patch` (nº original `0118`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0118-freeze-replay-frame-start-state.patch` (nº original `0118`, commit `d6292b2`, 2026-10-21)
- **Dragon-Burst**: `patches/0118-freeze-replay-frame-start-state.patch` (nº original `0118`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0056, X360-0105, X360-0109, X360-0117 (+2)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/command_processor.h:289; erro: include/rex/graphics/command_processor.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0056` (`gpu-startup-diagnostics`), `X360-0105` (`gpu-freeze-replay`), `X360-0109` (`freeze-record-flattened-frame`), `X360-0117` (`freeze-replay-restore-state`), `X360-0106` (`freeze-replay-in-waits`), `X360-0111` (`freeze-hold-frame-skip-ps-setter`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0118-freeze-replay-frame-start-state/X360-0118-freeze-replay-frame-start-state.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0118-freeze-replay-frame-start-state/X360-0118-freeze-replay-frame-start-state.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0118`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
