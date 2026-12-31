# X360-0307 — SwordMan (Android): limite de 30 FPS no Renut, 27/10.

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0307-renut-frameskip-30fps.patch](./X360-0307-renut-frameskip-30fps.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan (Android): limite de 30 FPS no Renut, 27/10.


> SwordMan (Android): limite de 30 FPS no Renut, 27/10.
> - O mesmo hack do Xenia (dbz3_frameskip = N, ao vivo): o jogo continua a 60 (a velocidade do MGR segue os frames),
>   mas so 1 em cada N+1 frames e desenhado. Nos outros, os draws, clears, resolves e command buffers nao vao para a
>   thread de render (backend/queued.cpp, guest/command_buffers.cpp) e o Swap nao apresenta (d3d/hooks/device.cpp).

**Arquivos alterados (4):** `app/src/renut_engine/gpu/backend/queued.h`, `app/src/renut_engine/gpu/backend/queued.cpp`, `app/src/renut_engine/gpu/guest/command_buffers.cpp`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0023-renut-frameskip-30fps.patch` (nº original `0023`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0023-renut-frameskip-30fps.patch` (nº original `0023`, commit `a6aa75a`, 2026-10-27)
- **Dragon-Burst**: `patches/renut/0023-renut-frameskip-30fps.patch` (nº original `0023`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0023-renut-frameskip-30fps.patch` (nº original `0023`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0023-renut-frameskip-30fps.patch` (nº original `0023`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/queued.h: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/queued.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0307-renut-frameskip-30fps/X360-0307-renut-frameskip-30fps.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0307-renut-frameskip-30fps/X360-0307-renut-frameskip-30fps.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0023`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
