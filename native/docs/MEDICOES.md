# Como medimos o desempenho e decidimos

Os números atuais estão em [ESTADO_ATUAL.md](ESTADO_ATUAL.md). Este documento descreve o método. As medidas antigas
ficam no [HISTORICO](../game/HISTORICO.md), com a data e o protocolo da época.

## 1. Regras

- Só contam **quadros reais**: um por flip do jogo.
- Diferenças entre protocolos nunca são apresentadas como ganho.
- O critério é fixado **antes** da série. Não se ampliam rodadas até aparecer significância.
- "Nenhuma diferença detectada" não prova igualdade nem ausência de regressão: diz só que a série não teve resolução
  para ver uma diferença menor que a menor diferença detectável.
- Ganhos medidos em datas diferentes não se somam: cada um vale sobre a base da sua época.

## 2. Protocolo atual (v1.4, desde 10/12/2026)

### Cenários

- **Horda de Gaia:** save congelado do combate com dezenas de mortos-vivos, restaurado por hash antes de cada rodada;
  roteiro com guarda, ataques e giro do analógico, sem mexer em vida, dano ou lógica; rodada de 170 s.
- **Início de Gaia em God:** Novo Jogo pelo menu, a fala do Kratos e a chegada dos inimigos; reproduzível em ±0,4 s;
  rodada de 200 s. A fala e os primeiros 30 s do combate também são relatados à parte.
- Os dois são alternados a cada par e **nunca comparados entre si**.
- Guardado como referência, fora das séries: o início de Gaia em Titan. Contra o God, deu +0,57 q/s (t 1,68): nenhuma
  diferença detectável nas condições testadas, o que não prova que pesem igual.

### Janela

Do início dos ataques até +120 s, sem descartar os primeiros segundos, que são os mais pesados. Par inválido se
alguma janela ficar abaixo de 118 s.

### Cache de shaders

Quente: cada rodada, dos dois lados, começa de uma cópia congelada (`cache_ref`, conferida por hash). O cache frio é
medido à parte, como "primeira partida". Os caches do driver de vídeo e do Windows não são zerados; a alternância
ABBA equilibra os dois lados.

### Métricas

- **Média** = número de intervalos / soma dos intervalos.
- **1% low** = 1000 / média, em ms, do 1% de intervalos mais lentos. É mais exigente que o "1000 / p99" de outros
  projetos.
- **p99**, **mediana**, **maior intervalo** e **quadros ≥ 50 ms** (travadinhas visíveis).
- Fonte: os intervalos entre flips, pelo relógio de alta resolução (QPC). O relógio antigo andava em degraus de
  ~15,6 ms.

### Série

- 16 pares em ordem ABBA.
- Ruído (A/A): menor diferença detectável ~0,98 q/s (horda) e ~0,85 q/s (Gaia/God).
- Cada rodada grava o ambiente (exe e hash, commits, save, variáveis); um par que difere além do comparado é recusado.

## 3. Outras ferramentas

- **Reprodução de jobs SPU** (`SPU_JOBCAP`, `SPU_JOBREPLAY`): exatidão de uma mudança no tradutor sem rodar o jogo.
- **Modo sombra:** a versão nova roda ao lado da original e compara; só vale com chamadas > 0.
- **A/B dentro da mesma execução** (ganchos EDGE): alternância em blocos de 3 s; promissor, ainda sem decisão.
- **Sensibilidade:** desacelerar uma lista ou o PPU de propósito para ver o que segura o quadro.
- **us/job** das listas EDGE (`SPURS_PM_STATS`), com ruído de ±0,7 us/job por execução.

## 4. Histórico dos protocolos

| Período | Medida | Observação |
|---|---|---|
| até 11/11 | contador `[fps]` do live draw | **contava cada quadro duas vezes**. Só os valores em "q/s" tirados desse contador ficam ~2x maiores; os "flips/s" do GCM já eram reais. Não divida outros números |
| 11/11 a 08/12 | quadros reais (`[flip]`), luta da fase da época | só a média; a tabela de evolução desse período já está em quadros reais |
| 09 a 10/12 | v1.3: horda congelada, amostra depois de 10 s de combate e 5 s sem compilar shader | referência 38,97 q/s (A/A, 32 rodadas) |
| desde 10/12 | v1.4 | dois cenários, janela inteira, cache quente |

### Evolução no protocolo de 11/11 a 08/12 (quadros reais, luta da fase da época)

