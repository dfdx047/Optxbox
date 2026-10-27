# Passagem para os chats dos Dragon Ball (Burst Limit e Budokai 3)

Documento para colar no início de um chat novo (Claude no claude.ai) dos projetos **Dragon Burst** (DBZ Burst
Limit) e **Dragon Fury** (DBZ Budokai 3 HD, com o Budokai 1). Resume tudo o que foi feito no projeto do Metal
Gear Rising (Zandatsu) entre 22 e 27/10/2026, o estado do Burst Limit em 27/10 e o que falta. Escrito pelo chat
do projeto "MGSR Android". Detalhes técnicos: [RENUT_DBZ.md](RENUT_DBZ.md) (no mesmo repositório).

---

## 1. Como trabalhamos (o chat precisa seguir isto)

- **Língua:** responder em português do Brasil. Comandos git e mensagens de commit em inglês, curtos.
- **Horas:** sempre na hora de Portugal (Europe/Lisbon).
- **Comandos sempre em bloco de código**, para copiar. O terminal do PC é **fish** (CachyOS): nada de
  `for ... do ... done` do bash; um comando por linha.
- **Direto ao ponto:** fazer, medir, mostrar números. Prompts para o Claude Code sempre **completos**, num bloco
  só, prontos para colar.
- **Divisão de papéis:**
  - **Claude Code no terminal** (PC, dentro do Android Studio) faz o trabalho prático sozinho: compila, instala,
    testa nos aparelhos pelo adb, lê logs, corrige, faz commit. Fica horas sem ninguém (tarde, noite).
  - **O chat** analisa o que o Claude Code relata, confere se está certo, aponta erros e escreve o próximo prompt.
    O utilizador cola no chat pedaços do terminal ou o link do relatório.
- **Relatórios como Artifact:** no fim de cada sessão longa o Claude Code publica uma página privada no claude.ai
  (tabela-resumo por item, fotos, antes/depois, drivers, pendências, commits). O chat lê pelo link.
- **Regras de segurança nos prompts:** branch próprio, limite de tempo por fase, no máximo 5 min por teste de
  opção, 3 falhas seguidas = abandona a abordagem e anota, regressão antes de cada commit, aparelhos na tomada,
  adb por Wi-Fi com reconexão, nada de push no main, tags ou releases sem o utilizador.
- **O que o Claude Code decide sozinho:** repetir/alongar medições (até 30 min por item), liberar memória
  (`./gradlew --stop`), reinstalar APK, repor saves de teste, mudar `cvars.txt`. **Só para pedir ok para:** apagar
  arquivos fora do projeto, push/merge no main, release, trocar o driver padrão da app, dados pessoais de um
  aparelho. (Já se perdeu uma tarde inteira com ele parado à espera de "ok" para medir.)
- **Estimativas:** o Claude Code estima como se fosse uma pessoa ("4 a 7 dias") e erra; código e build levam
  minutos a horas. O que define o tempo é o teste no aparelho e bugs intermitentes. Para bug intermitente, dar um
  **ponto de parada**, não prazo.
- **Prova é log, não ouvido nem olho do agente.** Ele não ouve que som falta nem vê o que está "estranho".

## 2. Aparelhos

| Aparelho | Serial / IP | GPU | Uso |
|---|---|---|---|
| Retroid Pocket 5 | `611e0fa0` / 192.168.1.89:5555 | Adreno 650 (SD865) | Metal Gear (ocupado) |
| RG Cube | `RGCUBE13528869` / 192.168.1.183:5555 | Mali-G57 | Metal Gear (ocupado) |
| **AYN Odin 2 Mini** | (ver `adb devices`) | **Adreno 740 (8 Gen 2, reporta "QCS8550")** | **Dragon Ball** |
| AYN Thor | — | Adreno 740 | testes à mão |
| AYN Odin 3 | — | Adreno 830 (8 Elite) | testes à mão |
| Honor Magic 7 Pro (celular) | `AQCK024C17035586` | Adreno 830, tela 20:9, 120 Hz | widescreen e 120 Hz |

- Um aparelho por sessão do Claude Code. Enquanto o Metal Gear usar o RP5 e o Cube, os Dragon Ball usam só o
  Odin 2 Mini.
- `adb tcpip 5555` uma vez pelo cabo; vale até reiniciar. Bateria baixa estrangula a GPU: testes longos na tomada.
- Aparelho fraco simulado: `tools/device-profile.sh` (repositório Hidden Leaf) + app `hlprofile` (root pelo
  PServerBinder da AYN/Retroid, sem su). Perfis prontos só para o RP5; o Odin 2 Mini precisa do seu.

## 3. Repositórios e SDK

