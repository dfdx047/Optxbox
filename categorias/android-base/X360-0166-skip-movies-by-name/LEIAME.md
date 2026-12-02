# X360-0166 — Skip movies by name

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0166-skip-movies-by-name.patch](./X360-0166-skip-movies-by-name.patch)

## O que corrige

**CVars definidas:** `swordman_skip_movies`

**Notas técnicas presentes no código do patch:**
- Project SwordMan (0166): pular os videos das logos. Cada abertura de um ficheiro de video
- (caminho com "movie") fica no log ("[movie] open ..."), e os que tiverem um dos textos de
- swordman_skip_movies no nome passam a "nao existe" (open e atributos): o jogo segue para o
- proximo video ou para o menu sem esperar.
- true = este video fica escondido do jogo.

**Arquivos alterados (1):** `src/kernel/xboxkrnl/xboxkrnl_io.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0166-skip-movies-by-name.patch` (nº original `0166`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0166-skip-movies-by-name.patch` (nº original `0166`, commit `4d27c3c`, 2026-10-23)
- **Dragon-Burst**: `patches/0166-skip-movies-by-name.patch` (nº original `0166`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0166-skip-movies-by-name/X360-0166-skip-movies-by-name.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0166-skip-movies-by-name/X360-0166-skip-movies-by-name.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_skip_movies`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
