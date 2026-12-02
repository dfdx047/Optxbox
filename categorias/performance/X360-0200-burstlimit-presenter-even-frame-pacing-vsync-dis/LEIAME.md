# X360-0200 — presenter: even frame pacing with VSync, guest vblank locked

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0200-burstlimit-presenter-even-frame-pacing-vsync-dis.patch](./X360-0200-burstlimit-presenter-even-frame-pacing-vsync-dis.patch)

## O que corrige

**Resumo documentado no patch:** presenter: even frame pacing with VSync, guest vblank locked


> to the display (#14)
> 
> - The guest output thread wakes the UI thread when a new frame is ready and a
>   frame is never presented twice; present_vsync (default on) presents with
>   sync interval 1, one new frame per display refresh.
> - frame_pacing: host vblank tracking; offline, a guest vblank rate that the
>   display's refresh rate is a whole multiple of fires on every k-th display
>   vblank instead of its own timer (no drift -> no skipped / doubled frames).
>   kGuestVblankRateDisplay = the display's refresh rate. Online timing is
>   unchanged.
> - perf: host present times and guest swap -> present latency; the FPS overlay
>   shows the real present rate, its 1% low and present-time graph; perf_repo...

**CVars / opções adicionadas pelo patch:**
- `present_letterbox`: Enable letterboxing for non-native aspect ratios

**Arquivos alterados (10):** `include/rex/graphics/frame_pacing.h`, `include/rex/perf/frame_rate.h`, `include/rex/ui/presenter.h`, `src/core/frame_pacing.cpp`, `src/core/perf/frame_rate.cpp`, `src/graphics/graphics_system.cpp`, `src/ui/d3d12/d3d12_presenter.cpp`, `src/ui/overlay/debug_overlay.cpp` (+2 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DarkSoulsAndroid**: `external/rexglue-sdk (origin/burstlimit c4db5a3)` (sem numeração, commit `c4db5a3`, 2026-10-12)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/ui/presenter.h:875; erro: include/rex/ui/presenter.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0200-burstlimit-presenter-even-frame-pacing-vsync-dis/X360-0200-burstlimit-presenter-even-frame-pacing-vsync-dis.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `present_vsync`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
