# X360-0014 — Quiet per frame debug logs

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0014-quiet-per-frame-debug-logs.patch](./X360-0014-quiet-per-frame-debug-logs.patch)

## O que corrige

**Arquivos alterados (2):** `src/audio/xma_decoder.cpp`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0013-quiet-per-frame-debug-logs.patch` (nº original `0013`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0013-quiet-per-frame-debug-logs.patch` (nº original `0013`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0013-quiet-per-frame-debug-logs.patch` (nº original `0013`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0013-quiet-per-frame-debug-logs.patch` (nº original `0013`, commit `b8555fe`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0013-quiet-per-frame-debug-logs.patch (1485 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0014-quiet-per-frame-debug-logs/X360-0014-quiet-per-frame-debug-logs.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0014-quiet-per-frame-debug-logs/X360-0014-quiet-per-frame-debug-logs.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
