# 120 FPS: nativo e interpolado

Como funcionam os dois modos de 120 FPS do Dragon Burst e como levá-los para outro port (o Dragon
Fury é o próximo). É o item 2 da regra fixa do [GUIA_DE_PORT.md §13](GUIA_DE_PORT.md#13-regra-fixa-de-todos-os-ports).

Patch do Dragon Burst: `0092-frame-interpolation` (SDK, presenter Vulkan) mais o app
(`GameActivity`, `DisplayRates`, `GameConfig`, launcher e menu do jogo).

## Conteúdo

1. [Os dois modos](#1-os-dois-modos)
2. [120 nativo: o que define a taxa de quadros](#2-120-nativo-o-que-define-a-taxa-de-quadros)
3. [O modo da tela no Android](#3-o-modo-da-tela-no-android)
4. [120 interpolado: geração de quadros no presenter](#4-120-interpolado-geração-de-quadros-no-presenter)
5. [Logs, linha perf e autoteste](#5-logs-linha-perf-e-autoteste)
6. [Validação](#6-validação)
7. [Como portar para outro jogo](#7-como-portar-para-outro-jogo)

---

## 1. Os dois modos

| Opção do launcher | Jogo | Tela | Custo | Latência |
|---|---|---|---|---|
| 30 FPS | 30 (`frame_rate = "30"`) | 60 Hz | 1x | - |
| 60 FPS | 60 (`frame_rate = "60"`) | 60 Hz | 2x | - |
| 120 (nativo) | 120 (`frame_rate = "120"`) | 120 Hz | 4x os quadros de 30 FPS, cada um em menos de 8,3 ms de GPU | - |
| 120 (interpolado) | 60 (`frame_rate = "60"`, `dbz3_frame_interpolation = true`) | 120 Hz | 60 FPS mais cerca de 1-3 ms por quadro gerado | +1 quadro da tela (8,3 ms) |

As duas opções de 120 só aparecem se a tela tiver um modo de 110 Hz ou mais na resolução atual
(`DisplayRates.supports120`). O Retroid Pocket 5 (AMOLED 1080p de 60 Hz) e o RG Cube mostram só
30/60, com o aviso "120 FPS precisa de uma tela de 120 Hz; esta vai até 60 Hz". O AYN Odin 3 tem
tela de 120 Hz e é o aparelho de teste dos dois modos.

As predefinições continuam com 30/60 e não mexem num modo de 120 escolhido (`withPreset` mantém a
taxa, a não ser que a predefinição seja de 30 FPS).

## 2. 120 nativo: o que define a taxa de quadros

A cadeia no SDK e no jogo:

1. O código do jogo (Burst Limit Recompiled, `src/burstlimit_patches.cpp`) traduz `frame_rate` em
   duas coisas: o **intervalo de quadros** do guest em `0x826DE600` (vblanks por tick do jogo: 2 =
   30 FPS, 1 = qualquer outra taxa, forçado pelos hooks `BurstLimit60FpsForceCap`) e a **taxa de
   vblank** do guest via `rex::graphics::SetGuestVblankRate` (60, 120, 144, ou 1000 para "sem limite").
2. A thread `GPU VSync` do SDK (`src/graphics/graphics_system.cpp`) gera a interrupção de vblank nessa
   taxa (dorme até cerca de 1 ms antes e depois cede, para 120/144 Hz ficarem regulares).
3. Com intervalo 1 o jogo espera o próximo vblank, então a taxa de vblank é a taxa de quadros:
   `frame_rate = "120"` dá 120 quadros diferentes por segundo.

**O jogo mantém a velocidade a 120?** O Burst Limit Recompiled do PC foi feito para isso: a opção
tem 120, 144 e sem limite, e o autor documenta que "com 1 [o jogo] espera o próximo vblank, e a
simulação segue o tempo que realmente passou, então a taxa de vblank define a taxa de quadros". As
correções que ele traz para taxas acima de 30 confirmam que a lógica é por tempo e listam o que não
era:

- pausa / sair da luta / "Reset Standing Position" do Training dependem de um contador de ticks que
  com intervalo 1 é sempre 0 (`BurstLimit60FpsSkipTickGate`);
- o tempo de jogo, que contava quadros apresentados (`BurstLimitPlayTime`, agora segundos reais);
- as cenas do modo história, cujos relógios de movimento eram arredondados a quadros de 30 FPS
  (`BurstLimitDramaSmoothMotion`).

**Veredito para o Burst Limit:** o 120 nativo funciona na velocidade normal por construção
(simulação por tempo, o mesmo caminho do 120/144 do PC), então é oferecido, marcado como
**experimental**, porque:

- não foi validado do nosso lado: não temos o executável do jogo aqui para ler o código dos ticks, e
  cenas e online não foram testados a 120 (no online os dois jogadores simulam a mesma luta);
- a GPU tem de terminar cada quadro em 8,3 ms. O RP5 (Adreno 650) mede 13,5-20 ms por quadro a 720p,
  então o 120 nativo é para Snapdragon 8 Gen 2 ou mais novo.

A interpolação é o caminho recomendado para 120. Para conferir o 120 nativo num aparelho de 120 Hz: a
linha perf tem de mostrar `game_fps` perto de 120 e `presented_fps` perto de 120, e o relógio do
round tem de descer um segundo por segundo real (cronômetro em 20 segundos do relógio; um erro de 2x
aparece na hora).

Num jogo cuja lógica avança um passo fixo por quadro (a maioria dos jogos de 360 feitos para 30 ou
60), o 120 nativo deixa o jogo 2-4x acelerado até cada passo fixo ser encontrado e escalado. Isso é
por jogo; até estar feito, publique só o modo interpolado.

## 3. O modo da tela no Android

O `GameActivity` forçava sempre um modo de 60 Hz (`requestSixtyHz`), então um jogo a 120 FPS aparecia
a 60 Hz. Agora ele segue a taxa de saída escolhida (`requestDisplayRate(hz)`):

- 60 Hz para 30/60 FPS, 120 Hz para os dois modos de 120 (`FrameMode.outputHz`);
- o modo é pedido **pelo id** (`preferredDisplayModeId`, mesma resolução; `DisplayRates.pickMode`
  pega a taxa exata, ou para 120 o modo mais alto entre 110 e 125 Hz) e a superfície do SDL é
  marcada com `Surface.setFrameRate(hz, FRAME_RATE_COMPATIBILITY_FIXED_SOURCE)`. O motivo é o do
  código antigo: o `preferredRefreshRate` sozinho é uma sugestão que vários fabricantes ignoram, e um
  jogo a 60 FPS numa FIFO de 120 Hz com um relógio que oscila 1 ms mostra quadros por 1 ou 3 vblanks
  (judder de 8/25 ms);
- sem modo de 120 Hz: registra `Ecra: sem modo de 120 Hz nesta tela (maximo 60 Hz): fica o de 60 Hz`
  e fica a 60;
- o menu do jogo muda o modo ao vivo (`InGameActions.setDisplayRate`);
- a taxa real da tela vai para o runtime: `NativeGameState.setDisplayHz` (JNI) ->
  `rex::perf::SetDisplayRefreshRate`, na inicialização, três segundos depois de cada mudança da
  superfície, e a cada mudança do `DisplayManager`. O presenter só gera quadros quando essa taxa
  permite.

## 4. 120 interpolado: geração de quadros no presenter

### 4.1 Onde e quando

- **No presenter Vulkan, na saída do guest** (o frontbuffer que o jogo apresentou), antes dos efeitos
  de apresentação (bilinear, CAS, FSR 1). Motivos: não depende do jogo (nenhum dado do jogo); roda na
  resolução do jogo (921.600 pixels a 720p contra 2.073.600 na saída 1080p); o quadro gerado passa
  pelos mesmos efeitos que os reais (nitidez, faixas pretas); e o teste do HUD (pixel que não mudou) é
  exato antes de qualquer reescala. O custo: os efeitos de apresentação rodam duas vezes por quadro
  do jogo (um FSR 1 a mais por quadro do jogo quando o FSR está ligado).
- **Quando:** um quadro novo do guest (um número de série por imagem do mailbox separa-o de um
  repaint), com `dbz3_frame_interpolation` ligada, swapchain **FIFO** e tela de pelo menos 1,8x a
  taxa do jogo (`GetGuestVblankRate`, 60 -> 108 Hz). É genérico: um jogo a 30 FPS numa tela de 60 Hz
  também serve.
- **Ritmo:** o `PaintAndPresentImpl` pega a saída do guest uma vez e apresenta o quadro gerado e,
  logo depois, o real. A FIFO mostra-os em vblanks seguidos, sem timer nenhum. O quadro real chega à
  tela um quadro da tela mais tarde do que sem a geração (8,3 ms a 120 Hz): é a latência que o aviso
  do app menciona. MAILBOX não é usado: o segundo present substituiria o primeiro, a não ser que a
  thread que apresenta dormisse uns 8 ms entre eles, e com MAILBOX essa thread é a da saída do guest.
- **Ordem com os efeitos:** passes de compute (geração) -> efeitos de apresentação -> swapchain ->
  overlays da UI (o ImGui é desenhado nos dois quadros).

### 4.2 Algoritmo

Fonte: `src/ui/shaders/dbz3_frame_interp.comp` (quatro passes de compute, SPIR-V pré-compilado em
`src/ui/shaders/vulkan_spirv/dbz3_frame_interp_p*_cs.h`). k = round(largura / 1280) mantém a busca de
movimento no orçamento de 720p a 2x/3x.

1. **Pirâmide** do quadro novo: Q = 1/4k e S = 1/16k do tamanho, em (Y, U, V) (a cor separa tons com
   a mesma luma, como o amarelo do Goku e o céu branco), guardada em rgba8. A pirâmide do quadro
   anterior é mantida (ping-pong).
2. **Movimento grosso em S** (80x45 a 720p): busca de blocos simétrica, `prev(c - v/2)` contra
   `cur(c + v/2)` com janela 3x3, v em +-3 texels (+-48 px) mais meio texel de refinamento, e uma
   pequena penalização de |v|. A busca simétrica dá os vetores em t = 0,5 direto, sem espalhar
   pixels para a frente e sem buracos.
3. **Refinamento por bloco de 8x8 em Q** (160x90 blocos): candidatos = o vetor S do bloco e os 4
   vizinhos mais o zero; depois +-1 e +-0,5 texel Q em volta do melhor; janela 4x4. Blocos cujo
   melhor erro continua alto contam como "não encontrados".
4. **Por pixel** (resolução inteira):
   - **HUD e áreas paradas:** pixel igual nos dois quadros (diferença máxima por canal <= 1,5/255) é
     copiado do quadro novo. O HUD fixo fica nítido e nunca se mexe.
   - **Corte de cena:** mais da metade dos blocos não encontrados -> o quadro gerado é o quadro novo.
   - senão, o melhor de {vetor interpolado entre blocos, vetor do bloco, os 4 vetores vizinhos na
     qualidade 2, zero}, pelo erro de cor entre as duas amostras **mais uma penalização de
     coerência**: o bloco onde cada amostra cai tem de se mexer com esse vetor. Sem ela, ao lado de um
     objeto liso as duas amostras podem cair no objeto com erro baixo e o objeto "pinta" o fundo que
     acabou de deixar (a primeira rodada do modelo mostrou blocos da calça do Kuririn no céu).
   - **Oclusão:** quando as duas amostras ainda discordam, usa o lado cujo bloco se mexe com o vetor
     (o quadro novo onde o fundo está sendo descoberto, o anterior onde está sendo tapado); se os dois
     ou nenhum forem coerentes, mistura simples dos dois quadros.
5. O mesmo passe copia o quadro novo para o histórico da próxima vez.

Qualidade (`dbz3_frame_interpolation_quality`): 0 = só mistura (o mais barato, fantasmas no
movimento), 1 = 3 candidatos por pixel, 2 = 7 candidatos (bordas melhores). O app escreve 2 nas GPUs
cuja predefinição recomendada é Alto ou Ultra (Adreno 730+, Dimensity 8100+, Exynos com Xclipse) e 1
nas outras.

### 4.3 Custo

Operações de textura por quadro gerado a 720p (todas bilineares em rgba8, menos as leituras de
vetores):

| Passe | Trabalho | Amostras |
|---|---|---|
| 1 pirâmide | 57.600 texels Q x 4 | 0,23 M |
| 2 grosso | 3.600 texels S x 57 candidatos x 18 | 3,7 M |
| 3 refinamento | 14.400 blocos x 22 candidatos x 32 | 10,1 M |
| 4 por pixel, qualidade 1 | 921.600 px x 12 | 11,1 M |
| 4 por pixel, qualidade 2 | 921.600 px x 32 | 29,5 M |

Mais duas escritas rgba8 de 720p (histórico e quadro gerado, 7,4 MB). Estimativa: qualidade 1 cerca de
2-3 ms e qualidade 2 cerca de 4 ms numa Adreno 650 (classe do RP5, que nem tem tela de 120 Hz); numa
Adreno 830 (Odin 3) qualidade 2 cerca de 1-1,5 ms. São estimativas pela contagem de operações; a linha
perf mede o valor real com timestamps da GPU (`interp=... gpu:X.XXms`).

### 4.4 Cvars

| Cvar | Padrão | |
|---|---|---|
| `dbz3_frame_interpolation` | false | Liga/desliga, ao vivo. |
| `dbz3_frame_interpolation_quality` | 1 | 0 mistura, 1 movimento, 2 movimento + vizinhos; ao vivo. |
| `dbz3_frame_interpolation_display_hz` | 0 | Força a taxa da tela (0 = da plataforma); para PC ou testes. |

## 5. Logs, linha perf e autoteste

A cada mudança de estado:

```
dbz3: interpolacao de frames: ativa (tela 120 Hz, jogo 60 FPS -> 120, FIFO_RELAXED, 1280x720, qualidade 2)
dbz3: interpolacao de frames: a espera: tela de 60 Hz, precisa de 108 Hz para 60 FPS
dbz3: interpolacao de frames: a espera: modo de apresentacao MAILBOX sem vsync (precisa de FIFO)
dbz3: interpolacao de frames: imagens 1280x720 (k=1, luma 320x180 e 80x45, blocos 160x90)
```

A linha perf (a cada 5 s com `dbz3_perf_logging`) agora mostra o que chega à tela ao lado do que o
jogo desenha, e a geração da janela:

```
dbz3: perf fps=60.0 ... game_fps=60.0 presented_fps=120.0 interp=gerados:300 sem_gerar:0 gpu:1.21ms recurso:2.3% cortes:0 gpu_ms=...
```

`gerados` = quadros gerados apresentados, `sem_gerar` = quadros novos mostrados sem um (primeiro
quadro, mudança de tamanho), `gpu` = tempo de GPU por quadro gerado, `recurso` = parte dos pixels que
mudaram que usou o recurso de oclusão, `cortes` = cortes de cena.

A interpolação não muda a imagem do jogo (o autoteste fotografa a saída do jogo), então não é um
interruptor do autoteste. O `autoteste.txt` ganha uma linha com o jeito como os quadros chegam à tela:

```
Apresentacao: FIFO_RELAXED, tela 120 Hz, jogo 60 FPS, interpolacao de frames: ativa (...) | frame_rate=60 dbz3_frame_interpolation=true
```

## 6. Validação

O `tools/frame_interp_ref.py` (Dragon Burst) é um modelo em numpy com as mesmas contas e limiares dos
shaders. Pares reais de quadros seguidos não existem offline: as capturas `.dfc` só leem de volta os
resolves do primeiro quadro. Então os pares são feitos de um quadro real: a imagem final, a mesma
antes do HUD e a profundidade linear (tudo do `dfc_textures.py --resolves`) separam fundo, personagens
e HUD; o fundo (com os buracos preenchidos) e cada personagem andam com vetores diferentes e o HUD
fica parado. Isso dá texturas reais, oclusões reais e uma referência exata em t = 0,5.

PSNR contra a referência, só nos pixels que mudam (três capturas, "rápido" = fundo 24 px e
personagens 36-38 px por quadro em sentidos opostos):

| Cena | Qualidade 2 | Qualidade 1 | Só mistura | Repetir quadro |
|---|---|---|---|---|
| Céu, motion blur, normal | 34,1 dB | 33,1 | 28,3 | 24,1 |
| Céu, motion blur, rápido | 28,2 | 26,9 | 23,8 | 20,0 |
| Paisagem com textura, normal | 33,9 | 32,1 | 25,5 | 22,8 |
| Paisagem com textura, rápido | 28,1 | 26,6 | 21,9 | 19,6 |
| Céu liso, personagens pequenos, normal | 39,3 | 38,3 | 34,1 | 29,5 |
| Céu liso, personagens pequenos, rápido | 28,6 | 28,6 | 29,3 | 26,4 |

O teste de corte de cena (duas capturas diferentes como par) dá exatamente o quadro novo. Pontos
fracos conhecidos: rastros semitransparentes de motion blur com movimento relativo grande rasgam nas
bordas, e movimentos acima de uns 54 px por quadro caem na mistura.

## 7. Como portar para outro jogo

1. Aplicar o patch do SDK (`0092-frame-interpolation`): não depende do jogo. As cvars e os logs
   mantêm o prefixo `dbz3_` (contrato do OptXbox).
2. App: trocar qualquer 60 Hz forçado por `requestDisplayRate(hz)`, chamar
   `NativeGameState.setDisplayHz` na inicialização e nas mudanças da tela, acrescentar o par JNI
   (`nativeSetDisplayHz`, `nativePresentInfo`) e copiar o `DisplayRates.kt` e a parte `FrameMode` do
   `GameConfig.kt`. Mostrar as opções de 120 só em telas de 110 Hz ou mais.
3. O 120 interpolado só precisa de 60 FPS estáveis do jogo. Confira que o swapchain é FIFO
   (`VulkanPresenter: Created ... presentation mode 2 ou 3` no log) e que o HUD fica nítido.
4. O 120 nativo precisa do jogo: achar como ele limita a taxa de quadros (intervalo de vblank,
   intervalo do swap, timer próprio), subir a taxa de vblank do guest (`SetGuestVblankRate`) e depois
   achar cada passo fixo por quadro (timers, física, relógios de animação, repetição de entrada, tempo
   de jogo). Até isso ser validado com cronômetro, não publique.
5. Acrescentar a linha do autoteste e conferir a linha perf num aparelho de 120 Hz.
