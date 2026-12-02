# X360-0384 — Dragon Fury renut/0211: on Android, setFramebuffer of the framebuffer whose render pass is open k...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0384-keep-open-render-pass.patch](./X360-0384-keep-open-render-pass.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury renut/0211: on Android, setFramebuffer of the framebuffer whose render pass is open keeps the pass open


> Dragon Fury renut/0211: on Android, setFramebuffer of the framebuffer whose render pass is open keeps the pass open
> instead of ending it and beginning it again with load op LOAD (every attachment stored and loaded back: on a tiler,
> color and D32S8 depth at 1080p each time). The "[renut] passes" line counted 4 such split passes a frame in a
> Budokai 3 fight. Env DF_KEEP_PASS=0 turns it off.

**Arquivos alterados (1):** `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali, Samsung Xclipse

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/renut/0211-keep-open-render-pass.patch` (nº original `0211`, commit `5596475`, 2026-11-28)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0384-keep-open-render-pass/X360-0384-keep-open-render-pass.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0384-keep-open-render-pass/X360-0384-keep-open-render-pass.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0211`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