- **Optxbox** (`github.com/dfdx047/Optxbox`): método, documentação em pt-BR e en, ferramentas (`optxbox hookmap`,
  `xex`, `d3dmap`), mapas de hooks (`maps/dbz-burst-limit/`, `maps/dbz-budokai-hd/`), modelo de `CLAUDE.md`
  (`templates/port/`) e o **SDK único** (`sdk/`): base fixada do ReXGlue SDK + série de patches numerada usada por
  todos os ports (`bash <optxbox>/sdk/setup.sh external/rexglue-sdk`). Nunca editar um patch publicado; correção =
  próximo número, no Optxbox.
- **Zandatsu** (ex-ProjectSwordMan, `github.com/dfdx047/Zandatsu`): o port do Metal Gear Rising.
- Os ports dos Dragon Ball: repositórios próprios (Dragon Burst e Dragon Fury), cada um com o seu `CLAUDE.md`.

## 4. O que foi feito no Metal Gear (Zandatsu)

**Lançamento:** v1.0 publicada no GitHub em 24–25/10 (ficou famoso; mais de 10 issues). A v1.1 está no `main`
local, ainda sem push: o utilizador testa antes.

**Renderizador nativo (Renut):** vem do mgr-nx-deko (tuancapoo, autorizado com créditos; projeto GPL-3.0).
Intercepta as funções de Direct3D do jogo e desenha com Vulkan (plume), em vez de emular a GPU do Xbox (Xenia).
Resultado no RP5 a 720p: ~60 fps com GPU de 8–11 ms, contra 45,9 fps e 17,5 ms no Xenia. Thor 1080p 60, Odin 3
2K 60, Honor 1080p com 120 interpolado. Mali (Cube): 36–40 fps com descompressão BC por compute.

**Mudanças que valem para os Dragon Ball** (tudo detalhado no RENUT_DBZ.md §2):
1. **Som:** o decodificador XMA do SDK parava um frame antes do fim de cada som; as vozes nunca terminavam e,
   na luta, faltavam sons de inimigos e de golpes em sequência. Corrigido no SDK. **Se faltar som de golpes nos
   Dragon Ball, é isto: atualizar o SDK.** Também: o stream de áudio que para é reaberto sozinho; cvar
   `audio_trace` para diagnóstico.
2. **Distribuição legal:** o código recompilado e os shaders vêm do jogo e não podem ir em claro no APK. Vão num
   `libgame.so` criptografado com a chave tirada da `default.xex` do jogador; `check-clean.py` confere o APK.
   Importação direto da ISO.
3. **Drivers:** o Renut é oferecido pelo que o driver ativo suporta; o aviso de driver também (no Adreno 650 o
   driver do sistema não tem `shaderInt64` e o Turnip é obrigatório; no Adreno 830 o driver da Qualcomm roda
   bem). Perda da GPU volta ao menu com aviso em vez de fechar. A escolha de driver é sempre do jogador.
4. **Primeiro arranque:** detecta a GPU e **sugere** um perfil pela tabela de aparelhos testados.
5. **FPS:** limite 30/60; interpolação no passe final do Renut (30→60 ou 60→120, até 1080p, só em telas que
   suportam). Medidor de FPS rotulado (Jogo / Tela / ms / GPU / CPU / 1% low / gráfico).
6. **Proporção** sempre visível (16:9 / Esticar / Widescreen); widescreen hor+ só no Renut. Paisagem com sensor.
7. **Controle na tela:** mapeamento tirado da tela de controles do próprio jogo; toque mínimo de 80 ms; troca
   automática menu ↔ luta; visual adicional inspirado no jogo (desenho original, sem nomes debaixo dos botões).
8. **Opções gráficas:** só o que o jogo tem e foi medido; desligar um efeito nunca deixa a textura sem escrever.

**Em aberto no Metal Gear (não bloqueia os Dragon Ball):** hangs da GPU no Adreno 650 com o Turnip MrPurple;
otimização "tiler" (LOAD/STORE nos passes do plume) em teste para Mali/GMEM; v1.1 por publicar.

## 5. Estado do Burst Limit em 27/10 (relato do Claude Code)

**Feito:**
- Mapa de hooks do Direct3D: **25 de 29** funções identificadas (XDK 6683, antigo; o mapa do MGR não servia).
- **Parte de shaders do M1 do Renut:** 284 shaders (139 diferentes) traduzidos sem erro a partir da ISO. Prova
  que o XDK antigo não impede a tradução.
- Primeiro arranque: o Odin 2 Mini reporta "QCS8550" e caía no perfil "Leve"; agora Adreno 740 → Alto (segura 60).
- Aviso de driver pelo que o driver suporta, não pela marca.
- Perda da GPU: volta ao launcher com aviso (testado com perda simulada).
- Retrato corrigido: o SDL forçava uma orientação; agora paisagem com sensor.
- Medidor de FPS rotulado em português, simples/completo, posição gravada.
- Controle na tela com toque mínimo de 80 ms.
- Já existiam: troca automática menu ↔ luta, 3 visuais de controle, 60→120 interpolado (no caminho emulado).
- Menu do jogo: 6 mudanças (detalhe do FPS, posição do FPS, ...; lista completa no relatório dele).

