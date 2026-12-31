# Índice por Sintoma Visível (`POR-SINTOMA.md`)

> Use este índice para ir direto do **problema observado em tela ou nos logs** até os patches existentes na biblioteca.
> Nenhum sintoma ou efeito foi inventado: todas as entradas refletem o conteúdo real dos patches e a documentação dos repositórios de origem.

## Sumário Rápido

1. [Tela preta, céu preto, imagem cortada ou crash em GPUs ARM Mali / PanVK](#tela-preta-ceu-preto-imagem-cortada-ou-crash-em-gpus-arm-mali-panvk)
2. [Texturas pretas, HUD ausente ou `VK_ERROR_DEVICE_LOST` no Adreno 6xx / 7xx com Mesa Turnip](#texturas-pretas-hud-ausente-ou-vkerrordevicelost-no-adreno-6xx-7xx-com-mesa-turnip)
3. [Crash ou erro ao trocar driver Vulkan / driver Qualcomm importado / cache de pipelines](#crash-ou-erro-ao-trocar-driver-vulkan-driver-qualcomm-importado-cache-de-pipelines)
4. [Gargalo na fila Vulkan (`VkQueue` / `vkQueuePresentKHR`), engasgos (hitches) e compilação de pipelines](#gargalo-na-fila-vulkan-vkqueue-vkqueuepresentkhr-engasgos-hitches-e-compilacao-de-pipelines)
5. [Frame Generation e Interpolação de Quadros (ZeroFG v1.1.0/v1.3.0, FSR 3.1, LSFG 3.1, 120 Hz)](#frame-generation-e-interpolacao-de-quadros-zerofg-v110v130-fsr-31-lsfg-31-120-hz)
6. [Limitador de FPS, VSync, pacing irregular (33/50/67 ms), cutscenes travando ou jogo preso a 20 FPS](#limitador-de-fps-vsync-pacing-irregular-335067-ms-cutscenes-travando-ou-jogo-preso-a-20-fps)
7. [Estalos de áudio, underruns / xruns no AAudio, música sumindo ou vozes XMA cortando](#estalos-de-audio-underruns-xruns-no-aaudio-musica-sumindo-ou-vozes-xma-cortando)
8. [Crash `SIGILL` em CPUs ARMv8.0-a (ex.: SD665 / Mi A3), FTZ e otimizações de CPU/NEON](#crash-sigill-em-cpus-armv80-a-ex-sd665-mi-a3-ftz-e-otimizacoes-de-cpuneon)
9. [Crash ou congelamento ao voltar do segundo plano (background / superfície Android)](#crash-ou-congelamento-ao-voltar-do-segundo-plano-background-superficie-android)
10. [Alto uso de CPU em esperas (polling / mutex / semáforos / MMIO)](#alto-uso-de-cpu-em-esperas-polling-mutex-semaforos-mmio)
11. [Gargalo de GPU em resolves, render targets, MSAA e largura de banda de memória (EDRAM)](#gargalo-de-gpu-em-resolves-render-targets-msaa-e-largura-de-banda-de-memoria-edram)
12. [Controles, toque, vibração presa e teclado virtual Android](#controles-toque-vibracao-presa-e-teclado-virtual-android)
13. [Falhas de XAM, STFS (DLC danificado), rede POSIX, AFS e descompressão XMem](#falhas-de-xam-stfs-dlc-danificado-rede-posix-afs-e-descompressao-xmem)
14. [Pulos de proporção em widescreen/ultrawide e emendas em menus 2D](#pulos-de-proporcao-em-widescreenultrawide-e-emendas-em-menus-2d)
15. [Erros de compilação/codegen (funções faltantes, `bctr`, ponteiros em dados, `vpkd3d128`)](#erros-de-compilacaocodegen-funcoes-faltantes-bctr-ponteiros-em-dados-vpkd3d128)
16. [Diagnóstico, telemetria, captura de frames e investigação de `VK_ERROR_DEVICE_LOST`](#diagnostico-telemetria-captura-de-frames-e-investigacao-de-vkerrordevicelost)

## Tela preta, céu preto, imagem cortada ou crash em GPUs ARM Mali / PanVK

Erros específicos de drivers Mali (vertex stores, shader features opcionais, `0 × inf = NaN` no céu/nevoeiro da Mali-G615, scissor/cutoff em Mali-G710/G720, dynamic rendering, ASTC/AFRC, compilação paralela de pipelines, geometry shaders de point sprites e robustez com ZeroFG).

**Total de patches relacionados:** 31

- [X360-0037 — mali no vertex stores](categorias/mali/X360-0037-mali-no-vertex-stores/LEIAME.md) (`mali`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0038 — mali optional features](categorias/mali/X360-0038-mali-optional-features/LEIAME.md) (`mali`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0102 — mali empty fs depth only](categorias/mali/X360-0102-mali-empty-fs-depth-only/LEIAME.md) (`mali`, `validado`, base 465f9ef: `depende de X360-0036, X360-0009, X360-0011, X360-0025, `)
- [X360-0103 — mali skip crashing vertex shaders](categorias/mali/X360-0103-mali-skip-crashing-vertex-shaders/LEIAME.md) (`mali`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0173 — driver quirks mali dynamic rendering](categorias/mali/X360-0173-driver-quirks-mali-dynamic-rendering/LEIAME.md) (`mali`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0221 — resolve draw depth mali default](categorias/mali/X360-0221-resolve-draw-depth-mali-default/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0304 — SwordMan (Android): Renut na Mali (RG Cube, Mali-G57 r40).](categorias/mali/X360-0304-mali-bc-decode-and-compact-descriptor-sets/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0313 — Zandatsu (01/11, issues #13 e #23): viewport e scissor repetidos dentro de cada passe de ren...](categorias/vulkan/X360-0313-plume-state-inside-render-pass/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0314 — Zandatsu (02/11, issues #2, #13 e #23): saida para a tela numa lista de comandos propria nas...](categorias/performance/X360-0314-present-own-command-list/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0315 — Zandatsu (02/11, minimapa nas Mali de tres digitos): o dump de um frame passa a dizer o scis...](categorias/diagnostico/X360-0315-frame-dump-scissor/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0316 — Zandatsu (02/11, issues #2 e #36): nas Mali de tres digitos cada troca de scissor abre outro...](categorias/mali/X360-0316-mali-scissor-pass-widescreen-flash/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0317 — Zandatsu (02/11, correcao do renut/0030): o envio de texturas do overlay na saida em lista p...](categorias/performance/X360-0317-own-present-list-overlay-uploads/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0318 — Zandatsu (03/11, issues #17, #22, #24, #29, #38 e #39): o pipeline em compilacao fica regist...](categorias/performance/X360-0318-compile-guard-serial-pipelines/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0319 — Zandatsu (03/11, issues #16, #20 e #40): o log do Renut diz o driver Vulkan por extenso (nom...](categorias/diagnostico/X360-0319-log-vulkan-driver-version/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0320 — Zandatsu (03/11, minimapa da POCO X7 Pro, Mali-G720): com o 0032 (renderArea = scissor exato...](categorias/mali/X360-0320-mali-scissor-area-modes/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0325 — Zandatsu (Android): ceu preto nas Mali-G615 (issues #24 e #35), 12/11 no POCO X6 Pro.](categorias/mali/X360-0325-finite-shader-constants/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0332 — Zandatsu (22/11): swordman_renut_scissor_pass so parte o render pass quando o scissor recort...](categorias/mali/X360-0332-mali-scissor-pass-only-subrect/LEIAME.md) (`mali`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0334 — Zandatsu (22/11, Fase 4A Mali): transcodifica texturas BC1 (DXT1) direto para ASTC 4x4 LDR n...](categorias/mali/X360-0334-mali-bc1-to-astc/LEIAME.md) (`mali`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0335 — Zandatsu (22/11, Fase 4B Mali): ativa AFRC (VK_EXT_image_compression_control) nos render tar...](categorias/mali/X360-0335-mali-afrc-compression-control/LEIAME.md) (`mali`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0336 — Zandatsu (Android, Mali Phase 5A): FP16 half-precision FSR 1 RCAS (FSR_RCAS_H) matching EASU...](categorias/performance/X360-0336-fsr-rcas-fp16/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0338 — Zandatsu (Android, Phase 5B): Mali-G720/G1-Ultra cut-off and scissor fixes (issue #78):](categorias/mali/X360-0338-mali-cutoff-and-scissor-fixes/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0339 — Zandatsu (Android, Phase 5B+): serialize vkCreateGraphicsPipelines by default on Mali/Immort...](categorias/mali/X360-0339-mali-serial-pipelines-auto/LEIAME.md) (`mali`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0340 — Zandatsu (Android, Mali Phase 5B++): compact vertex shader outputs from 29 (Location 0..28,...](categorias/mali/X360-0340-mali-compact-vertex-outputs/LEIAME.md) (`mali`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0341 — Zandatsu (Android, Mali Phase 5B+++): read SharedConstants from dynamic UBO (set 7, remapped...](categorias/vulkan/X360-0341-point-sprite-gs-ubo/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0343 — Zandatsu (Android, Phase 5D): fix Ultrawide Save/Pause menu 20% unfiltered seam and auto-ena...](categorias/vulkan/X360-0343-widescreen-menu-seam-and-afrc-auto/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0345 — Zandatsu (Android, Phase 5D++): skip point_sprite_gs on Mali GPUs (vendor 0x13B5) only.](categorias/mali/X360-0345-mali-no-point-sprite-gs/LEIAME.md) (`mali`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0353 — fix mali robustness zerofg cutscene pacing](categorias/frame-gen/X360-0353-fix-mali-robustness-zerofg-cutscene-pacing/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0376 — rect lists on cpu mali](categorias/mali/X360-0376-rect-lists-on-cpu-mali/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0396 — Dragon Blast (2026-11-19): Zandatsu's renut/0032 (Mali parts only, without MGR's widescreen...](categorias/mali/X360-0396-mali-scissor-pass/LEIAME.md) (`mali`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0411 — diff -ruN a/include/rex/graphics/vulkan/fh1_native_executor.h b/include/rex/graphics/vulkan/...](categorias/mali/X360-0411-shiftglue-rth-0015-fast-mali-depth-transfers/LEIAME.md) (`mali`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0469 — Renut: layout mesclado de 4 descriptor sets em qualquer GPU não-Turnip com maxBoundDescriptorSets < 5 (Mali-G52/G57)](categorias/mali/X360-0469-mali-four-descriptor-sets/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)

## Texturas pretas, HUD ausente ou `VK_ERROR_DEVICE_LOST` no Adreno 6xx / 7xx com Mesa Turnip

Workarounds e correções para Turnip (Adreno 650/610/7xx/8xx): carga de texturas na CPU, buffer único de 512 MB, resolves escrevendo na memória, modo seguro A6xx, preambles, bindless invalidate, restauração de registradores RB em preempção no A7xx e otimizações de 30 FPS no Adreno.

**Total de patches relacionados:** 34

- [X360-0025 — rb2 fixes turnip switches](categorias/adreno-turnip/X360-0025-rb2-fixes-turnip-switches/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0078 — no rit textures on turnip](categorias/adreno-turnip/X360-0078-no-rit-textures-on-turnip/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0011, X360-0018, X360-0019, X360-0020, `)
- [X360-0115 — turnip no skip memory](categorias/adreno-turnip/X360-0115-turnip-no-skip-memory/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0120 — xendroid plus turnip fixes](categorias/adreno-turnip/X360-0120-xendroid-plus-turnip-fixes/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0027, X360-0036, X360-0064, X360-0090, `)
- [X360-0153 — xp load textures straight into the image turnip adren](categorias/adreno-turnip/X360-0153-xp-load-textures-straight-into-the-image-turnip/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0021, X360-0029, X360-0039, X360-0050, `)
- [X360-0155 — xp optional adrenotools gpu turbo requested again aft](categorias/adreno-turnip/X360-0155-xp-optional-adrenotools-gpu-turbo-requested-agai/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0164 — adrenotools set turbo returns void](categorias/adreno-turnip/X360-0164-adrenotools-set-turbo-returns-void/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0010, X360-0155`)
- [X360-0171 — turnip rit textures without format list](categorias/adreno-turnip/X360-0171-turnip-rit-textures-without-format-list/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0011, X360-0018, X360-0019, X360-0020, `)
- [X360-0172 — turnip rit textures with signed view](categorias/adreno-turnip/X360-0172-turnip-rit-textures-with-signed-view/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0011, X360-0018, X360-0019, X360-0020, `)
- [X360-0198 — souls adreno 30fps optimizations](categorias/adreno-turnip/X360-0198-souls-adreno-30fps-optimizations/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0213 — lifecycle turnip fx render area](categorias/adreno-turnip/X360-0213-lifecycle-turnip-fx-render-area/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0225 — turnip a6xx safe gpulog](categorias/adreno-turnip/X360-0225-turnip-a6xx-safe-gpulog/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0226 — turnip a6xx bc stencil export](categorias/adreno-turnip/X360-0226-turnip-a6xx-bc-stencil-export/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0227 — turnip a6xx texture signs](categorias/adreno-turnip/X360-0227-turnip-a6xx-texture-signs/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0229 — turnip a6xx cpu texture load](categorias/adreno-turnip/X360-0229-turnip-a6xx-cpu-texture-load/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0230 — turnip a6xx no isam compute](categorias/adreno-turnip/X360-0230-turnip-a6xx-no-isam-compute/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0231 — turnip a6xx gpu path log](categorias/adreno-turnip/X360-0231-turnip-a6xx-gpu-path-log/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0232 — turnip a6xx resolve writes memory](categorias/adreno-turnip/X360-0232-turnip-a6xx-resolve-writes-memory/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0233 — revert turnip no isam](categorias/adreno-turnip/X360-0233-revert-turnip-no-isam/LEIAME.md) (`adreno-turnip`, `obsoleto`, base 465f9ef: `precisa de ajuste (em 0.10.0 f5337cd depende de X360-02`)
- [X360-0234 — turnip a6xx sysmem relax](categorias/adreno-turnip/X360-0234-turnip-a6xx-sysmem-relax/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0235 — turnip a6xx resolve memory cvar](categorias/adreno-turnip/X360-0235-turnip-a6xx-resolve-memory-cvar/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0305 — SwordMan (Android): Renut no RP5 (Adreno 650), 26/10.](categorias/adreno-turnip/X360-0305-rp5-1080p-mips-shadows/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0312 — Zandatsu (01/11, logs 30/10): driver Qualcomm no Adreno 7xx Gen 3/8xx com menos de 8 descrip...](categorias/adreno-turnip/X360-0312-qualcomm-compact-descriptor-sets/LEIAME.md) (`adreno-turnip`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0361 — Burst Limit (28/10, tarde): o Renut no driver da Qualcomm do Adreno 650, sem Turnip (4 descr...](categorias/adreno-turnip/X360-0361-qualcomm-driver-four-descriptor-sets/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0371 — Dragon Burst renut 0119: the Qualcomm driver gets the compact draw layout when it reports 5-...](categorias/adreno-turnip/X360-0371-qualcomm-driver-compact-sets/LEIAME.md) (`adreno-turnip`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0412 — feat(ui): load custom vulkan drivers and gpu turbo through](categorias/adreno-turnip/X360-0412-shiftglue-android-adrenotools-custom-vulkan-gpu/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0420 — fix(android): load imported qualcomm drivers under unique](categorias/adreno-turnip/X360-0420-shiftglue-android-qualcomm-drivers-unique-soname/LEIAME.md) (`adreno-turnip`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0432 — perf(android): compile turnip shaders without preambles](categorias/adreno-turnip/X360-0432-shiftglue-turnip-compile-shaders-without-preambl/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0437 — fix(vulkan): skip sparse shared memory on turnip](categorias/adreno-turnip/X360-0437-shiftglue-vulkan-skip-sparse-shared-memory-turni/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0438 — perf(vulkan): skip later tiles early and use sparse memory on](categorias/adreno-turnip/X360-0438-shiftglue-vulkan-skip-tiles-sparse-memory-adreno/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0440 — fix(vulkan): write pixel textures into sets on adreno](categorias/adreno-turnip/X360-0440-shiftglue-vulkan-write-pixel-textures-sets-adren/LEIAME.md) (`adreno-turnip`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0445 — tu: Fix bindless descriptor invalidate sequence](categorias/adreno-turnip/X360-0445-tu-fix-bindless-descriptor-invalidate/LEIAME.md) (`adreno-turnip`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0446 — tu: TU_DEBUG=oldbindlessinv switch, and a bindless](categorias/adreno-turnip/X360-0446-tu-cb-start-bindless-invalidate/LEIAME.md) (`adreno-turnip`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0447 — tu: restore the a7xx RB clear/buffer/CCU registers when](categorias/adreno-turnip/X360-0447-tu-a7xx-restore-rb-regs-on-preempt/LEIAME.md) (`adreno-turnip`, `experimental`, base 465f9ef: `precisa de ajuste`)

## Crash ou erro ao trocar driver Vulkan / driver Qualcomm importado / cache de pipelines

Carregamento via `libadrenotools`, renomeação de SONAMEs únicos para pacotes Qualcomm importados, cache de pipelines isolado por driver, lock ao salvar pipeline cache, leitura persistente e preflight de driver.

**Total de patches relacionados:** 18

- [X360-0009 — vulkan driver pipeline cache](categorias/vulkan/X360-0009-vulkan-driver-pipeline-cache/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0010 — custom vulkan driver](categorias/android-base/X360-0010-custom-vulkan-driver/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0077 — keep depth to color per driver cache](categorias/vulkan/X360-0077-keep-depth-to-color-per-driver-cache/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `depende de X360-0029, X360-0030, X360-0031, X360-0033, `)
- [X360-0155 — xp optional adrenotools gpu turbo requested again aft](categorias/adreno-turnip/X360-0155-xp-optional-adrenotools-gpu-turbo-requested-agai/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0164 — adrenotools set turbo returns void](categorias/adreno-turnip/X360-0164-adrenotools-set-turbo-returns-void/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0010, X360-0155`)
- [X360-0173 — driver quirks mali dynamic rendering](categorias/mali/X360-0173-driver-quirks-mali-dynamic-rendering/LEIAME.md) (`mali`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0174 — pipeline cache save lock](categorias/vulkan/X360-0174-pipeline-cache-save-lock/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `depende de X360-0009, X360-0011, X360-0025, X360-0036, `)
- [X360-0215 — rt direct switches driver cache](categorias/performance/X360-0215-rt-direct-switches-driver-cache/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0246 — android app provided vulkan loader](categorias/android-base/X360-0246-android-app-provided-vulkan-loader/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0247 — vulkan persistent pipeline cache and storage read fix](categorias/vulkan/X360-0247-vulkan-persistent-pipeline-cache-and-storage-rea/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0290 — plume android vulkan driver](categorias/android-base/X360-0290-plume-android-vulkan-driver/LEIAME.md) (`android-base`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0319 — Zandatsu (03/11, issues #16, #20 e #40): o log do Renut diz o driver Vulkan por extenso (nom...](categorias/diagnostico/X360-0319-log-vulkan-driver-version/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0402 — shiftglue fh4droid z driver preflight](categorias/android-base/X360-0402-shiftglue-fh4droid-z-driver-preflight/LEIAME.md) (`android-base`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0412 — feat(ui): load custom vulkan drivers and gpu turbo through](categorias/adreno-turnip/X360-0412-shiftglue-android-adrenotools-custom-vulkan-gpu/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0413 — feat(android): choose the recommended gpu driver by default](categorias/android-base/X360-0413-shiftglue-android-choose-recommended-gpu-driver/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0420 — fix(android): load imported qualcomm drivers under unique](categorias/adreno-turnip/X360-0420-shiftglue-android-qualcomm-drivers-unique-soname/LEIAME.md) (`adreno-turnip`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0439 — perf(vulkan): create stored android pipelines from the driver](categorias/performance/X360-0439-shiftglue-vulkan-stored-android-pipelines-driver/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0474 — Android 14+ W^X (libgame.so somente leitura), detecção de fallback silencioso do Turnip e fallback de SoC por placa](categorias/android-base/X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `precisa de ajuste`)

## Gargalo na fila Vulkan (`VkQueue` / `vkQueuePresentKHR`), engasgos (hitches) e compilação de pipelines

Instrumentação de contenção do lock da fila Vulkan (WIP 0199), compilação assíncrona sem drenar submissões, comando separado de present, serialização segura de pipelines, hitch diagnostics e pre-alocação de memória de texturas.

**Total de patches relacionados:** 13

- [X360-0011 — vulkan hitch diagnostics](categorias/diagnostico/X360-0011-vulkan-hitch-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0009`)
- [X360-0145 — xp optionally bound fence polling to the awaited subm](categorias/performance/X360-0145-xp-optionally-bound-fence-polling-to-the-awaited/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0157 — xp optional mid frame and after drain submissions](categorias/performance/X360-0157-xp-optional-mid-frame-and-after-drain-submission/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0034, X360-0035, X360-0138, X360-0139, `)
- [X360-0187 — Vulkan async pipelines no longer drained and awaited at every submission.](categorias/performance/X360-0187-vulkan-async-pipelines-no-submission-wait/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0009, X360-0011, X360-0025, X360-0036, `)
- [X360-0199 — WIP 0199: Vulkan queue lock timing (NOT built or tested yet)](categorias/diagnostico/X360-0199-dsa-0199-wip-vulkan-queue-lock-timing/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001..X360-0198 (checkpoint b769fa4)`)
- [X360-0240 — presenter keep swapchain pipeline](categorias/vulkan/X360-0240-presenter-keep-swapchain-pipeline/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0250 — vulkan completion queries upload ahead pacing diagnostics](categorias/diagnostico/X360-0250-vulkan-completion-queries-upload-ahead-pacing-di/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0251 — completion stamp fix volatile pages swap cap pacing](categorias/performance/X360-0251-completion-stamp-fix-volatile-pages-swap-cap-pac/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0314 — Zandatsu (02/11, issues #2, #13 e #23): saida para a tela numa lista de comandos propria nas...](categorias/performance/X360-0314-present-own-command-list/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0317 — Zandatsu (02/11, correcao do renut/0030): o envio de texturas do overlay na saida em lista p...](categorias/performance/X360-0317-own-present-list-overlay-uploads/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0318 — Zandatsu (03/11, issues #17, #22, #24, #29, #38 e #39): o pipeline em compilacao fica regist...](categorias/performance/X360-0318-compile-guard-serial-pipelines/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0433 — perf(vulkan): allocate android texture memory at startup](categorias/performance/X360-0433-shiftglue-vulkan-allocate-android-texture-memory/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0436 — fix(vulkan): read the pipeline's pending flag before its](categorias/vulkan/X360-0436-shiftglue-vulkan-pipeline-pending-flag-order/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)

## Frame Generation e Interpolação de Quadros (ZeroFG v1.1.0/v1.3.0, FSR 3.1, LSFG 3.1, 120 Hz)

Integração de ZeroFG no Renut/Plume (Vulkan 1.3 + sync2 + correção Mali/cutscenes), interpolação 60→120 Hz no Vulkan presenter, voto de refresh rate, FSR 3.1 e LSFG 3.1 no ShiftGlue (incluindo exclusão do HUD e suporte HDR).

**Total de patches relacionados:** 14

- [X360-0093 — frame interpolation](categorias/frame-gen/X360-0093-frame-interpolation/LEIAME.md) (`frame-gen`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0253 — frame generation display refresh vote](categorias/frame-gen/X360-0253-frame-generation-display-refresh-vote/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0262 — live settings spin windows fg factor event signal](categorias/frame-gen/X360-0262-live-settings-spin-windows-fg-factor-event-signa/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0269 — fg static pixels pixel vectors](categorias/frame-gen/X360-0269-fg-static-pixels-pixel-vectors/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0271 — display vsync lock presenter pacing fg wait](categorias/frame-gen/X360-0271-display-vsync-lock-presenter-pacing-fg-wait/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0309 — SwordMan (Android): 120 FPS interpolado no passe final do Renut, 27/10.](categorias/frame-gen/X360-0309-renut-frame-interpolation-120/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0350 — Zandatsu (Android, Phase 6): negotiate Vulkan 1.3 + synchronization2 + subgroup properties i...](categorias/frame-gen/X360-0350-plume-vulkan13-sync2-for-zerofg/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0351 — Zandatsu (Android, Phase 6): integrate ZeroFG v1.1.0 (ReallyZero / Zero) into Renut present.](categorias/frame-gen/X360-0351-renut-zerofg-framegen/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0353 — fix mali robustness zerofg cutscene pacing](categorias/frame-gen/X360-0353-fix-mali-robustness-zerofg-cutscene-pacing/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0379 — Dragon Fury renut/0206: dbz3_frame_interpolation_display_hz also sets the display rate for R...](categorias/frame-gen/X360-0379-interpolation-display-rate-override/LEIAME.md) (`frame-gen`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0424 — feat(ui): generate frames with fsr 3.1 in the vulkan](categorias/frame-gen/X360-0424-shiftglue-fsr31-frame-generation-vulkan-presente/LEIAME.md) (`frame-gen`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0425 — feat(ui): keep the hud out of frame generation and allow hdr](categorias/frame-gen/X360-0425-shiftglue-keep-hud-out-of-frame-generation-hdr/LEIAME.md) (`frame-gen`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0427 — feat(ui): run lsfg 3.1 frame generation from the player's dll](categorias/frame-gen/X360-0427-shiftglue-lsfg31-frame-generation-dll/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0471 — Renut / Plume: ZeroFG v1.3.0 (ReallyZero/Zero) com guarda de preempção Adreno 8xx/Turnip e fix sync_fd Mali](categorias/frame-gen/X360-0471-zerofg-v130-and-turnip-a8xx-guard/LEIAME.md) (`frame-gen`, `validado`, base 465f9ef: `precisa de ajuste`)

## Limitador de FPS, VSync, pacing irregular (33/50/67 ms), cutscenes travando ou jogo preso a 20 FPS

Frameskip 30 FPS, sincronização de vblank com display (`AChoreographer`, `VK_GOOGLE_display_timing`, `VK_PRESENT_MODE_MAILBOX_KHR`), pacing seguindo taxa do jogo, envio de tempo de GPU real para ADPF (evitando governador preso em 265 MHz / 20 FPS), vblank hold/grid e boot fast-forward.

**Total de patches relacionados:** 19

- [X360-0024 — frameskip 30fps](categorias/performance/X360-0024-frameskip-30fps/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0168 — boot fast forward until title](categorias/performance/X360-0168-boot-fast-forward-until-title/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0166, X360-0167`)
- [X360-0200 — presenter: even frame pacing with VSync, guest vblank locked](categorias/performance/X360-0200-burstlimit-presenter-even-frame-pacing-vsync-dis/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0250 — vulkan completion queries upload ahead pacing diagnostics](categorias/diagnostico/X360-0250-vulkan-completion-queries-upload-ahead-pacing-di/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0251 — completion stamp fix volatile pages swap cap pacing](categorias/performance/X360-0251-completion-stamp-fix-volatile-pages-swap-cap-pac/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0252 — vblank grid delivery shadow skip frame columns](categorias/performance/X360-0252-vblank-grid-delivery-shadow-skip-frame-columns/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0268 — vblank hold](categorias/performance/X360-0268-vblank-hold/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0271 — display vsync lock presenter pacing fg wait](categorias/frame-gen/X360-0271-display-vsync-lock-presenter-pacing-fg-wait/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0307 — SwordMan (Android): limite de 30 FPS no Renut, 27/10.](categorias/performance/X360-0307-renut-frameskip-30fps/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0322 — Zandatsu (12/11): "Pular as logos" volta a funcionar no Renut. O MGR conta as logos por fram...](categorias/performance/X360-0322-boot-fast-forward-no-pacing/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0324 — Zandatsu (Android): renut_vsync = false usa MAILBOX quando nao ha IMMEDIATE (o Android so da...](categorias/performance/X360-0324-plume-mailbox-when-vsync-off/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0326 — Zandatsu (Android): banjo_display_sync no Android com o AChoreographer (12/11, POCO X6 Pro).](categorias/performance/X360-0326-display-sync-android-choreographer/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0327 — Zandatsu (Android): hora de exibicao de cada quadro com VK_GOOGLE_display_timing (12/11, POC...](categorias/performance/X360-0327-present-timing-google-display-timing/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0328 — Zandatsu (Android): o intervalo de apresentacao que o MGR pede vai para o log a cada mudanca...](categorias/diagnostico/X360-0328-pacing-log-interval/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0329 — Zandatsu (Android): tempo de GPU do Renut exportado para o ADPF da app (swordman_renut_gpu_s...](categorias/performance/X360-0329-gpu-time-for-adpf/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0337 — Zandatsu (Android, Phase 5B): default swordman_present_timing = 0 to prevent cutscene slow-m...](categorias/performance/X360-0337-cutscene-present-timing-default-off/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0353 — fix mali robustness zerofg cutscene pacing](categorias/frame-gen/X360-0353-fix-mali-robustness-zerofg-cutscene-pacing/LEIAME.md) (`frame-gen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0369 — Dragon Burst renut 0117: the Swap pacing follows the frame rate the game asked for](categorias/performance/X360-0369-renut-pacing-follows-frame-rate/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0475 — Renut Glue: remover duplo pacing VBlank, liberar afinidade big.LITTLE, handshake 2 ms e turbo KGSL genérico no Turnip](categorias/performance/X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)

## Estalos de áudio, underruns / xruns no AAudio, música sumindo ou vozes XMA cortando

Saída estéreo forçada / downmix 5.1→2.0 em NEON, correção da cauda de onda XMA (`xma-wave-tail`), callbacks de 10 ms, AAudio xruns, retirada da bomba de áudio do lock global, watchdog e rastreamento de áudio.

**Total de patches relacionados:** 12

- [X360-0006 — android stereo audio](categorias/audio/X360-0006-android-stereo-audio/LEIAME.md) (`audio`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0149 — xp visit only the enabled xma contexts in the decoder](categorias/audio/X360-0149-xp-visit-only-the-enabled-xma-contexts-in-the-de/LEIAME.md) (`audio`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0150 — xp neon xma frame conversion and 5 1 to stereo fold o](categorias/audio/X360-0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-f/LEIAME.md) (`audio`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0151 — xp keep the audio pump off the global lock](categorias/audio/X360-0151-xp-keep-the-audio-pump-off-the-global-lock/LEIAME.md) (`audio`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0180 — Project SwordMan: contadores do audio no log (issues #3 e #5, o som some em lutas). Por clie...](categorias/audio/X360-0180-audio-stats-in-log/LEIAME.md) (`audio`, `validado`, base 465f9ef: `depende de X360-0151, X360-0006, X360-0150, X360-0014, `)
- [X360-0181 — Project SwordMan: o som que some (issues #3, #5, #8, #9, #11). Uma linha de audio por segund...](categorias/audio/X360-0181-audio-watchdog-1s-stats/LEIAME.md) (`audio`, `validado`, base 465f9ef: `depende de X360-0180, X360-0006, X360-0150, X360-0014, `)
- [X360-0182 — audio_trace (desligada por defeito) para os sons que faltam (#3, #5: os dos inimigos nunca t...](categorias/audio/X360-0182-audio-trace/LEIAME.md) (`audio`, `validado`, base 465f9ef: `depende de X360-0180, X360-0181, X360-0006, X360-0150, `)
- [X360-0183 — XMA waves came out one frame short; Wwise voices never ended](categorias/audio/X360-0183-xma-wave-tail/LEIAME.md) (`audio`, `validado`, base 465f9ef: `depende de X360-0180, X360-0181, X360-0182, X360-0149, `)
- [X360-0186 — rumble never holds on Android; AAudio xruns in the log.](categorias/audio/X360-0186-rumble-max-hold-aaudio-xruns/LEIAME.md) (`audio`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0273 — audio force stereo dump speaker config](categorias/audio/X360-0273-audio-force-stereo-dump-speaker-config/LEIAME.md) (`audio`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0422 — perf(audio): open android output in stereo with 10 ms](categorias/audio/X360-0422-shiftglue-audio-android-stereo-10ms-callbacks/LEIAME.md) (`audio`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0462 — Dragon Fury (2026-11-02): Gateway on Android: PS2 voices, ADX, music and effects through AAu...](categorias/audio/X360-0462-dragonfury-gateway-android-audio-usa-discs/LEIAME.md) (`audio`, `experimental`, base 465f9ef: `precisa de ajuste`)

## Crash `SIGILL` em CPUs ARMv8.0-a (ex.: SD665 / Mi A3), FTZ e otimizações de CPU/NEON

Variável `-march` para builds ARMv8.0-a (evitando `SIGILL` em instruções LSE `ldadd`), limpeza de Flush-to-Zero (FTZ) em threads do guest, switch do lock global PPC, conversões NEON e 2 MiB huge pages para código do jogo.

**Total de patches relacionados:** 6

- [X360-0190 — Zandatsu (12/11, POCO X6 Pro): swordman_ppc_global_lock = false tira o mutex global das zona...](categorias/cpu-armv8.0/X360-0190-ppc-global-lock-switch/LEIAME.md) (`cpu-armv8.0`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0280 — android march variable](categorias/cpu-armv8.0/X360-0280-android-march-variable/LEIAME.md) (`cpu-armv8.0`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0333 — Zandatsu (22/11, Fase 3A NEON): vetoriza em ARM64 NEON:](categorias/cpu-armv8.0/X360-0333-neon-format-and-constants/LEIAME.md) (`cpu-armv8.0`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0426 — perf(core): back linux game code with 2 MiB pages](categorias/cpu-armv8.0/X360-0426-shiftglue-linux-game-code-2mib-huge-pages/LEIAME.md) (`cpu-armv8.0`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0429 — fix(ppc): clear flush-to-zero host code leaves on guest](categorias/cpu-armv8.0/X360-0429-shiftglue-ppc-clear-flush-to-zero-guest-threads/LEIAME.md) (`cpu-armv8.0`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0468 — SDK CMake: respeitar REXGLUE_OUTPUT_DIR para isolar libs estáticas ARMv8.2 e ARMv8.0](categorias/cpu-armv8.0/X360-0468-sdk-respect-output-dir/LEIAME.md) (`cpu-armv8.0`, `validado`, base 465f9ef: `aplica limpo`)

## Crash ou congelamento ao voltar do segundo plano (background / superfície Android)

Pausa virtual da GPU, destruição/recriação segura da superfície/janela nativa após background, espera alertável sem busy-loop, watchdog de UI e bloqueio limpo do loop de eventos SDL no Android.

**Total de patches relacionados:** 15

- [X360-0013 — virtual gpu pause](categorias/android-base/X360-0013-virtual-gpu-pause/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0181 — Project SwordMan: o som que some (issues #3, #5, #8, #9, #11). Uma linha de audio por segund...](categorias/audio/X360-0181-audio-watchdog-1s-stats/LEIAME.md) (`audio`, `validado`, base 465f9ef: `depende de X360-0180, X360-0006, X360-0150, X360-0014, `)
- [X360-0204 — guest waits for the app while it is in the background](categorias/android-base/X360-0204-background-wait/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `depende de X360-0001, X360-0056, X360-0105, X360-0106, `)
- [X360-0206 — the presenter gets the new Android surface after the background (from DBZ3-Android 0049)](categorias/android-base/X360-0206-android-surface-after-background/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `depende de X360-0002, X360-0049`)
- [X360-0208 — the UI watchdog is quiet while the app is off screen](categorias/diagnostico/X360-0208-ui-watchdog-background/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0209 — off screen, a guest wait that times out waits for the app](categorias/android-base/X360-0209-background-wait-after-timeout/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0210 — off screen, an alertable wait stops between its 1 ms slices](categorias/android-base/X360-0210-background-alertable-slices/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0211 — the UI thread no longer spins in SDL_WaitEvent on Android](categorias/android-base/X360-0211-android-ui-loop-no-poll-sentinel/LEIAME.md) (`android-base`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0275 — background pause android surface lifecycle](categorias/android-base/X360-0275-background-pause-android-surface-lifecycle/LEIAME.md) (`android-base`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0278 — ui loop blocks on android](categorias/android-base/X360-0278-ui-loop-blocks-on-android/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0292 — android new window after background](categorias/android-base/X360-0292-android-new-window-after-background/LEIAME.md) (`android-base`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0367 — render thread background](categorias/android-base/X360-0367-render-thread-background/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0421 — fix(ui): stop the android ui thread spinning in sdl_waitevent](categorias/android-base/X360-0421-shiftglue-android-ui-thread-no-sdl-waitevent-spi/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0453 — dragon burst android pause point](categorias/android-base/X360-0453-dragon-burst-android-pause-point/LEIAME.md) (`android-base`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0465 — Dragon Burst game 0008: the wait for the GPU stops while the app is in the background](categorias/android-base/X360-0465-dragon-burst-gpu-wait-background/LEIAME.md) (`android-base`, `experimental`, base 465f9ef: `precisa de ajuste`)

## Alto uso de CPU em esperas (polling / mutex / semáforos / MMIO)

Eliminação de polling em `WaitMultiple` / `TimerQueue` / `NtYieldExecution` / `WaitRegMem`, fast path de falhas MMIO, despertar apenas threads necessárias em semáforos, spin configurável em critical sections e afinidade para núcleos prime.

**Total de patches relacionados:** 19

- [X360-0007 — waitmultiple no polling](categorias/performance/X360-0007-waitmultiple-no-polling/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0004`)
- [X360-0008 — mmio fault fast path](categorias/performance/X360-0008-mmio-fault-fast-path/LEIAME.md) (`performance`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0012 — alloc and multiwait fast paths](categorias/performance/X360-0012-alloc-and-multiwait-fast-paths/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0002, X360-0004, X360-0007`)
- [X360-0055 — pulse event registered waits](categorias/performance/X360-0055-pulse-event-registered-waits/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0004, X360-0007, X360-0012`)
- [X360-0057 — kernel wait diagnostics](categorias/diagnostico/X360-0057-kernel-wait-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0056`)
- [X360-0058 — auto reset event handoff](categorias/performance/X360-0058-auto-reset-event-handoff/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0004, X360-0007, X360-0012, X360-0055`)
- [X360-0147 — xp block the timer queue thread instead of spinning o](categorias/performance/X360-0147-xp-block-the-timer-queue-thread-instead-of-spinn/LEIAME.md) (`performance`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0148 — xp optionally sleep through long ntyieldexecution spi](categorias/performance/X360-0148-xp-optionally-sleep-through-long-ntyieldexecutio/LEIAME.md) (`performance`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0177 — critical section spin cvar](categorias/performance/X360-0177-critical-section-spin-cvar/LEIAME.md) (`performance`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0188 — Zandatsu (12/11, POCO X6 Pro): o semaforo acorda so quantos o contador deixa entrar (notify_...](categorias/performance/X360-0188-semaphore-wake-only-needed/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0004, X360-0007, X360-0012, X360-0055, `)
- [X360-0189 — Zandatsu (12/11, POCO X6 Pro): sinais sem futex quando ninguem dorme no evento/semaforo, e e...](categorias/performance/X360-0189-wait-spin-and-skip-idle-wakes/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0004, X360-0007, X360-0012, X360-0055, `)
- [X360-0205 — the online transport's timer waits instead of polling every 1 ms](categorias/performance/X360-0205-transport-timer-wait/LEIAME.md) (`performance`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0243 — kernel wait poll backoff](categorias/performance/X360-0243-kernel-wait-poll-backoff/LEIAME.md) (`performance`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0251 — completion stamp fix volatile pages swap cap pacing](categorias/performance/X360-0251-completion-stamp-fix-volatile-pages-swap-cap-pac/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0263 — regmem wait sleep window](categorias/performance/X360-0263-regmem-wait-sleep-window/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0266 — volatile demote option](categorias/performance/X360-0266-volatile-demote-option/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0270 — volatile compare outside global lock](categorias/performance/X360-0270-volatile-compare-outside-global-lock/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0414 — fix(android): deliver queued apcs to their thread](categorias/android-base/X360-0414-shiftglue-android-deliver-queued-apcs/LEIAME.md) (`android-base`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0416 — perf(android): pin the gpu command decoder to the prime](categorias/performance/X360-0416-shiftglue-android-pin-gpu-decoder-prime-cluster/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)

## Gargalo de GPU em resolves, render targets, MSAA e largura de banda de memória (EDRAM)

Resolve direto para textura, `rt-direct` (sem transferências desnecessárias), elisão de restauros e transferências sobrescritas, `clear-to-1x`, `skip-msaa-prepass`, `render-into-texture`, upload hoisting, FP16 relaxed precision, `tight-render-area`, resolução abaixo de 1x e upscalers FSR1 / CAS / SGSR1.

**Total de patches relacionados:** 57

- [X360-0016 — android fsr1 cas](categorias/vulkan/X360-0016-android-fsr1-cas/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0021 — direct resolve to texture](categorias/performance/X360-0021-direct-resolve-to-texture/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0018, X360-0019, X360-0009, X360-0011, `)
- [X360-0022 — direct resolve skip memory](categorias/performance/X360-0022-direct-resolve-skip-memory/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0018, X360-0019, X360-0021, X360-0009, `)
- [X360-0029 — rt direct depth resolve](categorias/performance/X360-0029-rt-direct-depth-resolve/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0009, X360-0011, `)
- [X360-0030 — rt direct keep msaa clear transfer](categorias/performance/X360-0030-rt-direct-keep-msaa-clear-transfer/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0029`)
- [X360-0031 — rt direct transfer log](categorias/diagnostico/X360-0031-rt-direct-transfer-log/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0029, X360-0030`)
- [X360-0033 — rt direct elide restores](categorias/performance/X360-0033-rt-direct-elide-restores/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0029, X360-0030, X360-0031, X360-0001, `)
- [X360-0034 — hoist uploads restore whitelist](categorias/performance/X360-0034-hoist-uploads-restore-whitelist/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0029, X360-0030, X360-0033, X360-0018, `)
- [X360-0041 — skip msaa prepass](categorias/performance/X360-0041-skip-msaa-prepass/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0042 — clear to 1x](categorias/performance/X360-0042-clear-to-1x/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0043 — clear to 1x viewport](categorias/performance/X360-0043-clear-to-1x-viewport/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0046 — skip depth restore](categorias/performance/X360-0046-skip-depth-restore/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0060 — bl clear to 1x](categorias/performance/X360-0060-bl-clear-to-1x/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0072 — render into texture](categorias/performance/X360-0072-render-into-texture/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0073 — selftest switches rit diagnostics](categorias/diagnostico/X360-0073-selftest-switches-rit-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0074 — rit bgra rt direct switches](categorias/performance/X360-0074-rit-bgra-rt-direct-switches/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0075 — rit non storage textures](categorias/performance/X360-0075-rit-non-storage-textures/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0021, X360-0029, X360-0039, X360-0050, `)
- [X360-0076 — rt direct keep kinds](categorias/performance/X360-0076-rt-direct-keep-kinds/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0029, X360-0030, X360-0031, X360-0033, `)
- [X360-0078 — no rit textures on turnip](categorias/adreno-turnip/X360-0078-no-rit-textures-on-turnip/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0011, X360-0018, X360-0019, X360-0020, `)
- [X360-0079 — rit render pass dc pairs mask robust](categorias/performance/X360-0079-rit-render-pass-dc-pairs-mask-robust/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0087 — glow chain rit stale](categorias/performance/X360-0087-glow-chain-rit-stale/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0009, X360-0011, X360-0018, X360-0019, `)
- [X360-0090 — vulkan below 1x](categorias/vulkan/X360-0090-vulkan-below-1x/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `depende de X360-0027, X360-0036, X360-0064, X360-0021, `)
- [X360-0092 — native steps below 1x](categorias/vulkan/X360-0092-native-steps-below-1x/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0095 — below 1x no present no composite](categorias/vulkan/X360-0095-below-1x-no-present-no-composite/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0097 — rit ban reasons and serve](categorias/diagnostico/X360-0097-rit-ban-reasons-and-serve/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0114 — ps fp16 relaxed precision](categorias/performance/X360-0114-ps-fp16-relaxed-precision/LEIAME.md) (`performance`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0116 — fp16 keep overflow prone math](categorias/performance/X360-0116-fp16-keep-overflow-prone-math/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0114`)
- [X360-0161 — xp skip the ownership transfers a rectangle draw over](categorias/performance/X360-0161-xp-skip-the-ownership-transfers-a-rectangle-draw/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0029, X360-0030, X360-0033, X360-0034, `)
- [X360-0163 — xp optional 4x msaa scenes drawn and resolved as 2x](categorias/performance/X360-0163-xp-optional-4x-msaa-scenes-drawn-and-resolved-as/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0034, X360-0035, X360-0138, X360-0139, `)
- [X360-0170 — rit signature includes sampled textures](categorias/performance/X360-0170-rit-signature-includes-sampled-textures/LEIAME.md) (`performance`, `validado`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0171 — turnip rit textures without format list](categorias/adreno-turnip/X360-0171-turnip-rit-textures-without-format-list/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0011, X360-0018, X360-0019, X360-0020, `)
- [X360-0172 — turnip rit textures with signed view](categorias/adreno-turnip/X360-0172-turnip-rit-textures-with-signed-view/LEIAME.md) (`adreno-turnip`, `validado`, base 465f9ef: `depende de X360-0011, X360-0018, X360-0019, X360-0020, `)
- [X360-0193 — Zandatsu (Phase 5C): allow "sgsr" (Qualcomm SGSR1 Edge Direction, renut/0058) in present_eff...](categorias/vulkan/X360-0193-present-effect-allow-sgsr/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0197 — souls tight render area and pass profiler](categorias/diagnostico/X360-0197-souls-tight-render-area-and-pass-profiler/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0215 — rt direct switches driver cache](categorias/performance/X360-0215-rt-direct-switches-driver-cache/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0216 — render into texture hot reload](categorias/performance/X360-0216-render-into-texture-hot-reload/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0241 — vulkan pass diagnostics upload hoisting msaa off](categorias/diagnostico/X360-0241-vulkan-pass-diagnostics-upload-hoisting-msaa-off/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0245 — vulkan texture load hoisting](categorias/performance/X360-0245-vulkan-texture-load-hoisting/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0252 — vblank grid delivery shadow skip frame columns](categorias/performance/X360-0252-vblank-grid-delivery-shadow-skip-frame-columns/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0254 — android fsr1 without fidelityfx sdk](categorias/vulkan/X360-0254-android-fsr1-without-fidelityfx-sdk/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0259 — fused direct resolve resolve census](categorias/performance/X360-0259-fused-direct-resolve-resolve-census/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0260 — fused depth resolve frame work hook](categorias/performance/X360-0260-fused-depth-resolve-frame-work-hook/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0265 — shadow skip depth only relaxed interpolators diag](categorias/performance/X360-0265-shadow-skip-depth-only-relaxed-interpolators-dia/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0272 — shadow skip mask](categorias/performance/X360-0272-shadow-skip-mask/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0293 — android 540p render scale](categorias/vulkan/X360-0293-android-540p-render-scale/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0301 — android 4k render scale](categorias/vulkan/X360-0301-android-4k-render-scale/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0303 — present fsr1 cas](categorias/vulkan/X360-0303-present-fsr1-cas/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0331 — Zandatsu (22/11, portado de Dragon-Burst renut/0107): passes sem profundidade abrem so com a...](categorias/performance/X360-0331-depth-drop-post-passes/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0336 — Zandatsu (Android, Mali Phase 5A): FP16 half-precision FSR 1 RCAS (FSR_RCAS_H) matching EASU...](categorias/performance/X360-0336-fsr-rcas-fp16/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0342 — Zandatsu (Android, Phase 5C): add Qualcomm SGSR1 Edge Direction (BSD-3-Clause) single-pass FP16](categorias/vulkan/X360-0342-present-sgsr1-edge-direction/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0352 — Zandatsu (Android, v1.4 polish): soften SGSR 1 edge sharpness and clamp negative deltaY.](categorias/vulkan/X360-0352-sgsr1-softer-edge-no-halo/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0375 — depth restore through colour](categorias/vulkan/X360-0375-depth-restore-through-colour/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0384 — Dragon Fury renut/0211: on Android, setFramebuffer of the framebuffer whose render pass is o...](categorias/performance/X360-0384-keep-open-render-pass/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0404 — shiftglue rth 0002 hoist scene uploads](categorias/performance/X360-0404-shiftglue-rth-0002-hoist-scene-uploads/LEIAME.md) (`performance`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0470 — Renut: escala nativa de resolução 900p (1600x900, fator 5/4 = 1.25x, código 7)](categorias/vulkan/X360-0470-renut-900p-resolution-scale/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0472 — Renut: otimizações genéricas mobile (triple buffering, DepthHandOver D24S8, native present, salto de dead resolves e sombras mobile)](categorias/performance/X360-0472-renut-generic-perf-native-present-handover-triple-buffer/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0473 — Renut: SPIR-V FP16 full-chain (RelaxedPrecision), LOAD_OP_CLEAR em pós-processamento fullscreen e bilinear < 720p](categorias/performance/X360-0473-renut-ps-fp16-discard-load-and-triple-buffer/LEIAME.md) (`performance`, `validado`, base 465f9ef: `precisa de ajuste`)

## Controles, toque, vibração presa e teclado virtual Android

Mapeamento de toque como jogador 1, limite de duração da vibração (evitando motor preso), hook de leitura de entrada, filtros de estado, botão Voltar como Escape e diálogo de teclado nativo no Android.

**Total de patches relacionados:** 9

- [X360-0015 — touch pad is player one](categorias/entrada/X360-0015-touch-pad-is-player-one/LEIAME.md) (`entrada`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0176 — input read hook](categorias/entrada/X360-0176-input-read-hook/LEIAME.md) (`entrada`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0186 — rumble never holds on Android; AAudio xruns in the log.](categorias/audio/X360-0186-rumble-max-hold-aaudio-xruns/LEIAME.md) (`audio`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0195 — souls android keyboard ui](categorias/entrada/X360-0195-souls-android-keyboard-ui/LEIAME.md) (`entrada`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0277 — input state filter](categorias/entrada/X360-0277-input-state-filter/LEIAME.md) (`entrada`, `validado`, base 465f9ef: `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f`)
- [X360-0282 — device state filter](categorias/entrada/X360-0282-device-state-filter/LEIAME.md) (`entrada`, `validado`, base 465f9ef: `precisa de ajuste (em 0.10.0 f5337cd depende de X360-02`)
- [X360-0288 — optional input read hook](categorias/entrada/X360-0288-optional-input-read-hook/LEIAME.md) (`entrada`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0397 — shiftglue fh4droid input](categorias/entrada/X360-0397-shiftglue-fh4droid-input/LEIAME.md) (`entrada`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0458 — dragonfury dragon universe input](categorias/entrada/X360-0458-dragonfury-dragon-universe-input/LEIAME.md) (`entrada`, `experimental`, base 465f9ef: `precisa de ajuste`)

## Falhas de XAM, STFS (DLC danificado), rede POSIX, AFS e descompressão XMem

Tratamento de cadeia STFS corrompida sem fechar o jogo, `getsockopt`/sockets POSIX, idioma do usuário em `XGetLanguage`, tabela AFS virtual com mid-insert para mods, padding de blocos XMem no `libmspack` e suporte a imagem de disco/descritor Android.

**Total de patches relacionados:** 12

- [X360-0052 — posix online sockets](categorias/xam-stfs-rede/X360-0052-posix-online-sockets/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0179 — disc image game root](categorias/xam-stfs-rede/X360-0179-disc-image-game-root/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0191 — Zandatsu (12/11): XamContentCreate no log (info): o pacote que o jogo cria ou abre, o result...](categorias/xam-stfs-rede/X360-0191-xam-content-create-log/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0192 — Zandatsu (12/11): pacote STFS danificado (tabela de hash ilegivel, ou proximo bloco fora do...](categorias/xam-stfs-rede/X360-0192-stfs-broken-chain-error/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0194 — souls xsocket getsockopt posix](categorias/xam-stfs-rede/X360-0194-souls-xsocket-getsockopt-posix/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `depende de X360-0052, X360-0099, X360-0144`)
- [X360-0283 — xgetlanguage uses user language](categorias/xam-stfs-rede/X360-0283-xgetlanguage-uses-user-language/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0284 — filesystem: virtual mid-insert AFS table for model-swap overrides (ReXGlue 0.10.0)](categorias/xam-stfs-rede/X360-0284-dbz-budokai3-afs-virtual-mid-insert/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f`)
- [X360-0410 — shiftglue rth 0014 android disc descriptor](categorias/xam-stfs-rede/X360-0410-shiftglue-rth-0014-android-disc-descriptor/LEIAME.md) (`xam-stfs-rede`, `experimental`, base 465f9ef: `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f`)
- [X360-0449 — libmspack xmem block padding](categorias/xam-stfs-rede/X360-0449-libmspack-xmem-block-padding/LEIAME.md) (`xam-stfs-rede`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0452 — dragonfury unlock all characters](categorias/xam-stfs-rede/X360-0452-dragonfury-unlock-all-characters/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0456 — dragonfury online android identity](categorias/xam-stfs-rede/X360-0456-dragonfury-online-android-identity/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0467 — POSIX ListFiles: usar S_ISDIR(st.st_mode) quando Android FUSE devolve DT_UNKNOWN (saves)](categorias/xam-stfs-rede/X360-0467-posix-listfiles-dt-unknown/LEIAME.md) (`xam-stfs-rede`, `validado`, base 465f9ef: `aplica limpo`)

## Pulos de proporção em widescreen/ultrawide e emendas em menus 2D

Detecção de frames 2D na thread de render com histerese, captura/blur de menus em largura total, viewport do backbuffer e posicionamento de overlays.

**Total de patches relacionados:** 13

- [X360-0201 — backport of the BL PC SDK commit cf75e40 (iExplosiveRage/rexglue-sdk)](categorias/vulkan/X360-0201-wide-aspect-from-bl-pc/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0238 — DBZ3-Android 0078: per-pixel-shader draw overrides (the Dragon Burst SDK's 0050, the registr...](categorias/vulkan/X360-0238-renut-draw-overrides-wide-aspect/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f`)
- [X360-0306 — SwordMan (Android): proporcao da imagem e widescreen do MGR no Renut, 26/10.](categorias/vulkan/X360-0306-mgr-widescreen-aspect/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0316 — Zandatsu (02/11, issues #2 e #36): nas Mali de tres digitos cada troca de scissor abre outro...](categorias/mali/X360-0316-mali-scissor-pass-widescreen-flash/LEIAME.md) (`mali`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0323 — Zandatsu (Android): o teste "frame 2D" do widescreen na thread de render, 12/11 (POCO X6 Pro...](categorias/vulkan/X360-0323-widescreen-2d-test-on-render-thread/LEIAME.md) (`vulkan`, `validado`, base 465f9ef: `precisa de ajuste`)
- [X360-0330 — Zandatsu (Android): menus sobre a cena no ultrawide (12/11): o frame com copia das 1280 colu...](categorias/diagnostico/X360-0330-widescreen-menu-capture-2d/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0343 — Zandatsu (Android, Phase 5D): fix Ultrawide Save/Pause menu 20% unfiltered seam and auto-ena...](categorias/vulkan/X360-0343-widescreen-menu-seam-and-afrc-auto/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0344 — Zandatsu (Android, Phase 5D+): prevent Ultrawide from flipping to 16:9 during boss attacks/h...](categorias/vulkan/X360-0344-widescreen-fix-2d-detection/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0346 — Zandatsu (Android, Phase 5D+++): remove 500-draw cap on captures-based 2D menu detection.](categorias/diagnostico/X360-0346-widescreen-menu-capture-always-2d/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0347 — Zandatsu (Android, Phase 5D++++): widen 1280x720 viewports on GuestScreenWidth()x720 back bu...](categorias/vulkan/X360-0347-widescreen-backbuffer-viewport/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0348 — Zandatsu (Android, Phase 5D+++++): fill full Ultrawide screen on 2D menus/videos too.](categorias/vulkan/X360-0348-widescreen-stretch-2d-menus/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0349 — Zandatsu (Android, Phase 5D++++++): expand viewport for XUI 2-pass menu blur (PS 10140E45F89...](categorias/vulkan/X360-0349-widescreen-menu-blur-fullwidth/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0370 — Dragon Burst renut 0118: widescreen - the game's 2D placed by Burst Limit (wide_aspect.h), t...](categorias/vulkan/X360-0370-widescreen-overlay-placement/LEIAME.md) (`vulkan`, `experimental`, base 465f9ef: `precisa de ajuste`)

## Erros de compilação/codegen (funções faltantes, `bctr`, ponteiros em dados, `vpkd3d128`)

Varredura de ponteiros de função na seção de dados, gapfill `bctr`, cópia de fonte em `vpkd3d128` quando `vd == vb`, opções de codegen, sufixo de módulo e correções no `XenonRecomp` / `XenosRecomp`.

**Total de patches relacionados:** 8

- [X360-0101 — codegen data fptr scan](categorias/codegen/X360-0101-codegen-data-fptr-scan/LEIAME.md) (`codegen`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0178 — # 0178 (SwordMan): the code generator options of mgr-nx-deko (third_party/mgr-nx-deko/patche...](categorias/codegen/X360-0178-codegen-options-from-mgr-nx-deko/LEIAME.md) (`codegen`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0196 — codegen gapfill bctr and data scan](categorias/codegen/X360-0196-codegen-gapfill-bctr-and-data-scan/LEIAME.md) (`codegen`, `validado`, base 465f9ef: `depende de X360-0101, X360-0178`)
- [X360-0387 — Dragon Blast (2026-11-13): XenosRecomp on Raging Blast 2's shaders (13 of its 538 vertex sha...](categorias/codegen/X360-0387-xenosrecomp-raging-blast-2-shaders/LEIAME.md) (`codegen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0405 — shiftglue rth 0003 module suffix](categorias/codegen/X360-0405-shiftglue-rth-0003-module-suffix/LEIAME.md) (`codegen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0423 — fix(codegen): read vpkd3d128's source from a copy when vd is](categorias/codegen/X360-0423-shiftglue-codegen-vpkd3d128-vd-equals-vb-copy/LEIAME.md) (`codegen`, `validado`, base 465f9ef: `aplica limpo`)
- [X360-0448 — XenonRecomp](categorias/codegen/X360-0448-xenonrecomp/LEIAME.md) (`codegen`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0450 — xenosrecomp](categorias/codegen/X360-0450-xenosrecomp/LEIAME.md) (`codegen`, `experimental`, base 465f9ef: `precisa de ajuste`)

## Diagnóstico, telemetria, captura de frames e investigação de `VK_ERROR_DEVICE_LOST`

Telemetria `dbz3:` / perf por categoria, `VK_EXT_device_fault`, registro de registradores em falhas, frame capture / freeze replay, dump de texturas/shaders e logs de validação.

**Total de patches relacionados:** 71

- [X360-0001 — dragon fury base telemetry](categorias/diagnostico/X360-0001-dragon-fury-base-telemetry/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0011 — vulkan hitch diagnostics](categorias/diagnostico/X360-0011-vulkan-hitch-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0009`)
- [X360-0014 — quiet per frame debug logs](categorias/diagnostico/X360-0014-quiet-per-frame-debug-logs/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0017 — gpu frame timing](categorias/diagnostico/X360-0017-gpu-frame-timing/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014`)
- [X360-0018 — gpu profile by category](categorias/diagnostico/X360-0018-gpu-profile-by-category/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0019 — gpu profile resolve texture counts](categorias/diagnostico/X360-0019-gpu-profile-resolve-texture-counts/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0018, X360-0001, X360-0011, X360-0014, `)
- [X360-0020 — log large resolves and textures](categorias/diagnostico/X360-0020-log-large-resolves-and-textures/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0009, X360-0011, X360-0018, X360-0019`)
- [X360-0023 — perf worst frame breakdown](categorias/diagnostico/X360-0023-perf-worst-frame-breakdown/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0028 — frame capture](categorias/diagnostico/X360-0028-frame-capture/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0031 — rt direct transfer log](categorias/diagnostico/X360-0031-rt-direct-transfer-log/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0029, X360-0030`)
- [X360-0040 — resolve cost diagnostic](categorias/diagnostico/X360-0040-resolve-cost-diagnostic/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0009, X360-0011, X360-0018, X360-0019, `)
- [X360-0045 — sample transition diagnostic](categorias/diagnostico/X360-0045-sample-transition-diagnostic/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0011, X360-0018, X360-0019, X360-0020, `)
- [X360-0054 — cvar gpu debug log draws](categorias/diagnostico/X360-0054-cvar-gpu-debug-log-draws/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0056 — gpu startup diagnostics](categorias/diagnostico/X360-0056-gpu-startup-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0057 — kernel wait diagnostics](categorias/diagnostico/X360-0057-kernel-wait-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0056`)
- [X360-0059 — capture resolve readback](categorias/diagnostico/X360-0059-capture-resolve-readback/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0028, X360-0035, X360-0001, X360-0011, `)
- [X360-0061 — swap diagnostics](categorias/diagnostico/X360-0061-swap-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0028, X360-0035, X360-0059, X360-0001, `)
- [X360-0062 — capture texture events](categorias/diagnostico/X360-0062-capture-texture-events/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0021, X360-0036, X360-0028, X360-0035, `)
- [X360-0063 — capture draw outcome](categorias/diagnostico/X360-0063-capture-draw-outcome/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0028, X360-0035, X360-0059, X360-0061, `)
- [X360-0064 — ignore fetch lod bias diagnostic](categorias/diagnostico/X360-0064-ignore-fetch-lod-bias-diagnostic/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0027, X360-0036, X360-0009, X360-0011, `)
- [X360-0073 — selftest switches rit diagnostics](categorias/diagnostico/X360-0073-selftest-switches-rit-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0097 — rit ban reasons and serve](categorias/diagnostico/X360-0097-rit-ban-reasons-and-serve/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0021, X360-0022, X360-0029, X360-0039, `)
- [X360-0105 — gpu freeze replay](categorias/diagnostico/X360-0105-gpu-freeze-replay/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0106 — freeze replay in waits](categorias/diagnostico/X360-0106-freeze-replay-in-waits/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0056, X360-0105`)
- [X360-0107 — ps skip census gpu stats](categorias/diagnostico/X360-0107-ps-skip-census-gpu-stats/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0011, X360-0014, X360-0017, `)
- [X360-0109 — freeze record flattened frame](categorias/diagnostico/X360-0109-freeze-record-flattened-frame/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0056, X360-0105, X360-0106`)
- [X360-0111 — freeze hold frame skip ps setter](categorias/diagnostico/X360-0111-freeze-hold-frame-skip-ps-setter/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0056, X360-0105, X360-0106, `)
- [X360-0112 — overlay drawn frame times](categorias/diagnostico/X360-0112-overlay-drawn-frame-times/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0117 — freeze replay restore state](categorias/diagnostico/X360-0117-freeze-replay-restore-state/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0056, X360-0105, X360-0109, `)
- [X360-0118 — freeze replay frame start state](categorias/diagnostico/X360-0118-freeze-replay-frame-start-state/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001, X360-0056, X360-0105, X360-0109, `)
- [X360-0119 — skip memory dest diagnostics](categorias/diagnostico/X360-0119-skip-memory-dest-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0021, X360-0036, X360-0054, X360-0062, `)
- [X360-0130 — xp enable vk ext device fault and log the fault on de](categorias/diagnostico/X360-0130-xp-enable-vk-ext-device-fault-and-log-the-fault/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0185 — FPS overlay with named numbers (game, display, frame time, GPU, main thread CPU, 1% low)](categorias/diagnostico/X360-0185-fps-overlay-named/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0093, X360-0175, X360-0112, X360-0001, `)
- [X360-0197 — souls tight render area and pass profiler](categorias/diagnostico/X360-0197-souls-tight-render-area-and-pass-profiler/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0199 — WIP 0199: Vulkan queue lock timing (NOT built or tested yet)](categorias/diagnostico/X360-0199-dsa-0199-wip-vulkan-queue-lock-timing/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `depende de X360-0001..X360-0198 (checkpoint b769fa4)`)
- [X360-0202 — "Recovered stale physical page protection" logged 16 times, then every 4096](categorias/diagnostico/X360-0202-stale-protection-log-limit/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0208 — the UI watchdog is quiet while the app is off screen](categorias/diagnostico/X360-0208-ui-watchdog-background/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0217 — freeze frame replay](categorias/diagnostico/X360-0217-freeze-frame-replay/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0218 — freeze frame ib fix](categorias/diagnostico/X360-0218-freeze-frame-ib-fix/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0219 — freeze ib swap diagnostics](categorias/diagnostico/X360-0219-freeze-ib-swap-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0228 — capture texture readback](categorias/diagnostico/X360-0228-capture-texture-readback/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0241 — vulkan pass diagnostics upload hoisting msaa off](categorias/diagnostico/X360-0241-vulkan-pass-diagnostics-upload-hoisting-msaa-off/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0248 — vulkan diagnostics live flags upload merge option](categorias/diagnostico/X360-0248-vulkan-diagnostics-live-flags-upload-merge-optio/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0249 — vulkan draw repeat diagnostics](categorias/diagnostico/X360-0249-vulkan-draw-repeat-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0250 — vulkan completion queries upload ahead pacing diagnostics](categorias/diagnostico/X360-0250-vulkan-completion-queries-upload-ahead-pacing-di/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0256 — shader cost diagnostics implicit lod static texture signs](categorias/diagnostico/X360-0256-shader-cost-diagnostics-implicit-lod-static-text/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0257 — diag pixel shader inputs only](categorias/diagnostico/X360-0257-diag-pixel-shader-inputs-only/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0261 — startup fps overlay](categorias/diagnostico/X360-0261-startup-fps-overlay/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f`)
- [X360-0294 — swordman renut skip ps](categorias/diagnostico/X360-0294-swordman-renut-skip-ps/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0298 — swordman renut gpu markers](categorias/diagnostico/X360-0298-swordman-renut-gpu-markers/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0299 — swordman renut frame dump](categorias/diagnostico/X360-0299-swordman-renut-frame-dump/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0308 — SwordMan (Android): o medidor de FPS do SDK (0185) no Renut, 27/10.](categorias/diagnostico/X360-0308-renut-fps-overlay-feed/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0315 — Zandatsu (02/11, minimapa nas Mali de tres digitos): o dump de um frame passa a dizer o scis...](categorias/diagnostico/X360-0315-frame-dump-scissor/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0319 — Zandatsu (03/11, issues #16, #20 e #40): o log do Renut diz o driver Vulkan por extenso (nom...](categorias/diagnostico/X360-0319-log-vulkan-driver-version/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0321 — Zandatsu (04/11): teste de GPU do app. swordman_diag_compile = serial | parallel compila de...](categorias/diagnostico/X360-0321-gpu-test-compile-mode/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0328 — Zandatsu (Android): o intervalo de apresentacao que o MGR pede vai para o log a cada mudanca...](categorias/diagnostico/X360-0328-pacing-log-interval/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0330 — Zandatsu (Android): menus sobre a cena no ultrawide (12/11): o frame com copia das 1280 colu...](categorias/diagnostico/X360-0330-widescreen-menu-capture-2d/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0346 — Zandatsu (Android, Phase 5D+++): remove 500-draw cap on captures-based 2D menu detection.](categorias/diagnostico/X360-0346-widescreen-menu-capture-always-2d/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0359 — Dragon Burst (2026-10-28): the Burst Limit diagnostics only with the draw log.](categorias/diagnostico/X360-0359-burst-limit-quiet-diagnostics/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0362 — census by primitive drawn resolves](categorias/diagnostico/X360-0362-census-by-primitive-drawn-resolves/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0364 — frame dump ucode edram skips](categorias/diagnostico/X360-0364-frame-dump-ucode-edram-skips/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0368 — Dragon Burst renut 0116: the 10 s stats say what reached the screen](categorias/diagnostico/X360-0368-presented-fps-line/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0381 — Dragon Fury renut/0208: on Android a device loss says why. VK_EXT_device_fault (the driver's...](categorias/diagnostico/X360-0381-android-device-fault-report/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0388 — Dragon Blast (2026-11-13): counters in the command buffer hooks (Begin, End, Run recorded in...](categorias/diagnostico/X360-0388-command-buffer-counters/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0390 — Dragon Blast (2026-11-13): swordman_renut_skip_ps changes live (the list is parsed again whe...](categorias/diagnostico/X360-0390-live-skip-ps/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0403 — shiftglue fh4droid zz validation](categorias/diagnostico/X360-0403-shiftglue-fh4droid-zz-validation/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0409 — shiftglue rth 0013 frame trace](categorias/diagnostico/X360-0409-shiftglue-rth-0013-frame-trace/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0415 — feat(android): log the registers of an unexpected fault](categorias/diagnostico/X360-0415-shiftglue-android-log-registers-unexpected-fault/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0441 — non renderer io profile](categorias/diagnostico/X360-0441-non-renderer-io-profile/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)
- [X360-0444 — non renderer wait profile](categorias/diagnostico/X360-0444-non-renderer-wait-profile/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `aplica limpo`)
- [X360-0466 — Dragon Burst game 0009: v7.3's sign-in with any controller and latency probe on Android too](categorias/diagnostico/X360-0466-dragon-burst-pc-signin-latency-probe/LEIAME.md) (`diagnostico`, `experimental`, base 465f9ef: `precisa de ajuste`)

## Upscaler SGSR 1.0 e Overlays ImGui 3D / Repetição de Texturas (Renut & SDK)

- [X360-0476 — Renut: upscaler Qualcomm SGSR 1.0 (Fast/HQ) + min-tex 1024](categorias/vulkan/X360-0476-renut-present-sgsr-and-min-tex-1024/LEIAME.md) (`vulkan`, `validado`)
- [X360-0477 — Renut: OverlayDrawer additive blend, samplers WRAP e swapchain Android](categorias/vulkan/X360-0477-renut-overlay-drawer-additive-and-wrap/LEIAME.md) (`vulkan`, `validado`)
- [X360-0478 — SDK ImGuiDrawer: suporte a VtxOffset (>65.535 vértices) e blend aditivo](categorias/vulkan/X360-0478-sdk-imgui-drawer-vtxoffset-and-additive/LEIAME.md) (`vulkan`, `validado`)

## Adições Recentes da Unificação (`X360-0479` a `X360-0497`)

Patches genéricos portados de `Bonfire` (`DarkSoulsAndroid`) e `DragonBlast` na unificação com o **OptXbox**:

- [X360-0479 — Vulkan: telemetria de contenção de lock da VkQueue e fallback seguro de driver Vulkan customizado](categorias/vulkan/X360-0479-bonfire-queue-lock-perf-print-custom-vulkan-fallback/LEIAME.md) (`vulkan`, `validado`) — Contenção da VkQueue sem visibilidade e falha ao carregar driver Vulkan customizado sem fallback
- [X360-0480 — Vulkan Presenter: integração do ZeroFG v1.1.0 (geração de quadros por fluxo óptico no ReXGlue SDK)](categorias/frame-gen/X360-0480-bonfire-vulkan-zerofg-v110-frame-generation/LEIAME.md) (`frame-gen`, `validado`) — Integração nativa de Frame Generation ZeroFG v1.1.0 diretamente no presenter Vulkan do ReXGlue SDK
- [X360-0481 — Mali: evitar geometry shaders pesados e desabilitar depth/stencil separado quando desnecessário](categorias/mali/X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds/LEIAME.md) (`mali`, `validado`) — Queda severa de FPS e overhead de tiler em GPUs ARM Mali causados por geometry shaders e depth/stencil separado
- [X360-0482 — PPC Intrinsics: corrigir deslocamento de bits em simde_mm_vsl e simde_mm_vsr](categorias/cpu-armv8.0/X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics/LEIAME.md) (`cpu-armv8.0`, `validado`) — Corrupção de bits em operações vetoriais AltiVec vsl/vsr traduzidas via SIMDe em ARM64
- [X360-0483 — Vulkan: eliminar engasgos (stutters) pré-alocando recursos de textura e buffers](categorias/vulkan/X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters/LEIAME.md) (`vulkan`, `validado`) — Picos de frametime (stutters) durante streaming de cena por alocação tardia de recursos de textura no Vulkan
- [X360-0484 — ZeroFG / UI: corrigir cadência de quadros interpolados, teto 1080p e modo compatível de backend](categorias/frame-gen/X360-0484-bonfire-zerofg-cadence-1080p-cap-compat-backend/LEIAME.md) (`frame-gen`, `validado`) — Cadência irregular (judder) no ZeroFG, estouro de banda acima de 1080p e falhas em backends Vulkan restritos
- [X360-0485 — Android: corrigir abort em pthread_gettid_np no encerramento e deadlock de APC do guest](categorias/android-base/X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock/LEIAME.md) (`android-base`, `validado`) — Crash SIGABRT em pthread_gettid_np ao sair do jogo no Android e travamento por deadlock em APCs de threads guest
- [X360-0486 — Vulkan CommandProcessor: aplicar rate-limit ao log de draws ignorados para evitar overhead de I/O](categorias/diagnostico/X360-0486-bonfire-rate-limit-skipped-draw-log/LEIAME.md) (`diagnostico`, `validado`) — Spam de logs de skipped draws no logcat consumindo CPU e causando stutters em tempo real
- [X360-0487 — Threading POSIX: fixar threads críticas no cluster big e ajustar nice da compilação de pipelines](categorias/performance/X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice/LEIAME.md) (`performance`, `validado`) — Threads críticas migrando para núcleos LITTLE e compilação de pipelines competindo com a thread principal do jogo
- [X360-0488 — Áudio: cadenciar callbacks de áudio e ajustar prioridade (nice) da thread de mixagem](categorias/audio/X360-0488-bonfire-audio-pace-callbacks-thread-nice/LEIAME.md) (`audio`, `validado`) — Estalos, underruns ou atraso de áudio em aparelhos sob carga alta de CPU/GPU
- [X360-0489 — CommandProcessor: aplicar rate-limit ao log failed-in-backend](categorias/diagnostico/X360-0489-bonfire-rate-limit-failed-in-backend-log/LEIAME.md) (`diagnostico`, `validado`) — Spam contínuo de mensagens de erro de backend no log reduzindo performance em cenas problemáticas
- [X360-0490 — ZeroFG 4x: geração de quadros 4x por pontos médios encadeados (chained midpoints)](categorias/frame-gen/X360-0490-bonfire-zerofg-4x-chained-midpoints/LEIAME.md) (`frame-gen`, `validado`) — Suporte a multiplicação 4x de FPS via interpolação encadeada de pontos médios em telas de 120 Hz+
- [X360-0491 — DRS: escalonamento dinâmico de resolução de desenho por percentual (Dynamic Resolution Scaling)](categorias/performance/X360-0491-bonfire-drs-dynamic-draw-resolution-percent/LEIAME.md) (`performance`, `validado`) — Quedas de FPS em cenas pesadas de GPU onde resolução fixa excede o orçamento de frametime mobile
- [X360-0492 — Vulkan / Kernel: tradução assíncrona de shaders em anel (ring) e redução de contenção em wait objects](categorias/performance/X360-0492-bonfire-async-shader-translation-ring-wait-object-lock/LEIAME.md) (`performance`, `validado`) — Stutters de tradução síncrona de shaders Xenos→SPIR-V e contenção de lock em objetos de espera do kernel
- [X360-0493 — POSIX Exception Handler: evitar spin infinito e registrar PC da instrução com falha](categorias/diagnostico/X360-0493-dragonblast-exception-handler-no-spin-log-pc/LEIAME.md) (`diagnostico`, `validado`) — App travando silenciosamente em loop infinito dentro do exception handler POSIX sem registrar o endereço PC do crash
- [X360-0494 — Logging / XMA: tag anti-spam no logger e silenciamento de avisos repetitivos do decodificador XMA](categorias/audio/X360-0494-dragonblast-logging-antispam-tag-xma-quiet/LEIAME.md) (`audio`, `validado`) — Flood de avisos do decodificador XMA poluindo logcat e consumindo ciclos de CPU em gameplay
- [X360-0495 — Perf Counter: flush imediato de CSV de telemetria para evitar perda de dados em crash](categorias/diagnostico/X360-0495-dragonblast-perf-csv-flush/LEIAME.md) (`diagnostico`, `validado`) — Arquivo CSV de métricas de performance ficando vazio ou truncado quando o app fecha abruptamente
- [X360-0496 — Entrada Android: suporte correto a gatilhos analógicos L2/R2 em gamepads Android (ex.: Retroid Pocket 5)](categorias/entrada/X360-0496-dragonblast-android-l2-r2-triggers/LEIAME.md) (`entrada`, `validado`) — Gatilhos L2/R2 de controles Android não respondendo ou sem eixo analógico mapeado corretamente no ReXGlue
- [X360-0497 — XenosRecomp: mapeamento correto de interpoladores semânticos entre vertex e pixel shaders](categorias/codegen/X360-0497-dragonblast-xenosrecomp-semantic-interpolators/LEIAME.md) (`codegen`, `validado`) — Geometria/efeitos visuais ausentes ou corrompidos por descasamento de interpoladores semânticos no XenosRecomp
