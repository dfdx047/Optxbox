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
| 0120 | 0 | teste de zero nos bits, máscaras da barreira do scratch, `sType` dos slots de cor sem uso, cache de pipelines pelo env do driver | XP `spirv_multiply_zero_test_on_bits`, 1554ba335, 41ffbbf0f | aplicado; o Turnip renderiza no RP5 (teste manual 21/10) | a levar | a levar |
| app | 0 | `TU_DEBUG=push_consts_per_stage` no Adreno 6xx; dica de UBWC no One UI / HyperOS | XenDroid `vulkan_instance.cc` | aplicado (`TurnipSupport.applyAutoEnv`) | a levar | a levar |
| 0121 | 1 | `vulkan_depth_clamp_without_depth` (padrão desligado) | XP 74d488123 (parte) | compilado; Turnip renderiza no RP5, frame time do Cube mais estável (manual 21/10) | a levar | a levar |
| 0122 | 1 | barreiras escrita-após-escrita nas texturas destino de resolve (os nossos `Dbz3Begin*Write` descartavam-nas) | XP b48e87ad1 (equivalente) | enviado | a levar | a levar |
| 0123 | 1 | fetch constants inválidos mantêm as componentes constantes 0/1 do swizzle (vistas nulas "ones") | XP 4bc9274d0 | enviado | a levar | a levar |
| 0124 | 1 | instruções kill escrevem 1.0/0.0 | XP 92254bc5a | enviado | a levar | a levar |
| 0125 | 1 | swizzle da ALU escalar quando a op vetorial usa a fonte 3 | XP 1b8a3f9c7 | enviado | a levar | a levar |
| 0126 | 1 | endereços de vertex fetch / índices / memexport mascarados para físicos | XP 6aa536428 | enviado | a levar | a levar |
| 0127 | 1 | offsets de destino de resolve tiled abaixo de 32 bpp | XP 1c4c3a6e7 | enviado | a levar | a levar |
| 0128 | 1 | traduções de shader publicadas só quando completas | XP 01d57d4ed | enviado | a levar | a levar |
| 0129 | 1 | scissor do guest limitado à área do framebuffer (device lost no Adreno) | correção da área de render do XP (equivalente) | enviado | a levar | a levar |
| 0130 | 1 | `VK_EXT_device_fault`: informação da falha no log ao perder o device | XP 4613b2cf7 | enviado | a levar | a levar |
| 0131–0137 | 1 | série de layouts de textura (página de mips, mips de array/volume, pitch de 96 bpp, limites 3D tiled, caudas de mips, strides de fatias) | XP 7c554153d…8073cdf4a | enviado | a levar | a levar |
| — | 1 | ficaram de fora: resolves signed/inteiros e A8 (precisam de bytecode dos shaders de resolve → lote 2), `texture_integer_num_format` (muito entrelaçado), `shared_memory_preserve_gpu_writes` (precisa de memória partilhada mapeada no host); resolves em texturas empilhadas já são seguros no nosso código | | | | |
| 0152 | 2 | untiling coalescido para texturas de 32/64 bits, profundidade e 10:11:11 (`vulkan_texture_load_coalesced`, ligado; saída idêntica num interpretador de SPIR-V) | XP AB6, 17abb793f | enviado (teste manual) | a levar | a levar |
| 0153 | 2 | texturas carregadas direto na imagem (`vulkan_texture_load_to_image_auto`: só Turnip Adreno 750+; desligado no Adreno 650 e no Mali) | XP | enviado | a levar | a levar |
| 0154 | 2 | sem geometry shaders para point sprites / quad lists no Qualcomm e no Turnip (`vulkan_avoid_geometry_shaders`, ligado) | XenDroid | enviado | a levar | a levar |
| 0155 | 2 | turbo da GPU pelo adrenotools, pedido de novo depois de pausas (`adrenotools_turbo`, desligado; `_reassert_seconds` 5) | XP | enviado | a levar | a levar |
| 0156 | 2 | expoente das texturas como specialization constant (SpecId 1040, ligado, exato); matemática relaxada em VS/PS (`spirv_vs/ps_relaxed_math`, 0) | XP | enviado | a levar | a levar |
| 0157 | 2 | submissões no meio do quadro e depois de drenar (`vulkan_mid_frame_submission_draws`, `vulkan_drained_submission_draws`, 0) | XP | enviado | a levar | a levar |
| 0158 | 2 | resolves signed/inteiros (`accurate_resolve_number_formats`, `resolve_copy_dest_number_packing`, desligados) e resolves A8 com o alfa (`resolve_a8_selects_alpha`, ligado) | XP 74d488123, 231e2265f | enviado | a levar | a levar |
| 0159 | 2 | render targets 7e3 como B10G11R11_UFLOAT (`render_target_7e3_as_r11g11b10`, desligado) | XP | enviado | a levar | a levar |
| 0160 | 2 | interpretador de shaders: formatos de vértice empacotados sem sinal nos seus offsets (o 0162 precisa) | XP febfe5904 | enviado | a levar | a levar |
| 0161 | 2 | pular transfers que um draw retangular sobrescreve (`skip_overwritten_transfers[_cutout]`, desligado) | XP | enviado | a levar | a levar |
| 0162 | 2 | passes 4x só de profundidade e simples desenhados na superfície 1x (`vulkan_depth_4x_as_1x`, `vulkan_samples_as_pixels_simple_ps`, desligados) | XP | enviado | a levar | a levar |
| 0163 | 2 | cenas MSAA 4x como 2x (`msaa_4x_as_2x`, desligado; a correção posterior d02120a8b do XP não foi portada) | XP 44b2f6fef | enviado | a levar | a levar |
| — | 2 | ferramentas de shader: `scripts/shaders/compile_shader_spirv.py` (glslang → spirv-opt -O → spirv-dis → header), fontes XESL em `src/graphics/shaders/`. As fontes do XP são de uma revisão mais nova do Xenia: não regenerar os nossos headers antigos a partir delas | | | | |
| 0138 | 3 | index buffer do DMA do guest ligado uma vez por submissão (`vulkan_bind_index_buffer_once`, ligado) | XP 916cfbe96 | compilado; Turnip renderiza no RP5, frame time do Cube mais estável (manual 21/10) | a levar | a levar |
| 0139 | 3 | descriptor sets de texturas reaproveitados por hash do conteúdo, também dentro do quadro (`vulkan_cache_texture_descriptors`, `vulkan_texture_descriptor_set_frame_reuse`, ligados) | XenDroid + XP e445ee4d9 | enviado | a levar | a levar |
| 0140 | 3 | escritas redundantes de fetch / bool-loop constants puladas (`vulkan_skip_redundant_fetch_constant_writes`, ligado — o primeiro a desligar se uma textura ficar velha) | XenDroid | enviado | a levar | a levar |
| 0141 | 3 | parâmetros e handles de samplers em cache entre draws (`vulkan_cache_sampler_parameters`, ligado) | XenDroid | enviado | a levar | a levar |
| 0142 | 3 | lookups de texturas memorizados (`texture_lookup_memo`, ligado) | XP 877396275 | enviado | a levar | a levar |
| 0143 | 3 | ponteiro de leitura do anel publicado a cada RB_BLKSZ dwords (`gpu_read_ptr_writeback_per_block`, ligado; desligado no replay do quadro congelado) | XP f8d56eec9 | enviado | a levar | a levar |
| 0144 | 3 | blocos de 64 páginas já vigiados pulados (`memory_watch_skip_watched_blocks`, ligado) | XP 04373481e (parte) | enviado | a levar | a levar |
| 0145 | 3 | polling de fences limitado à submissão esperada (`vulkan_bounded_fence_collection`, desligado) | XP f3fce5cfc | enviado | a levar | a levar |
| 0146 | 3 | backoff da re-checagem do WAIT_REG_MEM (`wait_reg_mem_backoff`, desligado; true + 200 µs por jogo) | XP 73f71a138, 8bcb5d248 | enviado | a levar | a levar |
| 0147 | 3 | timer queue bloqueia em vez de girar (Android); correção dos argumentos do `wait_for` no disruptorplus | XP eabef2178 | enviado | a levar | a levar |
| 0148 | 3 | dormir em sequências longas de `NtYieldExecution` (`guest_yield_sleep_us`, 0) | XP ff489e77a | enviado | a levar | a levar |
| 0149 | 3 | decoder XMA visita só os contextos ativos (`xma_worker_enabled_contexts_only`, ligado) | XP 163ea5d73 | enviado | a levar | a levar |
| 0150 | 3 | conversão XMA e 5.1→estéreo em NEON (`audio_neon_conversion`, ligado; idêntico bit a bit ao caminho escalar) | XP 5321f93c5 | enviado | a levar | a levar |
| 0151 | 3 | bomba de áudio fora do lock global | XP f2ce7eff3 | enviado | a levar | a levar |

## 4. Validação

Cada lote vai para o port e passa pelo loop de autoteste ([AUTOTESTE.md](AUTOTESTE.md)) no Adreno
(Turnip e driver da Qualcomm) e no Mali: build ok, mesma imagem de antes (ou corrigida), ms de GPU por
quadro, taxa de crash. Um lote que estraga a imagem em qualquer aparelho é bisseccionado pelos seus
interruptores antes de entrar o seguinte.
