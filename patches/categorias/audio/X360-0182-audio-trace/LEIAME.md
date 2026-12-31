# X360-0182 — audio_trace (desligada por defeito) para os sons que faltam (#3, #5: os dos inimigos nunca tocam).

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0182-audio-trace.patch](./X360-0182-audio-trace.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan 0182: audio_trace (desligada por defeito) para os sons que faltam (#3, #5: os dos inimigos nunca tocam).


> SwordMan 0182: audio_trace (desligada por defeito) para os sons que faltam (#3, #5: os dos inimigos nunca tocam).
> Cada open/atributos/leitura de um ficheiro de som (caminho com "sound", .bnk/.wem/.pck/.wsp/.wai e os .cpk) vai
> para o log com o caminho pedido, o real, o resultado (NAO ENCONTRADO em destaque) e as maiusculas/minusculas; nos
> .cpk, o ficheiro de dentro que foi lido (TOC lido no primeiro open). O resumo de 1 s do audio ganha os contadores
> do trace, que os hooks do jogo (src/mgr_audio_trace.cpp: bancos, eventos do Wwise) tambem enchem.

**CVars definidas:** `audio_trace`

**Arquivos alterados (4):** `include/rex/audio/audio_stats.h`, `src/audio/sdl/sdl_audio_driver.cpp`, `src/audio/xma_context.cpp`, `src/kernel/xboxkrnl/xboxkrnl_io.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: ProjectSwordMan/docs/DAY_2026-10-26.md#L313, ProjectSwordMan/docs/DAY_2026-10-26.md#L335)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/DAY_2026-10-26.md#L313, ProjectSwordMan/docs/DAY_2026-10-26.md#L335)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0182-audio-trace.patch` (nº original `0182`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0182-audio-trace.patch` (nº original `0182`, commit `fdea791`, 2026-10-27)
- **Dragon-Burst**: `patches/0182-audio-trace.patch` (nº original `0182`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0180, X360-0181, X360-0006, X360-0150, X360-0166 (+2)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/audio/audio_stats.h: Arquivo ou diretório inexistente; erro: falha no patch: src/audio/sdl/sdl_audio_driver.cpp:42`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0180` (`audio-stats-in-log`), `X360-0181` (`audio-watchdog-1s-stats`), `X360-0006` (`android-stereo-audio`), `X360-0150` (`xp-neon-xma-frame-conversion-and-5-1-to-stereo-fold-o`), `X360-0166` (`skip-movies-by-name`), `X360-0167` (`skip-movies-relative-to-folder`), `X360-0168` (`boot-fast-forward-until-title`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0182-audio-trace/X360-0182-audio-trace.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0182-audio-trace/X360-0182-audio-trace.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0182`).

## Como verificar

Verificar a presença e o efeito das CVars: `audio_trace`. Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
