# X360-0191 — Zandatsu (12/11): XamContentCreate no log (info): o pacote que o jogo cria ou abre, o resultado e...

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0191-xam-content-create-log.patch](./X360-0191-xam-content-create-log.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (12/11): XamContentCreate no log (info): o pacote que o jogo cria ou abre, o resultado e a licenca.


> Zandatsu (12/11): XamContentCreate no log (info): o pacote que o jogo cria ou abre, o resultado e a licenca.
> Para ver os DLC importados pela launcher a montar.

**Arquivos alterados (1):** `src/kernel/xam/xam_content.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0191-xam-content-create-log.patch` (nº original `0191`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0191-xam-content-create-log.patch` (nº original `0191`, commit `003a3d6`, 2026-11-12)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0191-xam-content-create-log/X360-0191-xam-content-create-log.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0191-xam-content-create-log/X360-0191-xam-content-create-log.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
