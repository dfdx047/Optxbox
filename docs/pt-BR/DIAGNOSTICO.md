# Diagnóstico: Logs que Todo Port Precisa Ter

[English](../en/DIAGNOSTICS.md) · **Português (Brasil)**

Este documento lista os logs, as capturas e os testes no jogo que um port Android de um jogo de
Xbox 360 recompilado precisa oferecer, e explica como ler cada um. Eles são a medição por trás de cada
decisão do [GUIA_DE_PORT.md](GUIA_DE_PORT.md) e do [RENDER_NATIVO.md](RENDER_NATIVO.md), e a entrada que
o OptXbox lê ([FERRAMENTA.md](FERRAMENTA.md)). A implementação de referência é o Dragon Burst (patches do
SDK e launcher), feita sobre a instrumentação do Dragon Fury.

## Sumário

1. [Diagnósticos obrigatórios](#1-diagnósticos-obrigatórios)
2. [Linhas de log do runtime](#2-linhas-de-log-do-runtime)
3. [Linhas de log do renderizador nativo](#3-linhas-de-log-do-renderizador-nativo)
4. [Captura de frames (.dfc)](#4-captura-de-frames-dfc)
5. [Arquivos de log do app](#5-arquivos-de-log-do-app)
6. [Autoteste do render no jogo](#6-autoteste-do-render-no-jogo)
7. [Exportar logs](#7-exportar-logs)
8. [O que enviar ao relatar um problema](#8-o-que-enviar-ao-relatar-um-problema)

---

## 1. Diagnósticos obrigatórios

| Diagnóstico | O que responde | Referência |
|---|---|---|
| Linha `perf` a cada 5 s | fps, GPU ms por frame e por categoria, resolves, passes, draws | patches 0016/0017/0018/0022 do DBZ3 |
| Linha `fins de passe` | o que parte os passes de render | DBZ3 0033/0043 |
| Captura `.dfc` de dois frames | o frame inteiro: registradores, draws, resolves, shaders, memória | DBZ3 0027 |
| Leitura de volta dos resolves, eventos de textura e resultado dos draws na captura | o que a GPU desenhou de fato, a vida das texturas, que draws rodaram | Dragon Burst 0058, 0061, 0062 |
| Tempo de GPU por draw (`.dfc.timing.txt`) | que shaders e passes custam mais | DBZ3 0034 |
| Linha `rt_direct:` | quantos resolves e restauros os render targets diretos eliminam | DBZ3 0032 |
| Linhas do renderizador nativo | se cada passo nativo está ativo e, se não, por quê | Dragon Burst 0065–0072 |
| Diagnósticos de abertura e de espera | se o jogo está travado e em quê | Dragon Burst 0055/0056 |
| `gpu_stats.log` | clock, carga e temperatura da GPU pelo kernel | launcher (`GpuStatsSampler`) |
| `controles.log` | trocas de layout de toque e detecção de luta/menus | launcher (`HelperEngine`) |
| Autoteste do render no jogo | que otimização muda a imagem e quanto cada uma vale | launcher (`RenderSelfTest`) |
| Botão **Exportar logs** | tudo isso num zip em `Download/`, sem adb | launcher (`LogExporter`) |

As linhas de desempenho só são escritas com **Diagnóstico de desempenho** ligado (launcher, aba
Depuração; cvar `dbz3_perf_logging`), o que também liga o `gpu_stats.log` e o `controles.log`. Faça os
testes de desempenho com o **Log detalhado** desligado: no DBZ3 um log em nível debug escreveu 222 mil
linhas em ~6 minutos.

Todas as linhas do runtime começam com o prefixo `dbz3: ` (mantido de propósito no Dragon Burst).

---

## 2. Linhas de log do runtime

### 2.1 Linha de desempenho (a cada 5 s)

```
dbz3: perf fps=… frames=… window=…s max_frame_ms=… backend=vulkan cfg=scale:…x… msaa:… cp_wait=…ms/f
    gpu_ms avg=… max=… >16.7=N >20=N
    | outros=…ms desenho=…ms/Np transfer=…ms/Np resolve=…ms/Np texturas=…ms/Np swap=…ms/Np draws=N
    | pior: … | resolves=R/f (X Mpx, atalho=…, sem_memoria=…) LxA:n … | cargas=…
```

| Campo | Significado |
|---|---|
| `fps`, `frames`, `window` | frames apresentados na janela e a duração dela |
| `max_frame_ms` | pior frame da janela |
| `cp_wait` | tempo que o command processor esperou por frame (se a GPU está bem abaixo do orçamento e o fps continua baixo, o problema não é a GPU) |
| `gpu_ms avg/max` | tempo de GPU por frame pelos timestamps do Vulkan; `>16.7` e `>20` contam os frames acima desses limites |
| `desenho` | passes de render com draws, incluindo o custo de carregar e gravar os tiles em cada passe |
| `resolve` | cópias EDRAM → memória/textura **e** a quebra de passe e o esvaziamento da GPU que cada uma força |
| `transfer` | cópias entre configurações de render target que compartilham EDRAM (propriedade) |
| `texturas` | upload/untile de texturas, incluindo as relidas depois de um resolve |
| `swap` | apresentação (presenter, escala, FSR) |
| `outros` | o resto (barreiras soltas, compute fora de passe) |
| `/Np` | número de passes daquela categoria por frame |
| `pior:` | categorias do pior frame da janela |
| `resolves=R/f` | resolves por frame, megapixels, quantos usaram o atalho direto para a textura (`atalho`) e quantos pularam a memória do guest (`sem_memoria`), e depois a contagem por tamanho |
| `cargas` | cargas de texturas por frame |

Como ler, em ordem:

1. **gpu_ms** contra o orçamento (16,7 ms para 60 fps, 33,3 ms para 30).
2. **Categorias:** `desenho` alto → shaders pesados ou muitos fins de passe no meio das cenas; `resolve`
   alto → cada cópia da tela fecha o passe (numa GPU tiler esse é o custo, não a cópia); `transfer`
   alto → cópias entre configurações que compartilham EDRAM, ou um `Clear()` 4x que depois tem de ir
   para 1x; `texturas` alto → cargas ou descompressão de texturas no meio do jogo.
3. **Fins de passe** (linha seguinte).

### 2.2 Fins de passe por causa

```
dbz3: fins de passe N/f | <causa>:<linha> X/f | …
```

O número de fins de passe de render por frame e as causas: `barreira de imagem (amostrar)`,
`barreira de imagem (render target)`, `mudanca_de_render_target`, `barreira de buffer (upload)` ou uma
linha do código. As barreiras de imagem dizem o destino (amostrar, carga, cópia, general, render
target, desde o DBZ3 0043). Foi o diagnóstico que mais fez diferença no DBZ3: nas GPUs tiler, o número
de passes por frame acompanhou o fps mais de perto do que qualquer outra métrica.

### 2.3 Outras linhas de desempenho

| Linha | Significado |
|---|---|
| `dbz3: perfil por draw: N draws, X ms (custo fixo por passe Y ms) \| PS <hash> Xms/Nd \| …` | tempo de GPU por pixel shader durante uma captura (cada draw no seu passe, por isso inflacionado) |
| `dbz3: rt_direct: N resolves eliminados, M restauros ignorados (600 frames)` | resolves eliminados e draws de restauro saltados pelos render targets diretos |
| `dbz3: tiron <ms> ms (vulkan cp_wait <ms> ms) \| …` | um travão (frame acima de 34 ms) com o tempo gasto em shaders, pipelines, pipelines provisórios, transferências de render target, texturas e espera da GPU; `tiron congelado` para frames escondidos pela compilação assíncrona |
| `dbz3: sinais de textura como spec constants: …, LOD implicito: …` | se os shaders especializados (0035) estão ativos |
| `dbz3: atalho resolve->textura nao aplicado (motivo N) dest=…` | por que um resolve não usou o atalho direto para a textura (por exemplo 6: a textura ainda não existe, normal no primeiro frame) |
| `dbz3: swap fb=… fetch: base=… fmt=… …` | cada variante nova do fetch constant do frontbuffer no swap (Dragon Burst 0060) |
| `dbz3: LOD bias dos fetch constants ignorado (diagnostico)` | a chave de diagnóstico do LOD bias (0063) está ligada |

### 2.4 Diagnósticos de abertura e de travamento

| Linha | Significado |
|---|---|
| `dbz3: gpu-diag t=…s frames=… irq_vblank=… irq_cp=… cp_counter=… ring_rptr=… ring_wptr=… vblank_hz=…` | a cada 2 s: frames apresentados, interrupções por fonte, ponteiros do ring buffer |
| `dbz3: GPU: SoC … Adreno … (…) Turnip <nível> [TU_DEBUG=…] kgsl=… driver=…` | uma vez no início (launcher, logcat): Snapdragon e Adreno detectados, nível de suporte do Turnip, `TU_DEBUG` automático, se `/dev/kgsl-3d0` existe, driver carregado (`sistema` = driver do sistema); veja [TURNIP.md](TURNIP.md#7-o-que-o-dragon-burst-faz-2026-10-16) |
| `dbz3: VdSwap #n` | cada swap do guest |
| `dbz3: esperas longas (>= Ns): …` e `dbz3: espera <s>s <tipo> "<thread>" …` | aos 10 s e aos 20 s, as threads do guest presas numa espera, com o objeto e quantos sinais ele recebeu |

Se os frames param e uma thread espera para sempre por um objeto que foi sinalizado, o bug está na
sincronização do runtime, não na GPU (Dragon Burst 0054/0057).

---

## 3. Linhas de log do renderizador nativo

Cada passo nativo registra quando ativa, registra contadores periodicamente e diz por que não pode
rodar. Todas as linhas têm limite de frequência.

| Linha | Passo | Significado |
|---|---|---|
| `render nativo: imagem final direta (N copias, M resolves saltados)` | 1 | cópias finais e resolves para o frontbuffer saltados |
| `render nativo: profundidade linear -> <endereço>` | 2 | destino aprendido |
| `render nativo: profundidade linear por compute (N frames, A=… B=…)` | 2 | ativo, com as constantes lidas |
| `render nativo: profundidade linear ainda nao (N)` | 2 | não pronto: 1 sem fonte única de profundidade, 2 sem textura de destino, 3 textura sem STORAGE, 4 pipeline do compute não pronto |
| `render nativo: profundidade linear falhou (N), volta ao caminho normal` | 2 | volta ao caminho normal |
| `render nativo: N draws nulos, M resolves repetidos e K sem leitor saltados (D destinos sem leitor agora)` | 3 | contadores de draws nulos, resolves repetidos e resolves mortos |
| `resolves: <endereço> (N KB) sem leitor ha N escritas, deixa de ser resolvido` | 3 | um destino lido só por draws saltados deixa de ser resolvido |
| `resolves: <endereço> voltou a ser lido, volta a ser resolvido` | 3 | um leitor real voltou; o resolve volta a ser feito |
| `passe sem carregar a cor (LxA em LxA; N ate agora)` | 3 | passes abertos sem carregar a cor (DONT_CARE) |
| `render nativo: passes desenhados direto na textura: N (D desistencias, S assinaturas)` | 4 | passes desenhados direto na textura |
| `render nativo: desenho direto na textura <endereço> abandonado (<motivo>); assinatura <sig> banida` | 4 | desistiu e baniu a assinatura (motivos: outro resolve, outro alvo antes do resolve, a textura é lida no próprio passe, draw fora da área, fim do frame) |
| `render nativo: o render target ainda era preciso depois do passe <sig> (<motivo>); fica banido` | 4 | um passe posterior precisou do conteúdo do render target |
| `passo 4: N assinaturas (R prontas, B banidas), F feitos, D desistencias; aprender falhou: …; inicio falhou: …` | 4 | a cada 3000 frames: por que aprender ou começar falhou (resolve diferente, outro alvo; sem previsão, banida, ainda aprendendo, área, texturas, não renderizável) |
| `passo 4: resolve de outro alvo (base … / … pitch … vs passe … …)` | 4 | o resolve veio de outro render target que não o do passe |
| `render nativo: pipeline BGRA ainda a compilar, passe … pelo caminho normal (N vezes)` | 4 (0073) | o passe com troca R/B esperou pelo pipeline B8G8R8A8; vai pelo render target sem banir |
| `rt_direct transferencia saltada/mantida: C0@0 pitch16 1x -> D0@0 pitch16 1x` | RT diretos (0073: cada par uma vez) | que transferências entre imagens o modo direto salta; se uma delas fizer falta, `dbz3_rt_direct_drop_transfers = false` muda a imagem no autoteste |

Se um passo está ligado no launcher e nenhuma das suas linhas aparece no log, ele nunca ativou. Foi
assim que o autoteste de 2026-10-16 14:06 mostrou que o passo 4 não tinha ligado no RG Cube.

---

## 4. Captura de frames (.dfc)

### 4.1 Como tirar uma captura

Menu do jogo (Back + Start, ou o botão de pausa) → **Sistema** → **Capturar 2 frames**. Os dois frames
seguintes são gravados em `logs/capture/<data>-<hora>.dfc` e entram no Exportar logs. Tire a captura na
cena em estudo, com as mesmas opções da medição de desempenho.

### 4.2 Formato

Binário little-endian: `b"DFC1"` e depois registros `<u32 tipo><u32 tamanho><corpo>`.

| Tipo | Nome | Corpo |
|---|---|---|
| 1 | regs | `u32 n`, n × (`u32 índice`, `u32 valor`): registradores da GPU escritos desde o registro anterior |
| 2 | draw | `u32 prim, u32 index_count, u32 ib_32bit, u32 ib_endian, u32 ib_base, u32 ib_size, u64 vs_hash, u64 ps_hash, u32 draw_index` |
| 3 | copy | resolve, com o estado atual dos registradores (`RB_COPY_*`, scissor); o draw anterior com `RB_MODECONTROL = 6` é o retângulo do resolve |
| 4 | swap | `u32 frontbuffer, u32 largura, u32 altura, u32 frame_index` (desde o 0060, precedido pelos registradores do swap) |
| 5 | shader | `u32 tipo (0 VS, 1 PS), u64 hash, u32 n_dwords`, dwords do ucode Xenos |
| 6 | memory | `u32 endereço físico, u32 n`, n bytes da memória do guest lida pelos draws seguintes (vértices, índices, texturas) |
| 7 | text | comentário UTF-8 (por exemplo `dbz3 capture frames=2 resolve_readback=1`) |
| 8 | leitura de volta do resolve | `u32 endereço físico, u32 len`, bytes que a cópia anterior escreveu, lidos de volta da GPU (só no primeiro frame capturado, até 160 MB) |
| 9 | evento de textura | `u32 tipo (1 carga, 2 invalidação), u32 base, u32 l, u32 a, u32 formato, u32 flags` (flags: bit 0 base, 1 mips, 2 substituição, 3 scaled; invalidação: bit 4 pela GPU) |
| 10 | resultado do draw | `u32 draw_index, u32 linha do return em IssueDraw, u32 resultado` |

Os hashes são os do Xenia (`ucode_data_hash`), os mesmos que as chaves do runtime usam.

Opcional: `<captura>.dfc.timing.txt`, uma linha por draw da captura,
`draw ms acima_do_minimo vs ps prim indices rt_pitch rt_base msaa`, medida com cada draw no seu próprio
passe.

### 4.3 Ferramentas de análise

| Comando | Saída |
|---|---|
| `python3 -m optxbox timeline captura.dfc [--frame N] [--draws]` | mapa de passes: passes por configuração de render target, resolves (origem, tamanho, destino, leitores), swap |
| `python3 -m optxbox analyze captura.dfc --device mali` | padrões A–D e o que tentar ([PADROES.md](PADROES.md)) |
| `python3 -m optxbox shaders captura.dfc --dump pasta/` | ucode de cada shader, desmontado se existir `xdisasm` |
| `python3 tools/dfc_parse.py captura.dfc [--draws] [--regs] [--dump-shaders] [--dump-mem]` | mapa de passes e dumps brutos (ferramenta do Dragon Fury / Dragon Burst) |
| `python3 tools/dfc_textures.py captura.dfc --out pasta --resolves` | um PNG por resolve do primeiro frame (registro 8), com a porcentagem de pixels não pretos |
| `python3 tools/dfc_textures.py captura.dfc --out pasta --eventos [--addr 0DE59000]` | linha do tempo de resolves, cargas e invalidações de texturas, e os draws que as leem (registros 9 e 10) |
| `python3 tools/dfc_textures.py captura.dfc --out pasta [--draws 200-260] [--addr X]` | as texturas lidas pelos draws, decodificadas da memória capturada (8_8_8_8, DXT1, DXT2_3, DXT4_5) |

O `dfc_textures.py` precisa do OptXbox (pasta irmã `../optxbox`, `~/Optxbox` ou `OPTXBOX=/caminho`). Sem
a leitura de volta, os resolves que usam o atalho em "modo rápido" nunca chegam à memória do guest e
saem zerados.

---

## 5. Arquivos de log do app

Todos na pasta `logs/` do app.

| Arquivo | Escrito por | Conteúdo |
|---|---|---|
| `<app>_last.log` (`dragonburst_last.log`) | runtime | o log da sessão; todas as linhas `dbz3:`, mais as linhas `autoteste:` do autoteste |
| `gpu_stats.log` | `GpuStatsSampler` | a cada 5 s: `HH:mm:ss clk_mhz min= avg= max= trocas= busy% avg= max= temp=…C`, amostrado 4 vezes por segundo do KGSL (Adreno) ou do devfreq (outros); uma linha de cabeçalho diz que arquivos foram lidos, ou que não há acesso a eles |
| `controles.log` | `HelperEngine` | `troca -> luta/menus (bandeira=…)` e `troca -> mapa / fora do mapa` nas trocas de layout; a cada ~0,5 s, quando muda, `battle=… free_camera=… lado=… layout=…` |
| `lutadores.bin` | `HelperEngine` | blocos brutos dos lutadores para a engenharia reversa da detecção do lado |
| `autoteste.txt`, `autoteste_NN.jpg` | `RenderSelfTest` | relatório do autoteste e uma captura de tela por estado |
| `capture/*.dfc`, `capture/*.dfc.timing.txt` | runtime | capturas de frames |

O `gpu_stats.log` explica travadinhas: compare com o `max_frame_ms` e o `gpu_ms` da mesma janela. No
DBZ3 a carga da GPU não descia com opções mais leves porque o governador baixava o clock para mantê-la
alta; um clock caindo ao mesmo tempo que um frame longo aponta para o governador, não para trabalho a
mais.

---

## 6. Autoteste do render no jogo

O autoteste responde a duas perguntas sem PC: que otimização muda a imagem, e quanto cada uma vale
neste aparelho.

### 6.1 Como rodar

1. Comece uma luta offline (o teste se recusa a começar fora de uma luta).
2. Abra o menu do jogo → **Sistema** → **Autoteste do render**.
3. Não toque no aparelho até a linha de estado na parte de baixo da tela dizer que o teste terminou.
4. O zip de logs é exportado sozinho para `Download/`; o nome aparece na tela.

### 6.2 Como funciona

1. **Congelar.** Guarda o valor atual de cada chave que vai mexer e liga `freeze_game = true` (a imagem
   da luta fica parada). Desde o 0073 a referência é **a configuração atual** (antes ligava todas as
   otimizações da lista, o que escondia as diferenças de config entre aparelhos); chaves que o build
   não conhece ficam de fora. A config usada vai na 4.ª linha do relatório.
2. **Referência.** Depois de 3,5 s tira duas capturas de tela com 0,6 s de intervalo. A diferença entre
   elas é o **ruído** (elementos animados que se mexem mesmo com o jogo congelado).
3. **Uma chave trocada de cada vez.** Para cada otimização: troca só ela (`sem X` se estava ligada,
   `com X` se estava desligada), espera 3,5 s, tira
   uma captura de tela, compara com a referência, espera 4,5 s. Cada estado dura ~8 s, para pelo menos
   uma janela perf de 5 s cair dentro dele. Um estado final desliga **tudo**.
4. **Comparar.** As capturas são feitas com `PixelCopy` da superfície do jogo e reduzidas para 320x180
   (o bastante para ver um efeito faltando, sem sofrer com o serrilhado). Um pixel conta como mudado se
   algum canal diferir em mais de 24. O teste também calcula o PSNR.
5. **Veredito** para cada estado:

   | Pixels mudados | Veredito |
   |---|---|
   | ≤ 2 × ruído + 0,05% | `igual` |
   | < 2,0% | `PEQUENA diferenca` |
   | ≥ 2,0% | `DIFERENTE` |

6. **Restaurar e exportar.** Devolve cada chave ao valor guardado, escreve `logs/autoteste.txt` e chama
   o Exportar logs.

Um `DIFERENTE` com uma chave **desligada** quer dizer que essa chave, quando ligada, muda a imagem: é a
causa provável de um defeito visual.

### 6.3 Chaves cobertas (Dragon Burst)

| Rótulo do estado | Cvar |
|---|---|
| imagem final direta (passo 1) | `dbz3_bl_native_present` |
| profundidade linear por compute (passo 2) | `dbz3_bl_native_linear_depth` |
| resolves repetidos/sem leitor (passo 3) | `dbz3_resolve_dedupe` |
| draws nulos (passo 3) | `dbz3_skip_null_draws` |
| preparacao do motion blur (passo 3) | `dbz3_bl_native_post_lite` |
| passe sem carregar a cor (passo 3) | `dbz3_discard_full_overwrite` |
| passes direto na textura (passo 4) | `dbz3_render_into_texture` |
| copia por desenho no atalho resolve -> textura (0095, desligado por padrão: o estado é "com ...") | `dbz3_direct_resolve_draw` |
| resolves servidos pela textura do passo 4 (0096, desligado por padrão) | `dbz3_rit_serve_resolves` |
| escritas sem leitor neutras (passo 3) (0097, desligado por padrão) | `dbz3_resolve_dedupe_unread_neutral` |
| RT diretos: restauros ignorados | `dbz3_rt_elide_restores` |
| RT diretos: restauro da profundidade | `dbz3_skip_depth_restore` |
| RT diretos: Clear 4x direto em 1x | `dbz3_clear_to_1x` |
| RT diretos: transferencias saltadas (0073) | `dbz3_rt_direct_drop_transfers` |
| RT diretos: limpa as imagens irmas (0073) | `dbz3_rt_direct_clear_siblings` |
| transferencias profundidade->profundidade (0075) | `dbz3_rt_keep_dd` |
| transferencias cor->profundidade (0075) | `dbz3_rt_keep_cd` |
| transferencias profundidade->cor (0075) | `dbz3_rt_keep_dc` |
| transferencias cor->cor (0075) | `dbz3_rt_keep_cc` |
| uploads antes do passe | `dbz3_hoist_uploads` |
| resolve: leitura logo no fim | `dbz3_resolve_early_transition` |
| render targets diretos (DF) | `dbz3_rt_direct` |
| resolve sem memoria (DF) | `dbz3_direct_resolve_skip_memory` |

Toda chave da lista precisa ter o ciclo de vida `HotReload`, para mudar ao vivo. O Dragon Burst 0072
tornou ao vivo as partes dos render targets diretos por esse motivo.

### 6.4 Como ler o resultado

- `autoteste.txt`: uma linha por estado, `<rótulo> <mudados>% pixels, PSNR <dB> -> <veredito>`, depois
  da linha do ruído da referência.
- `autoteste_NN.jpg`: captura de tela de 640x360 de cada estado, em ordem (00 e 01 são a referência).
- **Cruzamento com o desempenho:** cada estado escreve `autoteste: inicio '<rótulo>'` no log da sessão.
  As linhas perf entre dois desses marcadores dão o GPU ms com aquela chave desligada; a diferença para
  a referência é quanto a chave vale. Foi assim que os valores de
  [RENDER_NATIVO.md, seção 8](RENDER_NATIVO.md#8-resultados-do-autoteste-2026-10-16) foram obtidos.

---

## 7. Exportar logs

Disponível em três lugares: no launcher (aba Depuração, Logs), no menu do jogo (Sistema → Exportar
logs) e automaticamente no fim do autoteste. Grava `<App>-logs-AAAAMMDD-HHMMSS.zip`
(`DragonBurst-logs-…zip`) em `Download/` pelo MediaStore, visível por adb ou MTP.

| Entrada | Conteúdo |
|---|---|
| `aparelho.txt` | versão do app, fabricante e modelo, versão do Android e nível de API, SoC e se é Adreno, hardware/board, driver Vulkan ativo, drivers instalados, verificação dos arquivos do jogo, mods (ligados ou não), pack de texturas ativo, propriedades `getprop` ligadas a gráficos |
| `logcat.txt` | o logcat do app (formato `threadtime`); o jogo roda no mesmo processo, então inclui as linhas `dbz3` do runtime |
| `logs/*` | todos os arquivos da pasta `logs/` (seção 5) |
| `logs/capture/*.dfc` | **só a captura mais recente** (pode ter dezenas de MB) |
| `logs/capture/*.timing.txt` | todos os arquivos de tempo por draw (são pequenos) |
| `<jogo>.toml` (`burstlimit.toml`) | a configuração do runtime escrita pelo launcher |
| `cvars.txt` | overrides manuais (pode estar vazio) |
| `cache/*.log` | logs da pasta de cache do app |

O `optxbox report` lê este zip direto ([FERRAMENTA.md](FERRAMENTA.md#4-uma-rodada-de-testes)). Ele não
lê o `autoteste.txt`; abra esse arquivo a partir do zip.

---

## 8. O que enviar ao relatar um problema

1. Ligue o **Diagnóstico de desempenho**. Deixe o **Log detalhado** desligado em relatos de desempenho;
   ligue-o só para crashes ou erros.
2. Reproduza o problema numa cena fixa, num aparelho.
3. Se a imagem estiver errada: tire uma captura durante o problema e depois rode o autoteste do render
   na mesma luta.
4. Exporte os logs.
5. Envie:
   - o texto do `optxbox report` (ou o próprio zip quando for pedido, normalmente num problema visual ou
     num crash);
   - uma frase sobre o que você viu na tela (travou, piscou, ficou preto, cores erradas, controles);
   - o aparelho, o horário do problema e a cena;
   - qualquer opção que você mudou em relação ao padrão.

Para problemas de GPU e driver em aparelhos que não temos, o teste de GPU que o jogador roda dá um
relato melhor que esta lista: veja [TESTE_DE_GPU.md](TESTE_DE_GPU.md).