Ganhos medidos sobre a base de cada data; não se somam.

| Data | Q/s reais | Principal mudança |
|---|---|---|
| 17/11 | ~13 | integração da ponte do RSX e do executor Wws |
| 21/11 | ~15,2 | "caminho direto" do GOW3 no job de geometria EDGE |
| 23/11 | ~15,7 | mais uma etapa da geometria no caminho direto |
| 25/11 | ~19,2 | listas EDGE em até três SPUs |
| 26/11 | ~19,7 | registradores do PPU em variáveis locais |
| 02/12 | ~22,3 | as cópias de memória do MLAA voltaram a ser feitas |
| 02/12 | ~24,2 | RenderJobs e BatchJobList em até dois SPUs; fusão de laços SPU |
| 03/12 | ~27,7 | AVX2/FMA no código traduzido do PPU |
| 03/12 | ~28,3 | sementes dos desvios indiretos SPU que falhavam |
| 03/12 | ~28,9 | entrada enxuta do desvio indireto nos jobs SPU |
| 04/12 | ~31 | módulo SPU da BatchJobList traduzido |
| 06/12 | ~33 | instância SPURS "Little" com dois SPUs |
| 06/12 | ~34 | VMX do PPU em SSE + RenderJobs em até três SPUs |
| 07/12 | ~34,5 | float do SPU pelas instruções do PC + mais funções do PPU em locais |
| 07/12 | ~35,5 | runtime com PGO |

### Referências da v1.3 e da v1.4

| Data | Protocolo | Cenário e cache | Média | 1% low | ≥ 50 ms por rodada |
|---|---|---|---|---|---|
| 09/12 | v1.3 | horda, cache frio | 38,97 | 23,1 | 8 |
| 10/12 | v1.4 | horda, cache quente (cc1, 15 rodadas) | 38,06 | 16,0 | 20,5 |
| 10/12 | v1.4 | início de Gaia em God, cache quente (cc1, 15 rodadas) | 38,27 | 23,7 | 5,4 |
| 10/12 | v1.4 | início de Gaia em Titan, cache quente (aa5t, 32 rodadas) | 38,83 | 23,6 | 5,8 |

As linhas de protocolos diferentes não se comparam entre si.

## 5. Critérios de decisão

### Mudança individual

- Critério fixado antes da série. No item 5 de 10–11/12, por exemplo: t ≥ 2,5 nos dois cenários.
- Ganho num cenário só é **resultado específico**: registrado, sem ativar globalmente nem descartar sem analisar o
  outro.

### Pacote por acúmulo (autorização do Celso, 11/12/2026)

- Só entram mudanças **exatas**: testes sintéticos, capturas reais e modo sombra quando couber.
- Cada mudança pode ser retirada sozinha; o pacote fica num ramo experimental.
- O conjunto é medido num **único A/B** contra o padrão, nos dois cenários, com o critério fixado antes da série.
- Para entrar no padrão, o conjunto precisa:
  - **demonstrar benefício** (no pa1: t ≥ 2,5 em pelo menos um cenário);
  - **não mostrar regressão relevante** em nenhum dos dois: t ≤ −2,5, queda maior que a menor diferença detectável,
    caudas piores (1% low, p99, quadros ≥ 50 ms) ou falha de imagem, sombra, estabilidade ou saves.
- Não se exige ganho significativo nos dois cenários.
- Não se somam ganhos individuais: vale o conjunto.
- Inconclusivo: o pacote fica desligado e o trabalho segue para alvos maiores.

### Antes de entrar no padrão

Validação de inicializações em série, teste longo, saves e imagem ([VALIDACAO](VALIDACAO.md)).

## 6. Medidas invalidadas

| Medida | Motivo |
|---|---|
| Os valores em "q/s" tirados do contador `[fps]` antes de 11/11 | contagem dupla |
| "Ganho de 14%" sem os limites de float (07/11) | deixava a fase amarela (NaN): o trabalho mudava |
| "4:2 dá 32 q/s" | imagem errada (a `ModelServerPrep` tem dependência entre jobs) |
| Ganho em 7:4 pelo rastro de 4 s | os pares limpos deram −0,8 |
| +1,9 ms entre o início e o resto do combate (rastro de 10/12) | o "depois" caiu num trecho de vídeo |
| "Cache quente com mais quadros ≥ 50 ms" (horda, v1.3) | efeito da janela da v1.3; some na v1.4 |
