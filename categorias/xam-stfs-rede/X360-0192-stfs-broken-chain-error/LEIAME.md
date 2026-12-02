# X360-0192 — Zandatsu (12/11): pacote STFS danificado (tabela de hash ilegivel, ou proximo bloco fora do pacot...

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0192-stfs-broken-chain-error.patch](./X360-0192-stfs-broken-chain-error.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (12/11): pacote STFS danificado (tabela de hash ilegivel, ou proximo bloco fora do pacote) devolve erro


> Zandatsu (12/11): pacote STFS danificado (tabela de hash ilegivel, ou proximo bloco fora do pacote) devolve erro
> em vez de seguir um ponteiro nulo. O DLC "Wolf's Side Story" de um RAR com 202 blocos estragados derrubava o jogo em
> todos os arranques.

**Arquivos alterados (1):** `src/filesystem/devices/stfs_container_device.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Mini (SD8 Gen 2 / Adreno 740); Drivers: Turnip T30, Driver Qualcomm do sistema *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L36)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L36)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0192-stfs-broken-chain-error.patch` (nº original `0192`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0192-stfs-broken-chain-error.patch` (nº original `0192`, commit `bff9b6e`, 2026-11-12)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0192-stfs-broken-chain-error/X360-0192-stfs-broken-chain-error.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0192-stfs-broken-chain-error/X360-0192-stfs-broken-chain-error.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
