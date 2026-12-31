# X360-0284 — filesystem: virtual mid-insert AFS table for model-swap overrides (ReXGlue 0.10.0)

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0284-dbz-budokai3-afs-virtual-mid-insert.patch](./X360-0284-dbz-budokai3-afs-virtual-mid-insert.patch)

## O que corrige

**Resumo documentado no patch:** filesystem: virtual mid-insert AFS table for model-swap overrides (ReXGlue 0.10.0)


> Exported as unified diff from DBZ-Budokai-3-HD-Collection/patches/rexglue-sdk against
> rexglue-sdk f5337cdc947ff6d4c4196737e2c807a48f2a1fc2 (v0.10.0).
> Implements AfsGetVirtualTable() and AfsTranslateOffset() so override bins larger than
> the original AFS slot to_read grow in-place without rebuilding the ~280 MB AFS archive.

**CVars definidas:** `dbz3_io_logging`, `dbz3_io_slow_ms`, `dbz3_runtime_build`, `dbz3_afs_append`, `dbz3_io_readahead`, `dbz3_io_readahead_kb`

**Arquivos alterados (6):** `include/rex/filesystem/afs.h`, `src/filesystem/afs.cpp`, `include/rex/filesystem/devices/host_path_entry.h`, `src/filesystem/devices/host_path_entry.cpp`, `src/filesystem/devices/host_path_file.cpp`, `src/filesystem/CMakeLists.txt`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DBZ-Budokai-3-HD-Collection/AGENTS.md#L99, DBZ-Budokai-3-HD-Collection/AGENTS.md#L125, DBZ-Budokai-3-HD-Collection/AGENTS.md#L586)*

## De onde veio

- **DBZ-Budokai-3-HD-Collection**: `patches/rexglue-sdk (overlay diff vs f5337cd)` (sem numeração, commit `overlay`, 2026-08-25)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f5337cd; diverge em 465f9ef)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/filesystem/devices/host_path_entry.h:53; erro: include/rex/filesystem/devices/host_path_entry.h: patch não se aplica`).
  - Standalone em `rexglue-sdk` 0.10.0 (`f5337cd`): **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0284-dbz-budokai3-afs-virtual-mid-insert/X360-0284-dbz-budokai3-afs-virtual-mid-insert.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_io_logging`, `dbz3_io_slow_ms`, `dbz3_runtime_build`, `dbz3_afs_append`, `dbz3_io_readahead`, `dbz3_io_readahead_kb`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
