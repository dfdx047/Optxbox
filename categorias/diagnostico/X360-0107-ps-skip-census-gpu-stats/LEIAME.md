# X360-0107 — Ps skip census gpu stats

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0107-ps-skip-census-gpu-stats.patch](./X360-0107-ps-skip-census-gpu-stats.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_readback_resolve`: Read render-to-texture results on the CPU

**Notas técnicas presentes no código do patch:**
- Project SwordMan (0107): saltar draws por pixel shader, censo de pixel shaders e o tempo de
- GPU acumulado (o autoteste mede quanto custa cada passe com a imagem congelada).
- Tempo de GPU acumulado: out[0] = frames medidos, out[1] = microssegundos (dbz3_perf_logging).
- Censo: "HASH:draws:pitch:prim" separados por virgula, por ordem de draws; reset = recomeca.
- Project SwordMan (0107): censo e saltos por pixel shader.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/CLAUDE.md#L49, ProjectSwordMan/docs/NOITE_2026-10-27.md#L16, ProjectSwordMan/docs/RENUT_ANDROID.md#L89)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0107-ps-skip-census-gpu-stats.patch` (nº original `0107`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0107-ps-skip-census-gpu-stats.patch` (nº original `0107`, commit `fc0cb47`, 2026-10-20)
- **Dragon-Burst**: `patches/0107-ps-skip-census-gpu-stats.patch` (nº original `0107`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+46)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:28; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+41 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0107-ps-skip-census-gpu-stats/X360-0107-ps-skip-census-gpu-stats.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0107-ps-skip-census-gpu-stats/X360-0107-ps-skip-census-gpu-stats.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0107`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_skip_ps`, `swordman_ps_census`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
