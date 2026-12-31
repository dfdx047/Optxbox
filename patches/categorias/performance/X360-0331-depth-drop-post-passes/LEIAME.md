# X360-0331 — Zandatsu (22/11, portado de Dragon-Burst renut/0107): passes sem profundidade abrem so com a cor...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0331-depth-drop-post-passes.patch](./X360-0331-depth-drop-post-passes.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (22/11, portado de Dragon-Burst renut/0107): passes sem profundidade abrem so com a cor (swordman_renut_depth_drop, ligada).


> Zandatsu (22/11, portado de Dragon-Burst renut/0107): passes sem profundidade abrem so com a cor (swordman_renut_depth_drop, ligada).
> - O jogo deixa a profundidade da cena ligada nos passes de ecra inteiro do pos-processamento (brilho, sombra em tela,
>   composicao, HUD): o Renut abria-os com cor + profundidade, e numa GPU por blocos (Mali, GMEM do Adreno) cada um lia e
>   gravava a D32S8 inteira (~7 MB + 7 MB a 720p) sem a usar.

**CVars definidas:** `swordman_renut_depth_drop`

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali *(evidência: Dragon-Burst/docs/renut/PROGRESSO.md#L229, Dragon-Burst/docs/renut/PROGRESSO.md#L230)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L229, Dragon-Burst/docs/renut/PROGRESSO.md#L230)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0047-depth-drop-post-passes.patch` (nº original `0047`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0047-depth-drop-post-passes.patch` (nº original `0047`, commit `eabc3b4`, 2026-11-22)
- **Dragon-Burst**: `patches/renut/0107-depth-drop-post-passes.patch` (nº original `0107`, commit `cd129ce`, 2026-10-28)
- **DragonBlast**: `patches/renut/0107-depth-drop-post-passes.patch` (nº original `0107`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0107-depth-drop-post-passes.patch` (nº original `0107`, commit `89ef2e4`, 2026-10-30)

**Diferenças entre origens:**
- Variante em Dragon-Burst/patches/renut/0107-depth-drop-post-passes.patch (4080 B), DragonBlast/patches/renut/0107-depth-drop-post-passes.patch (4080 B), DragonFury/patches/renut/0107-depth-drop-post-passes.patch (4080 B): diff diferente (+3 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0331-depth-drop-post-passes/X360-0331-depth-drop-post-passes.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0331-depth-drop-post-passes/X360-0331-depth-drop-post-passes.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0047`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_depth_drop`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
