# X360-0005 — Single windowed app

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0005-single-windowed-app.patch](./X360-0005-single-windowed-app.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: no Android o Xenia registava varias apps numa biblioteca; aqui
- ha uma so app (libmain.so) e o SDL_main usa GetWindowedAppCreator(), como no
- Linux. Por isso o modo "varias apps" fica desligado.

**Arquivos alterados (1):** `include/rex/ui/windowed_app.h`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0004-single-windowed-app.patch` (nº original `0004`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0004-single-windowed-app.patch` (nº original `0004`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0004-single-windowed-app.patch` (nº original `0004`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0004-single-windowed-app.patch` (nº original `0004`, commit `6b1428b`, 2026-10-11)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0004-single-windowed-app.patch (535 B): diff diferente (-2 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0005-single-windowed-app/X360-0005-single-windowed-app.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0005-single-windowed-app/X360-0005-single-windowed-app.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
