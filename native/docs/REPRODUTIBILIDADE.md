# Reprodutibilidade: o que é publicado, o que é gerado no PC de quem instala e o que falta

**Atualizado em 11/12/2026.** Substitui o antigo `PLANO_BUILDER.md` (plano de 09/12/2026), cujo conteúdo está aqui
reorganizado. O estado geral está em [ESTADO_ATUAL.md](ESTADO_ATUAL.md).

## O que uma instalação limpa alcança hoje

- **Só a receita mínima do repositório** (sem passos de geração): compila e joga (boot, menu, fase, autosave), mas a
  **~1 q/s** (18/11/2026). Sem as sementes dos módulos de job, o job EDGE custa ~950 µs, quase tudo no interpretador.
- **Com os passos `sementes` e `executor`:** de 1,88 para **18,97 q/s reais** num teste de 02/12/2026 (fase do
  Poseidon, contador de quadros reais, antes dos protocolos v1.3/v1.4; sem os ganchos EDGE). O executor ficou com 0
  divergências.
- **Desenvolvimento, para comparar:** ~38–39 q/s reais nos cenários de Gaia em 11/12/2026 (v1.4). A diferença vem
  dos ganhos de 02–08/12/2026 e dos dados locais que ainda não têm gerador (tabela abaixo). O conjunto nunca foi
  conferido de ponta a ponta numa máquina de terceiros.

## Publicado e local

O ramo `native-recomp` contém as ferramentas, o código de integração, os patches do ps3recomp e os registros do
desenvolvimento.

Parte do desempenho alcançado no computador de desenvolvimento depende de arquivos gerados localmente a partir da
cópia do jogo: as sementes dos módulos de job, as constantes do executor Wws, os ganchos nativos do EDGE, a
especificação do `--spu-pic`, a lista de funções do PPU e o perfil do PGO. Esses arquivos não são distribuídos
(são dados do jogo ou derivados dele).

## Implementado

Cada resultado foi medido numa data, sobre a base de então. Os valores não se somam e não valem igual sobre a base
de hoje.

| Item | Desde | Comando | Resultado medido |
|---|---|---|---|
| Sementes dos módulos de job | 02/12/2026 | `--passos sementes`, depois `projeto,compilar` | 1,88 → 18,55 q/s reais (02/12, sem executor nem ganchos) |
| Constantes do executor Wws (`wws_exec/gow3_wws_const.h`) | 02/12/2026 | `--passos executor`, depois `projeto,compilar` | 18,97 q/s reais com as sementes (02/12); executor com 0 divergências |
| Constantes do executor da wid 4, forma b260 (`wws_exec/gow3_wws_const_b260.h`) | 17/12/2026 | manual (LEIA-ME, passo 2, "Opcional"): despejos `SPU_WWSDUMP=<arq>,<início>,1500,10` com `GOW3_WWS_EXEC_WIDS=700` em momentos diferentes, depois `native/tools/wws_gera_const_b260.py <despejos> <saída.h>` e `projeto,compilar` | A/B 16 pares no desenvolvimento: +0,53 q/s horda, +0,65 Gaia/God (17/12). O cabeçalho é dado do jogo (moldes da LS): não é publicado; só o gerador |
| Especificações da fusão de laços (`ciclos.txt`) | 02/12/2026 | `--passos ciclos`, depois `projeto,compilar` | ~+0,6 q/s reais (02/12, contador da época) |
| Perfil do runtime (`rt.profdata`) | 07/12/2026 | `--runtime-pgo gerar`, rodada de perfil, `llvm-profdata merge`, `--runtime-pgo <perfil>` | ~+1,1 q/s reais (16 pares, 07/12) |
| Build incremental | 09/12/2026 | automático (`--do-zero` desliga) | o `projeto` troca só os `.cpp` alterados; um build de 5 min caiu para 1 min 42 s (medido uma vez) |
| Rotação do log de cada passo | 09/12/2026 | automático | o log anterior vai para `<passo>.anterior.log` (o `compilar.log` chegou a 20 GB em semanas de builds) |
| Teste do compilador C++ antes do CMake | 17/12/2026 | automático no passo `projeto` | compila um `.cpp` com `<vector>`; uma combinação compilador/STL incompatível (ex.: STL1000) para em segundos com a mensagem do compilador |
| Cancelamento seguro (`gow3_build_seguro.py`) | 17/12/2026 | automático; para parar: Ctrl+C ou criar `<trabalho>\CANCELAR`; `--retomar` | cada comando roda num grupo de processos próprio e o cancelamento encerra só essa árvore (CTRL_BREAK, depois `taskkill /T /F` no PID dela); trava `.gow3_build.lock` com o PID; `carregar` e `traduzir` geram em `<pasta>.novo` e trocam no fim; o `compilar` publica `<trabalho>\saida` (exe, mapa, `manifesto.json` com SHA-256) só depois do sucesso e tira o exe do estado enquanto compila; `logs\execucoes.jsonl` registra etapa, entradas, saídas, resultado (ok/falhou/cancelado) e motivo; `--retomar` pula `carregar`/`traduzir` quando a última execução bem-sucedida tem as mesmas entradas e as saídas publicadas estão intactas (o `compilar` retoma pelo ninja). Testes: `native/game/tests/test_gow3_build_seguro.py` e `test_gow3_build_cancel.py` (sem o jogo) e, no build do jogo, cancelamento no `projeto` e na compilação, falha forçada e retomada (17/12) |

