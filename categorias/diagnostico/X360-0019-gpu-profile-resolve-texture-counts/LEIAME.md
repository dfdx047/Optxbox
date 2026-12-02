# X360-0019 — Gpu profile resolve texture counts

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0019-gpu-profile-resolve-texture-counts.patch](./X360-0019-gpu-profile-resolve-texture-counts.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Resolves e cargas de texturas (lado CPU): quantas, de que tamanho e quantas
- repetem a mesma textura no mesmo frame.
- "resolves=N/f (X Mpx) [WxH xN ...] cargas=N/f (X Mtexels, repetidas=N) [WxH fF xN ...]"
- por frame e com os 4 tamanhos mais frequentes. Reinicia os contadores.

**Arquivos alterados (4):** `include/rex/graphics/vulkan/dbz3_gpuprof.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0018-gpu-profile-resolve-texture-counts.patch` (nº original `0018`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0018-gpu-profile-resolve-texture-counts.patch` (nº original `0018`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0018-gpu-profile-resolve-texture-counts.patch` (nº original `0018`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0018-gpu-profile-resolve-texture-counts.patch` (nº original `0018`, commit `b4d1a0c`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0018-gpu-profile-resolve-texture-counts.patch (6253 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0018, X360-0001, X360-0011, X360-0014, X360-0017 (+1)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/dbz3_gpuprof.h: Arquivo ou diretório inexistente; erro: falha no patch: src/graphics/vulkan/command_processor.cpp:2477`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0018` (`gpu-profile-by-category`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0009` (`vulkan-driver-pipeline-cache`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0019-gpu-profile-resolve-texture-counts/X360-0019-gpu-profile-resolve-texture-counts.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0019-gpu-profile-resolve-texture-counts/X360-0019-gpu-profile-resolve-texture-counts.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0018`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
