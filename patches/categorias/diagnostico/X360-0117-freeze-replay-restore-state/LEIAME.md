# X360-0117 — Freeze replay restore state

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0117-freeze-replay-restore-state.patch](./X360-0117-freeze-replay-restore-state.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0117: estado da GPU guardado/reposto a volta de cada repeticao do frame congelado.
- 0117: o frame repetido mexe nos registos da GPU (constantes, fetch, estado) e nos shaders
- ativos; ao repetir a meio de um frame real (dentro de um WAIT_REG_MEM, 0106) o resto desse frame
- seguia com o estado do frame repetido - "Failed in backend" e, no Turnip, VK_ERROR_DEVICE_LOST
- ao descongelar. Guarda tudo antes e repoe depois (pelos WriteRegister, para as caches do backend

**Arquivos alterados (2):** `include/rex/graphics/command_processor.h`, `src/graphics/command_processor.cpp`

## Onde funcionou

Drivers: Mesa Turnip

## Jogos

não documentado

## De onde veio

- **DarkSoulsAndroid**: `patches/0117-freeze-replay-restore-state.patch` (nº original `0117`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0117-freeze-replay-restore-state.patch` (nº original `0117`, commit `2cf6285`, 2026-10-21)
- **Dragon-Burst**: `patches/0117-freeze-replay-restore-state.patch` (nº original `0117`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0056, X360-0105, X360-0109, X360-0106 (+1)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/command_processor.h:281; erro: include/rex/graphics/command_processor.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0056` (`gpu-startup-diagnostics`), `X360-0105` (`gpu-freeze-replay`), `X360-0109` (`freeze-record-flattened-frame`), `X360-0106` (`freeze-replay-in-waits`), `X360-0111` (`freeze-hold-frame-skip-ps-setter`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0117-freeze-replay-restore-state/X360-0117-freeze-replay-restore-state.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0117-freeze-replay-restore-state/X360-0117-freeze-replay-restore-state.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0117`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
