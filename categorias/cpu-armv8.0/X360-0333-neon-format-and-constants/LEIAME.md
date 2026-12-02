# X360-0333 — Zandatsu (22/11, Fase 3A NEON): vetoriza em ARM64 NEON:

- **Categoria:** `cpu-armv8.0` (CPU ARMv8.0 / NEON / PPC / Huge Pages)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0333-neon-format-and-constants.patch](./X360-0333-neon-format-and-constants.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (22/11, Fase 3A NEON): vetoriza em ARM64 NEON:


> Zandatsu (22/11, Fase 3A NEON): vetoriza em ARM64 NEON:
> - SwapEndian (8in16, 8in32, 16in32) e ConvertTexels (R5G6B5, R5G5B5A1, R4G4B4A4, Depth24) em render/format.cpp;
> - byteswap + sanitizacao +-inf -> +-FLT_MAX (renut/0041) no upload de constantes de shader em render/draw.cpp.

**Arquivos alterados (2):** `app/src/renut_engine/gpu/render/format.cpp`, `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0049-neon-format-and-constants.patch` (nº original `0049`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0049-neon-format-and-constants.patch` (nº original `0049`, commit `cc0b3a7`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/format.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0333-neon-format-and-constants/X360-0333-neon-format-and-constants.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/cpu-armv8.0/X360-0333-neon-format-and-constants/X360-0333-neon-format-and-constants.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0049`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Mudanças de arquitetura (`-march`), atomics/locks ou estado de ponto flutuante (FTZ) impactam estabilidade e desempenho global em todas as threads do guest.
