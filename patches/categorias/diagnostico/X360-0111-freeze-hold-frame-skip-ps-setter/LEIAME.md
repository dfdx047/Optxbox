# X360-0111 — Freeze hold frame skip ps setter

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0111-freeze-hold-frame-skip-ps-setter.patch](./X360-0111-freeze-hold-frame-skip-ps-setter.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0111: com a imagem congelada o frame gravado nao muda (um swap que ainda chegue, de um
- frame ja submetido, trocava a referencia do autoteste a meio).
- 0111: a lista vem do app por rex_swordman_set_skip_ps (copiada com um mutex): ler a cvar
- string em cada draw enquanto a thread do app a troca era uma corrida de dados.
- 0111: troca a lista de pixel shaders saltados (thread do app).

**Arquivos alterados (2):** `src/graphics/command_processor.cpp`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DarkSoulsAndroid**: `patches/0111-freeze-hold-frame-skip-ps-setter.patch` (nº original `0111`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0111-freeze-hold-frame-skip-ps-setter.patch` (nº original `0111`, commit `39897ab`, 2026-10-21)
- **Dragon-Burst**: `patches/0111-freeze-hold-frame-skip-ps-setter.patch` (nº original `0111`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0056, X360-0105, X360-0106, X360-0109 (+51)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/command_processor.cpp:750; erro: src/graphics/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0056` (`gpu-startup-diagnostics`), `X360-0105` (`gpu-freeze-replay`), `X360-0106` (`freeze-replay-in-waits`), `X360-0109` (`freeze-record-flattened-frame`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`) (+46 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0111-freeze-hold-frame-skip-ps-setter/X360-0111-freeze-hold-frame-skip-ps-setter.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0111-freeze-hold-frame-skip-ps-setter/X360-0111-freeze-hold-frame-skip-ps-setter.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0111`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
