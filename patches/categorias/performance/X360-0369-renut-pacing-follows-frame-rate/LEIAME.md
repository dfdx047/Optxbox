# X360-0369 — Dragon Burst renut 0117: the Swap pacing follows the frame rate the game asked for

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0369-renut-pacing-follows-frame-rate.patch](./X360-0369-renut-pacing-follows-frame-rate.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst renut 0117: the Swap pacing follows the frame rate the game asked for


> Dragon Burst renut 0117: the Swap pacing follows the frame rate the game asked for
> 
> sa2_renut_pacing released each Swap on a fixed 60 Hz grid (kRefresh = 1/60), so frame_rate = 120 and unlocked stayed at
> 60 FPS on the Renut (Odin 3, 2026-10-29: the screen at 120 Hz, game_fps 58.7). The refresh is now one of
> rex::graphics::GetGuestVblankRate (60, 120, 144, or 1000 for unlocked; unknown = 60).

**Arquivos alterados (1):** `app/src/renut_engine/gpu/sa2_renut_pacing.cpp`

## Onde funcionou

Aparelhos: AYN Odin 3

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **Dragon-Burst**: `patches/renut/0117-renut-pacing-follows-frame-rate.patch` (nº original `0117`, commit `2de5f81`, 2026-10-29)
- **DragonBlast**: `patches/renut/0117-renut-pacing-follows-frame-rate.patch` (nº original `0117`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0117-renut-pacing-follows-frame-rate.patch` (nº original `0117`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/sa2_renut_pacing.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0369-renut-pacing-follows-frame-rate/X360-0369-renut-pacing-follows-frame-rate.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0369-renut-pacing-follows-frame-rate/X360-0369-renut-pacing-follows-frame-rate.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0117`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
