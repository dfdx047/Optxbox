# X360-0373 — Budokai hd layout and hooks

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0373-budokai-hd-layout-and-hooks.patch](./X360-0373-budokai-hd-layout-and-hooks.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Fury (2026-10-30): the Budokai HD addresses Renut shares with the port's own hooks (renut_glue.cpp: Swap and
- DrawIndexedVertices; android_hooks.cpp: CBlocker::Check). The Budokai do not link a DrawVertices (MGR sub_826BC928).
- Gerado por tools/renut/budokai_hook_map.py a partir dos executaveis do jogador (nunca no git).
- Renut nos Budokai HD (XDK 21119, o layout do device do MGR): os enderecos de cada jogo, escolhidos por
- RENUT_GAME_B3 / RENUT_GAME_B1, e as guardas (64 bytes da imagem original, FNV-32). Provas:

**Arquivos alterados (12):** `app/src/renut_engine/gpu/backend/queued.cpp`, `app/src/renut_engine/gpu/banjo_shared_hooks.h`, `app/src/renut_engine/gpu/d3d/bl_hook_map.h`, `app/src/renut_engine/gpu/d3d/budokai_hook_map.h`, `app/src/renut_engine/gpu/d3d/d3d.h`, `app/src/renut_engine/gpu/d3d/d3d_native.h`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`, `app/src/renut_engine/gpu/d3d/hooks/draw.cpp` (+4 arquivos)

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/renut/HOOKMAP_BUDOKAI.md#L11)*

## De onde veio

- **DragonFury**: `patches/renut/0200-budokai-hd-layout-and-hooks.patch` (nº original `0200`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/queued.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/banjo_shared_hooks.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0373-budokai-hd-layout-and-hooks/X360-0373-budokai-hd-layout-and-hooks.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0373-budokai-hd-layout-and-hooks/X360-0373-budokai-hd-layout-and-hooks.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0200`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
