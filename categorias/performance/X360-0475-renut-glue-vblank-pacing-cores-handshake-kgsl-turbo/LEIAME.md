# X360-0475 — Renut Glue: remover duplo pacing VBlank, liberar afinidade big.LITTLE, handshake 2 ms e turbo KGSL genérico no Turnip

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Android App / Renut Glue
- **Arquivo do patch:** [X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo.patch](./X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo.patch)

## O que corrige

**CVars / flags:** `sa2_renut_vblank_pacing` (`false`), `swordman_renut_cores` (`0`), `swordman_renut_handshake_ms` (`2`), `adrenotools_turbo` (`true` em Turnip), `swordman_renut_resolve_mips` (`false`)

Correções genéricas de pacing e CPU/GPU no glue Android do Renut:
1. **Fim do duplo pacing de VBlank (`sa2_renut_vblank_pacing = false`):** quando o jogo já possui sua própria thread de VBlank a 60 Hz, manter o pacer do SA2 ativo cria dois relógios de 60 Hz fora de fase (perda de 50% das janelas → 44–51 FPS mesmo com GPU sobrando). Desligá-lo recuperou +7–10 FPS imediatos no POCO X6 Pro (59,1–59,7 FPS a 1080p), registrando `rex::perf::RecordMainThreadFrame()` no Swap para manter o medidor `CPU (principal)` no HUD;
2. **Afinidade big.LITTLE livre (`swordman_renut_cores = 0`):** evita disputar 1 único núcleo prime entre a thread principal e threads irmãs de simulação em SoCs Dimensity/Snapdragon;
3. **Handshake reduzido (`swordman_renut_handshake_ms = 2`):** reduz espera ociosa de 8 ms para 2 ms;
4. **KGSL turbo genérico no Turnip:** ativa `adrenotools_turbo = true` quando `driverID == VK_DRIVER_ID_MESA_TURNIP`, renova via `RequestGpuPowerControlIfDue()` e libera ao ir para segundo plano (`dragonburst_renut_background(true)`);
5. **Robustez restrita a Mali legada:** mantém `banjo_gpu_robustness_off = false` apenas em Mali Bifrost / Valhall Gen 1-3 (G31/G51/G52/G57/G68/G71/G72/G76/G77/G78/T*), permitindo desempenho pleno em Mali modernas (G615/G715/G720/Immortalis).

**Arquivos alterados:** `app/src/main/cpp/renut/renut_glue.cpp`, `app/src/main/java/.../data/GameConfig.kt`

## Onde funcionou

POCO X6 Pro 5G (salto de ~48 FPS para 59,1–59,7 FPS em 1080p ao remover duplo pacing + afinidade de 1 núcleo), Xiaomi Mi A3 (SD665/Adreno 610 + Turnip MrPurple T19c: KGSL turbo elevou para 31,2 FPS nativos a 540p), AYN Odin 3 *(evidência: Dragon-Burst/CHANGELOG.md v0.2.3, commit 1f344fc)*

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: commit `1f344fc` (`app/src/main/cpp/renut/renut_glue.cpp`, `app/src/main/java/.../GameConfig.kt`), 2026-12-25

## Base

- **Camada alvo:** Glue Android do Renut (`renut_glue.cpp` + `GameConfig.kt`; não se aplica à raiz do `rexglue-sdk`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (arquivos da camada Android do port).

## Relações

- **Complementa:** `X360-0155` / `X360-0164` (`adrenotools_turbo`), `X360-0472` e `X360-0473`.

## Como aplicar

```bash
cd <raiz-do-projeto-android>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo/X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo/X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo.patch
```

## Como verificar

Medir FPS em luta a 1080p (ex.: POCO X6 Pro Mali-G615: ~60 FPS com GPU < 14 ms) e confirmar em Turnip (ex.: Mi A3) que `adrenotools_turbo = true` ativa no log e é liberado ao apertar HOME.

## Status

`validado`

## Riscos

Em jogos que NÃO possuam sua própria thread de VBlank de 60 Hz, manter `sa2_renut_vblank_pacing = true`.
