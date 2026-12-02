# X360-0314 — Zandatsu (02/11, issues #2, #13 e #23): saida para a tela numa lista de comandos propria nas Mali...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0314-present-own-command-list.patch](./X360-0314-present-own-command-list.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (02/11, issues #2, #13 e #23): saida para a tela numa lista de comandos propria nas Mali de tres digitos, contra o recorte herdado dos passes do jogo. Tentativa, sem causa provada.

**CVars definidas:** `swordman_renut_present_own_list`

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/present.cpp`

## Onde funcionou

GPUs: Adreno 6xx, Mali-G615 MC6, Mali-G710; Drivers: Mesa Turnip, PanVK (Mesa), Driver Vulkan do sistema *(evidência: ProjectSwordMan/docs/HOTFIX_2026-11-04.md#L24, ProjectSwordMan/docs/HOTFIX_2026-11-04.md#L149, ProjectSwordMan/docs/ISSUES_2026-11-04.md#L6)*

## Jogos

Metal Gear Rising: Revengeance, Banjo-Kazooie / Renut, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/HOTFIX_2026-11-04.md#L24, ProjectSwordMan/docs/HOTFIX_2026-11-04.md#L149, ProjectSwordMan/docs/ISSUES_2026-11-04.md#L6)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0030-present-own-command-list.patch` (nº original `0030`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0030-present-own-command-list.patch` (nº original `0030`, commit `216b5ba`, 2026-11-03)
- **DragonBlast**: `patches/renut/0211-present-own-command-list.patch` (nº original `0211`, commit `5daaa9b`, 2026-11-19)

**Diferenças entre origens:**
- Variante em DragonBlast/patches/renut/0211-present-own-command-list.patch (9645 B): diff diferente (+31 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0314-present-own-command-list/X360-0314-present-own-command-list.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0314-present-own-command-list/X360-0314-present-own-command-list.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0030`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_present_own_list`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