## Parcial

| Item | O que existe | O que falta |
|---|---|---|
| Perfil do runtime | o passo de gerar e usar | um roteiro fixo para a rodada de perfil (o mesmo do benchmark) |
| Pasta dos módulos de job (`--spu-jobs`), passo `jobs` (17/12/2026) | `--passos jobs --spu-jobs <pasta>`: com a pasta vazia traduz os 24 módulos embutidos no EBOOT do usuário (conferido: os mesmos 24, nome, assinatura e tamanho, da pasta do desenvolvimento); depois, com o exe compilado, roda o jogo por um roteiro fixo de botões (X = Novo Jogo, ataques; 420 s), grava `<trabalho>\jobs\cobertura.json` (por módulo: entradas no interpretador e desvios sem destino; sinais do roteiro) e retraduz com as sementes somadas; `--jobs-reusar-captura` reprocessa a última captura | **não converge ainda**: na 2ª volta (17/12) 7 módulos caíram a 0 entradas no interpretador e o 912f de 26 para 3; restam 22 entradas em 9 módulos (algumas novas, da variação da rodada). As ~1.870 entradas atribuídas ao `baf5d88ebb3b` estão todas na LS 0x16410–0x22310, fora da imagem dele (0x4000–0xE190): é outra região de código do EBOOT, carregada durante esse job: são cópias de três rotinas curtas do EBOOT (EA 0x52B720–0x52B860, logo antes do módulo) que o job põe em vários endereços da LS. Ela é fria (a wid 5 ocupa 1,0–1,8 ms de SPU por quadro e nenhuma execução dela termina perto do flip, rastros de 17/12), então fica só como pendência de cobertura. Até 17/12 o `jobmod_seeds.py` somava essas entradas como sementes do módulo (inútil); agora ficam fora, em `interp_fora_da_imagem` / `paginas_fora_da_imagem` da cobertura; o roteiro padrão sem leitura de tela chega ao menu, Novo Jogo e carregamento, não ao combate; `GOW3_JOBS_ROTEIRO=horda` (22/12) carrega o AUTOSAVE mais recente em tempos fixos (o menu aparece aos 13,0–13,5 s em 30 de 30 inicializações) e ataca até o fim; a captura só vale se o log mostra `LOAD complete for 'BCES00510-AUTOSAVE'` (senão é marcada como falha, sem sementes); ainda não testado no jogo; a pasta usada pela referência (`spu_jobs2`) não tem origem reproduzível registrada |
| Especificação do `--spu-pic` (+2,2 a +3,1 q/s, 04/12) | a ferramenta genérica `spu_pic_lift.py` (ps3recomp); a especificação foi escrita à mão | um passo `spupic` que ache no EBOOT do usuário os módulos SPU independentes de posição (assinatura da entrada + tamanho) e escreva a especificação |

## O que falta para reproduzir o desempenho da referência (17/12/2026)

A referência atual (`exe_e4i`, ~35–38 q/s reais nos cenários v1.4) é compilada com as opções abaixo. Para cada uma, o
que uma instalação limpa tem hoje:

