# X360-0488 — Áudio: cadenciar callbacks de áudio e ajustar prioridade (nice) da thread de mixagem

- **Categoria:** `audio` (Áudio (AAudio, SDL, XMA))
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0212)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0488-bonfire-audio-pace-callbacks-thread-nice.patch](./X360-0488-bonfire-audio-pace-callbacks-thread-nice.patch)

## O que corrige

Estalos, underruns ou atraso de áudio em aparelhos sob carga alta de CPU/GPU.

**Arquivos alterados (5):** `include/rex/audio/audio_driver.h`, `include/rex/audio/audio_system.h`, `include/rex/audio/sdl/sdl_audio_driver.h`, `src/audio/audio_system.cpp`, `src/audio/xma_decoder.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0213-bonfire-audio-pace-callbacks-thread-nice.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/audio/X360-0488-bonfire-audio-pace-callbacks-thread-nice/X360-0488-bonfire-audio-pace-callbacks-thread-nice.patch
git apply <caminho-do-Optxbox>/patches/categorias/audio/X360-0488-bonfire-audio-pace-callbacks-thread-nice/X360-0488-bonfire-audio-pace-callbacks-thread-nice.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
