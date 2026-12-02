# X360-0202 — "Recovered stale physical page protection" logged 16 times, then every 4096

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0202-stale-protection-log-limit.patch](./X360-0202-stale-protection-log-limit.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0187: "Recovered stale physical page protection" logged 16 times, then every 4096


> Dragon Burst 0187: "Recovered stale physical page protection" logged 16 times, then every 4096
> (Burst Limit fights: ~20 per second, the log file stopped at ~500 KB without the perf lines).

**Arquivos alterados (1):** `src/system/xmemory.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0187-stale-protection-log-limit.patch` (nº original `0187`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0202-stale-protection-log-limit/X360-0202-stale-protection-log-limit.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0202-stale-protection-log-limit/X360-0202-stale-protection-log-limit.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
