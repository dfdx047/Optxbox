# X360-0017 — Gpu frame timing

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0017-gpu-frame-timing.patch](./X360-0017-gpu-frame-timing.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: tempo real de GPU por frame, com timestamps no inicio e no fim de
- cada submissao (so com `dbz3_perf_logging`). Mostra se um frame foi lento por
- trabalho da GPU (ou clock baixo) e nao pela CPU. Tudo na thread do command
- processor; os resultados sao lidos sem esperar, por ordem, quando ficam prontos.
- Frame em acumulacao e estatisticas da janela de 5 s.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DarkSoulsAndroid**: `patches/0016-gpu-frame-timing.patch` (nº original `0016`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0016-gpu-frame-timing.patch` (nº original `0016`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0016-gpu-frame-timing.patch` (nº original `0016`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0016-gpu-frame-timing.patch` (nº original `0016`, commit `b9e9af6`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0016-gpu-frame-timing.patch (8553 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:2272; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0017-gpu-frame-timing/X360-0017-gpu-frame-timing.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0017-gpu-frame-timing/X360-0017-gpu-frame-timing.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0016`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
