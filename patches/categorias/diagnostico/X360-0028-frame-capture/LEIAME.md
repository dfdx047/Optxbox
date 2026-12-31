# X360-0028 — Frame capture

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0028-frame-capture.patch](./X360-0028-frame-capture.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: captura de frames para o renderizador nativo.
- Grava, para N frames, tudo o que o jogo manda a GPU: registos (em deltas), cada draw
- (primitiva, indices, shaders), cada resolve, o swap, o microcodigo dos shaders e os
- bytes da memoria do guest que os draws leem (vertex buffers, index buffers, texturas).
- Com isto desenha-se offline o mapa de passes do jogo e escreve-se o renderizador

**Arquivos alterados (2):** `include/rex/graphics/vulkan/dbz3_capture.h`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/GUIA_PORT_XBOX360_ANDROID.md#L230, DragonFury/docs/PLANO_RENDER_NATIVO.md#L32)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0027-frame-capture.patch` (nº original `0027`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0027-frame-capture.patch` (nº original `0027`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0027-frame-capture.patch` (nº original `0027`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0027-frame-capture.patch` (nº original `0027`, commit `0db4ac5`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0027-frame-capture.patch (13632 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+3)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:37; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0028-frame-capture/X360-0028-frame-capture.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0028-frame-capture/X360-0028-frame-capture.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0027`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
