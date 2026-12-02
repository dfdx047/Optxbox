# X360-0218 — Freeze frame ib fix

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0218-freeze-frame-ib-fix.patch](./X360-0218-freeze-frame-ib-fix.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0058: bytes copiados, cursor das repeticoes (os indirect buffers repetem-se pela mesma ordem)
- e diagnostico (o 0056 nunca congelou no RG Cube, 17/10 14:09, sem linha nenhuma).
- 0058: pela ordem da gravacao (o mesmo endereco pode ter sido reusado no frame).

**Arquivos alterados (1):** `src/graphics/command_processor.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57) *(evidência: DragonFury/CHANGELOG.md#L405, DragonFury/docs/ESTADO.md#L965)*

## Jogos

não documentado

## De onde veio

- **DragonFury**: `patches/0058-freeze-frame-ib-fix.patch` (nº original `0058`, commit `108b5de`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/command_processor.cpp:141; erro: src/graphics/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0218-freeze-frame-ib-fix/X360-0218-freeze-frame-ib-fix.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
