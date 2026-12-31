# X360-0053 — Android overlay fonts

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0053-android-overlay-fonts.patch](./X360-0053-android-overlay-fonts.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst: as fontes do sistema Android (Roboto/Noto; os nomes mudam entre
- versoes e fabricantes, a primeira que existir serve).

**Arquivos alterados (1):** `src/ui/overlay/overlay_text.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L18, Dragon-Burst/docs/ESTADO.md#L180)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0052-android-overlay-fonts.patch` (nº original `0052`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0052-android-overlay-fonts.patch` (nº original `0052`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0052-android-overlay-fonts.patch` (nº original `0052`, commit `cb17b08`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0053-android-overlay-fonts/X360-0053-android-overlay-fonts.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0053-android-overlay-fonts/X360-0053-android-overlay-fonts.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
