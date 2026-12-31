# X360-0104 — Thread name race

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0104-thread-name-race.patch](./X360-0104-thread-name-race.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Project SwordMan: o nome pode ser mudado por duas threads ao mesmo tempo (a propria, ao
- arrancar, e o SetThreadName do jogo): um lock global para o name_.
- Set name immediately, if we have one. Project SwordMan: copia sob o thread_lock_ (o
- jogo da nome a thread logo depois de a criar, noutra thread: SetThreadName mexe no
- thread_name_ ao mesmo tempo e a copia sem lock libertava a string duas vezes - Scudo

**Arquivos alterados (2):** `src/core/threading_posix.cpp`, `src/system/xthread.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57)

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0104-thread-name-race.patch` (nº original `0104`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0104-thread-name-race.patch` (nº original `0104`, commit `192dcde`, 2026-10-20)
- **Dragon-Burst**: `patches/0104-thread-name-race.patch` (nº original `0104`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0104-thread-name-race/X360-0104-thread-name-race.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0104-thread-name-race/X360-0104-thread-name-race.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
