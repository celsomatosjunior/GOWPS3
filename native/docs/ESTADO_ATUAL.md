# Estado atual do GOW3 nativo

**Atualizado em 23/12/2026.** Este é o único lugar com os números atuais de desempenho, a tabela "Ligado
por padrão" e os problemas conhecidos. Os outros documentos apontam para cá. Como medimos: [MEDICOES.md](MEDICOES.md).
O diário: [../game/HISTORICO.md](../game/HISTORICO.md).

> **Desenvolvimento x instalação limpa.** Em 11/12/2026 o computador de desenvolvimento chega a **~38–39 q/s
> reais** nos dois cenários de Gaia. Isso **não** é o que qualquer pessoa reproduz hoje a partir do repositório.
> Uma instalação limpa, seguindo a receita mínima do LEIA-ME, roda a ~1 q/s. Com os passos opcionais `sementes` e
> `executor`, chegou a ~19 q/s reais num teste de 02/12/2026 (fase do Poseidon, contador de quadros reais, antes dos
> protocolos v1.3/v1.4). Parte do que falta para chegar perto do desenvolvimento ainda não tem gerador. Detalhes em
> [REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md).

## 1. Versão funcional (17/12/2026; RSX atualizado em 23/12/2026)

- **23/12/2026:** `ps3recomp-gpu-1.patch` regenerado do ps3recomp `43f6b467` (ramo local `roteiro`): envio dos
  comandos à GPU a cada 250 desenhos (`PS3_RSX_SUBMIT_DRAWS`, padrão 250, `=0` desliga). O executável de referência
  das próximas triagens é o EST10 com essa mudança; as medidas da tabela da seção 2 são do lado "variante" do A/B.
- **GOWPS3:** ramo `native-recomp`, publicado em 17/12/2026 com o executor nativo do ModelServerPrep (E4, commit
  `88da0d1`; ver seção 4). Antes disso o código nativo não mudava desde o `ed77353` de 11/12. O ramo `main` do GOWPS3 é a
  etapa do launcher; só o README é espelhado nele. O código nativo está no `native-recomp` (e no `main` do
  repositório compartilhado).
- **ps3recomp:** ramo local de trabalho `integra-17nov`. O que vai para o repositório são os patches
  `native/ps3recomp-*.patch` sobre o ps3recomp `4e8f3ca8`.
- **Executável de referência:** `exe_e4i` (sha256 `e4489f1f2249dec0…`, compilado em 17/12/2026 dos fontes
  integrados): as mesmas opções do `exe_est10` (09/12/2026, padrão "sk2") mais a E4 ligada por padrão.

## 2. Resultados atuais por cenário

Protocolo v1.4, cache de shaders quente, executável de referência. São referências de cenário, não ganhos.

| Cenário | Data e série | Média (q/s reais) | 1% low | p99 (ms) | Quadros ≥ 50 ms por rodada |
|---|---|---|---|---|---|
| Gaia, horda (save congelado) | 10/12/2026, cc1 (15 rodadas, rodada de 200 s) | 38,06 | 16,0 | 41,7 | 20,5 |
| Gaia, início em Novo Jogo (God) | 10/12/2026, cc1 (15 rodadas) | 38,27 | 23,7 | 37,4 | 5,4 |
| Gaia, horda, com a E4 | 17/12/2026, A/B e4 (16 rodadas do lado com a chave) | 39,18 | 17,0 | 39,0 | 16,5 |
| Gaia, Novo Jogo (God), com a E4 | 17/12/2026, A/B e4 (16 rodadas do lado com a chave) | 39,22 | 24,6 | 36,2 | 5,0 |
| Gaia, horda, com o envio a cada 250 desenhos | 23/12/2026, A/B sdab (16 rodadas do lado com a chave) | 39,53 | 17,0 | 38,4 | 16,8 |
| Gaia, Novo Jogo (God), com o envio a cada 250 desenhos | 23/12/2026, A/B sdab (16 rodadas do lado com a chave) | 39,89 | 24,8 | 36,0 | 4,1 |

As duas linhas de 17/12 vêm do lado "variante" do A/B da E4 (mesmo binário do `exe_e4i` com a chave ligada; ver
[MEDICOES.md](MEDICOES.md), seção 10). Não se comparam diretamente às de 10/12 (outra série, outro dia).

