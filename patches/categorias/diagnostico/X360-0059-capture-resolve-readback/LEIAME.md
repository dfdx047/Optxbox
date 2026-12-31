# X360-0059 — Capture resolve readback

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0059-capture-resolve-readback.patch](./X360-0059-capture-resolve-readback.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 8 RESOLVE u32 addr_fisico, u32 len, bytes: o que o resolve anterior (COPY) escreveu,
- lido de volta da GPU (so no 1.o frame da captura; ver IssueCopy). Assim ve-se
- offline a imagem de cada passe, que no Vulkan nunca chega a memoria do guest.
- Leitura de volta dos resolves: so no primeiro frame capturado (chega para ver cada
- passe e nao estica a captura demasiado), ate 160 MB.

**Arquivos alterados (3):** `include/rex/graphics/vulkan/dbz3_capture.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: Dragon-Burst/docs/ESTADO.md#L197, DragonFury/CHANGELOG.md#L411, DragonFury/docs/ESTADO.md#L903)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0058-capture-resolve-readback.patch` (nº original `0058`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0058-capture-resolve-readback.patch` (nº original `0058`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0058-capture-resolve-readback.patch` (nº original `0058`, commit `64e3870`, 2026-10-14)
- **DragonFury**: `patches/0050-capture-resolve-readback.patch` (nº original `0050`, commit `f60f59d`, 2026-10-17)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0050-capture-resolve-readback.patch (6970 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0028, X360-0035, X360-0001, X360-0011, X360-0014 (+28)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/dbz3_capture.h: Arquivo ou diretório inexistente; erro: falha no patch: src/graphics/vulkan/render_target_cache.cpp:32`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0028` (`frame-capture`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`) (+23 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0059-capture-resolve-readback/X360-0059-capture-resolve-readback.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0059-capture-resolve-readback/X360-0059-capture-resolve-readback.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0058`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
