# X360-0054 — Cvar gpu debug log draws

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0054-cvar-gpu-debug-log-draws.patch](./X360-0054-cvar-gpu-debug-log-draws.patch)

## O que corrige

**CVars definidas:** `gpu_debug_log_draws`

**Notas técnicas presentes no código do patch:**
- Dragon Burst: fora do Windows nao ha backend D3D12, que e quem define esta cvar
- (d3d12/command_processor.cpp); sem isto o link falha (simbolo indefinido).

**Arquivos alterados (1):** `src/graphics/pipeline/texture/cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L181)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0053-cvar-gpu-debug-log-draws.patch` (nº original `0053`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0053-cvar-gpu-debug-log-draws.patch` (nº original `0053`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0053-cvar-gpu-debug-log-draws.patch` (nº original `0053`, commit `02a7214`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0054-cvar-gpu-debug-log-draws/X360-0054-cvar-gpu-debug-log-draws.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0054-cvar-gpu-debug-log-draws/X360-0054-cvar-gpu-debug-log-draws.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_debug_log_draws`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
