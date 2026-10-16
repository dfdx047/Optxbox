# Render nativo, passo a passo

O OptXbox **não é um render nativo**: é uma ferramenta de captura e análise. Ele mostra, frame
a frame, o que o jogo pede à GPU do Xbox 360 (draws, resolves, texturas, shaders) e quanto cada
parte custa num aparelho Android. O que se faz com isso tem dois níveis:

1. **Otimizar a emulação** (interruptores `dbz3_*` do catálogo de padrões, [PATTERNS.md](PATTERNS.md)):
   o jogo continua a desenhar tudo como no Xbox, só que o Xenia faz menos trabalho inútil.
2. **Render nativo**: trocar, uma de cada vez, partes inteiras do frame do jogo por código
   escrito para a GPU do aparelho (um compute, um passe só no lugar de vários, a imagem final
   apresentada direto). Cada troca é um interruptor próprio, que se liga e desliga para comparar.
   No fim, o que sobra do caminho emulado são só os draws da cena; tudo o que é pós-processamento
   e cópia entre buffers é nativo.

O render nativo é o que deixa o jogo correr em aparelhos fracos (Mali), mas não sai de uma vez:
cada passo precisa de captura, de mapa do frame e de teste nos aparelhos. Este documento é o
método, com o Dragon Burst (Burst Limit, Dragon Ball Z) como exemplo real, para o próximo jogo já
começar com a base.

---

## 0. O que é preciso antes

- O jogo a dar imagem certa no Vulkan (no BL o preto da luta era um bug do tradutor SPIR-V, o
  `exp_adjust` lido da word 4 em vez da 3 — patch 0064). Render nativo em cima de imagem errada
  só esconde o problema.
- As otimizações de emulação ligadas e validadas (resolve direto para a textura, RT direto,
  Clear 4x → 1x): o render nativo reaproveita as peças delas.
- Capturas `.dfc` com:
  - leitura de volta dos resolves (registo 8) — o PNG de cada resolve (`dfc_textures.py --resolves`);
  - eventos de textura (registo 9) — quando cada textura é carregada / invalidada (`--eventos`);
  - resultado de cada draw (registo 10) — se foi desenhado, saltado (e por que linha do
    `IssueDraw`) ou ficou com um pipeline provisório.

## 1. Mapa do frame

Uma captura de luta, em sequência de passes. Cada passe tem: render target (pitch, MSAA, base no
EDRAM), shaders (hash do VS e do PS), o que lê (texturas por endereço) e para onde resolve.
Ferramenta: `runs.py` (agrupa draws seguidos iguais) + `--resolves` para ver cada imagem.

Mapa do BL (luta, 1280x720):

| Passe | O que é | Resolve |
|---|---|---|
| sombra | p1040 | — |
| Clear do XDK | VS 0A6D…/PS 2E37… (rect 4x, padrão A) | — |
| cena 1.ª passagem | personagens + cenário | 0E589000, prof. 0E921000, 0F0B9000 |
| A55B00 | composição | 0E589000 |
| profundidade linear | quad PS D9872B5A, RT 32_FLOAT | 0F451000 |
| cena 2.ª passagem + auras | | 0DE59000 |
| pós (bright pass, downsample, glow, composição, motion blur, DOF, soft) | quads | vários |
| HUD | | 0E1F1000 |
| cópia final | Clear 4x + quad VS 4666…/PS EC9B… (`tex * c5`) + 24 pontos | frontbuffer 0C000000 |

Depois: o custo de cada passe no aparelho mais fraco (perfil por draw). No Mali: pós 31%,
profundidade linear 22%, cópia final 14%, sombra 10%. **A ordem dos passos sai daqui**: primeiro o
que custa mais e é mais fácil de trocar sem mudar a imagem.

## 2. Para cada passo

1. **Reconhecer o passe com segurança.** No `IssueDraw`: hash do PS e do VS, primitiva e número
   de índices, formato e pitch do render target, MSAA, blend, máscara de cor, formato e tamanho
   da textura lida, constantes que mudam o resultado. Se uma condição falhar, o caminho normal
   segue (nunca saltar um draw que não foi reconhecido por inteiro).
2. **Fazer o mesmo trabalho de forma nativa.** Ler os registos de que precisa (constantes do
   shader, fetch constants) no draw e fazer o trabalho no sítio certo do frame — normalmente no
   resolve seguinte, que é onde o resultado do passe passa a existir em memória.
3. **Saltar o draw e o resolve** só quando o substituto está garantido (texturas de destino já
   existem, pipeline compilado). Senão: deixar o caminho normal correr e **aprender** (o primeiro
   frame ensina o endereço de destino; os seguintes usam-no).
4. **Marcar a memória** do destino como resolvida (`MarkRangeAsResolved`) **antes** de escrever
   nas texturas: assim a cache invalida as cópias antigas e a escrita nativa marca a textura como
   carregada (`Dbz3EndStorageWrite`). Ao contrário, a textura recarregava lixo da memória.