**O Renut ainda NÃO roda no Burst Limit.** Só o mapa e a tradução de shaders estão prontos. Falta o resto do M1
(compilar o renderizador com os hooks deste jogo, cache de shaders no build, cvar de escolha) e depois M2 (abrir
até ao título) e M3 (gameplay). Ele estimou 4,5 a 7 dias; pela experiência do MGR, deve ser bem menos (o M1 a M3
do MGR levou poucos dias com o Claude Code).

**Não aparece no relato (conferir):**
- Merge com a versão de PC.
- Teste de drivers no Odin 2 Mini (tabela de hangs).
- Perfil 480+ para o Odin 2 Mini (`device-profile.sh`).
- **Visual de controle novo inspirado no jogo:** ele listou "3 visuais já existiam"; o pedido era um **quarto**,
  novo, sem tirar os outros.
- **Editor do controle na tela** (pedido novo, ver §6).
- Validação na campanha/modo história (não só no menu de luta).
- Relatório como Artifact.

## 6. O que falta (pedidos do utilizador)

**Burst Limit (agora, no Odin 2 Mini):**
1. **Renut:** terminar o M1 e seguir para M2 e M3. Os 4 hooks que faltam: identificar ou provar que o jogo não usa.
2. **Visual de controle novo**, inspirado na interface do jogo (menus, tema, cores), desenho original, **sem nomes
   debaixo dos botões**: só o símbolo do botão (A, B, X, Y, LB...) como os visuais atuais. Os visuais existentes
   ficam.
3. **Editor do controle na tela:** tamanho e opacidade, por botão ou global, mover cada botão; editar **dentro do
   jogo**: pausar e editar com o frame do jogo parado por trás, para posicionar em cima da imagem real. Salvar e
   restaurar o padrão.
4. **120 fps interpolado também no Renut** (quando o Renut rodar).
5. **Perfil 480+ no Odin 2 Mini** e otimização em cima dele.
6. Merge com a versão de PC (o que fizer sentido no Android), teste de drivers, menu do jogo revisto.
7. Tudo validado na luta **e na campanha**.

**Depois: Budokai 3 com o Budokai 1.** Mesma lista, com o mapa de `maps/dbz-budokai-hd/` (27 de 29 nos dois
jogos), uma importação do disco da HD Collection e os dois jogos na launcher. No Budokai 3, o render nativo antigo
deixou problemas no modo campanha e nos menus.

## 7. Prompt para retomar o Burst Limit

```
Leia o docs/pt-BR/RENUT_DBZ.md e o docs/pt-BR/PASSAGEM_DBZ.md do Optxbox e o CLAUDE.md deste repositório.
Trabalhe sozinho; aparelho SÓ o Odin 2 Mini (Adreno 740). Não use o RP5 nem o RG Cube.
Regras: branch próprio, limite por fase, 5 min por teste de opção, 3 falhas = abandona e anota, regressão (luta E
campanha) antes de commit, nada de push no main/tags/releases. Decida sozinho sobre medições, memória (gradlew
--stop), reinstalar APK, saves de teste e cvars.txt; só pare para apagar arquivos fora do projeto, push/merge,
release, trocar driver padrão ou dados pessoais do aparelho. Estime em horas de trabalho seu, não de uma pessoa.

1. Estado: me diga em tabela o que do §6 da PASSAGEM já está feito, com prova (commit, foto ou log).
2. Renut: termine o M1 (renderizador compilando com os hooks deste jogo, cache de shaders no build, cvar de
   escolha, os 4 hooks que faltam identificados ou provados sem uso) e siga para o M2 (até o título) e o M3
   (luta e campanha). Fotos e fps Xenia vs Renut na mesma cena.
3. Controle na tela: um visual NOVO inspirado na interface do jogo (desenho original, sem nomes debaixo dos
   botões, só o símbolo do botão), sem remover os atuais. E o editor: tamanho e opacidade por botão ou global,
   mover cada botão, editar dentro do jogo com o jogo pausado e o frame parado por trás, salvar e restaurar o
   padrão. Teste por toque com fotos.
4. Perfil 480+ no Odin 2 Mini (device-profile.sh: X3 off, 2 A715 calibrados pelo Geekbench 7 do 480+, A710 off,
   A510 no papel dos A55, Adreno 740 no mínimo), linha de base e otimização. Restore no fim.
5. Merge com a versão de PC, drivers do Odin 2 Mini (10 min de luta cada, hangs pelo dmesg), menu do jogo.
6. Relatório como Artifact e o link; no terminal, 5 linhas.
```
