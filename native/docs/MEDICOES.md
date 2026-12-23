# Como medimos o desempenho do GOW3 nativo

**Atualizado em 11/12/2026.** Este é o único lugar com os protocolos de medida. Os números atuais ficam em
[ESTADO_ATUAL.md](ESTADO_ATUAL.md); a evolução completa, separada por protocolo, está no fim deste arquivo. Todo
número citado aqui leva o protocolo, o cenário e o estado do cache.

Máquina de medida: Ryzen 9 5950X, Radeon RX 9070 XT.

## 1. Cenários (desde 11/12/2026: só Gaia)

| Cenário | Como começa | Duração da rodada | Uso |
|---|---|---|---|
| **Gaia, horda** | autosave "Gaia" (dificuldade God) de uma cópia congelada (manifesto SHA-256, somente leitura), restaurada antes de cada rodada | 170 s (desde 11/12/2026; antes 200 s) | principal |
| **Gaia, início** | Novo Jogo em God por um caminho fixo no menu (X aos 3/7/15 s); vida 200 marca o nível carregado | 200 s | principal |
| Gaia, início em Titan | o mesmo caminho, na dificuldade Titan | 200 s | referência guardada (10–11/12/2026); fora das séries novas |

- **Roteiro:** bloqueio periódico (L1), ataques roteirizados e giro do analógico, disparados pelo sinal de início do
  combate. Nada mexe em vida, dano ou lógica do jogo.
- **Sinais verificáveis:** a vida do Kratos lida da memória (vida 200 = nível carregado; primeiro dano = combate) e
  as marcas do roteiro. Combate, morte, menu e carregamento são separados por esses sinais, não por limite de q/s.
- **Cena nova** só entra nas séries depois de A/A próprio e da decisão do Celso. Para cada save novo: roteiro, 3
  rodadas de reprodutibilidade e parecer (inimigos, movimento, peso). Originais intactos, só cópias.
- A Tumba de Ares não serve para medir (área de abrir portão, sem inimigos).

## 2. Janela e cache (protocolo v1.4, desde 10/12/2026)

- **Janela:** do início dos ataques até +120 s, **sem descarte** (os primeiros segundos são os mais pesados). No
  início de Gaia, a fala (vida 200 → ataques) e os primeiros 30 s do combate também são relatados à parte.
- **Par inválido** se alguma janela ficar abaixo de 118 s.
- **Cache de shaders quente:** cada rodada, dos dois lados, começa de uma cópia congelada do cache (`cache_ref`,
  hash conferido). O cache frio é medido à parte, como "primeira partida". Os caches do driver e do Windows não são
  zerados (limitação; a alternância ABBA equilibra os lados).

## 3. Métricas

Todas saem dos intervalos entre quadros reais apresentados (um por flip do jogo, relógio de alta resolução).

- **Média (principal)** = número de intervalos / soma dos intervalos.
- **1% low** = 1000 / média, em ms, do 1% de intervalos mais lentos (mais exigente que "1000 / p99").
- **p99**, mediana, desvio, maior intervalo e **quadros ≥ 50 ms** (travadinhas visíveis).
- Toda tabela informa: estado do cache, média, 1% low, p99 e quadros ≥ 50 ms.

## 4. A/A, A/B e critério

- **A/B:** 16 pares em ordem ABBA, alternando os dois cenários a cada par (`ab_dois.sh`). Cada cenário é analisado
  sozinho; nunca se compara um cenário com o outro.
- **Critério de aprovação:** t pareado da média ≥ 2,5 e diferença > 0. Uma mudança conta como ganho se ganhar nos
  dois cenários ou, ganhando em um, com explicação e sem regressão relevante detectada no outro. Ganho num cenário só é
  "resultado específico": registrado, sem ligar globalmente nem descartar.
- **A/A** (mesmo exe dos dois lados) mede o ruído. Menor diferença detectável com 16 pares: ~0,98 q/s na horda e
  ~0,85 no Gaia/God (10/12/2026). Redação obrigatória: o A/A "não detectou diferença sistemática nas condições
  testadas"; isso não prova ausência de viés.
- **Exclusão:** par inválido se um lado tem amostra curta, trava, cai, não chega ao combate, roda em máquina com
  carga externa (`maq_outros.py`, máximo de "outros" > 4) ou tem ambiente diferente do plano. Pares inválidos são
  repetidos no fim, até 4 por cenário. As séries não são ampliadas depois de começar.
