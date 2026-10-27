# Renut nos Dragon Ball: o que o Zandatsu ensinou e o plano

**Português (Brasil)** · [English](../en/RENUT_DBZ.md)

Documento único para o **Dragon Burst** (Burst Limit) e o **Dragon Fury** (Budokai 1 e 3, HD Collection). Cole-o
(ou aponte para ele) no Claude Code de cada port. Junta o que deu certo e errado no Zandatsu (Metal Gear Rising),
de 22 a 27/10/2026, e o plano para levar o renderizador nativo (Renut) e o resto para os dois jogos.
**Ordem: Burst Limit primeiro, depois Budokai 3 com o Budokai 1.** Por agora, **tudo para Adreno**; Mali depois.

Guia técnico do Renut: [RENDERIZADOR_D3D.md](RENDERIZADOR_D3D.md). Método de trabalho: [ROTEIRO.md](ROTEIRO.md)
("Como trabalhar"). SDK único: [../../sdk/README.md](../../sdk/README.md).

## 1. Resultados do Zandatsu (para calibrar expectativas)

| Aparelho | GPU / driver | Configuração | Resultado |
|---|---|---|---|
| Retroid Pocket 5 | Adreno 650 / Turnip MrPurple T19 | Renut 720p, luta | ~59–60 fps, GPU 8–11 ms (Xenia: 45,9 fps, GPU 17,5 ms) |
| Retroid Pocket 5 | Adreno 650 / Turnip | Renut 1080p | 47 fps no padrão, até 55,6 com as opções novas |
| RP5 limitado a Snapdragon 480+ | `device-profile.sh limit sd480p` | Renut | 33,7 → 42,4 fps depois de otimizar |
| AYN Thor | Adreno 740 / Turnip | Renut 1080p + FSR | 60 fps |
| AYN Odin 3 | Adreno 830 / Turnip Gen8 V38 **ou driver Qualcomm** | Renut 720p | 59,3 fps; GPU 5,3 ms (Turnip) e 4,8 ms (Qualcomm) |
| Honor Magic 7 Pro | Adreno 830 / Turnip Gen8 V38 | Renut 1080p, 120 interpolado | jogo 60, tela 117 fps, GPU 11,6 ms |
| RG Cube | Mali-G57 / driver do sistema | Renut (BC por compute) | 36–40 fps (Xenia: 33–35) |
| Galaxy S26 (Xclipse 960) | driver Samsung | Xenia 720p (Renut não foi oferecido) | 43–57 fps, GPU ~14 ms |

O Renut ganha sobretudo na GPU: o caminho emulado gasta muito em resolves e cópias de EDRAM. Na CPU, o que mais
rendeu foi `cores=2` e `-Bsymbolic-functions`; ThinLTO não deu nada.

## 2. Lições (valem para os dois jogos)

### Método
- **Claude Code no terminal** com os aparelhos no adb, trabalhando sozinho: compilar, instalar, testar, ler logs.
- **Aparelhos na tomada e adb por Wi-Fi** (`adb tcpip 5555` uma vez pelo cabo; vale até reiniciar). Bateria baixa
  estrangula a GPU e invalida números; foi o que pareceu um "hang a cada 13 min" no RP5.
- **Limites em tudo:** tempo por fase, no máximo 5 min por teste de opção, 3 falhas seguidas = abandonar a
  abordagem. Sem isso o agente passa a noite inventando modos de teste.
- **Um aparelho por sessão** do Claude Code: duas sessões no mesmo aparelho estragam as medições.
- **Branch por noite/dia**, nada no main sem revisão.
- **Relatório como Artifact** (página privada no claude.ai) no fim de cada sessão longa: tabela-resumo por item,
  fotos ao lado de cada item, antes/depois, drivers, pendências, commits; o mesmo em `docs/` como `.md`; no
  terminal só 5 linhas e o link.
- **Prova é log, não ouvido nem olho do agente:** ele não ouve que som falta nem vê o que é "estranho". Para som,
  a prova é o evento pedido que não vira voz; para imagem, foto comparada com referência.

### Drivers
- **O Renut é oferecido pelo que o driver ativo suporta**, não por marca: buffer device address, `shaderInt64`,
  descriptor indexing (8.192 texturas), texturas BC (ou descompressão por compute), D32S8. Quando não oferece,
  grava o motivo exato no log.
