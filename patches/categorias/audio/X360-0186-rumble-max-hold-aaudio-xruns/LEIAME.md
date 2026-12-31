# X360-0186 — rumble never holds on Android; AAudio xruns in the log.

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0186-rumble-max-hold-aaudio-xruns.patch](./X360-0186-rumble-max-hold-aaudio-xruns.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan 0186: rumble never holds on Android; AAudio xruns in the log.


> SwordMan 0186: rumble never holds on Android; AAudio xruns in the log.
> 
> Issues #8 and #28: the guest leaves ramps at a low nonzero value and SDL resent it every 2 s, so the motor never stopped
> (measured on the RP5, 01/11: amplitude 0.35 for over 8 s with nothing happening). Crackling with 0 underruns at the game's
> stream needs the driver's xrun count, now logged every 10 s when it changes.

**Arquivos alterados (3):** `src/input/sdl/sdl_input_driver.cpp`, `thirdparty/sdl3/src/audio/aaudio/SDL_aaudiofuncs.h`, `thirdparty/sdl3/src/audio/aaudio/SDL_aaudio.c`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650)

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0186-rumble-max-hold-aaudio-xruns.patch` (nº original `0186`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0186-rumble-max-hold-aaudio-xruns.patch` (nº original `0186`, commit `fbe3101`, 2026-11-02)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: thirdparty/sdl3/src/audio/aaudio/SDL_aaudiofuncs.h: Arquivo ou diretório inexistente; erro: thirdparty/sdl3/src/audio/aaudio/SDL_aaudio.c: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).
- **Requisito de submódulo:** modifica `thirdparty/sdl3/src/audio/aaudio/SDL_aaudio.c` e `SDL_aaudiofuncs.h`; exige o submódulo `thirdparty/sdl3` inicializado (não presente num clone sem submódulos).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0186-rumble-max-hold-aaudio-xruns/X360-0186-rumble-max-hold-aaudio-xruns.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
