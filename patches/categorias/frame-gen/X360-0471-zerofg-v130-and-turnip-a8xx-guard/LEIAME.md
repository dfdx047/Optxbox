# X360-0471 — Renut / Plume: ZeroFG v1.3.0 (ReallyZero/Zero) com guarda de preempção Adreno 8xx/Turnip e fix sync_fd Mali

- **Categoria:** `frame-gen` (Frame Generation e interpolação de quadros (ZeroFG, FSR 3.1, LSFG 3.1, 120 Hz))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0471-zerofg-v130-and-turnip-a8xx-guard.patch](./X360-0471-zerofg-v130-and-turnip-a8xx-guard.patch)

## O que corrige

**CVars / flags:** `swordman_renut_frame_gen` (`off` / `reallyzero` / `zero`)

Integra o **ZeroFG v1.3.0** (HUD S.H.I.E.L.D., Motion R.A.N.G.E., Clean S.C.O.U.T.) ao pipeline de apresentação do Renut sobre Vulkan 1.3 + `synchronization2`, expondo os modos `ReallyZero` (rápido para Mali e Adreno intermediários) e `Zero` (qualidade por camadas).

Inclui duas correções críticas para Android:
- `turnipA8xxPreemptGuard` para evitar travamentos de preempção em Adreno 8xx com drivers Turnip;
- Tratamento correto de `sync_fd == -1` em drivers Mali.

**Arquivos alterados:** `app/src/renut_engine/gpu/backend/present.cpp`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/thirdparty/plume/plume_vulkan.h`

## Onde funcionou

AYN Odin 3 (SD8 Elite / Adreno 830, 1080p 60→120 FPS com GPU 6,9 ms em modo `Zero`), POCO X6 Pro 5G (Mali-G615 MC6) *(evidência: Dragon-Burst/CHANGELOG.md v0.2.3, commit e1b2672 e validação ao vivo)*

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/renut/0136-zerofg-v130-and-turnip-a8xx-guard.patch` (nº original `0136`, commit `e1b2672`, 2026-12-25)

## Base

- **Camada alvo:** Renut / Plume (`present.cpp`, `plume_vulkan.cpp`, `plume_vulkan.h`, base `mgr-nx-deko` `ba1a837d`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (camada Renut/Plume fora do SDK)
- **Verificação `git apply --check` na sequência `Dragon-Burst/patches/renut/` (`ba1a837d`):** **aplica limpo**.

## Relações

- **Evolução de:** `X360-0350` (`plume-vulkan13-sync2-for-zerofg`), `X360-0351` (`renut-zerofg-framegen`, v1.1.0) e `X360-0353`. Exige o subdiretório `third_party/zerofg/` (v1.3.0) e `-DSM_HAS_ZEROFG=1` no CMake.

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0471-zerofg-v130-and-turnip-a8xx-guard/X360-0471-zerofg-v130-and-turnip-a8xx-guard.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0471-zerofg-v130-and-turnip-a8xx-guard/X360-0471-zerofg-v130-and-turnip-a8xx-guard.patch
```

## Como verificar

Ativar `Zero` em tela de 120 Hz (ex.: AYN Odin 3 a 1080p) e confirmar no log `[renut] presented: game_fps=60.00 presented_fps=120.00` (e no overlay de hardware `120 FPS`) sem artefatos no HUD.

## Status

`validado`

## Riscos

Em GPUs de entrada (ex.: Adreno 610), o custo de sync2/present do ZeroFG pode superar o ganho em FPS nativos; manter `Desligado` por padrão em presets baixos.
