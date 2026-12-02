# X360-0305 — SwordMan (Android): Renut no RP5 (Adreno 650), 26/10.

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0305-rp5-1080p-mips-shadows.patch](./X360-0305-rp5-1080p-mips-shadows.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan (Android): Renut no RP5 (Adreno 650), 26/10.


> SwordMan (Android): Renut no RP5 (Adreno 650), 26/10.
> - Relatorio de 10 s do thread do jogo: espera no Swap (fila do render thread) e em BlockOnFence, por frame.
> - swordman_renut_resolve_mips (padrao on): os niveis de mip do host nos resolves de cor com escala.
> - swordman_renut_resolve_mips_lazy (padrao off): os niveis de mip de um resolve so sao feitos quando um draw o le num alvo menor.
> - renut_shadow_resolution (1x..4x) passa a valer no MGR: escala so os alvos das sombras (quadrados >= 512 e o atlas 1024x2048).
> - FSR: EASU em meia precisao (min16float/RelaxedPrecision, sem shaderFloat16) e indice uniforme no EASU e no RCAS.
> - shaders do host: sem NonUniformResourceIndex (indices de pus...

**CVars definidas:** `swordman_renut_resolve_mips`, `swordman_renut_resolve_mips_lazy`

**Arquivos alterados (19):** `app/src/renut_engine/perf/frame_stats.h`, `app/src/renut_engine/perf/frame_stats.cpp`, `app/src/renut_engine/gpu/backend/render_thread.cpp`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`, `app/src/renut_engine/gpu/sa2_renut_pacing.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/src/renut_engine/gpu/render/textures.h`, `app/src/renut_engine/gpu/render/draw.cpp` (+11 arquivos)

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 650, ARM Mali; Drivers: Mesa Turnip *(evidência: ProjectSwordMan/docs/DAY_2026-10-26.md#L40, ProjectSwordMan/docs/DAY_2026-10-26.md#L292, DragonBlast/docs/ROADMAP.md#L79)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: ProjectSwordMan/docs/DAY_2026-10-26.md#L40, ProjectSwordMan/docs/DAY_2026-10-26.md#L292, DragonBlast/docs/ROADMAP.md#L79)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0021-rp5-1080p-mips-shadows.patch` (nº original `0021`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0021-rp5-1080p-mips-shadows.patch` (nº original `0021`, commit `f6dd300`, 2026-10-26)
- **Dragon-Burst**: `patches/renut/0021-rp5-1080p-mips-shadows.patch` (nº original `0021`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0021-rp5-1080p-mips-shadows.patch` (nº original `0021`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0021-rp5-1080p-mips-shadows.patch` (nº original `0021`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/perf/frame_stats.h: Arquivo ou diretório inexistente; erro: app/src/renut_engine/perf/frame_stats.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0305-rp5-1080p-mips-shadows/X360-0305-rp5-1080p-mips-shadows.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0305-rp5-1080p-mips-shadows/X360-0305-rp5-1080p-mips-shadows.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0021`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_resolve_mips`, `swordman_renut_resolve_mips_lazy`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
