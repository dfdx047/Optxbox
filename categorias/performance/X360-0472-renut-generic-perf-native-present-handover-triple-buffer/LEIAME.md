# X360-0472 — Renut: otimizações genéricas mobile (triple buffering, DepthHandOver D24S8, native present, salto de dead resolves e sombras mobile)

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0472-renut-generic-perf-native-present-handover-triple-buffer.patch](./X360-0472-renut-generic-perf-native-present-handover-triple-buffer.patch)

## O que corrige

**CVars / flags:** `swordman_renut_skip_dead_resolves` (default `true`), `swordman_renut_native_present` (default `true`)

Pacote 100% genérico de otimizações mobile para o Renut (sem hacks específicos de GPU):
1. **Triple buffering (`kFramesInFlight = 3`)** no Android, suavizando bolhas de CPU/GPU;
2. **Vulkan `DepthHandOver` zero-copy para `D24S8`** (elimina cópias de depth resolve; 0 lost validado);
3. **Apresentação nativa direta (`swordman_renut_native_present = true`)** a partir da textura resolvida após o HUD, compatível com Ultrawide, saltando a cópia final de tela inteira e o resolve redundante do frontbuffer;
4. **Salto auto-corretivo de resolves de cor mortos (`swordman_renut_skip_dead_resolves = true`)** indexado pelo escritor (elimina ~9,6–11,0 resolves mortos por frame e se auto-regenera imediatamente na primeira leitura, sem artefatos);
5. **Escala de sombras por tier de resolução mobile** (`0.5x` abaixo de 720p, teto `1x` acima de 720p);
6. **Exclusão mínima de `banjo_gpu_robustness_off`** apenas em Mali legada com driver instável.

**Arquivos alterados:** `app/src/renut_engine/gpu/backend/video.h`, `app/src/renut_engine/gpu/backend/video.cpp`, `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/surfaces.cpp`, `app/src/renut_engine/gpu/render/graphics_options.cpp`

## Onde funcionou

POCO X6 Pro 5G (Mali-G615 MC6: 1080p ~60 FPS, GPU 11,8–14,3 ms), Xiaomi Mi A3 (SD665/Adreno 610 + Turnip MrPurple T19c: 540p 31,2 FPS nativos, 3.001 dead resolves saltados e 307 depth hand-overs com 0 lost), AYN Odin 3 (SD8 Elite/Adreno 830: 1080p 60→120 FPS, GPU 6,9 ms) *(evidência: Dragon-Burst/CHANGELOG.md v0.2.3, commit 1f344fc)*

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/renut/0137-renut-generic-perf-native-present-handover-triple-buffer.patch` (nº original `0137`, commit `1f344fc`, 2026-12-25)

## Base

- **Camada alvo:** Renut (`app/src/renut_engine/gpu/`, base `mgr-nx-deko` `ba1a837d`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (camada Renut fora do SDK)
- **Verificação `git apply --check` na sequência `Dragon-Burst/patches/renut/` (`ba1a837d`):** **aplica limpo**.

## Relações

- **Complementado por:** `X360-0473` (`renut-ps-fp16-discard-load-and-triple-buffer`), que inicializa os 3 slots de `g_gpu_done_noted` no Android.

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0472-renut-generic-perf-native-present-handover-triple-buffer/X360-0472-renut-generic-perf-native-present-handover-triple-buffer.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0472-renut-generic-perf-native-present-handover-triple-buffer/X360-0472-renut-generic-perf-native-present-handover-triple-buffer.patch
```

## Como verificar

Conferir no log `[renut] depth hand-over ... 0 lost`, queda expressiva de tempo de GPU em cena fixa (ex.: POCO X6 Pro 1080p < 14 ms; Mi A3 540p > 30 FPS nativos) e ausência de artefatos em 16:9 e Ultrawide.

## Status

`validado`

## Riscos

Aplicar junto com `X360-0473` para garantir a inicialização dos 3 slots de `g_gpu_done_noted` quando `kFramesInFlight == 3`.