5. **Interruptor** (cvar `dbz3_<jogo>_native_<passo>`, `HotReload`) + opção no launcher, ligado por
   omissão só depois de testado nos dois aparelhos.
6. **Logs**: uma linha ao ativar, uma linha a cada N frames com contadores, e a razão quando não
   dá (ex.: `profundidade linear ainda nao (2)`), com limite de frequência.
7. **Testar**: imagem igual (captura antes/depois, os PNG dos resolves), FPS e GPU ms nos dois
   aparelhos, e o interruptor desligado tem de voltar exatamente ao de antes.

## 3. Passos feitos no Dragon Burst

### Passo 1 — imagem final direta (`dbz3_bl_native_present`, patch 0065)

O fim do frame copia a imagem pronta (0E1F1000) para o render target com um quad `tex * c5` e
resolve-a para o frontbuffer. Com `c5 = (1,1,1,1)` é uma cópia identidade:

- no `IssueDraw`: reconhece o quad (PS EC9B…, VS 4666…, quad_list de 4, pitch 1280, 1x, blend
  opaco, máscara F, textura 8888 1280x720, scissor inteiro, `c5` branco), guarda o fetch constant
  da textura e salta o draw;
- no `IssueCopy`: salta o resolve seguinte para o frontbuffer (sem clear, cor, destino = último
  frontbuffer);
- no `IssueSwap`: troca o fetch 0 pelo guardado antes de `RequestSwapTexture` (o presenter lê a
  textura da imagem pronta) e repõe-no depois.

Com outra cor em `c5` (fades entre rounds) fica o caminho normal. Mali: 18–20 FPS, GPU 50–54 ms
(antes ~17). Código: `dbz3_native_present` em `command_processor.cpp`.

### Passo 2 — profundidade linear por compute (`dbz3_bl_native_linear_depth`, patch 0066)

O quad PS D9872B5A lê a profundidade resolvida (k_24_8) e escreve `A / (A - d·B)` (A = c255.x =
10000, B = c255.y = 9999, a profundidade em espaço de vista) num RT 32_FLOAT, resolvido para a
textura k_32_FLOAT 0F451000 (lida pelo bright pass, motion blur e DOF).

- no draw: reconhece o quad (PS D987…, VS 36FB…, RT 32_FLOAT, textura 24_8 1280x720), lê A e B
  de `SHADER_CONSTANT_256_X + 255*4` (constantes do PS começam no índice 256), confirma que dá
  (destino aprendido, texturas k_32_FLOAT com STORAGE, profundidade num só render target com
  `GetSingleOwner`) e salta o draw;
- no resolve seguinte (cor 32_FLOAT → 0F451000, sem clear, sem exp bias): `MarkRangeAsResolved`,
  barreira do RT de profundidade para leitura no compute, e o compute (variante 6 do imageStore)
  lê a profundidade **direto do render target** e escreve a fórmula em cada textura do destino.

Peças que foram precisas além do compute:
- `VK_IMAGE_USAGE_STORAGE_BIT` também nas texturas k_32_FLOAT (o critério só tinha 8888 e 24_8);
- `Dbz3FindResolveTexture` aceitar k_32_FLOAT (R32_SFLOAT, load 32bpb) — sem isto o passo nunca
  ficava pronto e o log mostrava o destino "aprendido" a cada frame (logs de 16/10).

A profundidade está intacta no RT porque entre o resolve dela e o quad não há draws (ver o mapa).
Num jogo novo, **confirmar isso na captura** antes de ler do RT em vez da textura.

## 4. Próximos passos (BL)

3. **Pós-processamento num passe** quando os efeitos estão desligados: a cadeia inteira reduz-se
   a copiar a cena para o HUD; com efeitos, juntar bright pass + downsample + glow num compute.
4. **1.ª passagem da cena** só quando algum efeito a lê.
5. Sombra: resolução e filtro ajustáveis (predefinições gráficas).

## 5. Checklist para um jogo novo

- [ ] Imagem certa no Vulkan (sem bugs do tradutor; comparar com o D3D12 do PC se houver).
- [ ] Capturas com resolves (8), eventos de textura (9) e resultado dos draws (10).
- [ ] Mapa do frame (tabela como a de cima) e custo por passe no aparelho mais fraco.
- [ ] Padrões do catálogo (A–D) e os do render nativo (E, F) procurados primeiro: os do XDK
  (Clear, cópia final para o frontbuffer) repetem-se entre jogos.
- [ ] Cada passo com reconhecimento completo, aprendizagem do destino, interruptor, logs e teste.
- [ ] Regra fixa dos ports (guia 9.1): predefinições gráficas por peso da GPU, modo 120 FPS,
  widescreen quando der.
