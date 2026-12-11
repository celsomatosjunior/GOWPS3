# Estado atual do GOW3 nativo

**Atualizado em 11/12/2026**, com o que está publicado no ramo `native-recomp`. Esta é a fonte do estado atual. As
medidas antigas ficam no [HISTORICO](../game/HISTORICO.md), com a data e o protocolo da época.

## 1. Versão funcional

| Item | Valor |
|---|---|
| Ramo do GOWPS3 | `native-recomp` |
| Executável de referência | `est10` (= sk2), hash `61760244f190e85f` |
| ps3recomp | base 4e8f3ca8 (v0.18.0) + `native/ps3recomp-gow3.patch`, `-gpu-1.patch` e `-gpu-2.patch` |
| Máquina das medidas | Ryzen 9 5950X, Radeon RX 9070 XT |

O ps3recomp de trabalho é um ramo local; o que vai ao repositório são os patches.

## 2. Desempenho no computador de desenvolvimento

Protocolo v1.4 ([MEDICOES](MEDICOES.md)), cache de shaders quente, executável `est10`, série cc1 (15 rodadas por
cenário, 10/12/2026):

| Cenário | Média (q/s reais) | 1% low | Quadros ≥ 50 ms por rodada |
|---|---|---|---|
| Horda de Gaia (save congelado) | 38,06 | 16,0 | 20,5 |
| Início de Gaia, Novo Jogo, dificuldade God | 38,27 | 23,7 | 5,4 |

O p99 da série cc1 não foi publicado. Na série vp (11/12, 16 pares), a mesma base `est10` teve na horda média de
38,24 q/s, 1% low de 16,5 e p99 de 39,9 ms.

Ruído medido por A/A: menor diferença detectável ~0,98 q/s na horda e ~0,85 q/s no início de Gaia. Os A/A não
detectaram diferença sistemática nas condições testadas; isso não prova ausência de viés.

## 3. Uma instalação a partir do repositório

**O desenvolvimento chegar a ~38–39 q/s não significa que qualquer pessoa reproduz esse número com o repositório.**

| Teste | Data | Resultado |
|---|---|---|
| Instalação limpa completa, num clone novo (`instala18`), cena de 330 s | 18/11 | compila e joga (boot, menu, Novo Jogo, fase, autosave); ~1,1 q/s só com o repositório; ~9,9 com as sementes; ~12,2 com o executor e os ganchos locais |
| Passos `sementes` e `executor` gerados do zero (módulos traduzidos sem sementes, sem os ganchos EDGE) | 02/12 | ~1,9 → ~18,6 q/s com as sementes; ~19,0 com o executor |

Esses números são da máquina de desenvolvimento e do protocolo de cada data. Não são medição atual, não garantem o
resultado em outro PC e **não se comparam diretamente** com os 38–39 da v1.4. Depois de 02/12 entraram no padrão
mudanças que dependem de dados ainda sem gerador. Detalhes em [REPRODUTIBILIDADE](REPRODUTIBILIDADE.md).

## 4. O que limita o quadro

