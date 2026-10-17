# Resumo do Dragon Burst para o Dragon Fury

[English](../en/BURST_LIMIT_SUMMARY.md) · **Português (Brasil)**

Passagem de trabalho do port do Burst Limit (Dragon Burst) para o port do Budokai 3 (Dragon Fury).
Serve de entrada para a otimização final da atualização do Dragon Fury: diz o que foi feito no
Dragon Burst, o que já existe no Dragon Fury, o que vale levar e em que ordem. Todos os números vêm
do `docs/ESTADO.md` do Dragon Burst e dos documentos do OptXbox citados; os números de patch são os
do Dragon Burst (`patches/00NN-*.patch`), salvo quando diz "DF".

## Sumário

1. [Contexto](#1-contexto)
2. [Ordem recomendada para o Budokai 3 hoje](#2-ordem-recomendada-para-o-budokai-3-hoje)
3. [Autoteste do render (RenderSelfTest)](#3-autoteste-do-render-renderselftest)
4. [Logs detalhados](#4-logs-detalhados)
5. [Sombra](#5-sombra)
6. [Resolução](#6-resolução)
7. [120 FPS](#7-120-fps)
8. [Turnip](#8-turnip)
9. [Lições](#9-lições)
10. [Checklist curto para a atualização de hoje](#10-checklist-curto-para-a-atualização-de-hoje)

---

## 1. Contexto

**O que é o Dragon Burst.** Port Android do
[DBZ Burst Limit Recompiled](https://github.com/iExplosiveRage/DBZ-Burst-Limit-Recompiled)
(iExplosiveRage, v5.2 `bb60bc1`, SDK no fork `burstlimit`, base ReXGlue v0.10), feito sobre a
infraestrutura do Dragon Fury. Os patches `0000`–`0048` são os 49 patches do Dragon Fury refeitos
sobre o SDK do BL; `0049` em diante são do Dragon Burst. O backend Vulkan do SDK do BL nunca tinha
sido usado pelo autor (a "versão Linux" é o build D3D12 com vkd3d-proton), por isso apareceram bugs
do tradutor que o Budokai 3 não mostrava (ex.: `0064`, o `exp_adjust` lido da word errada).

**Aparelhos.**

| Aparelho | SoC / GPU | Driver | Observação |
|---|---|---|---|
| Retroid Pocket 5 (RP5) | Snapdragon 865 / Adreno 650 | Qualcomm (Vulkan 1.1, sem dynamic rendering) e Turnip | alvo de 60 FPS |
| Anbernic RG Cube | Unisoc T770 / Mali-G57 MC4 | sistema (r40p0, Vulkan 1.3) | alvo de 30 FPS |
| Odin 3 | classe Snapdragon 8 Gen 3 / 8 Elite | — | predefinição "Ultra" (1440p), **não medida** |

**Resultados atuais.**

- **RP5: 59,9 FPS a 720p com todos os efeitos**, ~13,5–14,5 ms de GPU (autoteste 17/10 05:21, build
  com `0088`, todos os estados "igual"). Tudo desligado: 32 FPS / 31 ms. Em cenas pesadas a GPU fica
  em 18–20 ms.
- **RG Cube: 20–24 FPS a 540p antes do `0091`** (17/10 07:12, GPU ~42–50 ms), ou seja, sem ganho
  sobre os 22–24 FPS a 720p. O `0091` foi feito para corrigir isso; o ganho esperado (GPU ~25–29 ms,
  30 FPS estáveis em "Leve") **ainda não foi medido no aparelho**.

**Onde está o código e os documentos.**

- Dragon Burst: https://github.com/dfdx047/Dragon-Burst (`docs/ESTADO.md`, `patches/`, `app/`).
- OptXbox: https://github.com/dfdx047/Optxbox. Documentos (`docs/pt-BR/` e `docs/en/`):
  - [DIAGNOSTICO.md](DIAGNOSTICO.md) — logs, captura, autoteste, Exportar logs;
  - [RENDER_NATIVO.md](RENDER_NATIVO.md) — método, §7.x passos do BL, §8 autotestes, §9 lições,
    §12 como acelerar o próximo jogo;
  - [GUIA_DE_PORT.md](GUIA_DE_PORT.md) — §10 Fase 5 (caminho emulado), §12 classes de aparelho,
    §13 regra fixa de todos os ports;
  - [TURNIP.md](TURNIP.md); [PADROES.md](PADROES.md) (padrões A–F).

**O que o Dragon Fury já tem** (clone `/home/claude/dbz3-android`, v0.3.0, patches DF `0000`–`0048`):
`dbz3_rt_direct`, `dbz3_direct_resolve_texture`/`_skip_memory`, `dbz3_clear_to_1x`,
`dbz3_hoist_uploads`, `dbz3_resolve_early_transition`, `dbz3_rt_elide_restores`,
`dbz3_skip_depth_restore`, `dbz3_spec_texture_signs`, `dbz3_frameskip`, `dbz3_frame_cap` (30/60),
`dbz3_resolution_scale` (1x–3x), linha perf, fins de passe, captura `.dfc` + timing,
`GpuStatsSampler`, `controles.log`, `LogExporter`, `nativeSetCvars`.
**Não tem:** `RenderSelfTest` (nem `nativeGetCvar`, nem `freeze_game`), `draw_resolution_percent`,
`dbz3_resolve_dedupe`, `dbz3_skip_null_draws`, `dbz3_discard_full_overwrite`,
`dbz3_render_into_texture`, `dbz3_rt_keep_*`, `dbz3_rt_direct_drop_transfers`, `TurnipSupport`,
os diagnósticos `0055`–`0062`, e 120 FPS. O `GameActivity.requestSixtyHz` existe lá também.

Os patches do Dragon Burst foram escritos sobre o SDK do BL: no Dragon Fury eles devem entrar com
ajustes nas zonas que o BL alterou (como aconteceu no sentido contrário com `0000`–`0048`).

---

## 2. Ordem recomendada para o Budokai 3 hoje

A lição do [RENDER_NATIVO.md §12](RENDER_NATIVO.md#12-como-deixar-o-processo-mais-rápido-no-próximo-jogo):
os patches `0073`–`0090` foram 18 rodadas de build → aparelho → zip → correção para os passos
nativos de **um** jogo, dependentes de hashes de shader e só a 1x. O que mais rendeu por hora foram
os passos **genéricos** que tiram desperdício da emulação: escritos uma vez, servem a qualquer jogo
e a qualquer resolução. O Budokai 3 já está a 59,9 FPS no RP5 só com o caminho emulado (GPU
~14,5 ms) e a 22–24 FPS no RG Cube (GPU 42–44 ms); talvez ele **não precise** de render nativo. A
ordem:

**Passo 1. Remoção de desperdício genérica, como pacote padrão.** O que cada chave faz:

| Chave (cvar) | Patch | O que faz | No DF |
|---|---|---|---|
| `dbz3_resolve_dedupe` | 0068, 0069 | **dedupe**: resolve sem draws desde o anterior, com os mesmos parâmetros, para um destino que já tem essa imagem, é saltado. **Sem leitor**: destino lido **só por draws saltados** durante 120 escritas deixa de ser resolvido; um draw desenhado que volte a lê-lo reativa (esse frame usa o conteúdo velho). Escrita sem leitor nenhum não conta (0069: no RP5 o 100F9000 ficou 2 s sem leitor entre rounds e voltou a ser lido). | não |
| `dbz3_skip_null_draws` | 0068 | draws nulos: sem cor, sem profundidade/stencil, sem memexport, fora de consultas de oclusão (no BL, 24 pontos por frame). | não |
| `dbz3_discard_full_overwrite` | 0070 | passe que começa com um quad opaco cobrindo o scissor não carrega a cor (`loadOp` DONT_CARE, área = scissor). Economiza banda em GPU por tiles. | não |
| `dbz3_clear_to_1x` | DF 0041/0042 (BL: 0059) | o `Clear()` 4x do XDK desenhado direto em 1x (padrão A). Mali: transfer 8,7 → 0,8 ms no DBZ3. | sim |
| `dbz3_rt_direct` | DF 0028/0029 | cada configuração de render target com a sua imagem, sem transferências. O maior ganho isolado do port. | sim |
| `dbz3_rt_direct_drop_transfers`, `dbz3_rt_direct_clear_siblings` | 0073 | as duas partes do modo direto que não tinham chave: saltar as transferências entre imagens e limpar as imagens irmãs. | não |
| `dbz3_rt_keep_dd/cd/dc/cc` | 0075, 0076 | mantêm **um tipo** de transferência (profundidade/cor → profundidade/cor) com o modo direto ligado. No BL só `dc` (profundidade → cor) faz falta: o jogo lê profundidade como cor pelo EDRAM, e só aparece em cenas com fundo distante (o desfoque depende disso). `dbz3_rt_keep_dc` ligado por padrão (0076). Custo: ~3 ms no RP5, ~8 ms no Mali. 0078/0079 separam por par (`dbz3_rt_dc_base0_to_pitch13/16`, `dbz3_rt_dc_other`): só D@0 → C pitch 16 muda a imagem no BL. | não |
| `dbz3_skip_depth_restore` | DF 0045/0046 | salta o restauro da profundidade como cor (PS ADCA…) que o modo direto torna inútil (padrões B/C). | sim |
| `dbz3_rt_elide_restores` | DF 0032 | ignora draws de restauro de tela cheia que releem um resolve deste frame no mesmo RT. No BL fica **só no Adreno** (no Mali uma parte do modo direto fazia sumir um lutador). | sim |
| `dbz3_hoist_uploads` + `dbz3_resolve_early_transition` | DF 0033/0043/0044 | uploads antes do passe + transição antecipada da textura resolvida. **Juntos**: no Mali do DBZ3 fins de passe 73 → ~33/frame, desenho 52 → 29 ms; cada um sozinho não deu ganho. | sim |
| `dbz3_direct_resolve_skip_memory` | DF 0020/0021/0038 | o resolve escreve a textura por imageStore e pula a memória do guest quando a CPU não lê. | sim |
| `dbz3_render_into_texture` (passo 4) | 0071–0074, 0078, 0079 | passe que termina num resolve de cor 8888 para uma textura desenha direto nela. Aprende sozinho por assinatura do quad que abre o passe (3 frames iguais); desiste e bane a assinatura se vier outro resolve, outro alvo, a textura lida no passe ou o RT for preciso depois. Reproduz a troca R/B do resolve (vista B8G8R8A8, 0073), aceita texturas sem STORAGE (0074) e roda com render pass no driver da Qualcomm, sem dynamic rendering (0078). Desligado no Turnip (0077). Mali: ~4–5 ms; RP5: 22–25 → 18 ms de GPU. | não |

Para o autoteste funcionar, toda chave da lista tem de ser `HotReload` (o `0072` fez isso com as
partes do modo direto).

**Passo 2. Medir.** Uma luta com "Diagnóstico de desempenho" ligado, captura de 2 frames, autoteste,
Exportar logs, em cada aparelho. Ler `gpu_ms` e as categorias da linha perf, e o tempo por draw do
`.dfc.timing.txt` (`python3 -m optxbox timeline captura.dfc --draws`).

**Passo 3. Render nativo só se um passe ainda estiver no topo do tempo.** Só os passes que, depois
do passo 1, continuam no topo do timing por draw são candidatos a um passo específico do jogo. E,
se fizer, escrever contra um **formato** que o SDK detecta (como o passo 4), não contra hashes do
jogo, e já com as posições de amostra escaladas (`X = a·(i + 0,5) + f·k`, ver §6).

---

## 3. Autoteste do render (RenderSelfTest)

Responde sem PC: **qual otimização muda a imagem** e **quanto cada uma vale** neste aparelho.
Detalhes: [DIAGNOSTICO.md §6](DIAGNOSTICO.md#6-autoteste-do-render-no-jogo).

### 3.1 Como funciona

1. **Luta congelada.** Guarda o valor atual de cada chave que vai tocar e liga `freeze_game = true`.
2. **Referência = a configuração atual** (desde o `0073`; antes ligava tudo, o que escondia diferenças
   de config entre Mali e Adreno). Chaves que o build não conhece (`getCvar` vazio) ficam de fora. A
   config usada vai na 4.ª linha do relatório; abaixo de 720p entra também
   `Resolucao interna: draw_resolution_percent=NN` (0091); com o bisect do Turnip, a linha do
   `turnip_bisect.txt`.
3. **Linha de ruído.** Após 3,5 s, duas fotos com 0,6 s de intervalo; a diferença entre elas é o
   ruído (o que se mexe mesmo congelado).
4. **Uma chave de cada vez**: `sem X` se estava ligada, `com X` se estava desligada. Espera 3,5 s,
   foto, compara, espera 4,5 s (~8 s por estado, para caber uma janela perf de 5 s). No fim, um
   estado "TUDO desligado".
5. **Comparação.** Foto por `PixelCopy` da superfície do jogo, reduzida a 320x180; pixel mudou se
   algum canal difere mais de 24; calcula também o PSNR. Veredito: `igual` se ≤ 2 × ruído + 0,05%;
   `PEQUENA diferenca` se < 2%; `DIFERENTE` se ≥ 2%.
6. **Fim.** Restaura todas as chaves, escreve `logs/autoteste.txt`, salva uma foto 640x360 por estado
   (`autoteste_NN.jpg`, 00 e 01 são a referência) e **exporta o zip para `Download/` sozinho**
   (o nome aparece na tela).

Cada estado escreve `autoteste: inicio '<rótulo>'` no log da sessão: as linhas perf entre dois
marcadores dão os ms de GPU daquele estado.

### 3.2 Arquivos e chaves no Dragon Burst

- `app/src/main/java/com/dfdx047/dragonburst/game/RenderSelfTest.kt` (281 linhas, a lista `opts`
  com rótulo → cvar → valores ligado/desligado).
- Chamado de `GameOverlay.kt` (`RenderSelfTest(activity, surface) { ... }.start()`), botão em
  `InGameMenu.kt` (só numa luta); `GameActivity.java` expõe a `SurfaceView`.
- `NativeGameState.kt`: `setCvars(Map)`, `getCvar(nome)`, `logLine(linha)` (JNI).
- `LogExporter.export(activity)` no fim.
- Cvars usadas: as da tabela do §2, mais `dbz3_bl_native_*` (passos 1, 2, 3b, específicos do BL),
  `freeze_game` e `draw_resolution_percent` (só leitura).

### 3.3 O que o Dragon Fury precisa para portar

1. **Cvars `HotReload`** para cada chave da lista (conferir nos patches do DF quais já têm
   `kHotReload`; as que não têm não mudam ao vivo).
2. **`nativeGetCvar`** no JNI (o DF tem só `nativeSetCvars`) e um `logLine` para o log da sessão.
3. **Um jeito de congelar a luta.** `freeze_game` é do Burst Limit; o Budokai 3 não tem. Sem
   congelar, o ruído sobe e o veredito perde valor (no Turnip, 17/10, "o congelar não segurou a
   imagem: o Goku mexeu-se entre fotos"). A definir lá.
4. **Leitura da tela**: `PixelCopy` da `SurfaceView` do jogo.
5. **Export** automático (`LogExporter` já existe no DF).
6. A lista de chaves com as do DF (sem as `dbz3_bl_native_*`) e mais as que entrarem hoje.

**Regra** ([GUIA_DE_PORT.md §13](GUIA_DE_PORT.md#13-regra-fixa-de-todos-os-ports), item 6): o
autoteste é **o teste padrão depois de cada build**; o log normal e a captura continuam, porque são
eles que **acham** o problema (sessão inteira, mapa do frame, custo por draw); o autoteste é o que
**prova** que uma mudança é segura. As opções de desenvolvedor (chaves por passo, captura, bisect)
podem ficar escondidas atrás de um modo de desenvolvedor, mas o código e as cvars ficam.

---

## 4. Logs detalhados

Referência: [DIAGNOSTICO.md](DIAGNOSTICO.md). Todas as linhas começam com `dbz3: `. Teste de
desempenho sempre com o **log detalhado desligado** (no DBZ3 o nível debug escreveu 222 000 linhas
em ~6 min).

| Diagnóstico | O que responde | Origem | No DF |
|---|---|---|---|
| Linha `perf` a cada 5 s | fps, ms de GPU por frame e por categoria, resolves, passes, draws | DF 0016/0017/0018/0022 | sim |
| `fins de passe` | o que quebra os render passes | DF 0033/0043 | sim |
| Captura `.dfc` de 2 frames | registradores, draws, resolves, shaders, memória | DF 0027 | sim |
| Readback dos resolves, eventos de textura, desfecho dos draws na captura | o que a GPU desenhou de fato, vida das texturas, que draws rodaram | 0058, 0061, 0062 | não |
| Tempo por draw (`.dfc.timing.txt`) | quais shaders e passes custam mais | DF 0034 | sim |
| Linha `rt_direct:` | quantos resolves e restauros o modo direto tira | DF 0032 | sim |
| Linhas do render nativo / passo 4 / transferências | se cada passo está ativo e por que não | 0065–0079 | não |
| Inicialização e travamento (`gpu-diag`, `VdSwap`, `esperas longas`) | se o jogo travou e em quê | 0055/0056 | não |
| `gpu_stats.log` | clock, carga e temperatura da GPU pelo kernel | `GpuStatsSampler` | sim |
| `controles.log` | troca de layout e detecção luta/menu | `HelperEngine` | sim |
| Autoteste | qual otimização muda a imagem e quanto vale | `RenderSelfTest` | não |
| **Exportar logs** | tudo num zip em `Download/`, sem adb | `LogExporter` | sim |

**Formatos principais.**

```
dbz3: perf fps=… frames=… window=…s max_frame_ms=… backend=vulkan cfg=scale:…x… msaa:… cp_wait=…ms/f
    gpu_ms avg=… max=… >16.7=N >20=N
    | outros=…ms desenho=…ms/Np transfer=…ms/Np resolve=…ms/Np texturas=…ms/Np swap=…ms/Np draws=N
    | pior: … | resolves=R/f (X Mpx, atalho=…, sem_memoria=…) WxH:n … | cargas=…
dbz3: fins de passe N/f | <causa>:<linha> X/f | …
dbz3: rt_direct: N resolves eliminados, M restauros ignorados (600 frames)
dbz3: perfil por draw: N draws, X ms (custo fixo por passe Y ms) | PS <hash> Xms/Nd | …
dbz3: gpu-diag t=…s frames=… irq_vblank=… irq_cp=… cp_counter=… ring_rptr=… ring_wptr=… vblank_hz=…
dbz3: esperas longas (>= Ns): …
dbz3: GPU: SoC … Adreno … (…) Turnip <nível> [TU_DEBUG=…] kgsl=… driver=…
dbz3: render nativo: N draws nulos, M resolves repetidos e K sem leitor saltados (D destinos sem leitor agora)
dbz3: resolves: <endereço> (N KB) sem leitor ha 120 escritas, deixa de ser resolvido
dbz3: passe sem carregar a cor (WxH em WxH; N ate agora)
dbz3: passo 4: N assinaturas (R prontas, B banidas), F feitos, D desistencias; aprender falhou: …; inicio falhou: …
dbz3: rt_direct transferencia saltada/mantida: C0@0 pitch16 1x -> D0@0 pitch16 1x
```

Como ler a perf: `gpu_ms` contra o orçamento (16,7 ms para 60, 33,3 para 30, **8,3 para 120**);
`desenho` alto → shaders pesados ou fins de passe no meio das cenas; `resolve` alto → cada cópia
fecha o passe (em GPU por tiles esse é o custo); `transfer` alto → cópias entre configurações ou
`Clear()` 4x; `texturas` alto → cargas no meio do jogo; `cp_wait` alto com GPU folgada → o gargalo
não é a GPU. Se um passo está ligado e nenhuma linha dele aparece, ele nunca ativou.

Ferramentas: `optxbox timeline`, `optxbox analyze --device mali`, `optxbox report` (lê o zip);
`tools/dfc_textures.py --resolves` (PNG por resolve) e `--eventos --addr X` (linha do tempo) precisam
dos registros 8–10 (`0058`, `0061`, `0062`).

---

## 5. Sombra

### 5.1 O que se mediu no Burst Limit ([RENDER_NATIVO.md §7.11](RENDER_NATIVO.md#711-o-passe-do-mapa-de-sombras-medido-fica-como-está))

- **Mapa:** dois clears **complementares, não redundantes** (1x pitch 1040, faixa x 960..1024 = 64x1024;
  4x pitch 520, 480x512 a 4x = 960x1024; juntos 1024x1024: a divisão do XDK), 27–29 draws dos dois
  lutadores (30–34 mil índices, 8% do frame) num alvo 8888 1024x1024 com profundidade em D@832, e um
  resolve para 0ECB9000, lido por 14 draws do cenário por frame.
- **Custo no RP5** (timing por draw de 5 capturas): draws **0,47–0,78 ms/frame, 3–7% do desenho**,
  cada um perto do mínimo por draw (limitado por vértices/overhead, não por preenchimento); clears
  0,1 ms; resolve ≤ ~0,5 ms.
- **Opções pesadas e descartadas:** sombra a 512x512 economizaria ≤ 0,4–0,5 ms com sombras mais moles
  (só clears e resolve escalam): não vale uma opção. Tirar o clear 4x: não é redundante. Passo 4 no
  passe: economizaria a cópia (≤ 0,5 ms), mas o passe abre com **dois retângulos de clear** e não com
  um quad opaco, então o passo 4 não o aprende.
- **Decisão:** nada entrou; sem opção "sombra" no launcher. O tempo das cenas pesadas (18–20 ms) está
  em outro lugar (passes de cena, resolves).
- **Mali:** a captura mostra 15–16 ms nos draws da sombra (10–13%), mas o tempo por draw no Mali em
  modo captura é inflado (um flush de tile por draw medido). Ver com A/B da linha perf no RG Cube.

### 5.2 Como medir o mesmo no Budokai 3

1. Captura de 2 frames numa luta; `python3 -m optxbox timeline captura.dfc --draws`.
2. **Achar o passe:** procurar o render target de sombra/silhueta (tamanho quadrado, pitch próprio,
   antes da cena). No ESTADO do Dragon Fury já aparece um candidato: por lutador, um passe de
   **512x512 (pitch 560, 21 draws)** "silhueta do lutador para o contorno/aura" → 1E2D3000, com
   resolves de 512x512 na contagem. Conferir se o B3 tem também um mapa de sombras de verdade.
3. **Somar o tempo:** os draws desse passe no `.dfc.timing.txt` (`draw ms above_minimum ...`),
   usando o frame 1 (o frame 0 tem os readbacks e sai inflado). Dividir pelo desenho do frame.
   Se `above_minimum` é pequeno em todos, o passe é limitado por vértices e baixar a resolução não
   adianta.
4. **Clears:** se forem vários, ver se são complementares (como no BL) antes de cortar algum.
5. **Leitores:** quem lê o resolve do passe (na timeline); se ninguém além dos draws saltados lê,
   `dbz3_resolve_dedupe` já tira.
6. **Passo 4:** ver se o passe abre com quad opaco (o passo 4 aprende) ou com clears (não aprende).

### 5.3 Quando expor "resolução da sombra" como opção

Só se o passe for limitado por preenchimento (tempo bem acima do mínimo por draw) **e** tiver
parte grande do frame. O alvo provável é o Mali: lá o timing da captura é inflado, então a decisão
sai de um **A/B da linha perf** no RG Cube (mesma cena, com e sem a sombra menor). Não existe cvar
pronta para baixar a resolução da sombra; seria trabalho novo, e no RP5 do BL não valeu.

---

## 6. Resolução

### 6.1 `draw_resolution_percent` no Vulkan (0089)

O fork do BL só tinha render abaixo de 1x no D3D12. O `0089` passa para o Vulkan com o mesmo
desenho: os render targets ficam com o tamanho de 1x e o jogo é desenhado no **canto superior
esquerdo**. Viewport e scissor escalados (scissor para fora); `GetResolveInfo` com a percentagem
(retângulo do resolve e destino no mesmo canto); texturas feitas de dados resolvidos (2D, 1 nível,
fora da cauda de mips) criadas e carregadas do canto no tamanho menor
(`IsDownscaledResolveSupportedForFormat`); frontbuffer no tamanho menor (o presenter estica, FSR 1
incluso); `ps_param_gen` do tradutor SPIR-V em pixels do guest; amostras de oclusão normalizadas; a
área do "passe sem carregar a cor" em pixels do host. Fica fixo na inicialização. Logs:
`Rendering below 1x: 67% (858x483 of 1280x720)` e `dbz3: resolucao interna 858x483 (escala 1x1, 67%)`.

**Resoluções oferecidas:** 480p (67%, 858x483), 540p (75%, 960x540), 720p (nativa), 2K/1440p (2x),
4K/2160p (3x). **Sem 1080p:** seria 1,5x; acima de 100% os render targets de 1x transbordam o EDRAM
e a escala do Xenia só é inteira. Juntar 2x com 75% (= 1920x1080) mexe no buffer de resolves com
escala, nunca testado no Vulkan. A tela do launcher diz isso em vez de fingir.
No DF hoje: só `dbz3_resolution_scale` 1–3.

### 6.2 A lição do RG Cube e o 0091

Com só o `0089`, a 540p o Cube ficou em **20–24 FPS, sem ganho**: desenho 17–23 ms, resolve
12–14 ms, texturas 8–9 ms (11–13 cargas/frame), contra desenho 27–37, resolve 7–10 e texturas ~0 a
720p com o render nativo. Os pixels economizados foram comidos pelos passos que o `0089` desligava
fora de 1x — **inclusive o atalho resolve → textura e o modo sem memória**, que no Dragon Fury são
o maior ganho depois do `rt_direct`. Ou seja: **no DF, o `0089` sem o `0091` provavelmente piora.**

`0091-native-steps-below-1x`:

- **Atalho resolve → textura, modo sem memória e passo 4 — exatos a qualquer percentagem** (cópia
  texel a texel do canto do RT). O bug era **tamanho do guest vs do host**: procuravam a textura pelo
  retângulo do resolve (960x544, host) e comparavam o pitch do destino (1280, guest); a textura tem a
  chave do guest (1280x720) e é `scaled_resolve` (960x540). Agora `ResolveInfo` guarda também o
  retângulo do guest (`dbz3_guest_width/height`), as texturas são procuradas com ele, os tamanhos
  escritos são os do host (`Dbz3TextureWidth/Height`), e o framebuffer do passo 4 tem o tamanho da
  textura no host (antes 544 linhas para 540).
- **Passos que refazem a conta do jogo** (passo 1, 2, contorno, composição): exatos só onde o tamanho
  do host é exato. **75%** (960x540, 480x270): todos. **67%** (857,6 → 858, 482,4 → 483): o próprio
  jogo pula uma linha por passe de tela cheia a partir da linha 402; só as cópias ficam ligadas.
- **Redução e desfoque:** os desvios do VS caem em `f·k` texels do host (75%: 0,75 / 1,5 / 2,25 / 3 /
  3,75); variante `SCALED` com bilinear à mão.
- **Portão por percentagem:** `Dbz3NativeStepsAtPercent(p)` — 75%: todos; 67%: só atalho e passo 4;
  60%: todos menos redução e desfoque; 50%: todos menos o contorno. Linha na inicialização:
  `dbz3: render nativo: a 75% ficam ligados ...; desligados ...`.
- **Bug do contador:** as cargas "1280x720f6" não eram texturas de 720p; a linha mostrava o tamanho
  do guest. O `0091` mostra o do host (`960x540f6`).
- Validado fora do aparelho (`tools/ref_below1x.py`): 100% e 75% com 0 pixels diferentes; 67%
  diferente em todos os passos de conta.

**Para o Budokai 3:** os tamanhos do frame (1280x720, 320x184, 160x96, 80x48, 512x512) são todos
exatos a 75% (960x540, 240x138, 120x72, 60x36, 384x384). Preferir 540p (75%) ou 60% (768x432) a
480p (67%).

### 6.3 Predefinições com processadores recomendados (Dragon Burst)

| Predefinição | Resolução | Efeitos do jogo | FPS | Apresentação | Aniso | Recomendada para |
|---|---|---|---|---|---|---|
| Mínimo | 480p | nenhum | 30 | bilinear | jogo | Helio G99, Snapdragon 4xx/6xx (Adreno 610–616), Unisoc T6xx (Mali-G52) |
| Leve | 540p | nenhum | 30 | FSR 1 | jogo | Mali-G57 MC4 (Unisoc T770, RG Cube), SD 720G/750G/695/845, Dimensity 700–1080 |
| Equilibrado | 720p | profundidade de campo + brilho | 60 | bilinear | 4x | SD 855/865/870/888 (RP5), 778G, 7 Gen 1/7+ Gen 2, Dimensity 1100/1200, Tensor |
| Alto | 720p | todos | 60 | FSR 1 | 16x | SD 8 Gen 1/8+ Gen 1/8 Gen 2 (Odin 2/Mini/Portal), 8s Gen 3, 7+ Gen 3, Dimensity 8100–9400, Exynos 2200/2400 |
| Ultra | 1440p | profundidade de campo + motion blur | 60 | bilinear | 16x | SD 8 Gen 3/8 Elite (Odin 3) |

A recomendação sai do Adreno (tabela `SOC_MODEL` → Adreno do `TurnipSupport`) ou do `SOC_MODEL`
(MediaTek MTxxxx, Unisoc Txxx/UMS, Exynos S5E, Tensor). "Personalizado" quando algo muda à mão. O
render nativo fica ligado em todas. Ultra não foi medido. A predefinição Mínimo pode passar a 540p
ou 60% se o teste confirmar que 480p é mais lenta que 540p.

---

## 7. 120 FPS

**Regra fixa** ([GUIA_DE_PORT.md §13](GUIA_DE_PORT.md#13-regra-fixa-de-todos-os-ports), item 2):
modo 120 FPS (ou o máximo da tela), mesmo que o jogo original não tenha: destravar o limite de
frames do jogo (vblank / swap interval) **e corrigir tudo que depende de tempo fixo por frame**
(física, animações, timers, lógica por tick). Sem isso o jogo corre rápido; o modo só é liberado
depois de a lógica estar validada.

**Estado no Dragon Burst:**

- O launcher tem 30 / 60 / 120 (nativo) / 120 (interpolado); as duas opções de 120 só aparecem em
  telas de 110 Hz ou mais (patch 0092, [TAXA_DE_QUADROS.md](TAXA_DE_QUADROS.md)).
- **Lado Android:** até o 0092 o `GameActivity.requestSixtyHz` **forçava 60 Hz sempre**
  (`preferredRefreshRate = 60`, modo de 60 Hz pelo id, `Surface.setFrameRate(60,
  FRAME_RATE_COMPATIBILITY_FIXED_SOURCE)`), fosse qual fosse o `frame_rate`, então o 120 nunca chegava
  à tela. Agora o `requestDisplayRate(hz)` segue a taxa de saída com o mesmo método. O Dragon Fury tem
  o mesmo código de 60 Hz (no ESTADO dele: "120 Hz a apresentar o mesmo frame", e o judder de 8/25 ms
  numa tela de 120 Hz que levou a pedir 60 Hz) e precisa da mesma mudança.
- Orçamento: 120 FPS reais pedem ≤ 8,3 ms de GPU por frame; o RP5 está em ~13,5–14,5 ms no BL e
  ~14,5 ms no DBZ3. Por isso a interpolação como opção.

No Dragon Fury: `dbz3_frame_cap` só aceita 30/60 e `dbz3_frameskip` faz o 30. Falta descobrir o
limite de frames do Budokai 3 e o que nele depende de tempo fixo.

### 120 FPS — detalhes da implementação do Dragon Burst

Texto completo: [TAXA_DE_QUADROS.md](TAXA_DE_QUADROS.md). Em resumo:

- **120 nativo** (`frame_rate = "120"`): o intervalo de quadros do jogo vai para 1 e o vblank do
  guest para 120 Hz, então o jogo desenha 120 quadros diferentes. A simulação do Burst Limit segue o
  tempo real (o build do PC tem 120/144/sem limite, com correções para a trava da pausa, o tempo de
  jogo e os relógios das cenas), então a velocidade fica normal por construção; está marcado como
  experimental (cenas e online não conferidos do nosso lado, e precisa de ≤ 8,3 ms de GPU por quadro).
- **120 interpolado** (`frame_rate = "60"` + `dbz3_frame_interpolation`): o patch 0092 do SDK gera um
  quadro no meio de cada dois quadros do jogo no presenter Vulkan, na saída do guest antes do FSR:
  busca de movimento simétrica por blocos (1/16 e depois 1/4 da resolução, luma + cor), escolha por
  pixel entre vetores de blocos com teste de coerência, pixels que não mudam mantidos (HUD), cortes de
  cena e oclusões caem no recurso. Os dois quadros vão para um swapchain FIFO, que os separa por um
  vblank; um quadro da tela (8,3 ms) de latência. Estimativa de 1-1,5 ms no Odin 3 e 2-4 ms numa
  Adreno 650.
- Linha perf: `game_fps=` e `presented_fps=`, mais `interp=gerados:N sem_gerar:N gpu:X.XXms
  recurso:X% cortes:N`. Autoteste: uma linha `Apresentacao:` com o modo de apresentação, os Hz da tela
  e o estado da interpolação.
- Para o Dragon Fury: a parte do SDK e o app (`requestDisplayRate`, `DisplayRates`, `FrameMode`, as
  duas chamadas JNI) passam como estão; o 120 interpolado só precisa de 60 estáveis; o 120 nativo
  precisa antes dos passos fixos por quadro do Budokai 3.

---

## 8. Turnip

- **A650 (RP5):** com Turnip (v26.3.0-R6, v25.3.0-R11) o BL mostra o mesmo defeito que o Dragon Fury
  viu: fundo cor de azeitona, lutadores com cores de normais, e sem "resolve sem memória" texturas em
  riscas. Geometria certa; não depende das otimizações (até "TUDO desligado"). `0077` cria as
  texturas como o Xenia no Turnip e desliga o passo 4 nele, mas não era a causa.
- **Bisect** (aba Drivers): cada inicialização com driver alternativo aplica um passo de
  `TurnipSupport.BISECT` — 12 passos: 0 base, 1 sem dynamic rendering/stencil export, 2–4 ir3
  nopreamble/nouboopt/nofp16, 5 sysmem, 6 noubwc+nolrz, 7 BC descomprimido, 8 buffer único 512 MB,
  9 sem robustBufferAccess/robustness2, 10 flushall+syncdraw, 11 depth float32. Vai para
  `logs/turnip_bisect.txt` e para o topo do `autoteste.txt`.
- **`drivers/TurnipSupport.java`:** `SOC_MODEL` → Adreno → geração → estável/experimental/sem suporte,
  na aba Drivers; `TU_DEBUG=sysmem` automático no A830 e A710/720/722; `FD_DEV_FEATURES` no Samsung
  A740; proteção contra driver que fecha o jogo em 30 s (o seguinte usa o do sistema); linha
  `GPU: ...` no logcat; cache de pipelines por driver (`0076`).
- Detalhes: [TURNIP.md §7–8](TURNIP.md).

---

## 9. Lições

Condensado de [RENDER_NATIVO.md §7.9, §9](RENDER_NATIVO.md#9-lições-aprendidas).

1. **Patch publicado nunca se altera.** O `apply-patches.sh` marca como aplicado; a correção do
   `0066` se perdeu e teve de sair como `0067`.
2. **Detectar dynamic rendering antes de depender dele.** O driver do Adreno 650 é Vulkan 1.1; o
   passo 4 precisou de render pass (`0078`).
3. **"Sem leitor" não é "morto".** Só conta leitura por draws saltados (`0069`).
4. **O autoteste pega o que um aparelho esconde.** O lutador sumido no Mali não aparecia no RP5; cada
   parte do modo direto virou chave ao vivo (`0072`).
5. **Confirmar as hipóteses da captura no jogo novo** (ex.: nada desenha entre o resolve da
   profundidade e o quad).
6. **Aprender, depois agir.** Os passos observam o caminho normal, guardam o destino e só depois
   substituem, com fallback em qualquer diferença.
7. **Resolve não é só cópia (BGRA/troca R/B).** `RB_COPY_DEST_INFO` pode trocar R/B, endian ou
   aplicar expoente; o passo 4 ficou um dia parado por causa do `copy_dest_swap = 1` (`0073`).
8. **Regra do quad saltado:** antes de saltar um quad, ver no mapa do frame se algum draw depois
   **carrega** o render target dele (`tools/rt_after_quad.py`); se carrega, o compute tem de escrever
   o RT também, ou o passe não é saltado.
9. **Marcas velhas (stale marks):** o `0086` apagava a marca do passo 4 "RT sem a imagem" ao saltar
   um quad e a imagem final virou só o brilho desfocado; o `0087` desfez.
10. **Barreiras:** um compute que lê textura escrita pelo passo 4, por cópia ou outro compute precisa
    de barreira para escritas de alvo de cor/cópias/computes (`0088`; sem ela, imagem amarela).
11. **Quando duas otimizações quebram a imagem igual, suspeite do que elas têm em comum** (as duas
    leram a mesma textura sem barreira). E medir a parte do passe antes de otimizar (sombra 3–7%).
12. **Abaixo de 1x o tamanho vem da textura**, não do resolve nem de constantes: 1280x720 (chave),
    960x540 (imagem), 960x544 (retângulo do resolve).
13. **Transferências do modo direto:** testar **cada tipo** no autoteste; o jogo pode ler
    profundidade como cor pelo EDRAM, e só aparece em cena com fundo distante.

---

## 10. Checklist curto para a atualização de hoje

- [ ] Trazer para o DF os genéricos: `0068` (dedupe + null draws; sem o `post_lite`, que é do BL),
  `0069`, `0070`, `0071`–`0074` + `0078`/`0079` (passo 4), `0073`/`0075`/`0076` (partes do modo direto,
  `keep_*`), `0072` (chaves `HotReload`), `0077` (passo 4 desligado no Turnip).
- [ ] Autoteste no DF: `RenderSelfTest` + `nativeGetCvar` + congelar a luta + export automático.
- [ ] Rodar o autoteste em RP5 e RG Cube: tudo `igual`; se `sem transferencias ...`/`com ...`
  mudar, ajustar o `keep_*` padrão por tipo.
- [ ] Diagnósticos: no mínimo `0058` (readback dos resolves) e as linhas do passo 4/dedupe.
- [ ] Medir (perf + captura + timing): achar o passe no topo; só então pensar em passo nativo.
- [ ] Sombra/silhueta 512x512: somar o tempo dos draws; no Mali, A/B pela linha perf.
- [ ] Resolução: `0089` **junto com** `0091`; oferecer 540p (75%) e não depender de 480p (67%);
  conferir as linhas `Rendering below 1x` e `cargas` perto de 0 a 540p.
- [ ] Predefinições por SoC (tabela do §6.3) ajustadas pelas medidas do B3.
- [ ] 120 FPS: modo da tela seguindo o FPS (não forçar 60 Hz); 120 real só com a lógica de tempo
  corrigida; interpolação como opção ([TAXA_DE_QUADROS.md](TAXA_DE_QUADROS.md) §7).
- [ ] Opções de desenvolvedor atrás de um modo de desenvolvedor, se for o caso.
- [ ] Export de logs final de cada aparelho guardado com a data.
