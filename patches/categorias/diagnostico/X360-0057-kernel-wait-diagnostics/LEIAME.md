# X360-0057 — Kernel wait diagnostics

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0057-kernel-wait-diagnostics.patch](./X360-0057-kernel-wait-diagnostics.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (0056): quantas vezes este objeto foi sinalizado (Set/Pulse de
- evento, Release de semaforo/mutex, disparo de timer) - so diagnostico.
- Dragon Burst (0056): regista as threads do guest em espera de objetos do kernel
- e escreve no log as que esperam ha pelo menos `min_seconds` (o objeto, o tipo e
- quantas vezes foi sinalizado). Chamado pelo "dbz3: gpu-diag".

**Arquivos alterados (8):** `include/rex/system/xobject.h`, `src/graphics/graphics_system.cpp`, `src/kernel/xboxkrnl/xboxkrnl_video.cpp`, `src/system/xevent.cpp`, `src/system/xmutant.cpp`, `src/system/xobject.cpp`, `src/system/xsemaphore.cpp`, `src/system/xtimer.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0056-kernel-wait-diagnostics.patch` (nº original `0056`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0056-kernel-wait-diagnostics.patch` (nº original `0056`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0056-kernel-wait-diagnostics.patch` (nº original `0056`, commit `057e5a0`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0056`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/graphics_system.cpp:195; erro: src/graphics/graphics_system.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0056` (`gpu-startup-diagnostics`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0057-kernel-wait-diagnostics/X360-0057-kernel-wait-diagnostics.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0057-kernel-wait-diagnostics/X360-0057-kernel-wait-diagnostics.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0056`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