- Desde 11/12/2026 a rodada da horda dura 170 s; a janela medida é a mesma (120 s).
- O Gaia em Titan (38,83 / 23,6 / 36,9 / 5,8; A/A aa5t, 10/12) fica guardado como referência e não é usado nas
  séries novas (ordem do Celso, 11/12/2026). Contra o God deu +0,57 q/s (t 1,68): não mostrou diferença detectável
  nas condições testadas, o que não prova que os dois pesem igual.
- O RPCS3 fez ~22 q/s na luta de referência antiga (05 e 11/11/2026). A comparação precisa ser refeita no mesmo
  cenário e com o PC livre antes de ser usada de novo.

## 3. Ligado por padrão (conferido no código em 15/12/2026; atualizado em 17/12/2026)

**De onde vem cada valor.** Há quatro origens:
- **exe:** padrão interno do executável (vale sempre, sem nenhuma variável);
- **rodar:** `env.setdefault(...)` no passo `rodar` do `gow3_build.py` (`step_rodar`);
- **.env:** o `GOW3Native.env` ao lado do exe, lido pelo `gow3_diag.cpp` ao abrir;
- **ambiente:** variável já definida por quem abre o jogo.

Precedência: o `setdefault` não substitui um valor que já está no ambiente, e o `.env` só define o que ainda não
existe no ambiente do processo. Pelo `rodar`: **ambiente > rodar > .env > exe** (o rodar entrega as variáveis ao
processo antes de o exe ler o `.env`). Abrindo o `GOW3Native.exe` direto: **ambiente > .env > exe**. O passo `rodar`
não gera `GOW3Native.env`, e em 15/12/2026 não havia nenhum atual: o mais recente (08/11/2026, guardado com uma
versão antiga) não tem `SPU_RZ`, `SPU_DMA_PROT_OK`, `SPU_IB_LEAN`, `SPURS_MAXCONT_WID` nem `SPURS_NSPUS`. Todas as
medidas deste projeto rodam pelo `rodar`.

