# X360-0302 — Gpu time skip stale timestamps

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0302-gpu-time-skip-stale-timestamps.patch](./X360-0302-gpu-time-skip-stale-timestamps.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Zandatsu (renut/0018): a list's span over 250 ms is a stale or unwritten timestamp (seen on Turnip: 14 s and
- 106 s "a frame" while the game ran at 59 fps); a list that long would be a device lost, so it is left out.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

Drivers: Mesa Turnip

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0018-gpu-time-skip-stale-timestamps.patch` (nº original `0018`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0018-gpu-time-skip-stale-timestamps.patch` (nº original `0018`, commit `6b5bd7a`, 2026-10-24)
- **Dragon-Burst**: `patches/renut/0018-gpu-time-skip-stale-timestamps.patch` (nº original `0018`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0018-gpu-time-skip-stale-timestamps.patch` (nº original `0018`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0018-gpu-time-skip-stale-timestamps.patch` (nº original `0018`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0302-gpu-time-skip-stale-timestamps/X360-0302-gpu-time-skip-stale-timestamps.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0302-gpu-time-skip-stale-timestamps/X360-0302-gpu-time-skip-stale-timestamps.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0018`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