- **Aviso de driver pelo que falta, não por ser Adreno.** No Adreno 650 o driver do sistema tem Vulkan 1.1 e não
  tem `shaderInt64`: sem Turnip, o jogo cai para o Xenia (metade do fps). No Adreno 830 o driver da Qualcomm roda
  o Renut, até mais leve que o Turnip. Avisar "Turnip obrigatório" num 8xx é errado.
- **Tabela de drivers testados:** Adreno 650 = Turnip MrPurple T19 (hangs raros; o driver Qualcomm v615.77 dá
  GPU fault em ~36 s); Adreno 740 = Turnip; Adreno 830 = Turnip Gen8 V38 ou driver do sistema; Adreno 710 com
  driver do sistema = SIGBUS ao abrir o Renut (cair para o Xenia).
- **Perda da GPU não pode fechar o jogo:** depois de um GPU hang, o MrPurple fecha o jogo com SIGSEGV em
  `kgsl_queue_submit`. Tratar `VK_ERROR_DEVICE_LOST`/fault: parar de submeter, logar, recriar o dispositivo ou
  voltar ao menu com aviso.
- **Mali:** sem BC. Descompressão BC1–7 por compute shader (Granite, MIT; ideia do
  [bcn_layer](https://github.com/leegao/bcn_layer)) **dentro do Renut**, no upload das texturas. Driver Arm antes
  do r52: dynamic rendering quebrado ([LICOES_EMULADORES.md §1.5](LICOES_EMULADORES.md)). MaliSX2 descartado.
- **Xclipse:** driver Samsung Vulkan 1.4; [RADV Xclipse](https://github.com/JimVulkan/radv-xclipse) importável
  como experimental.
- **Escolha de driver sempre do jogador**, nunca troca silenciosa; a tela de drivers só mostra os que servem para
  aquela GPU.

### Áudio (vale direto para os Dragon Ball)
- **Bug do XMA no SDK:** o decodificador parava 512 amostras (um frame) antes do fim de cada som. O motor de som
  (Wwise no MGR) só solta a voz quando o som termina, então cada voz ficava presa segurando um contexto XMA; numa
  luta os contextos acabavam e sons novos (inimigos, golpes em sequência) não tocavam. Corrigido no SDK: os Dragon
  Ball ganham a correção ao atualizar o SDK único. **Se faltarem sons de golpes ou de inimigos, é isto.**
- O stream de saída que para é reaberto sozinho (~0,5 s).
- Cvar `audio_trace` (desligada por padrão): arquivos de som abertos, leituras assíncronas, vozes XAudio2,
  contextos XMA, uma linha por segundo.

### Distribuição (obrigatório antes de qualquer release)
- Código recompilado e shaders traduzidos vêm do jogo: **nunca em claro no APK nem no git**.
- `libgame.so` à parte, **criptografado (AES-256-GCM) com chave = SHA-256 da imagem PE desencriptada da
  `default.xex`**; na importação a app confere a XEX do jogador, descriptografa para a pasta privada e faz
  `dlopen`. XEX errada = mensagem com o title ID esperado.
- `tools/check-clean.py` procura pedaços do jogo no APK final (com controle positivo); só se publica "LIMPO".
- Importação direto da ISO, sem extrair.
- `versionName`/`versionCode` sobem a cada release (o MGR saiu como 0.1.0 por engano); chave de assinatura com
  backup, senão as atualizações não instalam por cima.

### Interface e opções
- **Primeiro arranque:** detecta a GPU, compara com a tabela de aparelhos testados e **sugere** um perfil
  (Aceitar / Escolher eu mesmo). O texto tem de bater com a tabela de drivers acima, sem conselhos contraditórios.
- **Perfis com aparelho-alvo:** Mínimo = sd480p, 30 estáveis; Baixo = Mali-G57; Médio = Adreno 650 720p 60;
  Alto = 1080p; Ultra = Adreno 830 2K 60. Uma opção só entra num perfil se não derrubar a meta.
- **Só oferecer o que o jogo tem e foi medido.** Desligar um efeito nunca deixa a textura dele sem escrever.
- **FSR 1 (EASU+RCAS) e CAS** no passe final do Renut.
- **FPS:** limite 30/60 nos dois renderizadores (no Renut, 30 = desenhar um frame em cada dois, patch renut/0023).
  **Interpolação** (a `dbz3_frame_interpolation` do caminho emulado, SDK 0092) portada para o passe final do Renut
  (renut/0025): o jogo roda à taxa dele e a tela mostra um frame gerado a meio caminho. Só aparece em telas que
  suportam a taxa dobrada; custa 1,2–2,4 ms de GPU a 1080p; acima de 1080p desabilitar (a 2K o 8 Elite cai para 30).
  **Nos Dragon Ball que rodam a 30: 30 → 60 interpolado; nos de 60: 60 → 120.**
- **Medidor de FPS** em três níveis, rotulado: Jogo / Tela / tempo de frame / GPU / CPU da thread principal /
  1% low / gráfico, com os mesmos números do log (SDK 0185).
- **Proporção sempre visível:** Original 16:9 / Esticar / Widescreen; desabilitada com o motivo quando não se
  aplica. **Widescreen** (hor+) só no Renut: render targets na proporção da tela, FOV vertical mantido, HUD
  ancorado nos cantos, vídeos 16:9 com barras, barras nas cutscenes se algo aparecer fora do lugar.
- **Orientação:** paisagem com sensor (as duas paisagens), nunca voltar para retrato no arranque (issue #1 do MGR).

### Controle na tela
- **Mapeamento a partir da tela de controles do próprio jogo**, cada botão com a ação real; nada de combinação
  inventada. Testar cada botão por toque (`adb shell input tap/swipe`) com foto do efeito no jogo.
- **Cada toque fica premido no mínimo 80 ms:** o jogo lê o controle uma vez por frame (a 30 fps, 33 ms) e toques
  rápidos se perdiam entre duas leituras.
- **Troca automática menu ↔ combate** lendo estados do jogo na memória (achados comparando dumps), com espera de
  alguns ticks para não piscar nas telas de save. Nos menus: direcional + confirmar/voltar + Start.
- **Segundo visual como opção** (não substitui o atual), inspirado na interface do jogo mas com desenho original:
  nada de texturas, ícones ou logos tirados do jogo.

### Aparelho fraco sem comprar aparelho
- `tools/device-profile.sh` (Hidden Leaf) com o app `hlprofile` (PServerBinder, sem su) limita o aparelho a um
  Snapdragon 665/680/480+/695 (`HL_STOP_PERF=1 … limit sd480p`, `restore`). A GPU continua acima do alvo mesmo no
  mínimo: anotar a distância. Método: `claude/perfis-de-desempenho.md`.
- **Odin 2 Mini (8 Gen 2):** o script só tem perfis do RP5. Criar `odin2mini` + `sd480p`: Cortex-X3 desligado, os
  dois A715 no papel dos A76 (frequência calibrada pelo Geekbench 7 single-core do 480+), A710 desligados, os A510
  no papel dos A55, Adreno 740 no mínimo. Calibrar e gravar os números com data no script.

### Pendente no Zandatsu (pode valer para os DBZ)
- Passes do plume abrem com LOAD e fecham com STORE em cor e profundidade: numa GPU por tiles (Mali e GMEM do
  Adreno) isso lê e escreve o alvo inteiro a cada passe. CLEAR/DONT_CARE onde o alvo é limpo no início ou a
  profundidade não é lida depois. Em teste no branch `perf/tiler` do Zandatsu.

## 3. Plano por jogo

### 1º Dragon Burst (Burst Limit)
- XDK 6683: o mapa do MGR não serve. Ponto de partida do `optxbox d3dmap`: Swap `820B64C0`, KickOff `820AE690`,
  draws `820A8538`/`820A8A20`/`820A8E10`, CreateDevice `820AEAF0`, biblioteca D3D em `820ADFB0`–`820BF280`
  ([maps/dbz-burst-limit/](../../maps/dbz-burst-limit/)). Fazer o mapa de hooks próprio antes do M1.
- **Merge com a versão de PC:** trazer o que veio de novo no port de PC e faz sentido no Android (correções de
  jogo, opções), sem levar o que é só de PC.
- **Menu do jogo (in-game):** revisar o que está lá, tirar o que não serve no Android, acrescentar as opções do §2.

### 2º Dragon Fury (Budokai 3, e Budokai 1 junto)
- Disco: `yah_launcher` + `yae1_xenon.xex` + `yae3_xenon.xex`, XDK 21119. **Uma importação, os dois jogos na
  launcher.**
- Mapa de hooks: [maps/dbz-budokai-hd/](../../maps/dbz-budokai-hd/) — 27 de 29 funções nos dois. Falta
  `DrawVertices` (talvez só `DrawIndexed`); `InsertCallback` provável; `EngineSwapProgress` é do MGR.
- Ordem: M1 → M3 do [RENDERIZADOR_D3D.md §3](RENDERIZADOR_D3D.md) no Budokai 3; o Budokai 1 reaproveita.

### Os dois
- O render nativo antigo (passos `dbz3_*` no caminho emulado) deixou problemas abertos: rever antes de comparar.
- Levar do Zandatsu tudo do §2 que fizer sentido; o que não der, anotar o motivo e seguir.

## 4. Testes obrigatórios

- **Modo de luta e modo campanha/história.** Não basta o menu de luta: entrar na campanha, jogar alguns minutos,
  passar por cutscenes e transições de cena e mapa. Foi na campanha que o render nativo antigo deixou problemas.
- **Bench repetível:** luta CPU contra CPU, mesmos personagens e cenário, 2 min; fps médio, mínimo, GPU ms.
- **Regressão antes de cada commit:** título, menus, carregar save, campanha (alguns minutos + uma cutscene),
  luta, fim de luta / game over e continuar.
- **Orientação:** paisagem com sensor nas duas direções; retrato nunca.
- **Drivers:** todos os disponíveis para a GPU do aparelho, 10 min de luta cada, hangs contados pelo `dmesg`.
- **Fotos** antes/depois em pontos fixos; foto uniforme = teste inválido.

## 5. Prompts

### Burst Limit no Odin 2 Mini
```
Leia o docs/pt-BR/RENUT_DBZ.md do Optxbox (atualizado em 27/10) e o CLAUDE.md deste repositório. Trabalhe
sozinho a tarde toda; eu não vou estar aqui.

Aparelho: SÓ o AYN Odin 2 Mini (8 Gen 2, Adreno 740), serial <SERIAL-ODIN2MINI>, ligado no cabo e na tomada.
NÃO use o RP5 (611e0fa0) nem o RG Cube (RGCUBE13528869): estão ocupados com o Metal Gear.

Regras: branch próprio (day/2026-10-27), limite por fase, 5 min por teste de opção, 3 falhas seguidas = abandona
a abordagem e anota, regressão antes de commit (luta E campanha), nada de push no main, tags ou releases.

0. Preparação: copie o jogo de <CAMINHO-DO-BURST-LIMIT-NO-PC> para o aparelho, instale o APK novo deste port e
   importe. Linha de base: bench CPU x CPU 2 min + 5 min de campanha, fps/GPU ms e fotos, com o Turnip e com o
   driver do sistema.
1. Atualize o SDK para o SDK único do Optxbox (traz a correção do XMA e o resto). Confira se faltam sons de golpes
   ou de personagens antes e depois.
2. Merge com a versão de PC: traga o que faz sentido no Android. Liste o que trouxe e o que deixou de fora.
3. Renut: mapa de hooks próprio (XDK 6683; ponto de partida no §3) e M1 → M3. Até onde der hoje; anote onde parou.
4. Tudo do §2 que fizer sentido, só Adreno por agora: primeiro arranque com sugestão, aviso de driver pelo que
   falta, tratamento de perda da GPU, proporção + widescreen, orientação paisagem com sensor, FPS 30/60 e
   interpolado (30→60 se o jogo roda a 30; 60→120 em tela de 120 Hz), medidor de FPS rotulado, controle na tela
   pelo mapeamento do jogo com toque mínimo de 80 ms e troca automática menu ↔ combate, e um segundo visual de
   controle como opção nova (não substitui o atual).
5. Menu do jogo: revise o que está lá, tire o que não serve, acrescente o que falta. Liste a mudança.
6. Drivers no Odin 2 Mini: todos os disponíveis, 10 min de luta cada, hangs pelo dmesg. Tabela.
7. Perfil 480+: crie o perfil odin2mini/sd480p no device-profile.sh (§2, "Aparelho fraco"), calibre, meça a linha
   de base e otimize CPU e GPU com regressão. No fim, restore e confira com status.
8. Relatório como Artifact (formato do §2, "Método") e o link. No terminal, 5 linhas.
```

### Budokai 3 + Budokai 1 (depois do Burst Limit)
```
Leia o docs/pt-BR/RENUT_DBZ.md do Optxbox e o CLAUDE.md deste repositório. Mesmas regras e mesmo aparelho do
Burst Limit. Faça os itens 0 a 8 do prompt do Burst Limit para o Budokai 3, com o mapa de hooks de
maps/dbz-budokai-hd/, e acrescente o Budokai 1: uma importação do disco da HD Collection, os dois jogos na
launcher, cada um com o seu libgame criptografado.
```
