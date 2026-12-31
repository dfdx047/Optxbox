# X360-0184 — SDK version from the SDK repository

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0184-sdk-version-own-repo.patch](./X360-0184-sdk-version-own-repo.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan 0184: SDK version from the SDK repository


> SwordMan 0184: SDK version from the SDK repository
> 
> rex_resolve_version ran git describe in CMAKE_SOURCE_DIR, the game project: once the game repository had a v1.0 tag
> the SDK floor (0.10) was "behind" it and configure failed. Describe the SDK's own repository instead.

**Arquivos alterados (1):** `CMakeLists.txt`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0184-sdk-version-own-repo.patch` (nº original `0184`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0184-sdk-version-own-repo.patch` (nº original `0184`, commit `a6aa75a`, 2026-10-27)
- **Dragon-Burst**: `patches/0184-sdk-version-own-repo.patch` (nº original `0184`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0184-sdk-version-own-repo/X360-0184-sdk-version-own-repo.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0184-sdk-version-own-repo/X360-0184-sdk-version-own-repo.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
