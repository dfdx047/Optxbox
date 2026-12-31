# X360-0485 — Android: corrigir abort em pthread_gettid_np no encerramento e deadlock de APC do guest

- **Categoria:** `android-base` (Base Android e Ciclo de Vida)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0206)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock.patch](./X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock.patch)

## O que corrige

Crash SIGABRT em pthread_gettid_np ao sair do jogo no Android e travamento por deadlock em APCs de threads guest.

**Arquivos alterados (2):** `src/audio/sdl/sdl_audio_driver.cpp`, `src/core/threading_posix.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0207-android-fix-exit-pthread_gettid_np-abort-guest-APC-d.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/android-base/X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock/X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock.patch
git apply <caminho-do-Optxbox>/patches/categorias/android-base/X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock/X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
