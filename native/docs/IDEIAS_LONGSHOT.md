# Ideias e métodos do Longshot para as ferramentas do GOW3

> **Documento datado de 09/12/2026**, mantido como referência sem reescrever. O que foi experimentado está na seção
> "Resultado do que foi experimentado", no fim. O estado atual está em [ESTADO_ATUAL.md](ESTADO_ATUAL.md).

Estudo de 09/12/2026 (meio dia no máximo). Aproveitamos **só ideias e métodos**, reimplementados aqui. Os FPS do
Longshot não servem de régua para o GOW3: são outro jogo, outra arquitetura (Switch → PC) e outro caminho gráfico.
Ficaram de fora a reescrita em Rust e as otimizações do renderizador Vulkan deles.

## Fontes

- Código: <https://git.magicbean.dev/MagicBeanDev/Longshot>, commit consultado
  **`4c1a3ac06b19bc3506bfa8ef1cfe46f40e79fea4`** (09/12/2026). Clone raso local fora do repositório; só os arquivos
  abaixo foram lidos.
- PR 3491 ("dev.py ab flips the renderer's in-run switches within a run"), fechado em 07/12/2026.
- Notas das versões 4.0.0 e 4.1.0 (<https://longshot.magicbean.dev/news/>).
- Uma instalação do Longshot 4.1.0 (launcher 2.1.0) neste PC: só leitura dos logs do launcher e do build e do
  registro de arquivos do build (`longshot_build.json`).

| Arquivo | Assunto |
|---|---|
| `host/hos_ab.c` | A/B dentro da mesma execução (`HOS_AB`) |
| `scripts/profiling/ab.py` | leitura do A/B dentro da execução: períodos, corte, bootstrap |
| `scripts/devtools/ab.py` | `dev.py ab`: cenas, aquecimento, execuções intercaladas, veredito, tabela |
| `docs/dev/developing.md` ("Measure a change", "An A/B within one run") | regras de medida |
| `tests/test_hos_ab.py` | lista dos interruptores que podem mudar durante a execução |
| `builder/crates/build-driver/README.md`, `src/stages.rs` | etapas do build, regras de falha |
| `builder/crates/longshot-builder/src/progress.rs` | progresso por etapa e tempo restante |
| `builder/crates/build-driver/src/supervisor.rs` | preparo de shaders supervisionado (driver que cai) |
| `builder/crates/build-driver/src/bug_report.rs` | pacote de relatório de erro, censura de dados pessoais |
| `builder/crates/build-driver/src/storage.rs` | cache com orçamento, objetos por hard link |
| `builder/crates/build-driver/src/verify.rs` | verificação e reparo da pasta instalada por SHA-256 |
| `builder/crates/build-driver/src/shader_receipt.rs` | recibo do preparo de shaders (não refazer à toa) |
| `builder/crates/build-core/src/driver_caches.rs` | caches de shader do driver separados por jogo |
| `builder/crates/build-driver/src/perf/schema.rs` | esquema fechado do resumo de desempenho |

## 1. A/B dentro da mesma execução

**O que eles fazem.** Com `HOS_AB=<interruptor>=<valor>[,<período>[,<aquecimento>]]`:
- depois de um aquecimento (20 s), uma thread própria alterna o interruptor a cada 3 s entre o valor normal (lado 0)
  e o testado (lado 1);
- cada quadro é atribuído ao lado em que rodou. Os quadros de transição (uma troca dentro do quadro, ou menos de
  0,3 s antes do fim dele) ficam de fora;
- a leitura agrupa os quadros em períodos. O último período sai se ficou curto, e mais um se preciso, para começar
  e terminar no mesmo lado, de modo que a deriva lenta pese igual nos dois lados;
- o intervalo de 95 % da diferença das médias sai de um bootstrap por blocos (o período inteiro é reamostrado,
  porque quadros vizinhos se parecem).

Só participa um interruptor cujo leitor consulta o valor **a cada uso**, e só se "pode mudar entre duas chamadas sem
quebrar o que o outro valor construiu". Um teste lista esses leitores. O resto continua em execuções separadas,
intercaladas A, B, A, B.

**O problema que resolveria no GOW3.** A variação entre execuções é maior que os ganhos que procuramos (ver
`protocolo_medida.md`): sk3 (+0,3 q/s) e po1 ficaram abaixo da resolução de 16 pares. Dentro da execução, cena,
máquina e relógios derivam igual para os dois lados.

**Como implementar aqui (item 4 do plano).** Mudar a quantidade de SPUs por lista ou ligar e desligar o executor
Wws **não** é seguro: há jobs, DMAs e estado do SPURS em andamento, e "entre quadros" não garante que nada esteja
pendente. O candidato demonstrado são os **ganchos EDGE nativos** (`edge_nativo`, ex.: skinning `gow3_edge_skin_10e20`):
- **Onde a troca ocorre:** na entrada do gancho, no topo do laço traduzido. Hoje o gancho lê `on` uma vez
  (`GOW3_EDGE_NATIVO`); passaria a ler, a cada chamada, um lado global escrito só pela thread do A/B.
- **Como os trabalhos pendentes terminam:** cada chamada termina inteira no caminho em que começou. Ou faz os
  pares 0..n-2 no nativo e devolve o resto ao traduzido, ou retorna logo (`if (!on) return`) e o traduzido faz
  tudo. Não há estado entre chamadas: só a LS e os registradores do próprio contexto, na mesma thread.
- **Como o estado continua correto:** os dois caminhos deixam a mesma LS e os mesmos registradores (modo sombra: 0
  diferenças no skinning e em C168/DD50/10E20). Uma chamada lê o lado uma vez só, numa variável local.
- **Como voltar ao original:** lado 0 = caminho traduzido, o mesmo de `GOW3_EDGE_NATIVO=0`. Sem `GOW3_AB`, nada muda.

Desenho:
- blocos de 3 s, aquecimento a partir do sinal do roteiro;
- ordens ABBA e BAAB;
- troca registrada no relógio QPC dos flips (`[ab] lado t_us`); o quadro que contém uma troca é a única transição
  descartada;
- A/A dentro da execução (o mesmo valor nos dois lados) antes de usar;
- comparação com o A/B entre execuções do mesmo par.

Mudanças do tradutor continuam entre executáveis.

**Custo e limites.** ~1 dia: thread do A/B, lado por quadro no log e leitura com bootstrap. Vale só para mudanças
que são ganchos exatos, e não elimina efeitos de ordem nem mudanças da cena.

## 2. Cenas reproduzíveis e aquecimento

**O que eles fazem.**
- Cada cena é um save do repositório, mais teletransporte e ajuste da hora; a hora é reajustada quando o
  aquecimento termina.
- As configurações vêm de um arquivo fixo, e as execuções com qualquer diferença além da comparada são recusadas.
- Aquecimento: até não haver, por 5 s, quadro esperando pipeline ou shader. Se passar de 120 s, a execução falha.
- Uma "rota" (entrada gravada) é refeita nos dois lados, e a execução cuja reprodução divergiu é recusada.

**No GOW3.**
- Feito em 09/12: save congelado com hash e restauração antes de cada rodada; roteiro com sinal de início do
  combate; sinais de vida/morte.
- Falta: aquecimento por evento (a ponte do RSX avisa "Compiling shaders"). Contar as compilações de shader no log
  e exigir 5 s sem nenhuma antes da amostra.
- Falta: recusar a rodada quando os ambientes diferem além do comparado (`bench.sh` já grava as variáveis; comparar
  as linhas de configuração dos logs).
- Custo: ~meio dia. Limite: o GOW3 não tem teletransporte, então cada cena depende de um save.

## 3. FPS reais, 1 % low e regularidade

**O que eles fazem.** Tabela por execução: fps (1000 / tempo médio de quadro), 1 % low (para eles, 1000 / p99),
mediana, p99 e quadros de 50 ms ou mais ("travadinha visível"). O veredito de execuções separadas só diz
"ganho" quando todas as B ficam acima de todas as A.

**No GOW3 (feito em 09/12, protocolo v1.2).**
- Intervalo de cada flip pelo relógio QPC (`[flipus]`). O relógio antigo (`GetTickCount64`) tinha degraus de ~15,6 ms.
- FPS médio = intervalos / tempo; 1 % low = 1000 / média do 1 % mais lento (a definição pedida, mais exigente que a
  deles); mediana, desvio, p99, maior pico, quadros e duração.
- A acrescentar: a contagem de quadros >= 50 ms.

## 4. Progresso e cancelamento do build

**O que eles fazem.**
- O builder emite JSON por linha: `build_plan` (etapas), `stage`, `build_progress` (fração e segundos restantes) e `done`.
- O tempo restante só aparece depois de um período inicial.
- Arquivos novos entram como `<nome>.new` e só são trocados quando tudo terminou: o jogo antigo continua jogável.
- Uma falha deixa à próxima execução o necessário para não falhar igual (descarta o objeto ou a chave que falhou).
- Uma trava impede dois builds na mesma pasta.

**No GOW3.** O `gow3_build.py` já tem passos, `estado.json` e "PAROU / TUDO CERTO". Faltam: o JSON de progresso por
etapa, a troca atômica do exe (hoje o build escreve direto em `build/`), a trava contra dois builds e o
cancelamento seguro. Detalhes no PLANO_BUILDER.md.

## 5. Diagnóstico, driver e pacote de logs

**O que eles fazem.**
- Relatório de erro montado localmente, nada enviado: versão, GPU e driver, configurações fora do padrão, o log
  desta execução e da anterior, censurados e cortados em 10 MB (o começo e o fim), e uma captura.
- O preparo de shaders é supervisionado: um diário marca cada chamada ao driver. Se o driver cai ou trava, o
  shader culpado é anotado e pulado (com limites de tentativas). Assim o driver ruim é identificado com evidência,
  não por uma lista de versões.
- Caminhos pessoais viram marcadores nos logs (`<game source>`, `<builder cache>`).

**No GOW3.** `check_no_game_data.py` cobre o repositório, não os logs. A fazer:
- um pacote de logs (log do jogo, `estado.json`, versão, GPU e driver lidos do Vulkan, variáveis), com os caminhos
  do usuário trocados por marcadores e sem saves, EBOOT, memória ou endereços do jogo;
- o aviso de driver fundamentado no que a ponte do RSX observar (falha na criação do dispositivo, queda do Vulkan),
  não numa tabela inventada.

## 6. Compilação incremental e dados duplicados

**O que eles fazem.**
- Os objetos ficam num repositório único por conteúdo, e as pastas de trabalho apontam para eles por hard link.
- O cache tem orçamento com remoção do menos usado.
- A pasta instalada tem o SHA-256 de cada arquivo, para verificar e reparar.
- Um "recibo" evita refazer o preparo de shaders quando nada mudou.

**No GOW3.**
- Hoje há várias cópias completas do trabalho (`GOW3_trabalho`, `limpo15\trabalho`, exe por rótulo, ~100 MB cada).
  O ninja já recompila por dependência, mas o passo `projeto` regera todo o código traduzido.
- A fazer: gerar o código traduzido para um arquivo temporário e só substituir os `.cpp` que mudaram (o ninja então
  recompila só esses); guardar os exes por rótulo com hard link quando iguais; manifesto SHA-256 do pacote instalado.
- Custo: 1–2 dias. Limite: o código gerado do PPU muda inteiro quando muda o tradutor.

## Prioridade aqui

1. Métricas por quadro e o conjunto de cenas (itens 2 e 3 do plano): em curso.
2. A/B dentro da execução com os ganchos EDGE (item 4): depois do A/A entre execuções, para comparar os dois.
3. Builder (item 5): só no papel, em `PLANO_BUILDER.md` (hoje [REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md)).

## Resultado do que foi experimentado (11/12/2026)

As estimativas de custo acima são do estudo de 09/12/2026 e não são trabalho pendente.

- **Aquecimento por evento de shader e recusa de par por ambiente:** feitos no protocolo v1.3 (09/12/2026). O
  aquecimento foi substituído pela janela sem descarte da v1.4 (10/12/2026); a recusa por ambiente continua.
- **Quadros ≥ 50 ms e 1% low:** feitos (09/12/2026); estão em toda tabela (ver [MEDICOES.md](MEDICOES.md)).
- **A/B dentro da mesma execução com os ganchos EDGE:** feito (09/12/2026). A/A interno +0,1%; A/B +2,8%,
  inconclusivo. A eficiência maior que a do A/B entre execuções é projeção, não confirmada.
- **Geração incremental:** feita (09/12/2026): o `projeto` troca só os `.cpp` alterados; um build de 5 min caiu para
  1 min 42 s, medido uma vez.
- **Cenas reproduzíveis:** feitas: horda de Gaia (save congelado) e início de Gaia (caminho fixo pelo menu). A janela
  de 60 s foi testada e reprovada (10/12/2026).
- **Builder e pacote de logs:** só no papel, em [REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md).
