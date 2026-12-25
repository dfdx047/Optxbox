# X360-0473 — Renut: SPIR-V FP16 full-chain (RelaxedPrecision), LOAD_OP_CLEAR em pós-processamento fullscreen e bilinear < 720p

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0473-renut-ps-fp16-discard-load-and-triple-buffer.patch](./X360-0473-renut-ps-fp16-discard-load-and-triple-buffer.patch)

## O que corrige

**CVars / flags:** `swordman_renut_ps_fp16` (default `true`), `swordman_renut_discard_fullscreen_load` (default `true`)

Quatro otimizações genéricas de GPU mobile no Renut:
1. **Passe SPIR-V FP16 (`RelaxedPrecision`) full-chain em fragment shaders (`swordman_renut_ps_fp16 = true`):** relaxa `OpDot`, `OpLoad`, `OpComposite*`, `OpVectorShuffle`, resultados de `OpImageSample*`, `OpFAdd/Sub/Mul/Neg` e extensões `GLSL.std.450` seguras (57+ ops relaxadas por shader — 8× mais que um passe conservador que bloqueava `OpDot`), mantendo UVs, Dref, LOD/grad, `gl_FragDepth`, `FDiv/FRem/FMod` e `Pow/Exp/Log/Sqrt/Normalize/Reflect` em FP32 completo;
2. **Descarte de carga de DRAM em passes fullscreen opacos (`swordman_renut_discard_fullscreen_load = true`):** converte `VK_ATTACHMENT_LOAD_OP_LOAD` para `VK_ATTACHMENT_LOAD_OP_CLEAR` antes de passes de pós-processamento opacos de quad único (`kQuadList`, `draw_count <= 6`, `t0` escrito na GPU >= 640×360);
3. **Tier de baixa resolução (`< 720p`):** usa mipmaps bilineares sem anisotrópico de hardware quando o usuário mantém anisotrópico em "Jogo", rastreado em `Memo::low_res` para trocas de resolução ao vivo;
4. **Inicialização completa dos 3 slots de `g_gpu_done_noted`** no Android para triple buffering (`X360-0472`).

**Arquivos alterados:** `app/src/renut_engine/gpu/backend/video.cpp`, `app/src/renut_engine/gpu/render/shader_library.cpp`, `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`

## Onde funcionou

POCO X6 Pro 5G (Mali-G615 MC6: GPU caiu para 11,79–13,19 ms em 1080p), Xiaomi Mi A3 (SD665/Adreno 610 + Turnip MrPurple T19c: 31,2 FPS nativos a 540p), AYN Odin 3 (Adreno 830: GPU 6,94 ms a 1080p) *(evidência: Dragon-Burst/CHANGELOG.md v0.2.3, commit 1f344fc)*

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/renut/0138-renut-ps-fp16-discard-load-and-triple-buffer.patch` (nº original `0138`, commit `1f344fc`, 2026-12-25)

## Base

- **Camada alvo:** Renut (`app/src/renut_engine/gpu/`, base `mgr-nx-deko` `ba1a837d`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (camada Renut fora do SDK)
- **Verificação `git apply --check` na sequência `Dragon-Burst/patches/renut/` (`ba1a837d`):** **aplica limpo**.

## Relações

- **Depende de:** `X360-0472` (`kFramesInFlight = 3`). Equivalente Renut evoluído de `X360-0114` / `X360-0116` (que atuam no Xenia SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0473-renut-ps-fp16-discard-load-and-triple-buffer/X360-0473-renut-ps-fp16-discard-load-and-triple-buffer.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0473-renut-ps-fp16-discard-load-and-triple-buffer/X360-0473-renut-ps-fp16-discard-load-and-triple-buffer.patch
```

## Como verificar

Medir tempo de GPU em cena fixa com `swordman_renut_ps_fp16` e `swordman_renut_discard_fullscreen_load` ligados vs desligados e validar visualmente ausência de NaN/artefatos em Mali e Adreno.

## Status

`validado`

## Riscos

Em jogos futuros cujo fragment shader use `OpDot` com coordenadas de mundo de magnitude > 65504 antes de normalizar, desligar `swordman_renut_ps_fp16` via cvar para isolar.
