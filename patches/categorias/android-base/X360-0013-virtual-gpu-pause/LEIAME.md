# X360-0013 — Virtual gpu pause

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0013-virtual-gpu-pause.patch](./X360-0013-virtual-gpu-pause.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: pausa/retoma a GPU do guest (menus por cima do jogo). Virtual
- para quem esta fora do plugin da GPU (que compila com visibilidade hidden)
- poder chamar pela interface.

**Arquivos alterados (2):** `include/rex/graphics/graphics_system.h`, `include/rex/system/interfaces/graphics.h`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: ProjectSwordMan/docs/renut-port-analysis.md#L131, DragonFury/docs/ESTADO.md#L225)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0012-virtual-gpu-pause.patch` (nº original `0012`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0012-virtual-gpu-pause.patch` (nº original `0012`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0012-virtual-gpu-pause.patch` (nº original `0012`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0012-virtual-gpu-pause.patch` (nº original `0012`, commit `1f7ca5d`, 2026-10-12)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0013-virtual-gpu-pause/X360-0013-virtual-gpu-pause.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0013-virtual-gpu-pause/X360-0013-virtual-gpu-pause.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