| O quê | Origem | Sem o valor | Como desligar |
|---|---|---|---|
| RSX do RPCS3 (ponte `gpu/`) | exe (build com `--rsx-rpcs3`) | — | `PS3_RSX=live` volta ao live draw D3D12 |
| Executor Wws próprio nas listas EDGE | exe | — | `GOW3_WWS_EXEC=0` |
| GETs do módulo EDGE sem o caminho do canal | exe | — | `GOW3_WWS_ATALHO=0` |
| Executor nativo do ModelServerPrep (wid 4, forma b260), desde 17/12/2026 | exe, só com as constantes locais `gow3_wws_const_b260.h` | wid 4 no gerenciador traduzido | `GOW3_WWS_EXEC_WIDS=700` |
| Módulo reenviado sem comparação sob proteção de página (conferido no código em 17/12/2026; só age com `SPU_OVL_INCREMENTAL=1`, que vem do `rodar`) | exe | compara o reenvio inteiro | `SPU_OVL_PROT=0` |
| Reenvio que passa do fim do slot: a parte dentro do slot, já igual, não é copiada (só com `SPU_OVL_INCREMENTAL=1`) | exe | copia o pedaço inteiro | `SPU_OVL_PARTIAL=0` |
| Memória por thread do despacho indireto, com entradas negativas (conferido em 17/12/2026) | exe | resolve a cada desvio | `SPU_DISPATCH_CACHE=0`, `SPU_DCACHE_NEG=0` |
| Módulo SPU independente de posição traduzido | exe (build com `--spu-pic`) | — | `SPU_PIC=0` (`SPU_PIC=2` = sombra) |
| Listas EDGE e RenderJobs em até 3 SPUs, BatchJobList em até 2 (`SPURS_MAXCONT_WID=8:3,9:3,10:3,7:3,5:2`) | rodar | uma SPU por lista: mais lento | valor vazio |
| Instância SPURS "Little" com 2 SPUs (`SPURS_NSPUS=Little:2`) | rodar | 1 SPU: mais lento | valor vazio |
| DMA de SPU em página protegida pelo RSX, mas existente — MLAA (`SPU_DMA_PROT_OK=1`) | rodar | **desligado** (ver abaixo) | `SPU_DMA_PROT_OK=0` |
| Entrada enxuta do desvio indireto nos jobs SPU (`SPU_IB_LEAN=1`) | rodar | desligado: mais lento | `SPU_IB_LEAN=0` |
| Arredondamento para zero nas threads SPU (`SPU_RZ=1`) | rodar | **desligado** (ver abaixo) | `SPU_RZ=0` (só com build `--no-spu-rz`) |
| Denormais como zero nas threads SPU (`SPU_FTZ=1`) | rodar | desligado | `SPU_FTZ=0` |
| Policy module repete na mesma SPU até 1024 vezes (`SPURS_PM_STICKY=1024`) | rodar | 0 (devolve sempre ao kernel): mais lento | `SPURS_PM_STICKY=0` |
| Verificação incremental do módulo Wws reenviado (`SPU_OVL_INCREMENTAL=1`) | rodar | verificação completa: mais lento | `SPU_OVL_INCREMENTAL=0` |
| Memória por thread do último motor MFC (`SPU_MFC_LOOKUP_CACHE=1`) | rodar | desligada: mais lento | `SPU_MFC_LOOKUP_CACHE=0` |
| SEMAPHORE_ACQUIRE do RSX bloqueia (`GCM_SEMA_ACQUIRE=1`) e espera longa no "park" (`GCM_PARK_GRACE_MS=3600000`) | rodar | 0 e 50 ms (efeito com a ponte do RPCS3 não conferido à parte) | — |
| Vídeos sem o "idle drain" do cellVdec (`VDEC_IDLE_DRAIN_MS=0`) | rodar | 1500 ms: vídeos com quadros P/B vazios | — |
| Live draw (`RSX_LIVE_DRAW=1`) e FIFO sem dormir (`GCM_DRAIN_MS=0`) | rodar | 0 e 4 ms | com a ponte do RPCS3, ela própria põe `RSX_LIVE_DRAW=0` |
| Registro de flips no log (`GCM_FLIPCOUNT=1`) | rodar | sem registro | — (diagnóstico) |
| AVX2/FMA no código PPU (bit a bit igual) | exe (build) | — | `--sem-ppu-avx2` |
| Relatórios e labels do RSX dentro do lock de linha (corrige a travada do label 0x51) | exe | — | `PS3_RSX_STORE_LOCK=0` |
| Buffer de comandos do RSX enviado à GPU a cada 250 desenhos (`PS3_RSX_SUBMIT_DRAWS=250`; A/B 23/12: +0,9 e +1,3 q/s, p99 menor) | exe | só na troca de alvo de desenho | `PS3_RSX_SUBMIT_DRAWS=0` |
| PUT de SPU na FIFO com o salto-para-si da linha por último (corrige o desync da FIFO) | exe | — | `SPU_PUT_HOLE_ORDER=0` |
| Diagnóstico automático de FIFO, flag do RsxSync e travamento | exe (`gow3_diag.cpp`) | — | `GOW3_DIAG=0` |
| No tradutor SPU: RZ, `--spu-vivos seguro`, `shufb-inv`, `SPU_CFLT_INT`, `SPU_FCMP_HOST`, `SPU_CFL_CVT`, rotações e gather vetoriais | exe (build) | — | — |
| No tradutor SPU: recarga após chamadas | exe (build) | — | `--no-spu-recarga` |
| No tradutor SPU: folha 912f:4C48 fundida | exe (build) | — | `--sem-fundir-folha` |
| Núcleos EDGE nativos e caminho direto do GOW3 (locais, `edge_nativo`) | exe (build local) | — | — |
| PGO do runtime (perfil local) | exe (build) | — | sem `--runtime-pgo` |
| Registradores do PPU em variáveis locais (lista local de funções) | exe (build) | — | sem `--ppu-reg-locais` |

`GCM_PARK_WAIT_MS` também é definido pelo `rodar`, mas este runtime não o lê (é o nome do mesmo ajuste no ps3kit).

**Dependências de correção (o que já foi demonstrado, e em que condição):**
- **Build `--spu-rz` (o padrão) sem `SPU_RZ=1`.** O build `--spu-rz` tira os limites dos resultados de fa/fm/fma do
  modo aproximado (`SPU_AX_RZ`), porque com arredondamento para zero e FTZ/DAZ um estouro finito dá FLT_MAX, como na
  SPU. Sem `SPU_RZ=1` (e `SPU_FTZ=1`) o MXCSR fica no arredondamento padrão, e esses estouros passam a dar Inf/NaN
  — isto é dedução do código, não observação: a combinação build `--spu-rz` sem `SPU_RZ=1` nunca foi rodada nem
  conferida na imagem. O que foi conferido (18/11/2026) é o caso certo: com RZ, imagem sem o amarelo de NaN e
  sombra dos núcleos EDGE sem diferença. O `rodar` avisa se a combinação for pedida; quem abrir o exe direto, sem
  o `rodar` e sem um `.env` com `SPU_RZ=1`, cai nela.
