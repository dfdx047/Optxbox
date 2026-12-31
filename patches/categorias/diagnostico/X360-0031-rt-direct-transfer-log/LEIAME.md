# X360-0031 — Rt direct transfer log

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0031-rt-direct-transfer-log.patch](./X360-0031-rt-direct-transfer-log.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Diagnostico: as primeiras transferencias saltadas/mantidas, para ver que passes
- dependem de conteudo herdado.

**Arquivos alterados (1):** `src/graphics/pipeline/render_target/cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0030-rt-direct-transfer-log.patch` (nº original `0030`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0030-rt-direct-transfer-log.patch` (nº original `0030`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0030-rt-direct-transfer-log.patch` (nº original `0030`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0030-rt-direct-transfer-log.patch` (nº original `0030`, commit `d7de504`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0030-rt-direct-transfer-log.patch (1902 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/render_target/cache.cpp:1394; erro: src/graphics/pipeline/render_target/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0031-rt-direct-transfer-log/X360-0031-rt-direct-transfer-log.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0031-rt-direct-transfer-log/X360-0031-rt-direct-transfer-log.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0030`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
