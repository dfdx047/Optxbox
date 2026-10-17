# Renderizador Nativo: Método Passo a Passo

[English](../en/NATIVE_RENDERER.md) · **Português (Brasil)**

Este documento descreve como sair do caminho de GPU emulado (derivado do Xenia, com emulação do
EDRAM) e chegar a um renderizador nativo definitivo, trocando o frame do jogo uma parte de cada vez.
Cada passo tem a sua chave, os seus logs e o seu teste, de modo que o port sempre tem uma reserva que
funciona. O exemplo real é o Dragon Burst (Dragon Ball Z: Burst Limit), passos 1–4.

## Sumário

1. [Dois níveis de trabalho](#1-dois-níveis-de-trabalho)
2. [Pré-requisitos](#2-pré-requisitos)
3. [Etapa A: captura](#3-etapa-a-captura)
4. [Etapa B: mapa do frame](#4-etapa-b-mapa-do-frame)
5. [Etapa C: custo por passe](#5-etapa-c-custo-por-passe)
6. [Etapa D: o procedimento de troca](#6-etapa-d-o-procedimento-de-troca)
7. [Exemplo real: passos 1–4 do Burst Limit](#7-exemplo-real-passos-14-do-burst-limit)
8. [Resultados do autoteste (2026-10-16)](#8-resultados-do-autoteste-2026-10-16)
9. [Lições aprendidas](#9-lições-aprendidas)
10. [O que falta para o renderizador ser definitivo](#10-o-que-falta-para-o-renderizador-ser-definitivo)
11. [Checklist para um jogo novo](#11-checklist-para-um-jogo-novo)
12. [Como deixar o processo mais rápido no próximo jogo](#12-como-deixar-o-processo-mais-rápido-no-próximo-jogo)

---

## 1. Dois níveis de trabalho

O OptXbox **não** é um renderizador nativo. É uma ferramenta de captura e análise: mostra, frame a
frame, o que o jogo pede à GPU do Xbox 360 (draws, resolves, texturas, shaders) e quanto cada parte
custa num aparelho Android. Essa informação é usada em dois níveis:

1. **Otimizar a emulação** (as chaves `dbz3_*` de [PADROES.md](PADROES.md), padrões A–D): o jogo
   continua desenhando tudo como no Xbox; o Xenia só faz menos trabalho inútil.
2. **Renderizador nativo**: trocar partes inteiras do frame do jogo, uma de cada vez, por código escrito
   para a GPU do aparelho (um compute, um passe só no lugar de vários, a imagem final apresentada
   direto). Cada troca é uma chave própria, que pode ser desligada para comparar. No fim desta etapa só
   os draws da cena ficam no caminho emulado; o pós-processamento e as cópias entre buffers são
   nativos. A etapa final troca o próprio nível D3D
   ([seção 10](#10-o-que-falta-para-o-renderizador-ser-definitivo)).

O renderizador nativo é o que permite um jogo rodar em GPUs fracas (Mali), mas não sai de uma vez:
cada passo precisa de captura, de mapa do frame e de teste nos aparelhos.

---

## 2. Pré-requisitos

Não comece um passo nativo antes de tudo isto estar valendo:

1. **A imagem está certa no Vulkan.** No Burst Limit a luta preta era um bug do tradutor SPIR-V: o
   `exp_adjust` era lido da word 4 do fetch constant (o LOD bias) em vez da word 3 (patch 0064). Um
   renderizador nativo sobre uma imagem errada só esconde o problema. O método para chegar a uma imagem
   certa está em [GUIA_DE_PORT.md](GUIA_DE_PORT.md#8-fase-3-depurar-imagem-errada-ou-preta).
2. **As otimizações da emulação estão ligadas e validadas** (resolve direto na textura, render targets
   diretos, `Clear()` 4x → 1x). Os passos nativos reaproveitam as peças delas (o compute de resolve com
   imageStore, as imagens de render target por configuração).
3. **A captura grava os três tipos de registro extras** descritos na etapa A.
4. **O conjunto de aparelhos de teste está definido**: os aparelhos mais fracos do alvo (Dragon Burst:
   Retroid Pocket 5 / Adreno 650 e RG Cube / Mali-G57) e uma cena fixa.

---

## 3. Etapa A: captura

Tire uma captura `.dfc` de dois frames na cena mais pesada (menu do jogo → Sistema → Capturar 2 frames).
Para o trabalho nativo a captura precisa ter, além de registradores, draws, resolves, shaders e memória
(registros 1–7):

| Registro | Nome | Conteúdo | Patch (Dragon Burst) | Ferramenta |
|---|---|---|---|---|
| 8 | leitura de volta do resolve | os bytes que cada resolve do primeiro frame capturado escreveu, lidos de volta da GPU (até 160 MB por captura; os atalhos de resolve ficam desligados nesse frame para tudo passar pela memória) | 0058 | `dfc_textures.py --resolves` |
| 9 | evento de textura | cada carga e invalidação de textura: tipo (1 carga, 2 invalidação), base, largura, altura, formato, flags | 0061 | `dfc_textures.py --eventos [--addr X]` |
| 10 | resultado do draw | a linha em que cada draw terminou em `IssueDraw` e o resultado (desenhado, saltado, pipeline provisório) | 0062 | `dfc_textures.py --eventos` |

O registro 8 é o que torna o trabalho offline possível: no Vulkan os resolves nunca chegam à memória do
guest, então sem a leitura de volta as texturas da captura saem zeradas. Com ela, cada imagem
intermediária do frame pode ser salva como PNG:

```bash
python3 tools/dfc_textures.py captura.dfc --out resolves --resolves
```

Cada PNG vem com a porcentagem de pixels não pretos (alvos de profundidade e 32_FLOAT em tons de
cinza). Essas imagens também são a referência para validar uma troca nativa offline. O formato
completo dos registros está em [DIAGNOSTICO.md](DIAGNOSTICO.md#4-captura-de-frames-dfc).

---

## 4. Etapa B: mapa do frame

Transforme a captura numa tabela de passes na ordem do frame. Para cada passe anote: render target
(pitch, MSAA, base no EDRAM), shaders (hash do VS e do PS), o que ele lê (texturas por endereço) e
para onde faz resolve.

```bash
python3 -m optxbox timeline captura.dfc --frame 0
python3 -m optxbox timeline captura.dfc --frame 0 --draws
python3 tools/dfc_textures.py captura.dfc --out resolves --resolves
```

Frame de luta do Burst Limit (RP5, 332 draws, iguais no Mali):

| Draws | O que é | Alvo / resolve |
|---|---|---|
| 0–23 | 24 pontos sem cor (máscara 0, scissor 16x16) | p1280 1x |
| 24–53 | sombra / silhueta (Clear 1x + Clear 4x p520), resolve 0ECB9000 1024x1024 | p1040 1x |
| 54 | `Clear()` do XDK (VS 0A6D1DD7…, PS 2E372EA2…, 4x p640), padrão A | 4x → 1x |
| 55–128 | cena, 1.ª passagem (lutadores com um 2.º stream skinned) | p1280 1x |
| 129–136 | resolve de cor 0E589000 + resolve de profundidade 0E921000; profundidade 24_8 → profundidade linear 32_FLOAT (0F451000) | |
| 137–211 | Clear + cena, 2.ª passagem (mesmos draws) | p1280 1x |
| 212–218 | distorção + aura (sprites que usam a profundidade linear), resolve 0DE59000 | |
| 220–245 | pós-processamento: brilho (640x360), motion blur, DOF, filtro suave (saltados por padrão) | vários |
| 246–304 | HUD (profundidade sempre passa), resolve 0E1F1000 | |
| 306–307 | Clear 4x (cor@0 + profundidade@0) e cópia de 0E1F1000 para o alvo | |
| 308–331 | mais 24 pontos sem cor, resolve para o frontbuffer 0C000000 | |

---

## 5. Etapa C: custo por passe

Tire uma captura com tempo de GPU por draw no aparelho mais fraco e some o tempo por passe. Cada draw
roda no seu próprio passe durante essa captura, então os valores são inflacionados, mas comparáveis
entre si.

Burst Limit, luta com efeitos desligados, Mali-G57:

| Fase | Draws | % do tempo |
|---|---:|---:|
| pós-processamento (brilho/composição, mesmo com os efeitos "desligados") | 25 | 31% |
| profundidade linear (cópia da cena, A55B…, D987… 24_8 → 32_FLOAT) | 8 | 22% |
| final (Clear 4x + cópia de 0E1F1000 + resolve para o frontbuffer) | 27 | 14% |
| sombra/silhueta (p1040) | 30 | 10% |
| cena 2.ª passagem + auras | 87 | 8% |
| HUD | 65 | 7% |
| cena 1.ª passagem | 75 | 6% |

**A ordem dos passos sai desta tabela**: primeiro o que custa mais e é mais fácil de trocar sem mudar
a imagem. No Burst Limit as prioridades foram: (1) apresentar 0E1F1000 direto, (2) profundidade linear
calculada direto do depth buffer, (3) a cadeia de pós-processamento reduzida com os efeitos
desligados, (4) a 1.ª passagem da cena só quando algum efeito a lê.

---

## 6. Etapa D: o procedimento de troca

Aplique estes sete subpassos a cada passo nativo, nesta ordem.

1. **Reconheça o passe com segurança.** No `IssueDraw`, confira tudo o que define o passe: hash do PS e
   do VS, primitiva e número de índices, formato e pitch do render target, MSAA, blend, máscara de cor,
   formato e tamanho da textura lida e as constantes que mudam o resultado. Se alguma condição falhar,
   o caminho normal segue. Nunca salte um draw que não foi reconhecido por inteiro.
2. **Faça o mesmo trabalho de forma nativa.** Leia os registradores necessários (constantes do shader,
   fetch constants) no draw e faça o trabalho no ponto certo do frame, normalmente no resolve seguinte,
   que é onde o resultado do passe passa a existir na memória.
3. **Salte o draw e o resolve só quando o substituto estiver garantido** (texturas de destino existem,
   pipeline compilado). Senão, deixe o caminho normal rodar e **aprenda**: o primeiro frame ensina o
   endereço de destino; os seguintes o usam.
4. **Marque a memória de destino como resolvida** (`MarkRangeAsResolved`) **antes** de escrever nas
   texturas. Assim a cache de texturas invalida as cópias antigas, e a escrita nativa marca a textura
   como carregada (`Dbz3EndStorageWrite`). Na ordem inversa a textura recarrega lixo da memória.
5. **Chave.** Uma cvar `dbz3_<jogo>_native_<passo>` com ciclo de vida `HotReload` (para o autoteste
   poder mudá-la ao vivo), mais uma opção no launcher. Ligada por padrão só depois de testada nos dois
   aparelhos.
6. **Logs.** Uma linha quando o passo ativa, uma linha a cada N frames com contadores e o motivo quando
   ele não pode rodar (por exemplo `profundidade linear ainda nao (2)`), tudo com limite de frequência.
   Ver [DIAGNOSTICO.md](DIAGNOSTICO.md#3-linhas-de-log-do-renderizador-nativo).
7. **Teste.** Imagem igual (captura antes/depois e os PNG dos resolves, mais o autoteste do render), FPS
   e GPU ms nos dois aparelhos, e a chave desligada tem de voltar exatamente ao comportamento anterior.

---

## 7. Exemplo real: passos 1–4 do Burst Limit

| Passo | Patch | Chave (cvar) | Opção no launcher |
|---|---|---|---|
| 1. Cópia final apresentada direto | 0065 | `dbz3_bl_native_present` | Renderizador nativo: imagem final direta |
| 2. Profundidade linear por compute | 0066, 0067 | `dbz3_bl_native_linear_depth` | Renderizador nativo: profundidade linear por compute |
| 3. Pós-processamento enxuto | 0068, 0069, 0070 | `dbz3_resolve_dedupe`, `dbz3_skip_null_draws`, `dbz3_bl_native_post_lite`, `dbz3_discard_full_overwrite` | Renderizador nativo: pós-processamento enxuto (uma opção para as quatro) |
| 4. Desenhar direto na textura | 0071, 0072 | `dbz3_render_into_texture` | Renderizador nativo: passes direto na textura |
| 3b. Máscara do contorno por compute (1.º efeito) | 0080 | `dbz3_bl_native_contour` | (junto com o pós-processamento enxuto) |

### 7.1 Passo 1: cópia final apresentada direto (0065)

O fim de cada frame de luta copia a imagem pronta (0E1F1000) para o render target com um quad
`tex * c5` (VS 4666C5A9092B03DD, PS EC9B52789DD888F2) e faz resolve dela para o frontbuffer. Com
`c5 = (1,1,1,1)` é uma cópia identidade.

- **Reconhecimento** (`IssueDraw`): PS EC9B…, VS 4666…, quad list de 4, pitch 1280, 1x, blend opaco,
  máscara F, textura 8888 de 1280x720, scissor inteiro, `c5` branco. O fetch constant da textura é
  guardado e o draw é saltado.
- **Trabalho nativo:** no `IssueCopy`, o resolve seguinte para o frontbuffer é saltado (sem clear, cor,
  destino = último frontbuffer). No `IssueSwap`, o fetch constant 0 é trocado pelo guardado antes de
  `RequestSwapTexture` (o presenter lê direto a textura da imagem pronta) e reposto depois.
- **Reserva:** com qualquer outra cor em `c5` (fades entre rounds) roda o caminho normal.
- **Logs:** `dbz3: render nativo: imagem final direta (N copias, M resolves saltados)` a cada 3000
  frames apresentados.
- **Resultado** (logs de 2026-10-15): Mali 18–20 FPS / GPU 50–54 ms com efeitos desligados; RP5 47–54
  FPS com efeitos ligados. No autoteste de 2026-10-16 o passo valeu 1,4 ms no RG Cube.

### 7.2 Passo 2: profundidade linear por compute (0066, corrigido no 0067)

Depois do resolve da profundidade (0E921000) o jogo desenha um quad de tela cheia (VS 36FB87D3…,
PS D9872B5A…) que lê a profundidade resolvida (k_24_8) e escreve `A / (A - d·B)` (A = c255.x = 10000,
B = c255.y = 9999: profundidade em espaço de vista) num render target 32_FLOAT, resolvido para a
textura k_32_FLOAT 0F451000 (lida pelo bright pass, pelo motion blur e pelo DOF).

- **Reconhecimento:** PS D987…, VS 36FB…, render target 32_FLOAT, textura 24_8 de 1280x720. A e B são
  lidos de `SHADER_CONSTANT_256_X + 255*4` (as constantes do pixel shader começam no índice 256).
- **Verificação de prontidão:** destino aprendido, texturas k_32_FLOAT com uso STORAGE, profundidade
  num único render target (`GetSingleOwner`). Só então o draw é saltado.
- **Aprendizagem:** no primeiro frame o resolve normal ensina o endereço de destino.
- **Trabalho nativo:** no resolve seguinte (cor 32_FLOAT → 0F451000, sem clear, sem exp bias):
  `MarkRangeAsResolved`, barreira no render target de profundidade para leitura no compute e, depois,
  um compute (variante 6 do imageStore) lê a profundidade **direto do render target** e escreve a
  fórmula em cada textura de destino.
- **Reserva:** se algo não bater (destino, profundidade em outro render target), roda o caminho normal e
  o passo aprende de novo.
- **Peças que foram necessárias além do compute:** `VK_IMAGE_USAGE_STORAGE_BIT` também nas texturas
  k_32_FLOAT (o critério só tinha 8888 e 24_8), e `Dbz3FindResolveTexture` aceitando k_32_FLOAT
  (R32_SFLOAT, carga de 32 bpb). Sem a segunda peça o passo nunca ficava pronto e o log mostrava o
  destino "aprendido" a cada frame (16 mil linhas nos logs de 2026-10-16); o 0067 corrigiu e
  acrescentou a linha de motivo `profundidade linear ainda nao (N)`.
- **Pré-condição a verificar num jogo novo:** a profundidade está intacta no render target porque não
  há draws entre o resolve dela e o quad (ver o mapa do frame). Confirme isso na captura antes de ler do
  render target em vez da textura.
- **Logs:** `profundidade linear -> <endereço>` ao aprender; `profundidade linear por compute
  (N frames, A=… B=…)` a cada 3000 frames; `profundidade linear falhou (N), volta ao caminho normal` na
  reserva; `profundidade linear ainda nao (N)` com o motivo (1 sem fonte única de profundidade, 2 sem
  textura de destino, 3 textura sem STORAGE, 4 pipeline do compute não pronto).
- **Resultado** (logs de 2026-10-16 07:08/07:11): RG Cube de 19,6 para 21,7 FPS, GPU de 50 para 45 ms;
  RP5 ~50 FPS, GPU 16–19 ms com efeitos. No autoteste o passo valeu 4,5 ms no RG Cube.

### 7.3 Passo 3: pós-processamento enxuto (0068, 0069, 0070)

Com os efeitos desligados, os draw overrides saltam os desfoques, mas os resolves deles continuam: 12
resolves no pós-processamento (captura de 2026-10-16 07:07, RG Cube). O passo 3 remove o trabalho que
não muda nada.

- **Draws nulos** (`dbz3_skip_null_draws`): draws que não escrevem nada (sem cor, sem
  profundidade/stencil, sem memexport) fora de consultas de oclusão são saltados: os 24 pontos por frame
  (PS 2E37…, máscara 0, sem profundidade).
- **Resolves repetidos** (`dbz3_resolve_dedupe`): um resolve sem draws desde o anterior e com os mesmos
  parâmetros, para um destino que já tem essa imagem, é saltado (0FF19000 depois do DOF desligado).
- **Resolves mortos** (`dbz3_resolve_dedupe`): um destino cujas escritas só são lidas por draws
  saltados durante 120 escritas seguidas deixa de ser resolvido (10009000 duas vezes, 0F0B9000,
  0DE59000 duas vezes, e a profundidade 0E921000, que só o quad do passo 2 lia). Um draw desenhado que o
  volte a ler o reativa (esse frame usa o conteúdo antigo). Ver a lição sobre "sem leitor" na
  [seção 9](#9-lições-aprendidas).
- **Preparação do motion blur** (`dbz3_bl_native_post_lite`): com o motion blur desligado, o passe de
  preparação dele (PS 29D1F5CC913EBB07) e o resolve são saltados.
- **Sem carregar a cor quando tudo é sobrescrito** (`dbz3_discard_full_overwrite`, 0070): um passe que
  começa com um quad opaco cobrindo o scissor não carrega a cor (`loadOp` DONT_CARE, área de render =
  scissor). Vale para todos os passes do pós-processamento e economiza banda nas GPUs tiler.
- **Logs:** `render nativo: N draws nulos, M resolves repetidos e K sem leitor saltados (D destinos sem
  leitor agora)` a cada 3000 frames; `resolves: <endereço> (N KB) sem leitor ha 120 escritas, deixa de
  ser resolvido`; `resolves: <endereço> voltou a ser lido, volta a ser resolvido`; `passe sem carregar a
  cor (LxA em LxA; N ate agora)`.
- **Resultado:** ~1,5 ms no RG Cube no autoteste de 2026-10-16.

### 7.4 Passo 4: desenhar direto na textura (0071, diagnóstico no 0072)

O pós-processamento do Burst Limit é uma cadeia de "quad de tela cheia → resolve para uma textura → o
quad seguinte lê essa textura". Cada resolve custa um fim de passe e uma cópia de 3,7 MB (no Mali
~0,8 ms cada, ~17 por frame). O passo 4 faz o passe desenhar direto na textura de destino.

- **Reconhecimento:** um passe que abre com um quad opaco cobrindo o scissor ganha uma assinatura
  (shaders, alvo, scissor e o que o quad amostra).
- **Aprendizagem:** enquanto o passe roda normalmente, o resolve que o fecha diz para que textura ele
  vai. Depois de **3 frames com o mesmo resultado** para uma assinatura, o passe seguinte com essa
  assinatura desenha direto nessa textura (texturas 8888 podem ser alvo de cor) e o resolve é saltado.
- **Trabalho nativo:** a vista da textura é usada como alvo de cor do passe (COLOR_ATTACHMENT_OPTIMAL);
  no fim, a memória é marcada como resolvida e a textura como carregada e pronta para leitura.
- **Reserva e banimentos:** o passo desiste e **bane a assinatura** se vier outro resolve, se o passe
  mudar de alvo antes do resolve, se a textura for amostrada dentro do próprio passe, se um draw cair
  fora da área ou se o frame acabar. Também bane a assinatura se um passe normal posterior precisar do
  conteúdo do render target que foi para a textura.
- **Requisito:** dynamic rendering. O driver do sistema do RP5 é Vulkan 1.1, sem ele, então o passo 4
  não roda lá.
- **Logs:** `render nativo: passes desenhados direto na textura: N (D desistencias, S assinaturas)`;
  `desenho direto na textura <endereço> abandonado (<motivo>); assinatura <sig> banida`;
  `o render target ainda era preciso depois do passe <sig> (<motivo>); fica banido`. Desde o 0072:
  `passo 4: N assinaturas (R prontas, B banidas), F feitos, D desistencias; aprender falhou: ...;
  inicio falhou: ...` a cada 3000 frames, e `passo 4: resolve de outro alvo (...)` quando o resolve vem
  de outro render target.
- **Estado:** no autoteste de 2026-10-16 14:06 no RG Cube o passo não ligou (nenhuma linha no log). O
  0072 faz a comparação aceitar também a base original do resolve no EDRAM e registra no log por que o
  passo não liga.
- **20:04, RG Cube (com o 0072):** `aprender falhou: resolve diferente 6055` — **nenhum** resolve
  servia. A captura `.dfc` mostrou porquê: todos os resolves 8888 do pós do Burst Limit têm
  `copy_dest_swap = 1` (o resolve troca vermelho e azul ao copiar), e o passo 4 exigia `swap = 0`.
- **Correção (0073):** a troca entra na previsão. Quando o resolve troca R/B, o passe desenha numa
  **vista B8G8R8A8 da mesma imagem** (a textura passa a ser criada com `MUTABLE_FORMAT` e lista de
  formatos R8G8B8A8 + B8G8R8A8; a vista só tem `COLOR_ATTACHMENT`, via `VkImageViewUsageCreateInfo`,
  porque o B8G8R8A8 não precisa de suportar STORAGE). O shader escreve a cor como no render target e a
  imagem fica com R e B trocados, exatamente como o resolve deixaria. Com dynamic rendering o formato
  do alvo faz parte do pipeline, por isso há um bit novo na chave do passe (`dbz3_color_0_bgra`) e o
  draw dentro de um passe BGRA usa o mesmo pipeline com a cor 0 em B8G8R8A8. Se esse pipeline ainda
  estiver a compilar, o passe volta ao render target sem banir a assinatura (log `pipeline BGRA ainda a
  compilar`).
- **20:30, RG Cube (com o 0073):** a aprendizagem passou — `18 assinaturas (18 prontas)` — mas
  `nao renderizavel 15402`: as texturas do pós não têm STORAGE (a 8888 tem a vista com sinal
  R8G8B8A8_SNORM, por isso o resolve vai pelo caminho do buffer) e só as de STORAGE recebiam
  `COLOR_ATTACHMENT`. **0074:** qualquer textura 8888 2D sem mips pode ser alvo de cor (a imagem já é
  `MUTABLE_FORMAT`; a lista de formatos passa a {UNORM, SNORM, B8G8R8A8}; só se o SNORM também
  suportar ser alvo de cor, porque as vistas de amostragem herdam o uso da imagem). Vistas próprias
  de alvo de cor R8G8B8A8 e B8G8R8A8; o log separa "não renderizável" de "vista falhou".
- **21:12, RG Cube (com o 0074): o passo 4 funciona.** 18 assinaturas, 14 prontas, 13551 passes
  desenhados direto na textura, 4 banidas pelas reservas, imagem igual no autoteste. O Mali passou a
  ~24 FPS / 40 ms de GPU com tudo ligado; o passo 4 vale ~4–5 ms.
- **Regra para outros jogos:** antes de desenhar direto numa textura, ver na captura o
  `RB_COPY_DEST_INFO` dos resolves (endian, `swap`, `exp_bias`, formato). Cada um destes muda os bytes
  na memória e tem de ser reproduzido pelo desenho direto.

---

### 7.5 Passo 4 sem dynamic rendering (0078)

O driver do sistema do RP5 (Vulkan 1.1) não tem dynamic rendering. O 0078 faz o passo 4 também com
render passes: para um passe só de cor 0, um `VkRenderPass` da chave do passe (com o bit
`dbz3_color_0_bgra` quando o resolve troca R/B, o que dá o anexo B8G8R8A8) e um `VkFramebuffer` com a
vista da textura, do tamanho previsto. O framebuffer é destruído quando a submissão que o usou
termina (a vista pode morrer com a textura). O pipeline do draw é o mesmo com essa chave, por isso é
compatível com o render pass. Sem render pass possível, o passe volta ao render target sem banir.

**17/10 00:42 (RP5, driver da Qualcomm, 0078):** o passo 4 funciona também com render passes —
106 572 passes desenhados direto na textura, imagem igual. RP5 com efeitos: ~53 FPS / 18 ms de GPU
(eram 22–25 ms). Dos três pares profundidade → cor, só **D@0 → C pitch 16** muda a imagem; o 0079
desliga os outros dois por omissão.

### 7.6 Passo 3b, primeiro efeito: máscara do contorno por compute (0080)

**Escolha.** Custo por passe do pós no RP5 (driver do sistema), frame 1 das capturas de 16/10 07:32,
07:48 e 08:00 (o frame 0 tem as leituras de volta dos resolves e sai inflacionado), somando as duas
cadeias do frame (o jogo faz a cadeia duas vezes por frame, uma por lutador):

| PS | Passe | Draw ms/frame | Resolve ms/frame |
|---|---|---:|---:|
| ABBFE80C449D5F12 | máscara do contorno (1280x720 → 0F0B9000) | **0,89–0,93** | 1,16–1,19 |
| 404B492AE8FFB3C1 | contorno por ID misturado na cena (último draw do passe da cena) | 0,75–0,76 | (o resolve do passe da cena) |
| 97906B6915CE1A5E ×2 | desfoque 640x360 | 0,84 | 0,60 |
| F59256F3F90DE9FF | composição (cena + desfoque → 0E1F1000, 0F7E9000) | 0,46–0,48 | 1,26–1,97 (3 resolves) |
| B0133EF80147AD50 | redução para 640x360 | 0,33–0,34 | 0,29–0,30 |

O draw do contorno é o draw mais caro do pós (0,45 ms cada, para 8 leituras de textura e ~20
instruções ALU: o custo está no shader traduzido, não no trabalho) e o resultado é discreto (cores
constantes ou 0), por isso dá para reproduzi-lo bit a bit.

**O que o passe faz** (VS 7358C5B40024B42B, PS ABBFE80C449D5F12, desmontados com o `translator_disasm`
do SDK): o VS dá o pixel e os 4 vizinhos (desvios c255.xy = (−1, 1) texel, c4 = 1280x720). Para cada
vizinho o PS lê o ID do objeto em tf0 (0E589000, 1.ª passagem da cena, 8888, canal lido como `.z`,
filtro ponto, borda = aresta): `ID = floor(canal * c255.x)` com c255.x = 3,984375 = 255/64 (IDs
0..3); e a profundidade linear em tf1 (0F451000, passo 2, 32_FLOAT, filtro ponto, **borda com cor
preta**: fora da imagem a profundidade é 0). Se os 4 IDs não forem todos iguais, o pixel é aresta e
recebe a cor do ID do vizinho mais próximo da câmera (`c0`/`c1`/`c2` para os IDs `c254.xyz` = 1/2/3,
0 para o ID 0); senão 0. Os empates resolvem-se como no shader: `near = (Dr > Dl) ? IDl : IDr;
if (min(Dl,Dr) > Du) near = IDu; if (min(Dl,Dr,Du) > Dd) near = IDd`. Opaco, máscara F, render
target 8888 1x, resolvido para 0F0B9000 com troca R/B (lido pela redução B0133E).

**Validação fora do aparelho** (`tools/ref_contour.py` do Dragon Burst, numpy com as mesmas contas do
GLSL): as entradas são as leituras de volta dos resolves das capturas (registro 8: a textura dos IDs
e a profundidade 24_8, convertida em profundidade linear com A/(A − d·B) porque os resolves 32_FLOAT
não são lidos de volta), e a saída é comparada com o resolve que o jogo fez. **17 draws em 11
capturas** (6 do RP5 com o driver do sistema, 1 do RP5 com Turnip, 4 do RG Cube/Mali), incluindo
frames com os IDs 1 e 2 na tela e um `c1` azul: **erro máximo 0, erro médio 0, 0 pixels diferentes**
em 921 600 em todos os draws. Controle: sem a comparação de profundidade 2 936 pixels saem
diferentes; com borda = aresta em vez da borda preta na profundidade, 13 — a referência detecta
esses erros.

**Trabalho nativo** (`dbz3_native_contour` em `render_target_cache.cpp`): no resolve que fecha o
passe, um compute (8x8) lê os IDs dos 4 vizinhos e só lê a profundidade nas arestas (~0,5% dos
pixels), escreve as palavras 8888 (com a troca R/B do resolve) no buffer temporário e as copia para
cada textura do destino (`Dbz3CopyToResolveTexture`, que a marca como carregada). O caminho do buffer
é porque as texturas 8888 do pós não têm STORAGE (vista com sinal). Antes de escrever:
`MarkRangeAsResolved`, e as duas texturas de origem passam a leitura em compute (uso novo
`kDbz3ComputeSampled`).

- **Reconhecimento** (`Dbz3RecognizeContour` em `command_processor.cpp`, qualquer diferença = caminho
  normal): hashes do PS e do VS; quad list de 4, sem índices; render target pitch 1280, 1x, 8888, sem
  bias de expoente; mistura opaca, máscara F, sem alpha test / alpha to mask, sem stencil,
  profundidade desligada ou "sempre" sem escrita; scissor inteiro, sem window offset; viewport
  640/640/−360/360 ligado, XY não pré-transformado; c0–c4 do VS bit a bit e c255.xy = (−1, 1); os 4
  vértices lidos da memória (vf95, stride 4: posições ±0,5 e UV em pixels 0,5..1280,5 × 0,5..720,5,
  um por canto); c0–c2, c254 e c255.x do PS finitos, **c254.w = 0** (a forma "algum vizinho com
  outro ID" da aresta no compute depende disso), escala > 0; tf0 8888 2D tiled 1280x720, ponto,
  borda = aresta (aresta/halfway), sem mips, sem expoente, canal lido sem sinal e fração; tf1 32_FLOAT
  2D tiled 1280x720, ponto, borda com cor preta, `.x` da componente 0, sem mips, sem expoente.
- **Prontidão** (só então o draw é saltado): destino aprendido e a(s) textura(s) 8888 dele presentes,
  as duas texturas de origem presentes e **em dia** (nada a carregar da memória: na configuração
  padrão o passo 2 escreve a 0F451000 e o resolve direto escreve a 0E589000), vistas criadas,
  pipeline pronto. Senão `contorno ainda nao (N)`: 0 caminho/escala, 1 destino por aprender (1.º
  frame), 2 falta a textura do destino, 3 textura dos IDs ausente/desatualizada, 4 textura da
  profundidade ausente/desatualizada (passo 2 desligado), 5 vista, 6 pipeline; 11–19 o quad é outro
  (1 com índices, 2 alvo, 3 mistura/máscara/profundidade, 4 scissor/viewport, 5 constantes do VS,
  6 vértices, 7 constantes do PS, 8 tf0, 9 tf1).
- **Aprendizado:** enquanto o draw corre normal, o resolve seguinte ensina destino, endian e troca
  (`contorno -> 0F0B9000 (endian 2, troca R/B 1)`). Este gancho corre **antes do passo 4**, que de
  outro modo ficaria com esse resolve (o passe de aprendizado é desenhado direto na textura).
- **Passos 3 e 4:** as texturas que o compute lê contam como lidas para o `dbz3_resolve_dedupe` (a
  0F451000 não tem outro leitor e tem de continuar a ser resolvida); o destino sai dos "holders" do
  dedupe. Com o draw saltado não há passe para o passo 4, por isso aqui não é preciso dynamic
  rendering nem render pass: o compute corre fora de passes em qualquer driver.
- **Retorno:** um resolve que não bate, uma textura que falta ou um draw entre o quad saltado e o
  resolve (`falhou (7)`) → corre o caminho normal e o destino volta a ser aprendido. No frame de
  leitura de volta de uma captura corre o caminho normal (a captura fica com o passe original).
- **Logs:** `render nativo: contorno por compute ativo (0F0B9000 <- IDs 0E589000 canal 0,
  profundidade 0F451000; N textura(s), troca R/B 1)` uma vez; `contorno por compute: P passes,
  F falhas, ainda nao a/b/c/d/e/f/g (frame N)` a cada 3000 frames; `contorno falhou (N), volta ao
  caminho normal` e `contorno ainda nao (N)` com limite (1 em 600).
- **Chave:** `dbz3_bl_native_contour` (HotReload, ligada por padrão), no autoteste como "contorno
  por compute (passo 3b)" e no launcher junto com "pós-processamento enxuto".
- **A verificar no aparelho:** a linha de ativação e o contador (≈2 passes por frame, 0 falhas);
  imagem igual no autoteste com a opção ligada/desligada (o contorno e o desfoque dele em volta dos
  lutadores, sobretudo nos especiais em que o `c1` tem cor); ms de GPU com e sem (ganho esperado: a
  maior parte dos 0,9 ms dos dois draws e dos passes deles, menos o compute e a cópia de 3,7 MB).

### 7.7 Passo 3b, a cadeia do brilho: módulo comum e redução (0083)

**Mapa da cadeia** (todas as capturas, as duas cadeias do frame; `D` = o draw lê, `R` = o resolve
escreve):

```
R 0F0B9000 (contorno, 0080) -> D B0133E redução -> R 0FF19000 (640x360)
  -> D 97906B (VS 66B048, desfoque vertical)   -> R 10009000
  -> D 97906B (VS 4212920, desfoque horizontal) -> R 100F9000
  -> D F59256 composição (+ cena 0DE59000) -> R 0E1F1000 (+ R 0F7E9000 na primeira cadeia)
```

0F0B9000, 0FF19000, 10009000 e 100F9000 têm cada um exatamente um leitor (o passe seguinte da mesma
cadeia); nos frames com profundidade de campo os mesmos endereços 640x360 são reescritos (resolvidos
outra vez) antes de os passes do DOF os lerem. A cadeia podia ser fundida, mas as texturas
intermédias continuam a ser escritas: cada passe é trocado sozinho e, se a cadeia parar a meio (um
passe não reconhecido, um destino por aprender), o passe seguinte pelo caminho normal lê texturas em
dia. Mantê-las custa uma cópia de 0,9 MB (buffer → imagem) por passe 640x360.

**Módulo comum** (`dbz3_native_post` em `render_target_cache.cpp`, `Dbz3RecognizePost` e a tabela
`kDbz3PostSpecs` em `command_processor.cpp`), o mesmo esquema do contorno (0080) com o que o aparelho
ensinou lá: um só GLSL com um pipeline por tipo (`#define KIND`), push constants com as constantes do
PS de cada tipo, duas imagens amostradas (`descriptor_set_layout_sampled_image_x2_`), um buffer
escrito pelo compute e copiado para a(s) textura(s) do destino; destinos aprendidos por chave de
instância (tipo, VS, texturas lidas), **até 4 destinos por instância** (a composição resolve o mesmo
render target duas vezes); os parâmetros são guardados antes de qualquer "ainda não" (o erro do
0082); o resolve que ensina é aceite por `color_edram_info.base_tiles` **ou** `color_original_base`
(o erro do 0081). Todos os resolves do render target do passe até ao draw seguinte são feitos pelo
compute (um resolve que não bate depois do primeiro acaba o passe); um draw feito acaba o passe
saltado e o ensino (salvo o próprio quad que ensina).

**Redução** (VS 82BB812C66526343, PS B0133EF80147AD50, alvo 640x360): o VS dá o UV
(1..1281, 1..721)/(1280, 720) e os 3 vizinhos a +1 texel; tf0 = 0F0B9000 (8888 1280x720, **bilinear**,
borda = aresta). O UV cai exatamente entre 2x2 texels, por isso cada leitura é a média exata de 4
texels (pesos 0,5, provado nos dados: com a amostra a um texel de distância diferem 905–1247 pixels).
O PS: `oC0 = caixa(0,0) * c0 + max(caixa(0,0), caixa(1,0), caixa(0,1), caixa(1,1)) * c1`,
`caixa(dx,dy)` = média dos texels (2x+dx..2x+dx+1, 2y+dy..2y+dy+1) (c0 = c1 = 1). O compute lê os
3x3 texels com `texelFetch`, faz a média como o filtro (`(a+b)/2`, `(c+d)/2`, depois a média das
duas) e mantém a ordem das operações do PS com `precise` (o tradutor emite mul e add com
NoContraction).

**O que os dados mostraram** (vale para qualquer passe de pós em 8 bits):

- **O swizzle do fetch e a troca do resolve anulam-se.** Todas as texturas do pós são lidas com
  swizzle BGRA (0o3012) e resolvidas com troca R/B, por isso as contas por canal não precisam de
  permutação. Uma referência que só troca a saída parece certa enquanto o contorno é preto/só alfa e
  falha nos frames coloridos (c1 azul): o compute aplica o swizzle do fetch (bits 0/1 das flags) e a
  troca do resolve (bit 2).
- **A conversão unorm → float muda com a GPU.** O Adreno (Qualcomm e Turnip) devolve `t * (1/255)`
  em fp32, o Mali `t / 255`; com a errada o desfoque mostra 1–5 pixels a ±1. No aparelho o compute usa
  `texelFetch`, ou seja, a mesma conversão do draw original.
- **O render target arredonda o meio para cima** (`floor(v*255 + 0,5)` em fp32), confirmado em
  centenas de empates exatos em .5 por draw.
- **A precisão do filtro da própria unidade de texturas** não se reproduz exatamente com contas na
  ALU: quando a média bilinear cai exatamente em .5 de um nível (valores ímpares nos contornos
  coloridos), a TMU às vezes devolve um pouco menos e a saída arredonda para baixo. É o único resíduo.

**Validação fora do aparelho** (`tools/ref_glow.py` no Dragon Burst, numpy com as mesmas contas do
GLSL; entradas = as leituras de volta dos resolves antes do draw, saída = o resolve depois dele):
**29 draws em 24 capturas** (8 draws no Mali, 21 no Adreno, 23 com imagem não vazia, 103–2869
empates exatos em .5 por draw): **27 draws com 0 pixels diferentes**; os outros dois (contorno
colorido: RP5 driver do sistema 15/10 14:14, 52 pixels; Mali 16/10 06:44, 336 pixels) diferem
**só ±1, só em empates exatos em .5**, todos no mesmo sentido (precisão da TMU, acima). Erro máximo 1,
erro médio ≤ 0,0004.

- **Reconhecimento** (qualquer diferença = caminho normal): hashes do PS e do VS; quad list de 4, sem
  índices; alvo pitch 640, 1x, 8888, sem expoente; opaco, máscara F, sem alpha test / alpha to mask,
  sem stencil, profundidade desligada ou "sempre" sem escrita; scissor inteiro, sem window offset;
  viewport 320/320/−180/180; VS c0 = (1280, 720, 0, 0) e c1–c4 bit a bit; os 4 vértices (posições
  ±0,5, UV = (x+0,5)·1280 + 1, (0,5−y)·720 + 1); PS c0, c1 finitos; tf0 8888 2D tiled 1280x720,
  bilinear (mag e min), sem anisotropia, borda = aresta, sem mips, sem sinal, fração, sem expoente,
  swizzle RGBA ou BGRA.
- **Prontidão / logs:** `reducao 640 ainda nao (N)`: 0 caminho/escala, 1 destino por aprender (1.º
  frame), 2 falta a textura do destino, 3 textura lida em falta/desatualizada (contorno desligado e
  sem resolve direto), 5 vista, 6 pipeline; `reducao 640 ainda nao (quad diferente, 1N)` com N como no
  contorno (1 com índices, 2 alvo, 3 mistura/máscara/profundidade, 4 scissor/viewport, 5 constantes do
  VS, 6 vértices, 7 constantes do PS, 8 tf0). Ensino: `reducao 640 -> 0FF19000 (endian 2, troca R/B 1,
  1 destino(s))`, ou `reducao 640, resolve nao bate: ...` com todos os campos. Ativo: `reducao 640 por
  compute ativo (0FF19000 <- 0F0B9000; 640x360, N textura(s), troca R/B 1)` uma vez; `reducao 640 por
  compute: P passes, F falhas, ainda nao ... (frame N)` a cada 3000 frames; `reducao 640 falhou (N),
  volta ao caminho normal` (1 resolve diferente, 2 textura, 3 textura lida, 4 vista/pipeline, 5 buffer,
  6 descritor, 7 um draw antes do resolve, 8 destino não aprendido).
- **Passo 3 / passo 4:** como no contorno (as texturas lidas contam como lidas para o dedupe, o
  destino sai dos "holders", o gancho vem antes do passo 4 para o frame de ensino aprender mesmo com o
  passe desenhado direto na textura; no frame ativo não há passe para o passo 4).
- **Interruptor:** `dbz3_bl_native_downsample` (HotReload, ligado), no autoteste "reducao 640 por
  compute (passo 3b)", no launcher com o "pós-processamento enxuto".
- **Ganho esperado no RP5:** os dois draws (0,33 ms/frame) e os resolves deles (0,29 ms/frame, menos
  onde o passo 4 já os desenha na textura), menos dois computes 640x360 (9 leituras por pixel) e duas
  cópias de 0,9 MB: ~0,3–0,5 ms por frame.

### 7.8 Passo 3b, os dois desfoques 640x360 (0084)

**O que o passe faz** (PS 97906B6915CE1A5E, alvo 640x360, desenhado duas vezes por cadeia): o VS
66B048B2F9FEDDB4 desfoca na vertical (0FF19000 → 10009000), o VS 4212920CA5E1B3A8 na horizontal
(10009000 → 100F9000). O UV (0,5..640,5, 0,5..360,5)/(640, 360) cai nos centros dos texels, por isso
as leituras bilineares são texels exatos. O VS dá os desvios +1..+5 texels (c255.y, c254.z, c255.z,
c255.w, c255.x = 1, 2, 3, 4, 5) e um vetor c254 = −6 texels na direção do desfoque que o PS soma a
esses para os −5..−1. O PS (os swizzles `.xwzy`/`.xzwy` só permutam canais e anulam-se):
`oC0 = c0·c255.z · (T0 + (T+1 + T−1)·c255.y + (T+2 + T−2)·c254.x + (T+3 + T−3)·c254.y +
(T+4 + T−4)·c255.x + (T+5 + T−5)·c255.w)`, ou seja pesos 1, 0,9, 0,8, 0,6, 0,4, 0,2 normalizados
por 1/6,8 = 0,147059, acumulados mad a mad por esta ordem; borda = aresta.

**Trabalho nativo:** o `KIND 1` do shader comum: 11 `texelFetch` na direção do passe (bit 3 das
flags = vertical), a mesma ordem de acumulação com `precise`, a escala `c0·c255.z` calculada na CPU
em fp32 (o PS faz o mesmo mul).

**Validação fora do aparelho** (`tools/ref_glow.py`): **44 draws em 18 capturas** (4 no Mali, 32 com
imagem não vazia, 75–1649 empates exatos em .5 por draw): **36 draws com 0 pixels diferentes**; os
outros 8 (RP5 driver do sistema, 15/10 e 16/10 07:48) têm **1–3 pixels a ±1** (11 pixels em
44 × 230 400), todos em valores a menos de 1e−5 de um empate .5 — o compilador da Qualcomm contrai o
mul+add do PS num FMA apesar do NoContraction; no aparelho o compute passa pelo mesmo compilador. Erro
máximo 1. Controlo: com a conversão do Mali (`t/255`) nas capturas do Adreno os mesmos draws mostram
1–7 pixels diferentes, e o contrário no Mali. Excluídos: 14 draws em 7 capturas em que o desfoque não
correu nessa build (o resolve é igual ao conteúdo anterior do render target, sobretudo as capturas do
Mali de 15–16/10); a ferramenta deteta-os e diz.

- **Reconhecimento:** como na redução, mais VS c0 = (640, 360, 0, 0) e **VS c254 e c255 bit a bit**
  (têm os desvios: vertical c254 = (−6, 0, 2, 0), horizontal (2, 0, −6, 0), os dois com c255 =
  (5, 1, 3, 4)); vértices UV = (x+0,5)·640 + 0,5, (0,5−y)·360 + 0,5; PS c0, c254.xy, c255 finitos;
  tf0 8888 640x360 bilinear. Uma instância (chave) por VS e textura lida: cada desfoque aprende o seu
  destino.
- **Logs:** como na redução, com `desfoque 640`: `desfoque 640 -> 10009000 (...)` e
  `desfoque 640 -> 100F9000 (...)` ao aprender, `desfoque 640 por compute ativo (10009000 <-
  0FF19000; 640x360, ...)` uma vez, `desfoque 640 por compute: P passes, F falhas, ...` (≈4 passes por
  frame), `desfoque 640 ainda nao (N)` / `falhou (N)` com os mesmos códigos. Código 3 no desfoque
  vertical enquanto a redução estiver desligada ou ainda não ativa (a textura que ele lê tem de estar
  em dia).
- **Interruptor:** `dbz3_bl_native_blur` (HotReload, ligado), no autoteste "desfoque 640 por compute
  (passo 3b)", no launcher com o "pós-processamento enxuto".
- **Ganho esperado no RP5:** os quatro draws (0,84 ms/frame) e os resolves deles (0,60 ms/frame,
  menos onde o passo 4 já os desenha na textura), menos quatro computes 640x360 (11 leituras por
  pixel) e quatro cópias de 0,9 MB: ~0,8–1,2 ms por frame.

### 7.9 Passo 3b, a composição do brilho (0085)

**O que o passe faz** (VS 36FB87D39CDD870F — o mesmo VS do quad do passo 2 —, PS F59256F3F90DE9FF,
alvo 1280x720): `oC0 = tf1 · c0.x + tf0 · c0.w` com c0 = (8, 0, 0, 1); tf0 = a cena 0DE59000 (ponto,
o texel do próprio pixel), tf1 = o brilho desfocado 100F9000 (640x360, **bilinear**, borda "halfway").
O UV (0,5..1280,5)/(1280, 720) põe a amostra de tf1 em ((x+0,5)/2 − 0,5) texels: pesos exatamente
0,75/0,25 (o texel `(x−1)>>1` e o seguinte; 0,75 no seguinte para x par). Resolvido para 0E1F1000 e,
na primeira cadeia, outra vez para 0F7E9000 (a mesma imagem); o render target não é lido depois (o
draw seguinte é o quad do Clear 4x MSAA), por isso saltar o draw não deixa nada velho.

**Trabalho nativo:** `KIND 2`: um `texelFetch` da cena, 4 do brilho, os pesos bilineares como
produtos de (1−f) e f em fp32, depois `t1·c0.x + t0·c0.w` com `precise`. Cada resolve do render
target até ao draw seguinte (0E1F1000 e 0F7E9000) corre o compute e copia para as texturas desse
destino; a instância aprende os dois destinos (as duas cadeias partilham a instância).

**Validação fora do aparelho** (`tools/ref_glow.py`, compara também o segundo resolve):
**24 draws em 19 capturas** (8 no Mali; 5 com o segundo resolve, igual ao primeiro): **erro máximo
1**, 0–4494 pixels a ±1 por draw (Adreno ≤ 0,09% dos pixels, Mali ≤ 0,5%; 15 959 em 22,1 milhões no
total), **todos em empates exatos em .5** (a menos de 5e−5) e sempre com a referência a arredondar
para cima onde a GPU arredondou para baixo: o resultado bilinear da TMU fica um nada abaixo da média
exata em alguns empates, o mesmo efeito da redução, aqui ampliado pelo ×8. Excluídos: 4 draws em que
a composição não correu nessa build. Com pesos exatos a referência não erra fora dos empates, por isso
a posição da amostra e os pesos estão certos; para ser bit a bit seria preciso a própria TMU (sampler
de hardware com coordenadas não normalizadas no compute), fica como opção se o aparelho mostrar
alguma diferença.

- **Reconhecimento:** como nos outros, mais alvo pitch 1280 (viewport 640/640/−360/360), VS c0 =
  (1280, 720, 0, 0), vértices UV = (x+0,5)·1280 + 0,5, (0,5−y)·720 + 0,5, PS c0.x e c0.w finitos; tf0
  8888 1280x720 **ponto**, tf1 8888 640x360 bilinear, os dois com borda aresta/halfway. Código 19 =
  tf1.
- **Prontidão:** código 3 = a textura da cena 0DE59000 em falta/desatualizada (está em dia quando o
  resolve da cena passa pelo resolve direto ou pelo passo 4), código 4 = a textura do brilho
  desatualizada (desfoque desligado ou ainda não ativo).
- **Logs:** `composicao do brilho -> 0E1F1000 (..., 1 destino(s))` e `-> 0F7E9000 (..., 2
  destino(s))` ao aprender; `composicao do brilho por compute ativo (0E1F1000 <- 0DE59000 + 100F9000;
  1280x720, N textura(s), troca R/B 1)` uma vez; `composicao do brilho por compute: P passes, F
  falhas, ...` (≈3 passes por frame: 2 + 1 resolves); `ainda nao (N)` / `falhou (N)` como antes.
- **Passo 4 (0086):** um quad saltado é um passe opaco de ecrã inteiro; no caminho normal o início
  dele (sobrescreve tudo) apaga a marca "render target sem a imagem" do passo 4 para esse alvo. O
  módulo agora faz o mesmo quando salta o quad; sem isto, com a composição saltada, o passe seguinte
  que carrega o alvo de 1280 (depois do Clear 4x) banía o passe anterior desenhado direto na textura.
- **Interruptor:** `dbz3_bl_native_glow_composite` (HotReload, ligado; desligado no 0087, ligado outra vez no 0090, 7.10), no autoteste "composicao do
  brilho por compute (passo 3b)", no launcher com o "pós-processamento enxuto".
- **Ganho esperado no RP5:** os dois draws (0,47 ms/frame) e a maior parte dos três resolves
  (1,3–2,0 ms/frame: o passo 4 não fica com este passe, é resolvido duas vezes), menos três computes
  1280x720 (5 leituras por pixel) e três cópias de 3,7 MB: ~0,8–1,5 ms por frame.

**A cadeia toda** (0080 + 0083–0085) no RP5, pelos custos das capturas: draws 0,9 + 0,33 + 0,84 +
0,47 ≈ 2,5 ms e resolves 1,2 + 0,3 + 0,6 + 1,3–2,0 ≈ 3,4–4,1 ms por frame (menos o que o passo 4 já
tira), trocados por 9 computes pequenos e 9 cópias (≈ 24 MB de cópias por frame).

**Lição do 0086/0087 (17/10 04:58, RP5):** saltar um quad de ecrã inteiro não é só "a textura de destino
fica certa". Esse quad também deixa a imagem **no render target**, e um passe seguinte pode carregá-lo (o
HUD desenha por cima da composição). Com o draw saltado, o render target fica com outra imagem. O 0086
apagou a marca do passo 4 que detetava exatamente isto e a imagem final ficou só com o brilho
desfocado. O 0087 repõe a marca e deixa a composição por compute desligada; reduzir e desfocar (alvos de
640 que ninguém carrega depois) continuam. **Regra:** antes de saltar um quad, confirmar no mapa do frame
que nenhum draw posterior carrega o render target dele; se carregar, o compute tem de escrever também o
render target, ou o passe não se salta.

**17/10 05:21 (RP5, driver da Qualcomm, 0088):** todos os estados do autoteste "igual" com a luta
parada; **59,9 FPS e ~13,5–14,5 ms de GPU com os efeitos ligados** (tudo desligado: 32 FPS / 31 ms). O
0088 (barreira antes de cada compute do 3b ler uma textura escrita pelo passo 4, por cópia ou por outro
compute) corrigiu a imagem amarela.

### 7.10 A composição do brilho ligada outra vez (0090)

**Verificar o que o 0087 dizia.** O 0087 desligou a composição por compute com a ideia de que um passe
seguinte (o HUD) carrega o render target de 1280x720 que o quad saltado teria escrito. O mapa do frame
diz outra coisa. O `tools/rt_after_quad.py` (Dragon Burst) segue, para cada draw F59256, os draws
seguintes na mesma base de cor do EDRAM até ao primeiro que sobrescreve o alvo todo: **58 composições
nas 24 capturas que as têm (os dois frames de cada), 0 cargas.** Depois da composição e dos resolves
dela, o draw seguinte em C@0 é sempre o Clear 4x de ecrã inteiro (retângulo 640x360 a 4x = os 1280x720
todos) ou um quad opaco de ecrã inteiro (29D1F5, preparação do motion blur; ou AA377C depois de alguns
draws opacos de ecrã inteiro no alvo de 640). O HUD lê a composição pelas **texturas** 0E1F1000 e
0F7E9000 (quads EC9B52 que as amostram), nunca pelo render target.

**Porque é que o 0086 e o 0087 partiam a imagem.** 0086: a marca do passo 4 "render target sem a
imagem" era apagada no quad saltado (corrigido no 0087). 0087: "com composição" dava 88,6%, a mesma
assinatura de "sem contorno" (88,8%), a imagem amarela — o compute lia 0DE59000, que o passo 4 tinha
desenhado direto na textura, sem barreira. O 0088 pôs essa barreira e o autoteste dele (05:21) mostra
"com composicao do brilho por compute" **igual**, com o passo 4 a continuar a fazer os passes dele (0
banidos enquanto a composição corria). A regra do 7.9 mantém-se, e este quad passa nela.

O **0090** volta a ligar `dbz3_bl_native_glow_composite` (padrão do SDK e launcher, outra vez com o
"pós-processamento enxuto"). `tools/ref_glow.py` nas duas capturas mais recentes do RP5: erro máximo 1,
336–389 pixels a ±1 por draw, todos em empates .5 (como no 7.9). Ganho esperado no RP5: a estimativa
do 0085, ~0,8–1,5 ms por frame (dois quads e três resolves de 1280x720, menos três computes e cópias).
O teste no aparelho tem de mostrar `composicao do brilho -> 0E1F1000`, `composicao do brilho por
compute ativo (...)`, o contador com 0 falhas e, no autoteste, a linha passa a **"sem composicao do
brilho por compute (passo 3b)" → igual**.

### 7.11 O passe do mapa de sombras: medido, fica como está

**Mapa do frame** (todas as capturas que têm o passe): um clear a pitch 1040 1x (retângulo x 960..1024,
uma faixa de 64x1024) e um a pitch 520 4x (480x512 a 4x = 960x1024): juntos dão exatamente 1024x1024 —
a divisão do XDK, **complementares, não redundantes** (com `dbz3_clear_to_1x` o de 4x é desenhado na
imagem 1x). Depois 27–29 draws dos dois lutadores (VS 75605682 / 3D5BF5 + PS CF0D1D, VS 818BD0 + PS
323B49; 30–34 mil índices, 8% dos do frame) num alvo 8888 de 1024x1024 com profundidade em D@832, e um
resolve para 0ECB9000, que 14 draws do cenário por frame amostram (PS 36F749, 815BD2, 588262).

**Custo no RP5** (tempo por draw das cinco capturas SM8250 de 16/10): os draws levam **0,47–0,78 ms por
frame, 3–7% do tempo de desenho do frame**; cada um custa 0,011–0,08 ms, perto do mínimo por draw, por
isso são limitados por vértices/custo fixo, não por preenchimento. Os dois clears 0,1 ms. O tempo do
resolve em modo de captura não serve (leitura de volta); em jogo normal a linha perf dá ~6 ms aos 18
resolves de 12,6 Mpx, por isso o resolve de 1 Mpx da sombra é no máximo ~0,5 ms.

**Opções pesadas:**
- Resolução da sombra mais baixa: só as partes de preenchimento escalam (clears, resolve): ≤ 0,4–0,5 ms
  a 512x512, com sombras visivelmente mais moles. Não vale uma opção de qualidade.
- Tirar o clear 4x: não é redundante (ver acima).
- Passo 4 para este passe (desenhar em 0ECB9000, sem resolve): exato, poupa a cópia (≤ 0,5 ms), mas o
  passe abre com dois retângulos de clear em vez de um quad opaco, por isso o passo 4 não o aprende;
  ensiná-lo a passes abertos por clears é outra mudança, mais arriscada, para menos de 1 ms.

**Decisão:** nada entregue para o passe de sombras no RP5. O tempo das cenas pesadas (18–20 ms) está
noutro lado (passes da cena, resolves); é preciso uma captura de uma cena dessas para o achar. No Mali
o tempo da captura dá 15–16 ms aos draws da sombra (10–13%), mas o tempo por draw do Mali em modo de
captura vem inflacionado (um flush dos tiles por draw medido); uma corrida A/B de perf no RG Cube é a
forma de ver se uma sombra de resolução mais baixa conta lá.

### 7.12 Os passos nativos abaixo de 1x (0091)

**O que o 0089 deixou.** Renderizar abaixo de 1x (`draw_resolution_percent`, 0089) mantém os render
targets em 1x e desenha no canto superior esquerdo, na `percent`; as texturas feitas de dados
resolvidos são criadas com `DownscaleCeil(tamanho, percent)` e carregadas desse canto. O 0089
desligava ali todos os passos nativos que dependem do tamanho. No RG Cube (17/10 07:12, 540p = 75%,
FSR) isso **não deu ganho nenhum**: 20–24 FPS, GPU 42–50 ms, com desenho 17–23 ms, resolves 12–14 ms
e cargas de textura 8–9 ms (11–13 por frame), contra desenho 27–37, resolves 7–10 e cargas ~0 em 720p
com os passos nativos ligados. Os pixels economizados foram consumidos pelos passos desligados: toda
textura resolvida voltava a ser carregada da memória a cada frame (sem o atalho resolve → textura) e o
passo 4 deixou de tirar resolves. As cargas listadas como `1280x720f6` não eram texturas de 720p: o
contador mostrava o tamanho do guest de uma textura que no host tem 960x540 (o 0091 mostra o tamanho
no host).

**O que quebrava em cada passo, e a correção.**

- **Atalho resolve → textura (e o modo sem memória), passo 4.** Procuravam a textura pelo retângulo do
  resolve (960x544, do host) e comparavam o pitch do destino (1280, do guest) com ele; a textura tem a
  chave do tamanho do guest (1280x720) e é uma textura `scaled_resolve`. Agora o `ResolveInfo` também
  traz o retângulo do guest (`dbz3_guest_width/height`, alinhado como o do host); os passos procuram a
  textura com ele (`scaled_resolve` abaixo de 1x), escrevem o tamanho da textura no host
  (`Dbz3TextureWidth/Height`) e exigem que o retângulo do host cubra a textura inteira. O framebuffer
  e a área do passe do passo 4 têm o tamanho da textura no host (antes, o do resolve: 544 linhas para
  uma imagem de 540), e essas texturas agora podem ser alvo de cor / STORAGE. **Exatos em qualquer
  percentagem**: copiam texel a texel do canto do render target, que é o que o resolve seguido da carga
  faz.
- **Passos que refazem as contas do jogo (1, 2, 3b).** Com a posição s na tela do guest, o centro do
  pixel do host é i + 0,5 = f·(s + 0,5) (f = percent/100; o meio pixel do Xenia é escalado junto com
  o viewport). Um quad de tela inteira com UV = UV0 + a·s (texels do guest), amostrando uma textura do
  host de largura W_h feita de uma largura do guest W_g, lê X = (UV0 + a·s + k)/W_g·W_h, sendo k o
  deslocamento do VS em texels do guest. Se W_h = f·W_g exato, X = a·(i + 0,5) + f·(UV0 − a/2) + f·k,
  e todos os quads do Burst Limit têm UV0 = a/2 (redução 1 e 2, os outros 0,5 e 1), então **X =
  a·(i + 0,5) + f·k**: a fórmula de 1x em texels do host, com os deslocamentos do guest multiplicados
  por f. Consequências:
  - Passo 1, passo 2, composição do brilho: k = 0, as mesmas fórmulas nos tamanhos do host.
  - Contorno: vizinhos com amostra de ponto a ±f: continuam sendo o texel ao lado no host para
    0,5 < f < 1,5.
  - Redução e desfoque: amostras bilineares a f·k texels do host (75%: 0,75, 1,5, 2,25, 3, 3,75), não
    mais texels inteiros. Uma variante `SCALED` dos dois kernels faz o bilinear à mão com esses pesos
    (exatos quando 16·percent é múltiplo de 100); em 1x ficam os kernels validados (pipelines
    separados).
  - Quando W_h é arredondado (67%: 857,6 → 858, 482,4 → 483) as amostras escorregam: na vertical, a
    partir da linha 402, o próprio quad do jogo lê a linha seguinte. O jogo em 67% perde então uma
    linha a cada passe de tela inteira, e nenhuma razão de viewport corrige isso ao mesmo tempo para os
    tamanhos 720 e 360. Um compute não tem como reproduzir isso de forma sensata, então esses passos
    ficam desligados ali.
- **Portão por passo.** `Dbz3NativeStepsAtPercent(percent)` (render_target_cache.h): 75%: todos; 67%:
  só o atalho e o passo 4; 60%: todos menos redução e desfoque; 50%: todos menos o contorno. Cada
  passo também confere os tamanhos reais das texturas (`ainda nao (7)` no contorno e no brilho, `(5)`
  na profundidade linear). Linha no arranque: `dbz3: render nativo: a 75% ficam ligados ...;
  desligados ... (tamanhos de 1280x720 e 640x360 exatos a esta percentagem)`. Em 2x/3x continuam
  desligados.

**Validação fora do aparelho** (`tools/ref_below1x.py` no Dragon Burst). (1) Para cada passo e cada
pixel do alvo, calcula as amostras que o draw do jogo faz numa percentagem (a partir dos UV dos
vértices e do mapeamento do 0089, com os tamanhos reais do `DownscaleCeil`) e as que o compute faz:
**0 diferentes em 100% e 75%** em todos os passos; em 67% todos diferem (por isso desligados). (2) Com
as entradas de 5 capturas (Mali e Adreno, 27 draws de redução, desfoque e composição): em 100% o modelo
do draw reproduz os resolves do jogo (0 pixels; a composição só com os empates .5 já conhecidos,
215–4.494), o que confere as convenções dos UV; em 75% (as entradas recortadas para o tamanho do host),
modelo do draw contra o compute `SCALED`: **erro máximo 1, um pixel em 27 draws** (um empate). Isso
confere a dedução com o mapeamento do 0089; o autoteste no aparelho confere o próprio mapeamento.

**Ganho esperado no RG Cube em 540p:** cargas 8–9 → ~0,2 ms, resolves 12–14 → ~4–6 ms (720p com os
passos: 7–10 ms para 1,8x os pixels), desenho 17–23 → ~16–19 ms (quads pulados): **GPU ~42–50 →
~25–29 ms, 30 FPS estáveis no preset Leve**. Em 480p (67%) só rodam o atalho e o passo 4, então 480p
provavelmente fica mais lento que 540p (sem o passo 2, que valia 4,5 ms em 720p); 60% (768x432)
manteria todos menos redução e desfoque.

**Para conferir no aparelho (540p):** a linha do arranque com todos os passos ligados; `profundidade
linear por compute`, `contorno por compute ativo`, `reducao 640 por compute ativo (...; 480x270, ...)`,
`desfoque 640 por compute ativo (...; 480x270, ...)`, `composicao do brilho por compute ativo (...;
960x540, ...)`, `feitos` > 0 no passo 4, `atalho=` e `sem_memoria=` > 0 e `cargas` perto de 0 na linha
perf; no autoteste (referência = a config em 75%, linha nova `Resolucao interna:
draw_resolution_percent=75`) todas as linhas dos passos nativos **igual**.

### 7.13 Bans do passo 4 e custo dos resolves no Mali em 540p (0095–0097)

**Dados (Galaxy M54, Exynos 1380 / Mali-G68 MP5, 75%, limite de 30 FPS, todos os efeitos do jogo
desligados).** Autoteste todo "igual"; luta a 24–27 FPS, GPU 33–40 ms (limitado pela GPU): desenho
17–18 ms, resolves 11–12 ms com 19 por frame (`atalho=14-16`, `sem_memoria=14-16`), `cargas=0`. Passo
4: `5 assinaturas (2 prontas, 3 banidas)` com uma única linha de ban no log; passo 3: `0 sem leitor
saltados`.

**Por que o passo 4 baniu 3 de 5 — não é a percentagem.** As verificações de tamanho do 0091
(retângulo do resolve de 960x544 contra uma textura de 960x540, "o resolve tem de cobrir a textura")
passam todas: nenhuma falha `area` ou `texturas`. Um Galaxy S20 FE em 720p (1x) baniu 9 de 12. A causa
são os **efeitos desligados**: o draw override pula o quad do efeito, mas o resolve dele continua e
copia o que o render target tem — a imagem do passe anterior. Se esse passe anterior foi desenhado
direto na textura, o render target não tem a imagem e a assinatura é banida. Mapeando os cinco passes
do M54 com a captura do RG Cube de 16/10 07:07 (efeitos desligados) e a lista de overrides: f592 →
0E1F1000 (pronto); cac2 → 0DE59000, depois o quad do motion blur (1D25) é pulado e o resolve dele copia
o render target para 0E1F1000 (**banido**, "resolvido outra vez"); ec9b em 640 → 0FF19000, os dois
desfoques do DOF (0A9E) pulados, os resolves deles vão para 10009000 e 0FF19000 (**banido**); aa37 →
0DE59000, o filtro suave (04FC) pulado e o quad seguinte, com mistura, carrega o render target
(**banido**, "passe que o carrega"); a cópia final → 0C000000 (pronto). Com DOF e brilho ligados (RP5
em 1x) esses quads são desenhados e nada disso acontece. Nos cenários com o passe a55b havia ainda um
ban falso: o resolve da profundidade linear (32_FLOAT na mesma base do EDRAM, quad pulado, calculado
pelo passo 2) contava como "resolvido outra vez".

**Por que "sem leitor" era 0 — não é a chave guest/host.** O passo 3 identifica as entradas pelo
início do destino (a base, a mesma em qualquer percentagem) e marca as leituras pela base da textura;
nenhum tamanho entra. O que morria agora não chega lá: 10009000 e 0FF19000 são escritos pela redução
640 por compute (que atende os três resolves depois dos desfoques pulados, antes de o passo 3 os ver;
só 100F9000 é lido — uns 0,3 ms de escritas inúteis, fica assim), e a profundidade 0E921000, nos
cenários em que o jogo a resolve duas vezes por frame, tem a primeira escrita sobrescrita sem leitor
nenhum, o que recomeçava a contagem das 120 escritas a cada frame.

**O que são os 11–12 ms de resolves.** No Mali as texturas 8888 não têm STORAGE (a vista SNORM não
suporta, e o STORAGE desligaria a AFBC), então o atalho fazia compute (render target → buffer linear) +
`vkCmdCopyBufferToImage`: ~8 MB de tráfego por resolve de 960x540 e duas barreiras, ~0,7 ms cada.

**Patches** (os caminhos novos de GPU ficam **desligados por padrão** até um teste no aparelho; o
autoteste liga cada um):

- **0095, cópia por desenho** (`dbz3_direct_resolve_draw`): o atalho escreve as texturas sem STORAGE
  com um desenho — um render pass próprio com a vista de alvo de cor da textura (0074), um triângulo de
  tela inteira, `texelFetch(render target, gl_FragCoord)`, a vista B8G8R8A8 para a troca R/B como no
  passo 4. ~4 MB por resolve, sem buffer; exato (UNORM → float → UNORM). Volta ao caminho do buffer
  quando a textura não é renderizável (`copia por desenho para a textura nao feita (N; ...)`). A linha
  do arranque passa a calcular a exatidão direto (`Dbz3PostSizesExactAtPercent`; desde o 0094 dizia
  "arredondados" em 75%).
- **0096, motivos dos bans e servir a partir da textura.** Cada ban registra uma linha por assinatura
  com o motivo, o destino e os acertos (em "resolvido outra vez", também o resolve que o causou); a
  linha periódica do passo 4 ganha `banidas por: ...`. O resolve da profundidade linear deixa de banir.
  `dbz3_rit_serve_resolves`: um resolve do render target que ficou sem a imagem, sem nada desenhado
  desde então (nenhum passe, transferência, compute que substitua um quad, resolve pulado ou escrita na
  textura) e com o mesmo retângulo, formato, endian e troca, recebe a imagem da textura do passo 4 pela
  cópia por desenho (o destino fica com os mesmos bytes; exige o resolve sem memória); um resolve de
  volta para o próprio destino da textura não faz nada. Ligar ao vivo faz as assinaturas banidas por
  "resolvido outra vez" voltarem a aprender. Esperado no M54: 4 prontas, 1 banida (aa37: precisaria
  repor o render target, o que custa o mesmo que o resolve).
- **0097, diagnóstico do passo 3** (`resolves (lidas/sem leitor/so saltados): <destino> L/S/P seq N
  leitor <hash do PS>` a cada 3000 frames; 1 = apresentação, 2 = compute nativo) e
  `dbz3_resolve_dedupe_unread_neutral`: uma escrita que ninguém leu não recomeça a contagem.

**Ganho esperado no M54 (GPU 33–40 ms):** cópia por desenho em ~8–10 resolves de cor por frame, ~0,7 →
~0,35 ms cada (−3 ms); servir a partir da textura tira os resolves de 0DE59000 e dois de 0FF19000 e
troca dois atalhos por cópias (−1 a −1,5 ms); as escritas neutras poupam o resolve da profundidade
(~0,7 ms) só nos cenários com a escrita dupla. Total ~−4 a −5 ms → **~29–35 ms**: 30 FPS na maior parte
da luta, sem garantia. O mesmo raciocínio vale para o RG Cube.

**Para conferir no aparelho (540p):** no arranque `(tamanhos de 1280x720 e 640x360 exatos a esta
percentagem)`; uma linha `passo 4: assinatura ... banida (<motivo>): ...` por assinatura banida e
`banidas por: resolvido outra vez 2, passe que o carrega 1`; as três linhas novas do autoteste
**igual**, com o GPU ms de cada. Com os três interruptores em `true`: `copia por desenho para a textura
ativa`, `copia por desenho para a textura: 1 (960x540, troca R/B 1)`, `resolve do render target servido
pela textura do passe (0DE59000 -> 0E1F1000, 960x540, ...)`, `resolve para o proprio destino 0FF19000
sem copia`, `passo 4: 5 assinaturas (4 prontas, 1 banidas)`, `resolve=` ~6–8 ms na linha perf.

## 8. Resultados do autoteste (2026-10-16)

O autoteste do render no jogo ([DIAGNOSTICO.md](DIAGNOSTICO.md#6-autoteste-do-render-no-jogo)) congela
uma luta e desliga uma otimização de cada vez.

**13:40, RP5 e RG Cube, efeitos ligados:** nenhuma otimização muda a imagem. RG Cube:

| Estado | GPU ms por frame |
|---|---:|
| referência (tudo ligado) | 43,6 (22,4 FPS) |
| passo 1 desligado | +1,4 |
| passo 2 desligado | +4,5 |
| passo 3 desligado | ~+1,5 |
| render targets diretos desligados | 79 |
| resolve sem memória desligado | 69 |

No estado de referência o desenho era 28 ms em 16 passes e os resolves 13,7 ms com 17,5 por frame. O
passo 4 ataca esses resolves.

**14:06, RG Cube:** com `dbz3_rt_direct` ligado, o Goku (P1, no ar) não aparece e o fundo fica com
outro desfoque; no RP5 isso não acontece. O passo 4 não ligou.

**20:04, RG Cube (build com o 0072, `dbz3_rt_elide_restores` desligado no Mali):** o Goku aparece,
mas com `dbz3_rt_direct` ligado o Krillin (P2) fica meio transparente, com o cenário por cima, e o fundo
mais desfocado (14,7% dos pixels diferentes). Nenhuma das partes já separadas muda isso (restauros,
restauro da profundidade, uploads, transição do resolve: todas "igual"; Clear 1x: 1,75%). Ficam as duas
partes do modo direto que não tinham chave própria: **saltar as transferências entre imagens** e
**limpar as imagens irmãs**. O 0073 dá-lhes chave (`dbz3_rt_direct_drop_transfers`,
`dbz3_rt_direct_clear_siblings`) e regista cada par origem → destino de transferência uma vez.
Custo: referência 64 ms de GPU (15 FPS, efeitos todos ligados); sem `dbz3_rt_direct` 84–105 ms.

**21:08, RP5 (com o 0074):** numa cena com o fundo longe, fazer **todas** as transferências
(`dbz3_rt_direct_drop_transfers` desligado) muda 22% da imagem — o fundo fica nítido em vez de
desfocado —, o mesmo que desligar o modo direto. Ou seja: alguma transferência que o modo direto salta
leva conteúdo que o desfoque (profundidade) precisa. Fazer todas custa ~20 ms no Mali, por isso o
0075 separa-as por tipo (`dbz3_rt_keep_dd/cd/dc/cc`: profundidade/cor → profundidade/cor) e o
autoteste testa cada tipo.

**22:17 RP5 / 22:19 RG Cube (com o 0075):** só `com transferências profundidade->cor` corrige a
imagem (24% e 11,5% dos pixels, o mesmo que desligar o modo direto). Custo: ~3 ms no RP5, ~8 ms no
Mali. O 0076 liga-as por omissão (`dbz3_rt_keep_dc`). Pares em causa: D0@0 pitch16 → C0@0 pitch13
e pitch16, D0@720 pitch16 → C0@0 pitch13 (o jogo lê a profundidade como cor a partir do EDRAM).
Próximo: manter só o par que o desfoque usa.

**Regra:** o modo direto (cada configuração com a sua imagem, sem transferências) só é seguro depois
de testar **cada tipo** de transferência no autoteste: o jogo pode ler a profundidade como cor pelo
EDRAM partilhado, e isso só aparece em cenas com o fundo longe (o desfoque depende dela).

A partir do 0073 a referência do autoteste é **a configuração atual** (antes ligava tudo, o que
escondia diferenças entre a config do Mali e a do Adreno); cada linha troca uma otimização (`sem` =
desligada, `com` = ligada) e o relatório começa com a config usada.

---

## 9. Lições aprendidas

1. **Nunca altere um patch já publicado.** O `apply-patches.sh` marca o patch como aplicado, então uma
   versão alterada não entra nas máquinas que já o aplicaram. A primeira correção do 0066 se perdeu
   assim; teve de sair como 0067.
2. **Confira o suporte a dynamic rendering antes de depender dele.** O driver do sistema do Adreno 650
   é Vulkan 1.1; um passo que precisa de dynamic rendering (passo 4) tem de detectá-lo e ficar
   desligado lá.
3. **"Sem leitor" não é "morto".** A primeira versão da regra de resolves mortos parava de resolver
   qualquer destino que ninguém lesse durante 120 escritas. No RP5, o alvo do brilho 100F9000 ficou 2 s
   sem leitor entre rounds (a composição não roda) e voltou a ser lido depois. O 0069 mudou a regra para
   "lido **só por draws saltados**" (draws de efeitos saltados pelos overrides, o quad do passo 2);
   escritas sem leitor nenhum deixaram de contar.
4. **O autoteste pega o que um único aparelho esconde.** O problema específico do Mali com os render
   targets diretos (um lutador sumindo) não aparecia no RP5. O 0072 transformou cada parte dos render
   targets diretos (restauros, restauro da profundidade, Clear 1x, uploads, transição do resolve) numa
   chave ao vivo para o autoteste poder isolá-la. Até a parte ser identificada, `dbz3_rt_elide_restores`
   fica ligado só nos Adreno (launcher do Dragon Burst).
5. **Confirme as hipóteses da captura no jogo novo.** O passo 2 lê a profundidade do render target só
   porque nada desenha entre o resolve e o quad no Burst Limit.
6. **Primeiro aprender, depois agir.** Os passos 2 e 4 nunca saltam trabalho nos primeiros frames:
   observam o caminho normal, guardam o destino e só então o substituem, com reserva a cada divergência.
7. **O resolve não é só "copiar".** O `RB_COPY_DEST_INFO` pode trocar R/B, mudar o endian ou aplicar
   um expoente. Uma substituição nativa que salta o resolve tem de reproduzir tudo isso (o passo 4
   ficou um dia sem ligar por causa do `swap`).
8. **Quando duas otimizações partem a imagem da mesma forma, suspeitar do que têm em comum.** No 0087
   "com composição" e "sem contorno" davam ambos ~88%: nenhuma estava errada, os dois computes liam
   uma textura que o passo 4 acabara de desenhar, sem barreira (0088). Ver o mapa do frame antes de
   culpar o quad saltado (`tools/rt_after_quad.py`), e medir a parte de um passe antes de o otimizar
   (7.11: o passe de sombras é 3–7% do tempo de desenho no RP5).
9. **Abaixo de 1x, o tamanho vem da textura, não do resolve nem de constantes.** A chave da textura
   guarda o tamanho do guest, a imagem tem `DownscaleCeil` dele e o retângulo do resolve é o do host
   arredondado a 8: são três tamanhos diferentes (1280x720, 960x540, 960x544). E um contador que mostra
   o tamanho da chave engana (as "cargas de 1280x720" a 75% eram de 960x540). Antes de ligar um passo
   que refaz as contas do jogo numa percentagem, calcule onde o draw do jogo amostra
   (`ref_below1x.py`): a 67% o próprio jogo pula linhas.

10. **Um quad pulado ainda deixa o resolve dele.** Os draw overrides (efeitos desligados) pulam um
   quad de tela inteira, mas não o resolve que vem depois, que então copia a imagem do passe anterior
   para outro destino. Qualquer passo que tira a saída de um passe do render target (passo 4) tem de
   contar com esse resolve e atendê-lo de onde a imagem foi parar, não banir o passe.

---

## 10. O que falta para o renderizador ser definitivo

Em ordem:

1. **Cadeia de pós-processamento em compute** (passo 3b do Burst Limit; o primeiro efeito, a máscara do
   contorno ABBF, está feito no 0080, [seção 7.6](#76-passo-3b-primeiro-efeito-máscara-do-contorno-por-compute-0080)): a cadeia inteira num compute
   (contorno ABBF, brilho B0133E/F59256, máscara CAC24, DOF/cor AA377), validada fora do aparelho contra
   as imagens dos resolves das capturas. Com os efeitos desligados a cadeia se reduz a copiar a cena
   para o alvo do HUD.
2. **Passes da cena:** a 1.ª passagem da cena só quando algum efeito a lê; resolução e filtro da sombra
   ajustáveis (presets gráficos, ver a [regra fixa](GUIA_DE_PORT.md#13-regra-fixa-de-todos-os-ports)).
3. **Renderizador no nível D3D:** trocar o render no nível da biblioteca D3D do XDK, como planejado para
   o Budokai 3 (hooks nas ~42 funções D3D, uma fila de comandos consumida por uma thread de render
   Vulkan, resolves sem cópia, shaders do jogo traduzidos offline). O método está em
   [GUIA_DE_PORT.md, seção 11.2](GUIA_DE_PORT.md#112-etapa-2-renderizador-no-nível-d3d-o-método-reutilizável).
   Nesse ponto o caminho emulado fica só para o que o nível D3D não vê (memexport, PM4 direto, leituras
   do EDRAM sem resolve).

---

## 11. Checklist para um jogo novo

- [ ] Imagem certa no Vulkan (sem bugs do tradutor; comparar com o build D3D12 do PC, se houver).
- [ ] Capturas com leitura de volta dos resolves (8), eventos de textura (9) e resultado dos draws (10).
- [ ] Mapa do frame (uma tabela como a da seção 4) e custo por passe no aparelho mais fraco.
- [ ] Padrões do catálogo (A–D) e padrões do render nativo (E, F) procurados primeiro; os do XDK
  (`Clear()`, cópia final para o frontbuffer) se repetem entre jogos.
- [ ] Cada passo com reconhecimento completo, aprendizagem do destino, reserva, chave HotReload, logs e
  teste em todos os aparelhos.
- [ ] Autoteste do render aprovado em todos os aparelhos (nenhuma otimização muda a imagem).
- [ ] Regra fixa dos ports ([GUIA_DE_PORT.md, seção 13](GUIA_DE_PORT.md#13-regra-fixa-de-todos-os-ports)):
  presets gráficos por peso na GPU, modo 120 FPS, widescreen quando viável.

---

## 12. Como deixar o processo mais rápido no próximo jogo

**O que o Burst Limit ensinou (17/10).** Os patches 0073–0090 foram 18 voltas de build → aparelho →
zip → correção para os passos nativos de um só jogo. Cada passo dependia de hashes de shader desse
jogo, só funcionava a exatamente 1x e quebrava a imagem de formas que só apareciam no aparelho
(barreira faltando, marcas velhas, quads saltados cujo render target era lido depois). Os passos que
mais renderam por hora foram os genéricos que tiram o lixo da emulação (resolves mortos ou
duplicados, transferências entre render targets diretos, clears a 1x, draws nulos, loads
descartados): escritos uma vez, servem todos os jogos e todas as resoluções. As trocas por compute
específicas do jogo deram menos por hora de trabalho.

Ordem de trabalho no próximo jogo:

1. **Primeiro a remoção genérica do lixo, como pacote padrão.** Ligar os patches da Fase 5 e os
   passos nativos que não dependem do tamanho (dedupe, draws nulos, discard, passo 4 render direto
   na textura, que aprende sozinho) logo no início, validados com um autoteste por aparelho. Só as
   passagens que continuam no topo do tempo por draw depois disso são candidatas a um passo do jogo.
2. **Padrões em vez de hashes.** Um passo novo é escrito contra uma forma que o SDK consegue
   detectar (por exemplo "quad opaco de tela inteiro que lê a textura X, escreve um render target
   que é resolvido para Y e é sobrescrito por inteiro antes de qualquer outra leitura"), não contra
   os hashes de shader de um jogo. O passo 4 já funciona assim. Tabelas de hashes por jogo ficam como
   último recurso.
3. **Passos que acompanham a escala.** Os passos que escrevem texturas do tamanho 1x usam a escala
   do render target nos tamanhos e nos dispatches, e continuam funcionando abaixo de 1x e a 2x/3x em
   vez de se desligarem. É uma mudança no SDK, não uma por jogo. **Abaixo de 1x: feito no 0091**
   ([7.12](#712-os-passos-nativos-abaixo-de-1x-0091)): tamanhos tirados das texturas e dos resolves
   reais, um portão por passo a partir das posições das amostras (as cópias rodam em qualquer
   percentagem, os passos que refazem as contas do jogo só onde os tamanhos do host são exatos).
   Escreva as posições das amostras do passo como X = a·(i + 0,5) + f·k desde o início e confira com o
   `ref_below1x.py`. Em 2x/3x continuam desligados.
4. **Lista automática de candidatos.** O `optxbox` lê as duas capturas e o arquivo de tempos e
   imprime as passagens ordenadas por tempo de GPU, cada uma já com as verificações de segurança
   feitas (`rt_after_quad.py` generalizado: quem lê o render target depois, se é sobrescrito por
   inteiro, que texturas o leem) e a chave ou passo existente que se aplica. A leitura manual do mapa
   do frame em cada passo vira um relatório.
5. **Volta ao aparelho mais curta.** Um script no PC faz pull → patches → build → instala em todos
   os aparelhos ligados → espera o zip do autoteste em `Download/` → copia para uma pasta com data.
   Com o autoteste iniciando sozinho quando a luta é detectada, cada build é um comando e uma luta
   por aparelho.
