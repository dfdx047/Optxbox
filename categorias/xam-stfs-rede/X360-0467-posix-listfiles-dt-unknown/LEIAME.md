# X360-0467 — POSIX ListFiles: usar S_ISDIR(st.st_mode) quando Android FUSE devolve DT_UNKNOWN (saves)

- **Categoria:** `xam-stfs-rede` (XAM, STFS, rede POSIX, saves e formatos de pacote)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0467-posix-listfiles-dt-unknown.patch](./X360-0467-posix-listfiles-dt-unknown.patch)

## O que corrige

**CVars / flags:** nenhuma

No armazenamento Android FUSE/sdcardfs (`/storage/emulated/0/Android/data/...`), `readdir()` pode devolver `ent->d_type == DT_UNKNOWN` para subdiretórios. Antes deste patch, `rex::filesystem::ListFiles()` testava apenas `ent->d_type == DT_DIR`, marcando pastas de save (ex.: `Game Data.dat/`) como arquivos e fazendo `ContentManager::ListContent()` retornar 0 saves.

O patch aproveita o `stat()` já chamado para cada entrada e verifica `stat_ok && S_ISDIR(st.st_mode)`, corrigindo a detecção de diretórios em qualquer filesystem POSIX/Android.

**Arquivos alterados:** `src/core/filesystem_posix.cpp`

## Onde funcionou

POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6), Xiaomi Mi A3 (SD665 / Adreno 610), AYN Odin 3 *(evidência: Dragon-Burst/CHANGELOG.md v0.2.3, commit 290c04d)*

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0198-posix-listfiles-dt-unknown.patch` (nº original `0198`, commit `290c04d`, 2026-12-25)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma (aplica de forma independente sobre `465f9ef`).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0467-posix-listfiles-dt-unknown/X360-0467-posix-listfiles-dt-unknown.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0467-posix-listfiles-dt-unknown/X360-0467-posix-listfiles-dt-unknown.patch
```

## Como verificar

Salvar um jogo em armazenamento Android FUSE (`/storage/emulated/0/Android/data/...`), reiniciar o app e confirmar que `ContentManager::ListContent()` lista e carrega o save corretamente.

## Status

`validado`

## Riscos

Baixo. Apenas usa `S_ISDIR(st.st_mode)` do `stat()` já executado para classificar diretórios.
