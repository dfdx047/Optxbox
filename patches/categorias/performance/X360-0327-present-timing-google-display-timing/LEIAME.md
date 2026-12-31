# X360-0327 — Zandatsu (Android): hora de exibicao de cada quadro com VK_GOOGLE_display_timing (12/11, POCO X6...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0327-present-timing-google-display-timing.patch](./X360-0327-present-timing-google-display-timing.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android): hora de exibicao de cada quadro com VK_GOOGLE_display_timing (12/11, POCO X6 Pro).


> Zandatsu (Android): hora de exibicao de cada quadro com VK_GOOGLE_display_timing (12/11, POCO X6 Pro).
> Com o 0042 os frames ja saem no vsync, mas o trabalho de cada um varia (jogo 13 ms com picos de 30, GPU, present)
> e o video a 30 quadros/s numa tela de 120 Hz ainda ficava 3, 4 ou 5 refreshes. O present pede a hora do quadro
> anterior mais os refreshes do frame, na grelha do vsync, com 20 ms de margem (swordman_present_timing = 1: so
> frames de 30 fps ou menos, cutscenes, videos e menus; o gameplay a 60 nao ganha latencia).

**CVars definidas:** `swordman_present_timing`, `swordman_present_margin_us`

**Arquivos alterados (2):** `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/display_sync.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6); GPUs: Mali-G615 MC6 *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L22, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L109, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L111)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L22, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L109, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L111)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0043-present-timing-google-display-timing.patch` (nº original `0043`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0043-present-timing-google-display-timing.patch` (nº original `0043`, commit `59829a4`, 2026-11-12)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/display_sync.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0327-present-timing-google-display-timing/X360-0327-present-timing-google-display-timing.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0327-present-timing-google-display-timing/X360-0327-present-timing-google-display-timing.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0043`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_present_timing`, `swordman_present_margin_us`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
