# X360-0318 — Zandatsu (03/11, issues #17, #22, #24, #29, #38 e #39): o pipeline em compilacao fica registado e...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0318-compile-guard-serial-pipelines.patch](./X360-0318-compile-guard-serial-pipelines.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (03/11, issues #17, #22, #24, #29, #38 e #39): o pipeline em compilacao fica registado em cache/renut_compiling.bin; um que o driver nao acabou em 2 sessoes fica bloqueado, e depois da primeira a compilacao passa a ser uma de cada vez (sempre na PowerVR). Mali-G615: sinal 11 dentro do cmpbe_v2_compile_multiple_shaders; PowerVR: Scudo dentro do vulkan.mtk.so num PrebuildWorker.

**CVars definidas:** `swordman_renut_serial_pipelines`, `swordman_renut_compile_guard`

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/pipeline.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx, Mali-G615 MC6; Drivers: Driver Vulkan do sistema *(evidência: ProjectSwordMan/docs/TARDE_2026-11-03.md#L12, ProjectSwordMan/docs/TARDE_2026-11-03.md#L13, ProjectSwordMan/docs/TARDE_2026-11-03.md#L34)*

## Jogos

Metal Gear Rising: Revengeance, Banjo-Kazooie / Renut, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/TARDE_2026-11-03.md#L12, ProjectSwordMan/docs/TARDE_2026-11-03.md#L13, ProjectSwordMan/docs/TARDE_2026-11-03.md#L34)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0034-compile-guard-serial-pipelines.patch` (nº original `0034`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0034-compile-guard-serial-pipelines.patch` (nº original `0034`, commit `ded22c2`, 2026-11-03)
- **DragonBlast**: `patches/renut/0213-compile-guard-serial-pipelines.patch` (nº original `0213`, commit `5daaa9b`, 2026-11-19)

**Diferenças entre origens:**
- Variante em DragonBlast/patches/renut/0213-compile-guard-serial-pipelines.patch (10187 B): diff diferente (+11 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/pipeline.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0318-compile-guard-serial-pipelines/X360-0318-compile-guard-serial-pipelines.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0318-compile-guard-serial-pipelines/X360-0318-compile-guard-serial-pipelines.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0034`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_serial_pipelines`, `swordman_renut_compile_guard`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