- **Exatidão antes do A/B:** mudança no tradutor SPU → gravação e reprodução de jobs (`SPU_JOBCAP`/`SPU_JOBREPLAY`)
  com os DMAs sem diferença; núcleo nativo → modo sombra no jogo com 0 diferenças e chamadas > 0. "Nenhuma diferença
  detectada" vale só para os casos e chamadas conferidos; não prova igualdade em geral.
- **Integração no padrão:** depois do A/B aprovado, 30 inicializações, teste de 1.200 s, saves e imagem.

## 5. Pacote por acúmulo (autorização do Celso, 11/12/2026)

Mudanças exatas, pequenas demais para passar no critério uma a uma, podem ser acumuladas num pacote experimental:
exatidão sintética e no jogo (sombra quando couber), cada mudança retirável, um único A/B final contra o padrão,
horda + Gaia/God, com critério fixado antes. Os ganhos individuais não são somados para prever o resultado.
Inconclusivo → o pacote fica desligado e o trabalho vai para alvos maiores, sem repetir a série atrás de
significância.

**pa1 (critério fixado em 11/12/2026, antes do build):**
- benefício: média com t ≥ 2,5 em pelo menos um cenário;
- regressão relevante, em qualquer cenário: média com t ≤ −2,5 ou queda maior que a menor diferença detectável do A/A;
  1% low com t ≤ −2,5; p99 ou quadros ≥ 50 ms piores com |t| ≥ 2,5; queda, travamento, imagem errada ou diferença
  na sombra.

O andamento do pa1 está em [ESTADO_ATUAL.md](ESTADO_ATUAL.md).

## 6. O trecho pesado do início do combate de Gaia (11/12/2026)

Nos 0–30 s do combate a média fica em ~36 q/s, contra 39–42 depois (curva de 32 rodadas, v1.4).

- **Medida invalidada:** a comparação "início x depois" de um rastro por quadro de 10/12/2026 (+1,9 ms por quadro no
  início, e crescimento por lista SPU). O trecho "depois" (130–136 s desde o boot, numa rodada só) caiu num trecho
  curto de vídeo: o jogo decodifica vídeo (`cellVdec`) por 1–2 s, num instante variável do combate, com quadros de
  ~9 ms. Com o "depois" limpo, o quadro do rastro é 24,3 ms no início contra 25,4 ms depois (diferença de rastro de
  uma rodada, sem valor de média).
- **Perfil das três funções de colisão** (0x247E5C, 0x293A88, 0x293BF0): veio de outra medida, o perfil por amostragem
  do PPU principal em duas janelas de 30 s (68–98 s e 130–160 s desde o boot). A janela do início não tem vídeo. A
  janela "depois" pode conter 1–2 s do trecho de vídeo em 30 s, pouco para o resultado. Mesmo assim, **refazer** o
  perfil "depois" numa janela escolhida longe do fechamento do vídeo antes de usá-lo como número.
- **O que está provado:** a sensibilidade de +3 ms no PPU principal custa −3,17 q/s no início (t −6,95). Isso prova
  que o PPU limita o trecho. **Não** prova que as três funções explicam toda a diferença.
- **Para rastros e perfis curtos:** escolher a janela longe do `Close` do `cellVdec` (ver o log da rodada).

## 7. Histórico dos protocolos

| Protocolo | Período | O que media |
|---|---|---|
| `us/job(60s)` | 04/11–08/12/2026 | velocidade dos jobs EDGE (µs por job, `SPURS_PM_STATS`); ruído ±0,7 µs por execução |
| contador antigo do live draw | até 11/11/2026 | **contava cada quadro duas vezes**: os "~19 q/s" eram ~10 reais |
| quadros reais (`fps_real.py`) | 11/11–08/12/2026 | quadros reais na luta do Poseidon; mediana de janelas (corte em 40, depois 55 q/s) |
| v1.3 | 09–10/12/2026 | horda de Gaia congelada; aquecimento por evento de shader (amostra começa depois de 10 s de combate e 5 s sem compilar); média, 1% low, ≥ 50 ms |
| v1.4 | desde 10/12/2026 | §1–4 acima |

- Uma diferença entre protocolos nunca é ganho.
- A janela de 60 s foi avaliada em 10/12/2026 e reprovada (menor diferença detectável 1,22 na horda e 1,19 no Gaia
  com 16 pares, acima do limite de 1,1).
- Na v1.3, frio x quente não era comparável na horda: as compilações empurravam o início da amostra para +23..+28 s
  no frio. Na v1.4 a janela é a mesma nos dois.

## 8. Medições invalidadas ou enganosas (registro)