| Entrada da referência | Como é gerada hoje | Falta |
|---|---|---|
| `--spu-jobs spu_jobs2` (módulos de job com sementes) | passo `jobs` (acima), iterado | repetir as voltas até 0 entradas nos módulos (a região fria do `baf5d88ebb3b` à parte); testar no jogo o roteiro `horda`; conferir que a pasta gerada dá o mesmo desempenho da `spu_jobs2` (A/B) |
| constantes do executor Wws (`wws_exec/gow3_wws_const.h`) | passo `executor` | — (gerador existe) |
| constantes da wid 4, forma b260 (`gow3_wws_const_b260.h`, E4) | manual (despejos `SPU_WWSDUMP` + `wws_gera_const_b260.py`) | um passo que faça os despejos pelo roteiro |
| `--spu-fundir-ciclo @ciclos_auto.txt` | passo `ciclos` (gera `ciclos/ciclos.txt`) | conferir que o passo reproduz o `ciclos_auto.txt` usado |
| `--spu-pic @spu_pic.txt` | escrito à mão | passo `spupic` (tabela "Parcial") |
| `--ppu-reg-locais ppu_rl_337.txt` | lista à mão (amostragem + `ppu_rl_diff`) | passo `perfil-ppu` (tabela "Planejado") |
| `--runtime-pgo rt.profdata` | manual (rodada de perfil) | roteiro fixo da rodada de perfil |
| ganchos EDGE nativos (`edge_nativo/`) | locais, não publicados | decisão do Celso sobre publicar os núcleos; gerador por assinatura |
| variáveis que só o passo `rodar` define (`SPURS_*`, `SPU_*`, `GCM_*`) | `step_rodar` | embutir no exe (item "Pacote final") |

Nenhuma instalação limpa foi medida com todos esses passos; os ganhos medidos em datas diferentes não se somam.

## Planejado (não implementado)

| Item | Ideia | Valor medido do dado que falta |
|---|---|---|
| Lista de funções do PPU (`--ppu-reg-locais`, 337 funções) | passo `perfil-ppu`: rodada com amostragem e as N funções mais quentes que passam no `ppu_rl_diff` | ~+0,5 q/s (26/11) |
| Ganchos EDGE nativos (`edge_nativo/`) | identificar o módulo pelo hash do conteúdo, achar a função por assinatura de instruções, ligar o gancho só com 0 diferenças no modo sombra numa rodada curta | skinning sozinho ~+1,5 q/s (08/12); o conjunto ~+1–2 q/s. Publicar os núcleos depende de decisão do Celso; sem eles, o builder funciona e avisa |
| Etapas com progresso e retomada | ferramentas → leitura do disco (hashes) → sementes/executor/módulos → projeto → compilação → perfil e ajustes → verificação; progresso em JSON por linha; tempo restante só depois de uma etapa medida; `estado.json` com entradas, saída e duração de cada etapa | — |
| Validação das entradas | versão do disco (BCES00510) e hash dos executáveis; clang-cl do próprio VS (o CI quebrou em 12/2026 com a STL do VS 18 e o clang 20 avulso); compilar um `<vector>` de teste; espaço em disco por etapa | — |
| Aviso de driver | versão do driver e GPU registradas pela ponte; aviso só com falha reproduzida e registrada | — |
| Pacote de logs | pasta `relatorio_<data>/` com logs cortados, `estado.json`, versões, GPU/driver/Windows, variáveis usadas; caminhos e nome do usuário censurados; nunca saves, EBOOT, PRX, memória, código traduzido ou endereços do jogo; nada é enviado sozinho | — |
| Menos cópias de dados | objetos por conteúdo com hard links; exes de teste por hash; dados do jogo lidos no lugar | — |
| Pacote final | exe, DLLs da ponte, licença e manifesto SHA-256; saves fora do que o builder toca; padrões embutidos no exe, sem depender das variáveis que hoje só o `rodar` define (ver [ESTADO_ATUAL.md](ESTADO_ATUAL.md), "Ligado por padrão") | — |

Ideias de método vindas do Longshot: [IDEIAS_LONGSHOT.md](IDEIAS_LONGSHOT.md).
