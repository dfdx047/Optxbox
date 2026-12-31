# X360-0326 — Zandatsu (Android): banjo_display_sync no Android com o AChoreographer (12/11, POCO X6 Pro).

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0326-display-sync-android-choreographer.patch](./X360-0326-display-sync-android-choreographer.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android): banjo_display_sync no Android com o AChoreographer (12/11, POCO X6 Pro).


> Zandatsu (Android): banjo_display_sync no Android com o AChoreographer (12/11, POCO X6 Pro).
> A HyperOS ignora o pedido de 60 Hz (tela a 120 Hz); o timer proprio de 60 Hz do pacing escorregava contra ela e o
> video a 30 quadros/s ficava 2, 3, 5 ou 6 refreshes em vez de 4 (24% dos quadros). O limitador passa a soltar os
> frames no vsync real da tela. Fase fixa (sem fences de present no Vulkan). Frame que nao e um numero inteiro de
> refreshes (60 fps a 90 Hz): o timer, como antes.

**Arquivos alterados (1):** `app/src/renut_engine/display_sync.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6); GPUs: Mali-G615 MC6 *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L22, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L107, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L216)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L22, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L107, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L216)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0042-display-sync-android-choreographer.patch` (nº original `0042`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0042-display-sync-android-choreographer.patch` (nº original `0042`, commit `59829a4`, 2026-11-12)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/display_sync.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0326-display-sync-android-choreographer/X360-0326-display-sync-android-choreographer.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0326-display-sync-android-choreographer/X360-0326-display-sync-android-choreographer.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0042`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
