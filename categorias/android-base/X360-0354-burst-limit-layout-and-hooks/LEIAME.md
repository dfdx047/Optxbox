# X360-0354 — Dragon Burst (2026-10-27): the Renut on Burst Limit (XDK 2.0.6683).

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0354-burst-limit-layout-and-hooks.patch](./X360-0354-burst-limit-layout-and-hooks.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst (2026-10-27): the Renut on Burst Limit (XDK 2.0.6683).


> Dragon Burst (2026-10-27): the Renut on Burst Limit (XDK 2.0.6683).
> 
> The device is N&B's layout (the values in brackets in the code) with the BL's own tail; the hooks at the
> BL's addresses; the device creation is the hook on the hardware setup 0x820B7230 (Direct3D_CreateDevice is
> inlined into the game); the interrupt packet writer 0x820AE868 stands in for InsertCallback; XGRegisterPixelShader
> is inlined, so the hooks are on CreatePixelShader 0x820A24E8 and the game's material loader 0x820F9CF8.
> Evidence: docs/renut/HOOKMAP_BL.md and AVALIACAO_M1.md.

**Arquivos alterados (11):** `app/src/renut_engine/gpu/backend/queued.cpp`, `app/src/renut_engine/gpu/banjo_shared_hooks.h`, `app/src/renut_engine/gpu/d3d/bl_hook_map.h`, `app/src/renut_engine/gpu/d3d/d3d.h`, `app/src/renut_engine/gpu/d3d/d3d_native.h`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`, `app/src/renut_engine/gpu/d3d/hooks/draw.cpp`, `app/src/renut_engine/gpu/d3d/hooks/resource.cpp` (+3 arquivos)

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L13, DragonBlast/docs/renut/HOOKMAP_RB2.md#L220)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0100-burst-limit-layout-and-hooks.patch` (nº original `0100`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0100-burst-limit-layout-and-hooks.patch` (nº original `0100`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0100-burst-limit-layout-and-hooks.patch` (nº original `0100`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/queued.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/banjo_shared_hooks.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0354-burst-limit-layout-and-hooks/X360-0354-burst-limit-layout-and-hooks.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0354-burst-limit-layout-and-hooks/X360-0354-burst-limit-layout-and-hooks.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0100`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
