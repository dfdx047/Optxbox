# X360-0106 — Freeze replay in waits

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0106-freeze-replay-in-waits.patch](./X360-0106-freeze-replay-in-waits.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Pode ser chamado a meio de um pacote (WAIT_REG_MEM): guarda o leitor em curso.
- Project SwordMan: o jogo congelou com a GPU a meio de um frame, a espera de algo que
- so o jogo escreve: repete o ultimo frame completo daqui ate descongelar.

**Arquivos alterados (1):** `src/graphics/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0106-freeze-replay-in-waits.patch` (nº original `0106`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0106-freeze-replay-in-waits.patch` (nº original `0106`, commit `9816d77`, 2026-10-20)
- **Dragon-Burst**: `patches/0106-freeze-replay-in-waits.patch` (nº original `0106`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0056, X360-0105`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/command_processor.cpp:659; erro: src/graphics/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0056` (`gpu-startup-diagnostics`), `X360-0105` (`gpu-freeze-replay`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0106-freeze-replay-in-waits/X360-0106-freeze-replay-in-waits.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0106-freeze-replay-in-waits/X360-0106-freeze-replay-in-waits.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0106`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
