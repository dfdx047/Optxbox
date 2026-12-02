# X360-0167 — Skip movies relative to folder

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0167-skip-movies-relative-to-folder.patch](./X360-0167-skip-movies-relative-to-folder.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0167: o MGR abre as pastas media\movie e media\movie_ui e depois cada video relativo a elas
- (so o nome do ficheiro): o teste usa a pasta + o nome.

**Arquivos alterados (1):** `src/kernel/xboxkrnl/xboxkrnl_io.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0167-skip-movies-relative-to-folder.patch` (nº original `0167`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0167-skip-movies-relative-to-folder.patch` (nº original `0167`, commit `b6a3225`, 2026-10-23)
- **Dragon-Burst**: `patches/0167-skip-movies-relative-to-folder.patch` (nº original `0167`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0166`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/kernel/xboxkrnl/xboxkrnl_io.cpp:180; erro: src/kernel/xboxkrnl/xboxkrnl_io.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0166` (`skip-movies-by-name`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0167-skip-movies-relative-to-folder/X360-0167-skip-movies-relative-to-folder.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0167-skip-movies-relative-to-folder/X360-0167-skip-movies-relative-to-folder.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0167`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