- Tirar os limites de float do SPU (07/11/2026): "ganho" de 14% falso, a fase ficava amarela (NaN); o trabalho dos
  jobs mudava.
- `SPURS_MAXCONT_WID` com `7:4` (06/12/2026): um rastro de 4 s sugeriu ganho; os pares limpos deram −0,8.
- `4:2` (03/12/2026): 32 q/s com imagem errada (a lista 4 tem dependência entre jobs). Rejeitado.
- Rastro "início x depois" de Gaia (10/12/2026): ver §6.
- Pares com carga externa na máquina (19/11/2026: um build de outro projeto no mesmo PC) foram descartados pela regra.
- **`GOW3_PROF` e travas (17/12/2026):** o amostrador suspende cada thread para ler o RIP (com `GOW3_PROF_WID`,
  suspende todas e solta as de outra wid). Se suspende quem segura uma trava, as outras giram enquanto isso e são
  amostradas girando: no `spu_lockline_lock`, 75–81% das amostras caem no giro, contra 1,8–2,3% de espera medida
  pela sonda de TSC (15/12). O `GOW3_PROF` não mede corretamente o tempo de espera em travas; para custo de
  sincronização, vale a sonda de TSC.
- **Métrica us/execução da wid 4 como critério de triagem (16/12/2026):** varia mais entre rodadas do mesmo exe
  (41,9–48,1 µs) do que o efeito esperado (−5 a −10%); deixou de ser critério (ver §10).

## 9. Evolução do desempenho (por protocolo)

**Quadros reais na luta da fase do Poseidon (contador corrigido, até 08/12/2026).** Sem 1% low nem ≥ 50 ms.

| Data | Quadros reais/s | Principal mudança |
|---|---|---|
| 17/11/2026 | ~13 | integração da ponte do RSX e do executor Wws |
| 21/11/2026 | ~15,2 | "caminho direto" do GOW3 dentro do job de geometria EDGE |
| 23/11/2026 | ~15,7 | mais uma etapa da geometria no caminho direto |
| 25/11/2026 | ~19,2 | listas EDGE em até três SPUs |
| 26/11/2026 | ~19,7 | registradores do PPU em variáveis locais nas funções mais usadas |
| 02/12/2026 | ~22,3 | as cópias de memória do antisserrilhado (MLAA) voltaram a ser feitas |
| 02/12/2026 | ~24,2 | RenderJobs e BatchJobList em até dois SPUs; fusão de laços SPU ligada |
| 03/12/2026 | ~27,7 | instruções vetoriais AVX2/FMA no código traduzido do PPU |
| 03/12/2026 | ~28,3 | sementes dos desvios indiretos SPU que falhavam |
| 03/12/2026 | ~28,9 | entrada enxuta do desvio indireto nos jobs SPU |
| 04/12/2026 | ~31 | módulo SPU da BatchJobList, que rodava todo no interpretador, traduzido |
| 06/12/2026 | ~33 | a instância SPURS secundária ("Little") com dois SPUs em vez de um |
| 06/12/2026 | ~34 | operações vetoriais de ponto flutuante do PPU em SSE + RenderJobs em até três SPUs |
| 07/12/2026 | ~34,5 | comparações e conversões float do SPU pelas instruções do PC + registradores do PPU em locais em mais funções |
| 07/12/2026 | ~35,5 | runtime recompilado com perfil de execução (PGO) |
| 08/12/2026 | ~35,7 | skinning EDGE novo (sk2) |

**Protocolo v1.3 (horda de Gaia, save congelado).** Não se compara com a tabela acima.

| Data | Média | 1% low | Quadros ≥ 50 ms | O que é |
|---|---|---|---|---|
| 09/12/2026 | 38,97 | 23,1 | 8 | A/A aa3, 32 rodadas: referência do protocolo, não um ganho |

**Protocolo v1.4 (cache quente).** Não se compara com as tabelas acima.

| Data | Cenário | Média | 1% low | p99 (ms) | ≥ 50 ms/rodada | O que é |
|---|---|---|---|---|---|---|
| 10/12/2026 | horda | 38,06 | 16,0 | 41,7 | 20,5 | série cc1, 15 rodadas: referência |
| 10/12/2026 | Gaia início, God | 38,27 | 23,7 | 37,4 | 5,4 | série cc1, 15 rodadas: referência |
| 10/12/2026 | Gaia início, Titan | 38,83 | 23,6 | 36,9 | 5,8 | A/A aa5t, 32 rodadas: referência guardada |
| 17/12/2026 | horda | 39,18 | 17,0 | 39,0 | 16,5 | lado com a E4 do A/B e4 (16 rodadas) |
| 17/12/2026 | Gaia início, God | 39,22 | 24,6 | 36,2 | 5,0 | lado com a E4 do A/B e4 (16 rodadas) |
| 23/12/2026 | horda | 39,53 | 17,0 | 38,4 | 16,8 | lado com o envio a cada 250 desenhos do A/B sdab (16 rodadas; base 38,64) |
| 23/12/2026 | Gaia início, God | 39,89 | 24,8 | 36,0 | 4,1 | lado com o envio a cada 250 desenhos do A/B sdab (16 rodadas; base 38,58) |

