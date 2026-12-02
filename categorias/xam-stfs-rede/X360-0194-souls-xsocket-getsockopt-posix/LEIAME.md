# X360-0194 — Souls xsocket getsockopt posix

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0194-souls-xsocket-getsockopt-posix.patch](./X360-0194-souls-xsocket-getsockopt-posix.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Xbox 360 envia inteiros de 4 bytes em big-endian; converte para host-endian.

**Arquivos alterados (4):** `include/rex/system/xsocket.h`, `src/system/xsocket.cpp`, `src/kernel/xam/xam_net.cpp`, `src/system/xmemory.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (DS1) *(refs: DarkSoulsAndroid/README.md#L293)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0194-souls-xsocket-getsockopt-posix.patch` (nº original `0194`, commit `40aaa52`, 2026-12-01)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0052, X360-0099, X360-0144`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/system/xsocket.cpp:30; erro: src/system/xsocket.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0052` (`posix-online-sockets`), `X360-0099` (`fixed-noreplace-fallback`), `X360-0144` (`xp-skip-already-watched-64-page-blocks-when-enabling-`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0194-souls-xsocket-getsockopt-posix/X360-0194-souls-xsocket-getsockopt-posix.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0194-souls-xsocket-getsockopt-posix/X360-0194-souls-xsocket-getsockopt-posix.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0194`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
