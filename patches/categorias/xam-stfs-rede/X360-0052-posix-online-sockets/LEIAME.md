# X360-0052 — Posix online sockets

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0052-posix-online-sockets.patch](./X360-0052-posix-online-sockets.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (Android/POSIX): o codigo de rede do Burst Limit usa os nomes do
- Winsock para o ultimo erro e para o retorno de erro.
- Dragon Burst (Android/POSIX): o codigo de rede do Burst Limit usa os nomes do
- Winsock para o ultimo erro.

**Arquivos alterados (2):** `src/kernel/xam/xam_net.cpp`, `src/system/xsocket.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L179)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0051-posix-online-sockets.patch` (nº original `0051`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0051-posix-online-sockets.patch` (nº original `0051`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0051-posix-online-sockets.patch` (nº original `0051`, commit `cb17b08`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0052-posix-online-sockets/X360-0052-posix-online-sockets.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0052-posix-online-sockets/X360-0052-posix-online-sockets.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
