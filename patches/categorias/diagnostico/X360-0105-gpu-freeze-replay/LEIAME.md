# X360-0105 — Gpu freeze replay

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0105-gpu-freeze-replay.patch](./X360-0105-gpu-freeze-replay.patch)

## O que corrige

**CVars definidas:** `swordman_freeze_replay`

**Notas técnicas presentes no código do patch:**
- Project SwordMan: congelar a imagem com o jogo parado (autoteste do render). O jogo fica
- preso no VdSwap seguinte (pausa do app) e o CP volta a executar os comandos do ultimo
- frame completo (de um swap ao seguinte, no anel) e apresenta-o outra vez, com as cvars
- Project SwordMan: imagem congelada - o CP ja executou tudo e o jogo esta preso no
- VdSwap: repete o ultimo frame ~60 vezes por segundo.

**Arquivos alterados (2):** `include/rex/graphics/command_processor.h`, `src/graphics/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0105-gpu-freeze-replay.patch` (nº original `0105`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0105-gpu-freeze-replay.patch` (nº original `0105`, commit `500a20e`, 2026-10-20)
- **Dragon-Burst**: `patches/0105-gpu-freeze-replay.patch` (nº original `0105`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0105-gpu-freeze-replay/X360-0105-gpu-freeze-replay.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0105-gpu-freeze-replay/X360-0105-gpu-freeze-replay.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_freeze_replay`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
