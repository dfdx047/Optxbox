# X360-0329 — Zandatsu (Android): tempo de GPU do Renut exportado para o ADPF da app (swordman_renut_gpu_stats,...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0329-gpu-time-for-adpf.patch](./X360-0329-gpu-time-for-adpf.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android): tempo de GPU do Renut exportado para o ADPF da app (swordman_renut_gpu_stats, 12/11).


> Zandatsu (Android): tempo de GPU do Renut exportado para o ADPF da app (swordman_renut_gpu_stats, 12/11).
> O WorkDuration ia com o contador do Xenia, a zero com o Renut: o sistema recebia GPU 1 ns por quadro.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/banjo_renut_tuning.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L23, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L129, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L217)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0045-gpu-time-for-adpf.patch` (nº original `0045`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0045-gpu-time-for-adpf.patch` (nº original `0045`, commit `af44760`, 2026-11-12)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/banjo_renut_tuning.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0329-gpu-time-for-adpf/X360-0329-gpu-time-for-adpf.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0329-gpu-time-for-adpf/X360-0329-gpu-time-for-adpf.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0045`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
