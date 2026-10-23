# Lições do XenDroid e do XenDroid Plus

[English](../en/EMULATOR_LESSONS.md) · **Português (Brasil)**

O [XenDroid](https://github.com/rfandango/XenDroid) (Xenia Edge com JIT ARM64, última atualização
em 2026-08-20) e o fork dele com manutenção ativa, o [XenDroid Plus](https://github.com/phforner0/Xendroid-Plus)
(682 commits até 2026-10-20), são os emuladores de Xbox 360 mais maduros no Android. O backend de
GPU deles é o mesmo código Vulkan do Xenia que os nossos ports ReXGlue usam, então a maioria das
correções e otimizações de GPU deles vale diretamente para nós. Só o trabalho no JIT de CPU não vale
(o nosso código de CPU já é C++ nativo).

Lido em 2026-10-21. Caminhos: **XP** = `emulator-core/src/main/cpp/xenia/src/xenia` no XenDroid Plus;
**SDK** = `src/` do nosso fork do ReXGlue SDK. As medições são deles, quase todas num POCO F7
(Adreno 825, Turnip); só o estudo do Geometry Wars é de um Retroid Pocket 5 (Adreno 650); nada foi
medido no Mali. Tratar todo ganho como "a medir nos nossos aparelhos".

## Sumário

1. [Correção e estabilidade no Adreno / Turnip](#1-correção-e-estabilidade-no-adreno--turnip)
2. [Desempenho, por prioridade para um Adreno 650 / Mali-G57 limitado pela GPU](#2-desempenho-por-prioridade-para-um-adreno-650--mali-g57-limitado-pela-gpu)
3. [Processo e ferramentas](#3-processo-e-ferramentas)
4. [Referências externas](#4-referências-externas)
5. [Situação nos ports](#5-situação-nos-ports)

---

## 1. Correção e estabilidade no Adreno / Turnip

### 1.1 Ambiente do driver (definido antes de o driver carregar)

| Configuração | Onde | Corrige |
|---|---|---|
| `TU_DEBUG=push_consts_per_stage` quando `/sys/class/kgsl/kgsl-3d0/gpu_model` é Adreno 6xx | XenDroid `ui/vulkan/vulkan_instance.cc` | Corrida no envio de constantes compartilhadas no a6xx ("a650 4-squares", provada com WFI): os shaders leem constantes erradas ou zeros. |
| `TU_DEBUG=sysmem` (padrão nos dois forks até 2026-07) | mesmo | Esconde artefatos do GMEM e travamentos da GPU (EPROTO = "Protocol error" no kgsl). Caro; usar para diagnosticar. |
| `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` no One UI / HyperOS / MIUI (`ro.build.version.oneui`, `ro.mi.os.*`, `ro.miui.*`) | mesmo | Essas pilhas de framebuffer precisam da dica para o Turnip amostrar as imagens renderizadas. |
| Outras flags do `TU_DEBUG`, uma por execução: `noubwc` (texturas/RTs corrompidos), `nolrz`, `nomultipos` (polígonos esticados), `flushall,syncdraw` (achar o draw que trava) | app do XP `settings/TurnipFlags.kt` | Diagnóstico. |

### 1.2 Correções no backend

| Correção | Fonte | Nossa árvore |
|---|---|---|
| Teste de zero de `0 * x` nos bits do operando (`UMin(bits) == 0`) em vez de `min(|a|,|b|) == 0`: o Mesa transforma a forma em float em `fmulz`/`fmadz`, que o ir3 não compila → o shader aborta, o draw se perde | XP `spirv_shader_translator_alu.cc`, cvar `spirv_multiply_zero_test_on_bits` | SwordMan 0120 (`swordman_mul_zero_on_bits`, automático no Turnip) |
| Máscaras de stage/access do scratch buffer guardadas trocadas (barreira inválida) | xenia-edge 915532b8 / XP 1554ba335 | SwordMan 0120 |
| `sType` faltando nos slots de cor não usados do dynamic rendering | XP 41ffbbf0f | SwordMan 0120 |
| Cache de pipelines do driver chaveado pela identidade do driver **e** pelas flags do ir3 (binários velhos depois de mudar o `TU_DEBUG`) | XP `vulkan_pipeline_cache.cc` | SwordMan 0120 (sufixo do arquivo = hash de `TU_DEBUG`, `IR3_*`, `FD_DEV_FEATURES`) |
| `depth_float24_convert_in_pixel_shader=true`: a transferência de profundidade float24/32 faz o kgsl falhar (RP5 / Adreno 650 e Adreno 830) | XP/XenDroid `GAME_COMPAT.md` | a cvar existe; em teste |
| `vulkan_depth_unorm24=false` (caminho de profundidade float32, o que o driver da Qualcomm sempre usa) | GAME_COMPAT.md (Fable II) | `vulkan_disable_depth_unorm24` existe |
| Uniform buffers com offset dinâmico leem zeros no driver da **Qualcomm**; o Turnip lê bem | `vulkan_command_processor.cc` | não usamos — manter assim |
| Um retângulo de draw fora da área de render → `DEVICE_LOST` no Adreno | XP `vulkan_render_target_cache.cc` ~2763 | a verificar nos nossos caminhos de resolve direto |
| Log do `VK_EXT_device_fault` no `DEVICE_LOST` (endereços da falha); cabeçalhos de falha do kgsl legíveis com `adb shell dmesg` | XP `ui/vulkan/vulkan_device.cc` | a adicionar |
| Carregamento de texturas por storage image só no Adreno 750+ (Adreno mais antigos perdem a compressão com o uso STORAGE) | XP `vulkan_texture_cache.cc` 121–136 | bate com o nosso `dbz3_rit_textures_turnip=false` |

### 1.3 Bugs de emulação que parecem bugs de driver

| Sintoma | Causa / correção | Fonte |
|---|---|---|
| Menu azul liso, superfícies iluminadas pretas ou brancas | Resolves com sinal/inteiros empacotados como frações sem sinal: `accurate_resolve_number_formats`, `resolve_copy_dest_number_packing`, `texture_integer_num_format` | XP 74d488123 |
| Gradação de cor verde/roxa | Draws sem profundidade cortados fora de [0,1]: `vulkan_depth_clamp_without_depth` | XP `vulkan_pipeline_cache.cc` 80–90 |
| Algo "desenhado em azul" depois de escritas da CPU | Uma escrita da CPU sobre uma página escrita pela GPU reenvia RAM velha: `shared_memory_preserve_gpu_writes` | XP c7b0c49a1 |
| Desbotado, quase cinza | Resolve para uma textura empilhada/3D através de uma view 2D preenche só a camada 0 | XP f908b9751 |
| Vídeo invisível (Bink/CRI) | Uma fetch constant inválida precisa manter os componentes constantes 0/1 do swizzle (o nosso `TextureCache::RequestTextures` os zera) | XP 4bc9274d0 |
| Resultados de pixel kill | Os kills precisam retornar 1.0/0.0 | xenia-edge, XP 92254bc5a |

Também há correções do xenia-edge upstream que a nossa árvore não tem: mascarar endereços de
fetch/index/memexport para físicos (6aa536428), offsets de resolve em tiles abaixo de 32 bpp
(1c4c3a6e7), resolve A8 seleciona o alfa (231e2265f), a série de layout de texturas (7c554153d,
069a20779, 953ae78a2, e50a8b28a, 4c1ac973f, c94c2792b, 8073cdf4a), barreira depois de store dentro
do passe (b48e87ad1), publicação atômica da tradução de shaders (01d57d4ed).

### 1.4 Outros emuladores (Dolphin, Eden, PPSSPP), lidos em 2026-10-21

Nenhum tem uma correção para o Turnip ligada a texturas corrompidas, texturas de 8 bits ou storage
buffers; as entradas de Adreno deles são quase todas para o driver da **Qualcomm** (o Dolphin
classifica o Turnip como Mesa/Freedreno, então a lista de bugs da Qualcomm nunca vale para o Turnip).
O que serve:

- O Eden não usa timeline semaphores no Turnip (pool de fences + thread de espera) — o nosso código
  já usa só fences.
- PPSSPP: a auto-dependência de subpass (feedback do framebuffer) está quebrada em todos os Adreno,
  Turnip incluído.
- Pistas do nosso próprio código para as texturas em mosaico no Turnip a6xx: o caminho genérico de
  texturas cria imagens com `MUTABLE_FORMAT` + uma lista de 2 formatos (pares signed/unsigned); no
  a6xx isso decide a compressão UBWC. Testar `TU_DEBUG=noubwc`; se corrigir, tirar o flag mutável /
  a lista de formatos no Turnip ou usar uma imagem por sinal (o 0077 do Dragon Burst já fez isso para
  as 8888 RGBA/BGRA).
- Uploads lineares de 8 bits (vídeo CRI, `k_8`) vão buffer → `vkCmdCopyBufferToImage` com offsets
  arbitrários; se continuarem errados, alinhar pitch/offsets a 64 bytes.

### 1.5 ARMSX2 (PCSX2 para ARM64), lido em 2026-10-23

O ARMSX2 mantém um banco de bugs de driver (`GSGPUDriverProfile.cpp`, 35 regras por driver, versão,
modelo e SoC) e distribui drivers Vulkan próprios em pacotes AdrenoTools. O que serve para um
backend Vulkan vindo do Xenia:

- **Mali (driver da Arm), Vulkan:** dynamic rendering quebrado antes do r52, extended dynamic state
  antes do r44p1, primitive restart, push descriptors e layouts de feedback loop quebrados; G57 e
  MediaTek devolvem preto nas leituras em ordem de rasterização. O RG Cube usa o r40p0. O SwordMan
  0173 (`vulkan_driver_quirks`, ligado) desliga o dynamic rendering no Mali antes do r52.
- **Turnip:** abaixo do Mesa 26.2, D32S8 com discard trava a GPU. O D24FS8 do Xenos vira D32S8 e os
  shaders do MGR descartam pixels: confira a versão do Mesa do Turnip ao investigar DEVICE_LOST.
- **Guardar a cache de pipelines enquanto outras threads criam pipelines** crashava no Adreno e no
  Xclipse. SwordMan 0174: criar pega um lock partilhado, `vkGetPipelineCacheData` um exclusivo.
- **ADPF** (Android Performance Hint): as threads do jogo que mais trabalham ganham uma sessão com
  a meta de quadro e o tempo medido de cada quadro é reportado, para o governador não baixar o
  clock no meio da luta (SwordMan `AdpfHint.kt`).
- **Drivers:** `bmdhacks/malisx2` (Vulkan do Mesa para Mali Valhall/Bifrost sobre o kbase: G52,
  G57, G68, G77, G78, G615, G715) e `bmdhacks/armsx2-turnip`. Os dois são zips do AdrenoTools; a
  página de downloads do SwordMan lista-os (o MaliSX2 só em aparelhos que não são Adreno).
- Ainda não trazido: ler o alvo no próprio tile (`VK_EXT_rasterization_order_attachment_access`),
  que exige reescrever o caminho do EDRAM do Xenia; PGO (CPU) enquanto a GPU é o gargalo.

## 2. Desempenho, por prioridade para um Adreno 650 / Mali-G57 limitado pela GPU

| # | Otimização | Ganho deles | Nossa árvore |
|---|---|---|---|
| 1 | Untiling de texturas: loads coalescidos (`vulkan_texture_load_coalesced`) + loads direto na imagem (`vulkan_texture_load_to_image`) | untile −42 %; juntos +16 % fps a quente | falta (medir a parte direto na imagem no Mali: STORAGE pode desativar o AFBC) |
| 2 | Clock da GPU: chamar de novo `adrenotools_set_turbo` depois de cada retomada e a cada 5 s | depois de uma perda de foco, 48 → 101 ms/frame até reiniciar | nunca chamamos |
| 3 | Pular/cortar transferências de EDRAM quando o primeiro draw as sobrescreve (`skip_overwritten_transfers`); profundidade 4x e draws 4x simples na superfície 1x (`vulkan_depth_4x_as_1x`, `vulkan_samples_as_pixels_simple_ps`) | −1 a −2 ms; Crysis 3 −15 % GPU; Gears 3 passes 143 → 66 | parcial (`dbz3_clear_to_1x`) |
| 4 | Render targets 7e3 como `B10G11R11_UFLOAT` (`render_target_7e3_as_r11g11b10`) | −3,5 % GPU, resolves −2,7 ms | falta (RGBA16F) |
| 5 | MSAA 4x como 2x lógico (opção de qualidade) | −15 % GPU | falta — grande alavanca para o Mali |
| 6 | Matemática de shader mais leve: `spirv_texture_exp_adjust_specialization`, "0×x=0" relaxado no VS (e no PS por título) | −0,2 a −0,7 ms; passe principal do PS −5 a −7 % | falta |
| 7 | Alpha-to-coverage em hardware (`host_alpha_to_coverage`) | passe principal −7,5 % | falta (só se o jogo usa A2C) |
| 8 | Juntar faixas de tiling predicadas (`merge_tiling_bands`) | −1,1 ms | falta (só se `SET_BIN_SELECT` é usado) |
| 9 | Resolves diretos especializados por formato, 4 px/thread para fontes MSAA | −0,4 a −0,8 ms | parcial |
| 10 | Envio no meio do frame a cada 1300 draws; depois de a GPU esvaziar, a cada 100 draws × 16 | NFS 12,5 → 18,9 fps | falta |
| 11 | Evitar geometry shaders no Adreno (serializam o binning) | — | GS usado quando disponível |
| 12 | Thread de comandos da GPU: vincular o index buffer uma vez por envio, reuso de descriptor sets, memo da busca de texturas, polling de fences limitado (`vkGetFenceStatus` bloqueia no kgsl) | escritas de descritores 3530 → 951 /frame | falta |
| 13 | Runtime: fila de timers sem busy-spin (~19 % de um núcleo), `guest_yield_sleep_us=50` | threads do guest 460 → 270 % | falta |
| 14 | Áudio: percorrer só os contextos XMA ativos, `ConvertFrame`/downmix em NEON, fila adaptativa | 0,18 → 0,15 núcleo; menos falhas | falta |

Já na nossa árvore: variante de shader sem alpha test (o nosso `kEarlyHint` é mais forte), sinais
das texturas como constantes de especialização (`dbz3_spec_texture_signs`), LOD implícito
(`dbz3_tex_implicit_lod`), shaders de resolve enxutos, apresentação FIFO, uploads antecipados,
transição de resolve antecipada, resolve direto na textura.

Não servem para nós: `noearlypreamble` e VRS (Adreno 7xx+), trabalho no JIT de CPU, ADPF da thread
de comandos. Térmico: declarar o app como jogo, deixar o modo de desempenho sustentado desligado; um
perfil de aparelho que fixa os clocks mínimos da CPU enquanto a GPU é o gargalo só gera calor.
Geração de quadros: o LSFG-VK v2 é CC BY-NC-ND (inutilizável); o fork Android baseado no v1
(FrankBarretta) é MIT.

## 3. Processo e ferramentas

O que pode substituir ou acelerar o nosso ciclo de testes ([AUTOTESTE.md](AUTOTESTE.md)):

1. **A/B em tempo de execução com `setprop`**: a thread de comandos consulta as propriedades
   `debug.<app>.*` a cada 30 frames e sobrescreve cvars, registrando uma linha marcadora; os braços
   rodam `0 1 0 1 0 1` **numa única sessão de jogo** e um script recorta cada braço do log
   (XP `PollDebugPropertyOverrides`, `tools/forza_segstats.py`).
   Sem relançar por variante, e a alternância cancela a deriva térmica.
2. **Máquina de estados guiada pelo log no aparelho** em vez de entradas gravadas: avançar título →
   menu → no jogo → "cena parada" com grep no log (XP `tools/fh_auto.sh`).
3. **Proteções de validade**: esperar a GPU ficar abaixo de uma temperatura; só a segunda execução
   (pipelines compilados); o log precisa mostrar a chave aplicada; fixar o driver; marcar execuções
   com estado de energia suspeito. "Armadilhas de metodologia" do XP
   (`docs/gw-gpu-bottleneck-investigation.md §10`).
4. **Métricas estáveis**: fps apresentados pelo `dumpsys SurfaceFlinger --latency`; instruções por
   thread com `simpleperf stat` (repete dentro de ~1 % onde o tempo de CPU variava 1,6×).
5. **A/B de crashes**: N lançamentos por braço, taxa de crash e PC do guest (XP `tools/crash_ab.ps1`).
6. **Identidade do build** em todo resultado: commit base + hash do diff sujo (XP `tools/build-identity.sh`).
7. **Estatísticas de shaders offline**: traduzir os shaders do jogo no PC e compilá-los com o Turnip
   upstream no `drm-shim` do freedreno (sem GPU) para contar instruções/registradores por variante
   (XP `tools/ir3_offline/`), mais `spirv-val` no corpus. Uma contagem estática não é tempo de GPU.
8. **Dump de frame**: comparar a cópia na GPU de cada textura/vertex buffer de um frame com a memória
   do guest e gravar as duas quando diferem (XP `PollFrameDump`) — acha bugs de textura velha.
9. **Turnip instrumentado** com um amostrador de contadores do KGSL (`adb shell "echo 1 > /sys/class/kgsl/kgsl-3d0/perfcounter"`
   funciona sem root); capturas `.rd` decodificadas com `cffdump`; um registro de achados com
   execuções Estabelecidas / Refutadas / Inválidas.
10. **Tabela de quirks por título** `{title_id, cvar, value, note}` aplicada abaixo da config do usuário
    (XP `xenia/game_quirks.cc`) — um modelo para perfis por jogo.
11. **Gerenciador de drivers**: fontes de releases no GitHub (padrão K11MCH1/AdrenoToolsDrivers),
    pacotes por SHA-256, sugestão por família de Adreno, identidade do driver registrada por execução
    (XP `app/.../driver/`).
12. **Varreduras do upstream**: filtrar commits candidatos por área e `git apply --check`, veredito por
    commit (Port / Maybe / Have / N/A), lotes ordenados, um PR cada (XP `docs/varredura-upstream-2026-10-15.md`).

## 4. Referências externas

- Builds do Turnip: K11MCH1/AdrenoToolsDrivers, whitebelyash/AdrenoToolsDrivers, StevenMXZ,
  MrPurple666/purple-turnip; ferramentas do Mesa: `drm-shim`, `cffdump`, `crashdec`, `replay.c`.
- Emuladores: xenia-edge (has207), xenia-canary + game-patches, XeniOS, aX360e, X360 Mobile.
- Upscaling / geração de quadros: SGSR 1 (BSD-3), Lanczos-2, lsfg-vk-android (MIT, baseado no v1).

## 5. Situação nos ports

| Item | SwordMan | Dragon Fury | Dragon Burst |
|---|---|---|---|
| `push_consts_per_stage` no a6xx | automático (2026-10-21) | a portar | a portar |
| Dica de UBWC no One UI / HyperOS | automático | a portar | a portar |
| Buffer único de 512 MB para a memória do guest no Turnip a6xx | em teste (rodada 11) | chave manual (flag 1) | a verificar |
| Patch 0120 (teste de zero nos bits, máscaras de barreira, sType, chave do cache) | aplicado | a portar | a portar |
| `depth_float24_convert_in_pixel_shader` | em teste | — | — |