- O quadro (~26 ms) depende de esperas entre o PPU e as listas de jobs dos SPUs. As dependências e sobreposições
  observadas estão em [ARQUITETURA §8](ARQUITETURA.md#8-o-caminho-de-um-quadro).
- No teste de sensibilidade de 07/12 (cada lista desacelerada de propósito, 3 rodadas), a EDGE foi a que mais pesou,
  seguida da `ModelServerPrep`.
- **Início do combate em Gaia** (os primeiros 30 s, ~36 q/s contra ~39 no resto):
  - a thread principal do PPU limita esse trecho: +3 ms por quadro nela derrubam o trecho de 35,8 para 32,6 q/s
    (t −6,95);
  - um perfil apontou três funções de colisão contra o cenário (func_00247E5C, 00293A88 e 00293BF0), que crescem de
    ~0,45 para ~2,1 ms por quadro. Ainda não está esclarecido se esse perfil foi afetado pelo mesmo trecho de vídeo
    que invalidou a medida abaixo; até lá, é uma indicação, não uma conclusão;
  - a sensibilidade prova que o PPU limita o trecho; **não** prova que essas três funções explicam toda a diferença;
  - não apareceram como causa: shaders, a lista wid 6, o `vperm` sozinho;
  - **invalidado:** a diferença de +1,9 ms entre o início e o resto do combate, do rastro de 10/12, cujo "depois"
    caiu num trecho de vídeo (`cellVdec`). Com o trecho limpo, o "depois" não é mais leve.

## 5. Ligado por padrão

### No executável

Valem sempre, mesmo rodando o `GOW3Native.exe` direto.

| O quê | Como desligar |
|---|---|
| RSX do RPCS3 (ponte `gpu/`) | `PS3_RSX=live` volta ao live draw D3D12 |
| Executor Wws próprio nas listas EDGE | `GOW3_WWS_EXEC=0` |
| GETs do módulo EDGE sem o caminho do canal | `GOW3_WWS_ATALHO=0` |
| Módulo SPU independente de posição traduzido (com `--spu-pic`) | `SPU_PIC=0` (`SPU_PIC=2` = sombra) |
| Relatórios e labels do RSX dentro do lock de linha | `PS3_RSX_STORE_LOCK=0` |
| PUT de SPU na FIFO com o salto-para-si da linha por último | `SPU_PUT_HOLE_ORDER=0` |
| Diagnóstico automático de FIFO, flag do RsxSync e travamento | `GOW3_DIAG=0` |

### No código gerado pelo build

| O quê | Como desligar |
|---|---|
| AVX2/FMA no código PPU (bit a bit igual) | `--sem-ppu-avx2` |
| Tradutor SPU: RZ, `--spu-vivos seguro`, `shufb-inv`, `SPU_CFLT_INT`, `SPU_FCMP_HOST`, `SPU_CFL_CVT`, rotações e gather vetoriais | — |
| Tradutor SPU: recarga após chamadas | `--no-spu-recarga` |
| Tradutor SPU: folha 912f:4C48 fundida | `--sem-fundir-folha` |
| Núcleos EDGE nativos e caminho direto do GOW3 (locais, `edge_nativo`) | — |
| PGO do runtime (perfil local) | sem `--runtime-pgo` |
| Registradores do PPU em variáveis locais (lista local, 337 funções) | sem `--ppu-reg-locais` |

### Só pelo `gow3_build.py --passos rodar`

O passo `rodar` define estas variáveis antes de abrir o jogo (`setdefault`: um valor já definido no ambiente
prevalece). **Quem roda o executável direto, sem elas, tem outro comportamento e menos desempenho.** O build com
`--spu-rz` precisa de `SPU_RZ=1`; sem ela, estouros de ponto flutuante viram Inf/NaN.

| Variável | Valor | O que faz |
|---|---|---|
| `SPURS_MAXCONT_WID` | `8:3,9:3,10:3,7:3,5:2` | listas EDGE e RenderJobs em até 3 SPUs, BatchJobList em até 2 |
| `SPURS_NSPUS` | `Little:2` | instância SPURS "Little" com 2 SPUs |
| `SPURS_PM_STICKY` | `1024` | o policy module segue com a mesma lista por até 1024 repetições |
| `SPU_OVL_INCREMENTAL` | `1` | confere só o trecho reenviado do código do job |
| `SPU_FTZ` | `1` | denormais como zero nas threads de SPU, como o SPU |
| `SPU_RZ` | `1` | arredondamento para zero nas threads de SPU, como o SPU |
| `SPU_DMA_PROT_OK` | `1` | DMA de SPU em página protegida pelo RSX, mas existente (MLAA) |
| `SPU_IB_LEAN` | `1` | entrada enxuta do desvio indireto nos jobs SPU |
| `PS3_VFS_ROOT` | a pasta do jogo | o disco do jogo como `/dev_bdvd` |

Vazio ou `0` desliga cada uma.

## 6. Experimentos em andamento

### Pacote pa1 (experimental, fora do padrão)

Critério do pacote por acúmulo (autorização do Celso, 11/12): [MEDICOES §5](MEDICOES.md#5-critérios-de-decisão).

| Etapa | Estado registrado |
|---|---|
| P1 = `vperm` por PSHUFB: exatidão sintética | ✔ 4 milhões de casos idênticos |
| P1: sombra no jogo | ✔ 0 diferenças em 272,6 milhões de chamadas (horda) e 352,3 milhões (Gaia/God) |
| P2 = núcleo nativo "E" das duas folhas de colisão: exatidão sintética | ✔ 160.000 casos |
| Build `epa1` com o gancho conferido | ✔ 11/12, 18h06, hash `9350c9fb…` |
| P2: sombra na horda | em andamento às 18h06 de 11/12 |
| P2: sombra no Gaia/God, imagem, série A/B, decisão | ○ |

Só a decisão pelo critério e a integração colocam o pacote no padrão. Inconclusivo: o pacote fica desligado. O
andamento entre um envio e outro fica no registro local da IA de desenvolvimento e entra aqui no envio seguinte.

### Sem ganho demonstrado (fora do padrão)

sk3; sk3 + runtime com AVX2; `vperm` por PSHUFB sozinho; janela de medida de 60 s (reprovada); A/B dentro da mesma
execução com os ganchos EDGE (+2,8%, inconclusivo).

## 7. Problemas conhecidos

| Problema | Taxa observada | Estado |
|---|---|---|
| Primeiro zero do flag do RsxSync perdido (label 0x51 parado em 1, ~13 s) | ~1 em 400 execuções; 0 em 200 inicializações seguidas (17/11) | Aberto, com diagnóstico automático |
| Duas quedas do Vulkan na ponte do RSX | 24/11 | Aberto, sem causa conhecida |
| Sombra de borda reta no chão em algumas capturas | — | A comparar com o RPCS3 |
| O diálogo de escolha de save do sistema não é desenhado | sempre | Aberto; vale o foco inicial do jogo; `PS3_SAVEDATA_ESCOLHA` para testes |
| "Patamares" de us/job ~2x | 15/11, não se repetiram | Causa desconhecida |
| `--passos compilar` falha se o exe estiver aberto | — | Feche o exe e repita |
| O Kratos morre em testes longos sem comando | — | É o jogo |

Resolvidos (detalhes no HISTORICO): travada do label 0x51 pelo lock (16/11); desync da FIFO (18/11); nomes de save
com data errada (18/11); ordem da lista de saves (18/11); travada com as listas EDGE em 3 SPUs (25/11); DMAs do MLAA
descartados (02/12).

## 8. Frentes suspensas

**Progressão na Tumba de Ares.** Sequência de decisões de 11/12/2026:
- à tarde, o Celso autorizou investigar a grade logo depois do altar "Tomb of Ares" com os saves existentes; a rodada
  tg1 (36 toques rápidos de Círculo em várias posições) não abriu a grade;
- às 17h58, o Celso mandou parar de rodar na Tumba ("não tem inimigos; é área de abrir portão") e focar só nos dois
  cenários de Gaia, até ele enviar saves novos.

Estado vigente: **suspensa**. Pendência: "progressão bloqueada na grade da Tumba de Ares; hipótese principal: o
roteiro (Círculo rápido na posição certa); não investigada até o fim no jogo".

## 9. Próximos marcos

| Marco | Estado |
|---|---|
| 30 q/s reais | ✔ passado em 04/12 (protocolo da época) |
| 45 q/s reais | ○ pendente |
| 60 q/s reais | ○ meta da missão (18/11) |
| Progressão contínua pela campanha | ○ |
| Instalação para terceiros com o desempenho do desenvolvimento | ○ |
| Beta público | ○ |
