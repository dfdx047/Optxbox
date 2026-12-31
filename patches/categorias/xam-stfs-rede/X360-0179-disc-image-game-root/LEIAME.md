# X360-0179 — Disc image game root

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0179-disc-image-game-root.patch](./X360-0179-disc-image-game-root.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Zandatsu (0179): /proc/self/fd/N (a disc image the app opened through the content resolver) is the descriptor
- itself, duplicated: opening the link again checks the file's owner, and a shared-storage file is not the app's.
- Zandatsu (0179): a disc image (an .iso, or /proc/self/fd/N of one the app opened) is read in place, as Xenia
- does, through the GDFX file system: no folder extracted from it.
- Zandatsu (0179): or a disc image (Runtime::SetupVfs mounts it).

**Arquivos alterados (3):** `src/core/mapped_memory_posix.cpp`, `src/system/runtime.cpp`, `src/ui/rex_app.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: ProjectSwordMan/docs/BUILDING.md#L123)*

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/BUILDING.md#L123)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0179-disc-image-game-root.patch` (nº original `0179`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0179-disc-image-game-root.patch` (nº original `0179`, commit `e2d9cac`, 2026-10-24)
- **Dragon-Burst**: `patches/0179-disc-image-game-root.patch` (nº original `0179`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0179-disc-image-game-root/X360-0179-disc-image-game-root.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0179-disc-image-game-root/X360-0179-disc-image-game-root.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