Resultados de A/B sem ganho pelo critério (10–11/12/2026): sk3 (núcleos EDGE transpostos), sk3 + runtime com AVX2,
`vperm` por PSHUFB sozinho. Detalhes no [HISTORICO](../game/HISTORICO.md).

## 10. Triagens e séries de 16–17/12/2026 (executor da wid 4 e proteção do módulo)

**Método de triagem desde 16/12/2026 (Celso):** 4 pares por cenário em ordem balanceada; o q/s pareado é o sinal
principal (a métrica da wid 4 é só diagnóstico). Média positiva em pelo menos um cenário, sem piora relevante no
outro, permite considerar o A/B. Piora relevante = média além da margem (1% em q/s; 2% em 1% low, p99 ou quadros
≥ 50 ms), sem exigir t. Negativos nos dois cenários: arquivar. Conflitantes: analisar. Não se acrescentam pares a
uma triagem encerrada, e a menor diferença detectável não serve de margem de regressão.

| Data | O que | Comparação | Resultado | Decisão |
|---|---|---|---|---|
| 16/12 | W5 (W4 + I1, entrega de jobs à wid 4) | 4 pares Gaia/God x est10; critério da época: wid 4 ≤ 0,95 e q/s não menor | 39,01 x 38,91 q/s; wid 4 razão 0,971 | sem ganho demonstrado; desligado |
| 16/12 | W7 (E4, executor b260) | 4 pares Gaia/God x est10; critério: wid 4 ≤ 0,92 e q/s não menor | 38,59 x 38,14 q/s (+0,45); razão 0,940 | sem ganho demonstrado (a métrica da wid 4 oscilou na própria base) |
| 16/12 | W8 (E4b) | idem | 39,88 x 38,62 q/s (+1,26); razão 0,973 | sem ganho demonstrado pelo critério; o Celso levou a E4 ao A/B por exceção, sem reclassificar estas triagens |
| 17/12 | A/B v1.4 da E4 (16 pares ABBA; base = o mesmo exe sem a chave) | critério: benefício t ≥ 2,5 em um cenário; regressão: q/s −1% ou 1% low/p99/≥ 50 ms +2% com t ≤ −2,5 | horda +0,53 q/s (t 2,99; 13/16), 1% low −0,07, p99 −0,15, ≥ 50 ms 0; Gaia/God +0,65 (t 1,67), 1% low +0,35, p99 −0,43 (t −2,53, melhor), ≥ 50 ms −0,38; fala +0,95 (t 14,7) | benefício cumprido, sem regressão: integrada depois da validação |
| 17/12 | O2 (proteção do módulo reenviado) | triagem 4 pares por cenário; base = o mesmo exe com `SPU_OVL_PROT_RENDE=0` | horda +0,85 q/s (t 1,42), 1% low +0,26, p99 −0,87, ≥ 50 ms +1,0 (~+7%, pior); Gaia/God −0,46 q/s (−1,17%, t −1,19), 1% low +1,38, p99 −0,99, ≥ 50 ms −2,75 | conflitante (piora além da margem em Gaia no q/s e na horda em ≥ 50 ms): analisada por perfil; desligada, pergunta ao Celso |
| 17–21/12 | A/B v1.4 da O2 (16 pares ABBA por cenário; base = exe_e4i; pares 14g–16 em 21/12, depois da interrupção de 17/12) | critério registrado antes: benefício t ≥ 2,5 em um cenário; regressão q/s −1%, 1% low/p99/≥ 50 ms +2%, t ≤ −2,5 | horda +0,60 q/s (38,57 → 39,17; t 1,90; 10/16), 1% low +0,11, p99 +0,04, ≥ 50 ms −0,25; Gaia/God +0,69 (38,61 → 39,30; t 1,49; 11/16), 1% low +0,17, p99 −0,60, ≥ 50 ms +0,25 (t 0,58) | benefício não demonstrado: não integrada, desligada |
