# Fusão do XenDroid Plus no nosso SDK

[English](../en/SDK_MERGE.md) · **Português (Brasil)**

Decisão de 2026-10-21: trazer para o nosso fork do SDK ReXGlue todas as correções e otimizações de GPU
do [XenDroid Plus](https://github.com/phforner0/Xendroid-Plus) que servem para recompilação
estática. Assim todo port começa com um backend de GPU pelo menos tão bom quanto o melhor emulador de
Xbox 360 no Android, mais o código de CPU nativo e o trabalho por jogo que só um port pode fazer (ver
[LICOES_EMULADORES.md](LICOES_EMULADORES.md)).

Este documento é o plano e o registro. Os patches ficam em
[`sdk-patches/xendroid-plus/`](../../sdk-patches/xendroid-plus/) deste repositório, para todos os
ports aplicarem a mesma série.

## Sumário

1. [Como a série funciona](#1-como-a-série-funciona)
2. [Ordem dos lotes](#2-ordem-dos-lotes)
3. [Registro](#3-registro)
4. [Validação](#4-validação)

---

## 1. Como a série funciona

- **Árvore de referência:** o SDK do Project SwordMan (patches base 0000–0119). A série do XenDroid
  Plus começa no **0120**, com os mesmos números em todos os ports, para achar uma correção pelo
  número em qualquer lugar.
- **Levar um patch para outro port** (Dragon Burst, Dragon Fury): copiar o arquivo para o `patches/`
  dele e rodar o `apply-sdk-patches.sh`. Se não aplicar (as árvores diferem perto dos 0100–0119 do
  SwordMan), refazer o patch sobre a árvore desse port, manter o número com um sufixo (`0121b-...`)
  e anotar no registro.
- **Toda mudança de comportamento tem um interruptor** (cvar ou env), com o padrão do XenDroid Plus
  salvo se os nossos aparelhos mediram outra coisa. Correções que o upstream fez incondicionais
  ficam incondicionais.
- **Cada mensagem de commit cita** o commit do XenDroid Plus / xenia-edge de origem.
- Bytecode de shaders: o nosso SDK traz SPIR-V pré-compilado (`src/graphics/shaders/vulkan_spirv/*.h`).
  Mudanças em shaders são compiladas com o `glslangValidator` construído a partir do
  `thirdparty/glslang` do SDK.

## 2. Ordem dos lotes

A ordem segue o [roteiro](ROTEIRO.md): imagem certa primeiro, depois velocidade, depois ferramentas.

| Lote | Conteúdo | Por que nesta ordem |
|---|---|---|
| 0 | Essenciais do Turnip: `push_consts_per_stage` no a6xx, dica de UBWC, teste de zero nos bits (`fmadz` do ir3), máscaras da barreira, `sType`, chave da cache de pipelines | o RP5 não tinha imagem no Turnip |
| 1 | Correção: resolves signed/inteiros, depth clamp sem profundidade, preservar escritas da GPU, resolves em texturas empilhadas, swizzle do fetch vazio, kills, máscaras de endereço físico, offsets de resolve tiled, resolves A8, barreira após store no passe, publicação atômica de shaders, limite da área de render, `VK_EXT_device_fault`, série de layouts de textura | cores erradas / preto / device lost |
| 2 | Desempenho de GPU: untiling coalescido + carga direto na imagem, pular transfers + 4x como 1x, 7e3 como R11G11B10, MSAA 4x como 2x, matemática dos shaders, divisão das submissões, reafirmar o turbo, sem GS no Adreno | a GPU é o gargalo nos dois aparelhos de teste |
| 3 | CPU: index buffer por submissão, reuso de descritores, memo de lookup, cache de viewport, ponteiro do anel, vigilância de páginas, fences sem bloquear, re-checagem de espera; timer queue, sleep no yield; XMA, áudio NEON, lock do áudio | thread de comandos da GPU ~26 %, áudio |
| 4 | Ferramentas: interruptores em tempo real por `setprop` com marcadores no log, frame dump | A/B mais rápido (sem reabrir o jogo por variante) |

## 3. Registro

| Patch | Lote | Conteúdo | Origem | SwordMan | Dragon Burst | Dragon Fury |
|---|---|---|---|---|---|---|
| 0120 | 0 | teste de zero nos bits, máscaras da barreira do scratch, `sType` dos slots de cor sem uso, cache de pipelines pelo env do driver | XP `spirv_multiply_zero_test_on_bits`, 1554ba335, 41ffbbf0f | aplicado, build ok (rodada 11) | a levar | a levar |
| app | 0 | `TU_DEBUG=push_consts_per_stage` no Adreno 6xx; dica de UBWC no One UI / HyperOS | XenDroid `vulkan_instance.cc` | aplicado (`TurnipSupport.applyAutoEnv`) | a levar | a levar |
| 0121+ | 1 | série de correções | ver lote 1 | em andamento | — | — |
| — | 3 | série de CPU | ver lote 3 | em andamento | — | — |

## 4. Validação

Cada lote vai para o port e passa pelo loop de autoteste ([AUTOTESTE.md](AUTOTESTE.md)) no Adreno
(Turnip e driver da Qualcomm) e no Mali: build ok, mesma imagem de antes (ou corrigida), ms de GPU por
quadro, taxa de crash. Um lote que estraga a imagem em qualquer aparelho é bisseccionado pelos seus
interruptores antes de entrar o seguinte.