- **MLAA sem `SPU_DMA_PROT_OK=1`.** As páginas do quadro que o RSX protege (0x70A80000..) recusavam os DMAs das
  tarefas MLAA: numa rodada de 130 s, 10,7 milhões de "SKIP ... EA not committed", nenhum dado transferido e cada
  DMA pagando um VirtualQuery (02/12/2026). O efeito medido foi de desempenho (MLAA ativo até ~23 ms do quadro
  seguinte, a EDGE e o RSX esperando; +3,68 q/s ao ligar). O efeito na imagem de rodar sem a opção não foi
  conferido à parte; o jogo não travou nessas rodadas.

## 4. Experimentos (15/12/2026)

**Pacote por acúmulo pa1** (experimental; encerrado em 11/12/2026 como inconclusivo, desligado). Protocolo e critérios fixados antes
(ver [MEDICOES.md](MEDICOES.md), "Pacote por acúmulo"). Duas mudanças exatas, cada uma retirável:
P1 = `vperm` por PSHUFB (ps3recomp, ramo `vperm-sse`); P2 = núcleo nativo das folhas de colisão 0x293A88 / 0x293BF0
(local, por gancho; `GOW3_PK_E=0` desliga).

| Etapa | Situação em 11/12/2026 | Evidência |
|---|---|---|
| Exatidão sintética | feita | P1: 4 milhões de casos sem diferença; P2: 160.000 comparações sem diferença; gancho nos 3 modos sem diferença do traduzido em 40.000 casos |
| Build com o gancho conferido | feito, 18:02 | exe `epa1`, sha256 `9350c9fb…`; gancho presente no texto com registradores locais |
| Sombra na horda | feita, 0 diferenças | P1: 272,6 milhões de chamadas; P2: 360 mil chamadas |
| Sombra no Gaia/God | feita, 0 diferenças | P1: 352,3 milhões; P2: 414 mil chamadas |
| Conferência de imagem | feita, imagem certa | Gaia/God: Kratos vivo, 38,58 q/s. Atenção: 29 quadros ≥ 50 ms nessa rodada única (o normal é 3–7), sem causa determinada; a série decide |
| Série A/B (16 pares, horda + Gaia/God) | feita, 18:20–21:39, 0 inválidos | horda +0,57 q/s (t 1,59); Gaia/God −0,16 (t −0,47); início do combate +0,01 (t 0,03); caudas sem diferença detectável (todos os \|t\| < 2,5) |
| Decisão pelo critério fixado | **inconclusivo**: sem benefício e sem regressão relevante detectada | — |
| Integração no padrão | **não**: o pacote fica desligado e preservado no ramo experimental | — |

**Frente B: onde vai o tempo (12–15/12/2026; só perfis e leitura, nada mudou no executável).** Observações, não
ganhos. Perfis do Gaia/God com o executável de referência e cache quente; o "depois" é 205–235 s, com a janela
conferida sem decodificação de vídeo e com o Kratos vivo.

| Pergunta | Resposta |
|---|---|
| O peso da colisão no início do combate (~0,2 → ~1,8 ms por quadro no PPU) foi efeito do trecho de vídeo? | Não. O perfil contaminado foi um de 11/12 em Titan (vídeo dentro da janela), descartado; o de God, com a janela limpa, confirma o aumento |
| A colisão pesa por número de chamadas ou por custo de cada chamada? | Número de chamadas (combate e inimigos): 0x293A88 979 x 194 chamadas/s, 0x293BF0 3518 x 1116, 0x247E5C 446 x 72, no início x depois; o custo por item não muda |
| 0x247E5C (o maior dos três no início) tem núcleo exato viável? | Sim, mas o teto é ~0,3 ms por quadro: fica como candidato de um pacote futuro, sem série própria |
| Depois do início, o que limita o quadro? | A cadeia EDGE: ~85% da parede do quadro (rastro por quadro), atravessando o flip. No início do combate ela cobre ~65% e espera o PPU |
| E o ModelServerPrep (wid 4)? | Serial, ~10–11 ms por quadro, quase todo por baixo da EDGE: só ~1,7 ms aparecem além dela |
| Dentro da EDGE, o que pesa? | O código do job é plano (a maior função tem ~1,5%). Por workload (15/12): EDGE = 40% código do job, 15% núcleos EDGE nativos, **28% runtime de execução** (trava global de linha 6,3%, FIFO 2,4%, busca de função 1,9%, canais, MFC, coerência), 10% memcpy. ModelServerPrep: 54% job, **34% runtime** |

