# X360-0143 — Xp publish the ring read pointer every rb blksz dword

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0143-xp-publish-the-ring-read-pointer-every-rb-blksz.patch](./X360-0143-xp-publish-the-ring-read-pointer-every-rb-blksz.patch)

## O que corrige

**CVars definidas:** `gpu_read_ptr_writeback_per_block`

**Notas técnicas presentes no código do patch:**
- ExecutePrimaryBuffer republishes this every read_ptr_update_freq_ dwords
- as it drains (gpu_read_ptr_writeback_per_block), this is the final
- position for the burst.
- block_size = RB_BLKSZ, log2 of the number of quadwords read between
- updates of the read pointer. Kept in dwords, the unit read_ptr_index_ and

**Arquivos alterados (1):** `src/graphics/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0143-xp-publish-the-ring-read-pointer-every-rb-blksz-dword.patch` (nº original `0143`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0143-xp-publish-the-ring-read-pointer-every-rb-blksz-dword.patch` (nº original `0143`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0143-xp-publish-the-ring-read-pointer-every-rb-blksz-dword.patch` (nº original `0143`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0056, X360-0105, X360-0106, X360-0109 (+3)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/command_processor.cpp:661; erro: src/graphics/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0056` (`gpu-startup-diagnostics`), `X360-0105` (`gpu-freeze-replay`), `X360-0106` (`freeze-replay-in-waits`), `X360-0109` (`freeze-record-flattened-frame`), `X360-0111` (`freeze-hold-frame-skip-ps-setter`), `X360-0117` (`freeze-replay-restore-state`), `X360-0118` (`freeze-replay-frame-start-state`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0143-xp-publish-the-ring-read-pointer-every-rb-blksz/X360-0143-xp-publish-the-ring-read-pointer-every-rb-blksz.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0143-xp-publish-the-ring-read-pointer-every-rb-blksz/X360-0143-xp-publish-the-ring-read-pointer-every-rb-blksz.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0143`).

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_read_ptr_writeback_per_block`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
