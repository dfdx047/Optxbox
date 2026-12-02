# X360-0324 — Zandatsu (Android): renut_vsync = false usa MAILBOX quando nao ha IMMEDIATE (o Android so da FIFO...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0324-plume-mailbox-when-vsync-off.patch](./X360-0324-plume-mailbox-when-vsync-off.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android): renut_vsync = false usa MAILBOX quando nao ha IMMEDIATE (o Android so da FIFO e MAILBOX), 12/11.


> Zandatsu (Android): renut_vsync = false usa MAILBOX quando nao ha IMMEDIATE (o Android so da FIFO e MAILBOX), 12/11.
> Antes caia em FIFO e o frame de 27 ms ficava em 33 (30 fps cravados no POCO X6 Pro).

**Arquivos alterados (1):** `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6); GPUs: Adreno 6xx, Mali-G615 MC6; Drivers: Driver Vulkan do sistema *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L19, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L75, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L212)*

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L19, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L75, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L212)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0040-plume-mailbox-when-vsync-off.patch` (nº original `0040`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0040-plume-mailbox-when-vsync-off.patch` (nº original `0040`, commit `597348a`, 2026-11-12)
- **DragonBlast**: `patches/renut/0215-plume-mailbox-when-vsync-off.patch` (nº original `0215`, commit `5daaa9b`, 2026-11-19)

**Diferenças entre origens:**
- Variante em DragonBlast/patches/renut/0215-plume-mailbox-when-vsync-off.patch (1126 B): diff diferente (+3 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0324-plume-mailbox-when-vsync-off/X360-0324-plume-mailbox-when-vsync-off.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0324-plume-mailbox-when-vsync-off/X360-0324-plume-mailbox-when-vsync-off.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0040`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