**E4: executor nativo do ModelServerPrep (16–17/12/2026; integrado, ligado por padrão com as constantes locais).**
A forma b260 da wid 4 roda num executor em C que repete a sequência de canais, DMAs e atômicas do gerenciador Wws e
recusa, antes da reserva, tudo o que sai do molde. A/B v1.4 de 16 pares: horda +0,53 q/s (t 2,99), Gaia/God +0,65
(t 1,67), sem regressão. Validação diferencial isolada, 50 inicializações, combate e saves em
[VALIDACAO.md](VALIDACAO.md). Triagens anteriores (W5, W7, W8) em [MEDICOES.md](MEDICOES.md), seção 10.

**O2: política da proteção do módulo reenviado (17/12/2026; A/B oficial em 17–21/12: sem ganho demonstrado, desligada).** A proteção
de página entrava em descanso de 10 s nos slots em que uma DMA de dados cai na primeira página do código, e nesse
tempo cada reenvio era comparado inteiro (~2,5 GB/s). A O2 só deixa descansar a proteção que não rendeu (< 64
comparações puladas antes da falta). Pretende preservar o comportamento: o que é pulado continua sendo só o que a
proteção cobre, e a auditoria (1 em 256) seguiu sem diferença; não está demonstrada exata, só sustentada por essas
evidências. Comparação inteira −72%, 30/30 inicializações. Triagem conflitante: horda +0,85 q/s mas quadros ≥ 50 ms
pior (+1,0 por rodada, ~+7%); Gaia/God −0,46 q/s (−1,17%, além da margem de 1%), com 1% low, p99 e quadros lentos
melhores. O perfil com e sem a chave em Gaia mostra o memcmp da thread crítica −2,4 pontos e o código dos jobs +12%,
sem custo novo. O Celso a levou ao A/B oficial v1.4 por exceção (16 pares por cenário contra a exe_e4i): horda +0,60 q/s (t 1,90), Gaia/God +0,69 q/s (t 1,49), sem regressão significativa; o critério de benefício (t ≥ 2,5 em um cenário) não foi cumprido. Fica desligada, candidata do pacote por acúmulo. (A O1, que excluía a página de borda da proteção, piorou e foi arquivada.)

**Cuidado ao ler perfis:** o `GOW3_PROF` suspende cada thread para ler o RIP. Se suspende quem segura uma trava, as
outras giram durante a suspensão e aparecem girando; por isso ele não mede corretamente a espera em travas (no
`spu_lockline_lock`, 75–81% das amostras no giro, contra 1,8–2,3% de espera medida por TSC). Para custo de
sincronização vale a sonda de TSC.

**Trava global de linha (15/12/2026, medida e testada).** Sondas no Gaia/God: espera na trava = 0,65% do tempo
total (1,8–2,3% nas SPUs mais ocupadas, ~200 mil tomadas/s cada); microbenchmark: ~20 ns por adquirir+liberar sem
disputa. O candidato C1′ (WrEventAck só toma a trava quando o ack inclui LR; `SPU_ACK_TRAVA_LR`, ramo local
`c1-ack-lr` do ps3recomp) tirou ~90% dos acks da trava (sonda: 6,07 M de 64,6 M), passou no teste concorrente, em
30/30 inicializações com sinais de menu e carregamento e em 104 rodadas de combate sem ocorrência, mas o A/B v1.4
deu **neutro** (horda +0,45 q/s, t 1,53; Gaia/God −0,24 q/s, t −0,75). Não integrado. Travas por linha não serão
implementadas: o teto do ganho (~1–2%) fica abaixo do detectável e o risco (41 pontos de tomada, operações de várias
linhas, estado global) é alto.

Próximo alvo: o código do job e o runtime de execução fora da trava (40%/54% e 28%/34% do tempo da EDGE/MSP).

## 5. Problemas conhecidos (11/12/2026)

