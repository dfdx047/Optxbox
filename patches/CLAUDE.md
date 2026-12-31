# CLAUDE.md — Regras para Agentes na Biblioteca `Xbox360-Patches`

## Regra Obrigatória para Todos os Projetos Xbox 360 / ReXGlue

**ANTES de escrever qualquer correção, workaround de driver/GPU, ajuste de áudio, otimização de Vulkan, código de Frame Generation ou mudança no `rexglue-sdk` / `Renut` / `Plume` / `ShiftGlue` do zero, PROCURE PRIMEIRO AQUI (`/home/dfdx047/AndroidStudioProjects/Xbox360-Patches/`).**

Muitos problemas já foram diagnosticados, medidos em hardware real e corrigidos em outros ports do workspace (`DarkSoulsAndroid`, `ProjectSwordMan`, `Dragon-Burst`, `DragonFury`, `DragonBlast`, `RoadToHorizons`, `Xenaissance`, etc.).

## Fluxo Obrigatório de Consulta (em ordem)

1. **Busca por sintoma:** leia [`POR-SINTOMA.md`](POR-SINTOMA.md) para ver se o sintoma (tela preta no Mali, texturas pretas no Turnip A6xx, crash ao trocar driver, estalo de áudio, gargalo de fila Vulkan, pacing de cutscenes, `SIGILL` ARMv8.0, etc.) já tem patch catalogado.
2. **Busca por aparelho/GPU/driver:** leia [`POR-APARELHO.md`](POR-APARELHO.md) para verificar correções validadas no mesmo hardware ou driver.
3. **Busca exata no índice tabular:** consulte [`INDICE.tsv`](INDICE.tsv) com `grep` / `rg` por CVar, subsistema, arquivo ou palavra-chave:
   ```bash
   grep -i "<termo>" /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/INDICE.tsv
   ```
4. **Leitura obrigatória do `LEIAME.md`:** antes de aplicar qualquer `.patch`, leia o `LEIAME.md` dentro de `categorias/<categoria>/X360-NNNN-<nome>/` e confira:
   - **Base** e resultado de `git apply --check`;
   - **Relações** (dependências e conflitos conhecidos — atenção especial a patches marcados como `obsoleto`, ex.: `turnip-a6xx-no-isam-compute`, ou cumulativos como `0197`/`0198`);
   - **Status** (`validado`, `experimental`, `obsoleto`) e **Riscos**.
5. **Validação antes de aplicar:** nunca aplique às cegas. Execute sempre `git apply --check` na árvore alvo primeiro.

## Regras ao Adicionar ou Atualizar Patches Nesta Biblioteca

1. **Deduplicação:** nunca crie uma entrada duplicada se o patch já existir sob outro número em outro repositório. Atualize a entrada existente listando a nova origem, mantendo a versão mais recente e registrando diferenças relevantes.
2. **Proibido inventar fatos:** só atribua aparelho, GPU, driver ou jogo quando houver evidência documental real (mensagem de commit, comentário no código/patch, `PROGRESS.md`, `CHANGELOG.md`, relatório de teste). Sem evidência, escreva literalmente **`não documentado`**.
3. **Sem assets ou binários de jogos:** esta biblioteca contém apenas arquivos `.patch` de texto e documentação em Markdown/TSV.
4. **Idioma:** toda a documentação (`README.md`, `CLAUDE.md`, `LEIAME.md`, `POR-SINTOMA.md`, `POR-APARELHO.md`, `INDICE.tsv`) deve ser escrita em **português**. Mensagens de commit git neste repositório seguem o padrão em inglês.
5. **Verificação real obrigatória:** todo novo patch incluído deve ser testado com `git apply --check` sobre a base `rexglue-sdk` `465f9ef502f96c3652b85daa223608920faf451a` (e, se aplicável, sobre a camada/base específica) em um clone temporário **dentro** de `/home/dfdx047/AndroidStudioProjects/Xbox360-Patches/` (nunca em `/tmp` nem em pastas ocultas de `~`), removendo o clone temporário antes do commit.
6. **Atualize todos os índices:** ao adicionar um patch `X360-NNNN`, atualize `INDICE.tsv`, `POR-SINTOMA.md`, `POR-APARELHO.md` e `README.md`.
