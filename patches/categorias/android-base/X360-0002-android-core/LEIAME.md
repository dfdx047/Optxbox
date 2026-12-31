# X360-0002 — Android core

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0002-android-core.patch](./X360-0002-android-core.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Nivel de API do Android em que o processo esta a correr (ex.: 34).
- Pasta de dados da app (definida pelo lado Java na variavel REX_APP_DIR).
- E aqui que ficam o jogo (DBZ3/), as configuracoes, os logs e a cache.
- Pasta das bibliotecas nativas extraidas (variavel REX_NATIVE_LIB_DIR).
- Inicializa os subsistemas Android do runtime (memoria, threads).

**Arquivos alterados (16):** `include/rex/main_android.h`, `include/rex/string/numeric.h`, `include/rex/thread/fiber.h`, `include/rex/ui/surface_android.h`, `src/core/CMakeLists.txt`, `src/core/fiber_posix.cpp`, `src/core/filesystem_posix.cpp`, `src/core/logging.cpp` (+8 arquivos)

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/GUIA_PORT_XBOX360_ANDROID.md#L35, DragonFury/docs/PROGRESSO.md#L13)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0001-android-core.patch` (nº original `0001`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0001-android-core.patch` (nº original `0001`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0001-android-core.patch` (nº original `0001`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0001-android-core.patch` (nº original `0001`, commit `c818502`, 2026-10-11)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0001-android-core.patch (22052 B): diff diferente (-20 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0002-android-core/X360-0002-android-core.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0002-android-core/X360-0002-android-core.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