| Problema | Taxa | Estado |
|---|---|---|
| **Desync do FIFO do RSX:** o leitor da FIFO via a primeira palavra nova de uma linha (um salto-para-si trocado) e o resto ainda velho | Antes: 2 em ~340 cenas, depois 2 em 60 (caçada 7); 1 virou travada ("Dead FIFO") | Corrigido em 18/11/2026: o PUT de SPU em memória mapeada para o RSX grava o salto-para-si da linha por último (`spu_put_copy`; `SPU_PUT_HOLE_ORDER=0` desliga). 0 em 40 cenas + 12 do A/B. O diagnóstico automático continua ligado |
| **Primeiro zero do flag do RsxSync perdido** (label 0x51 parado em 1, ~13 s) | 1 em ~400 execuções com o lock; 0 em 200 inicializações seguidas | Aberto, com diagnóstico automático. **Não** é o mecanismo antigo do label 0x51, já corrigido pelo lock |
| **"Patamares" de us/job ~2x**, agrupados no tempo, nos dois executáveis de um A/B (15/11/2026) | não se repetiram | Causa desconhecida. `maquina.ps1` registra o estado da máquina durante as medidas |
| Duas quedas do RSX em Vulkan (`VK_ERROR_INVALID_EXTERNAL_HANDLE`, 24/11/2026) | 2 no dia, uma sem mudança ligada | Aberto; a investigar à parte |
| Sombra de borda reta no chão | — | Aberto; comparar com o RPCS3 |
| O Kratos morre em testes longos sem comando ("Estás morto") | — | É o jogo, não um erro |
| `--passos compilar` falha ("PAROU") se o exe ainda estiver aberto | — | Feche o exe e repita |
| Nome dos saves novos com data errada (`BCES00510-18446743773817603022`) | sempre, no Windows | Corrigido em 18/11/2026: a syscall 145 (`time()`) dava o tempo desde que o PC ligou, não a hora real |
| Lista de saves na ordem alfabética do Windows: "Carregar" abria um save manual em vez do autosave | sempre | Corrigido em 18/11/2026: a lista segue `sortType`/`sortOrder` e o foco (`focusPosition`) pedidos pelo jogo |
| O diálogo de escolha de save do sistema não é desenhado (vale o foco inicial do jogo) | — | Aberto; `PS3_SAVEDATA_ESCOLHA` para testes |
| **Instalação só a partir do repositório roda lenta** | sempre | Em parte resolvido; números e o que falta em [REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md) |

## 6. Frentes suspensas

- **Progressão além da Tumba de Ares — suspensa por decisão do Celso (11/12/2026, 17h58).** Pendência: "progressão
  bloqueada na grade da Tumba de Ares; hipótese principal: roteiro (Círculo rápido na posição certa); não
  investigada no jogo". Sequência: a campanha guiada por imagem parou duas vezes na mesma grade (10–11/12); a frente
  foi reaberta na tarde de 11/12 e uma rodada com toques rápidos de Círculo não abriu a grade; depois foi suspensa,
  com foco só em Gaia, até chegarem saves novos. Não é defeito confirmado do port nem campanha validada.

## 7. Próximos marcos (23/12/2026)

- 30 q/s reais: alcançado em 04/12/2026 no contador da época. 45 e 60 q/s reais: em aberto (meta: 60 estáveis).
- pa1 fechado (inconclusivo, desligado). E4 integrada (17/12). O2 no A/B oficial: sem ganho demonstrado, desligada (22/12).
- 23/12: envio dos comandos à GPU a cada 250 desenhos integrado (`PS3_RSX_SUBMIT_DRAWS=250`; A/B: +0,9 e +1,3 q/s, p99 menor). Em validação: importar a memória de vídeo inteira na inicialização da ponte (`PS3_RSX_DMA_VIDEO_PREMAP`, desligado), contra os travamentos de 10–40 ms na chegada de inimigos. Frente seguinte: travada rara do label 0x51 na abertura.
- Antes (22/12): diagnóstico por quadro lento (registro de espera e despertar `PS3_WTRACE`, desligado por padrão, nunca em A/B). O próximo candidato sai do caminho crítico por quadro, não do tempo de CPU.
- Próximo alvo: o código traduzido dos jobs da EDGE (41% das threads da EDGE; nas instruções amostradas, 21%
  derramamento para a pilha e 10% pshufb). Primeiro experimento: alocação de registradores só nas fontes SPU da
  EDGE, validado por reprodução dos jobs, 30 inicializações e triagem.
- Campanha além da Tumba de Ares: parada até chegarem saves novos.
- Instalação para terceiros: geradores que faltam (ver [REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md)).
