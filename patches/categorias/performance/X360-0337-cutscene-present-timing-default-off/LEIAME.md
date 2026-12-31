# X360-0337 — Zandatsu (Android, Phase 5B): default swordman_present_timing = 0 to prevent cutscene slow-motion...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0337-cutscene-present-timing-default-off.patch](./X360-0337-cutscene-present-timing-default-off.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5B): default swordman_present_timing = 0 to prevent cutscene slow-motion/lag


> Zandatsu (Android, Phase 5B): default swordman_present_timing = 0 to prevent cutscene slow-motion/lag
> on LTPO/VRR and Adreno/HyperOS devices (issues #78, #84, #99, #114) where holding 30 fps frames 20 ms
> ahead via VK_GOOGLE_display_timing stalls vkAcquireNextImageKHR. AChoreographer pacing (0042) remains active.

**CVars definidas:** `swordman_present_timing`

**Arquivos alterados (1):** `app/src/renut_engine/display_sync.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L111)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L111)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0053-cutscene-present-timing-default-off.patch` (nº original `0053`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0053-cutscene-present-timing-default-off.patch` (nº original `0053`, commit `deb8905`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/display_sync.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0337-cutscene-present-timing-default-off/X360-0337-cutscene-present-timing-default-off.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0337-cutscene-present-timing-default-off/X360-0337-cutscene-present-timing-default-off.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0053`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_present_timing`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
