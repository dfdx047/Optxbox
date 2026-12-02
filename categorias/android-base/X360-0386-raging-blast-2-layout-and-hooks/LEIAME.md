# X360-0386 — Dragon Blast (2026-11-13): the Renut on Raging Blast 2 (default.xex USA Rev 1, XDK 2.0.12625), ov...

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0386-raging-blast-2-layout-and-hooks.patch](./X360-0386-raging-blast-2-layout-and-hooks.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-13): the Renut on Raging Blast 2 (default.xex USA Rev 1, XDK 2.0.12625), over Dragon Burst's


> Dragon Blast (2026-11-13): the Renut on Raging Blast 2 (default.xex USA Rev 1, XDK 2.0.12625), over Dragon Burst's
> patches/renut 0001-0120 (Burst Limit's layout).
> 
> The device is a third layout: N&B's up to 10943, then +176 (bound objects to InKickOff), +212 (command buffer to the
> gamma ramp), +216 (Swap count on); BehaviorFlags 24200, 0x5F00 bytes. The hooks at RB2's addresses; the device
> creation is the hook on the hardware setup 0x824ABAE8 (RB2's Direct3D_CreateDevice 0x8249AD90 calls it for the
> title device, as Burst Limit's), plus the no-hardware path 0x824ABD50 for the two devices of type 2 on which the game
> records its command buffers (N&B's command buffer hooks, bound for the first...

**Arquivos alterados (12):** `app/src/renut_engine/gpu/backend/queued.cpp`, `app/src/renut_engine/gpu/banjo_shared_hooks.h`, `app/src/renut_engine/gpu/d3d/d3d.h`, `app/src/renut_engine/gpu/d3d/d3d_native.h`, `app/src/renut_engine/gpu/d3d/d3d_native_state.cpp`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`, `app/src/renut_engine/gpu/d3d/hooks/draw.cpp`, `app/src/renut_engine/gpu/d3d/hooks/resource.cpp` (+4 arquivos)

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball: Raging Blast 2

## De onde veio

- **DragonBlast**: `patches/renut/0200-raging-blast-2-layout-and-hooks.patch` (nº original `0200`, commit `07928db`, 2026-11-13)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/queued.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/banjo_shared_hooks.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0386-raging-blast-2-layout-and-hooks/X360-0386-raging-blast-2-layout-and-hooks.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0386-raging-blast-2-layout-and-hooks/X360-0386-raging-blast-2-layout-and-hooks.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0200`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
