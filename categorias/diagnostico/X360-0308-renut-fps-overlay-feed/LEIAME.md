# X360-0308 — SwordMan (Android): o medidor de FPS do SDK (0185) no Renut, 27/10.

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0308-renut-fps-overlay-feed.patch](./X360-0308-renut-fps-overlay-feed.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan (Android): o medidor de FPS do SDK (0185) no Renut, 27/10.


> SwordMan (Android): o medidor de FPS do SDK (0185) no Renut, 27/10.
> - GPU ms (frame_stats OnGpuFrame), CPU ms da thread do jogo ("from Swap to Swap" do log, sa2_renut_pacing.cpp) e os
>   frames que chegam a tela (Swap que apresenta; com o dbz3_frameskip, metade).

**Arquivos alterados (3):** `app/src/renut_engine/perf/frame_stats.cpp`, `app/src/renut_engine/gpu/sa2_renut_pacing.cpp`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0024-renut-fps-overlay-feed.patch` (nº original `0024`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0024-renut-fps-overlay-feed.patch` (nº original `0024`, commit `a6aa75a`, 2026-10-27)
- **Dragon-Burst**: `patches/renut/0024-renut-fps-overlay-feed.patch` (nº original `0024`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0024-renut-fps-overlay-feed.patch` (nº original `0024`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0024-renut-fps-overlay-feed.patch` (nº original `0024`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/perf/frame_stats.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/sa2_renut_pacing.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0308-renut-fps-overlay-feed/X360-0308-renut-fps-overlay-feed.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0308-renut-fps-overlay-feed/X360-0308-renut-fps-overlay-feed.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0024`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
