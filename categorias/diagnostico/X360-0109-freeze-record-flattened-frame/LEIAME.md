# X360-0109 — Freeze record flattened frame

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0109-freeze-record-flattened-frame.patch](./X360-0109-freeze-record-flattened-frame.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `swordman_freeze_replay`: Project SwordMan: com o jogo pausado no VdSwap, repete o ultimo frame (imagem congelada que segue as cvars ao vivo; autoteste do render)

**Notas técnicas presentes no código do patch:**
- 0109: frame gravado "achatado" (pacotes do anel e dos buffers indiretos copiados em ordem,
- os INDIRECT_BUFFER expandidos), para repetir mesmo quando o swap vem de um buffer indireto
- (MGR). Grava com swordman_freeze_record ou swordman_freeze_replay ligados.
- 0109: copia o pacote acabado de executar (de from_offset ate a posicao do leitor, com a volta
- do anel) para o frame em curso; no XE_SWAP o frame passa a ser o "ultimo completo".

**Arquivos alterados (2):** `include/rex/graphics/command_processor.h`, `src/graphics/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0109-freeze-record-flattened-frame.patch` (nº original `0109`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0109-freeze-record-flattened-frame.patch` (nº original `0109`, commit `410a51f`, 2026-10-20)
- **Dragon-Burst**: `patches/0109-freeze-record-flattened-frame.patch` (nº original `0109`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0056, X360-0105, X360-0106`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/command_processor.h:276; erro: include/rex/graphics/command_processor.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0056` (`gpu-startup-diagnostics`), `X360-0105` (`gpu-freeze-replay`), `X360-0106` (`freeze-replay-in-waits`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0109-freeze-record-flattened-frame/X360-0109-freeze-record-flattened-frame.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0109-freeze-record-flattened-frame/X360-0109-freeze-record-flattened-frame.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0109`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_freeze_record`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
