# God of War: recompilação nativa do PS3 para PC

Projeto independente de fã, idealizado e conduzido pelo **Dr. Celso Matos Junior**, com
desenvolvimento auxiliado por inteligência artificial e contribuições da comunidade.

O projeto nasce de um sonho: trazer os **God of War do PlayStation 3 para execução nativa no PC**,
preservando os jogos e, aos poucos, aproveitando os recursos dos computadores atuais.

O trabalho começou pelo **God of War III**. A intenção de longo prazo é estender a experiência aos
demais títulos da série lançados no PS3.

> [!WARNING]
> **Em desenvolvimento experimental.** A abertura, os menus, o combate e os saves já funcionam no
> GOW3 recompilado, mas ainda não existe uma versão beta validada para jogar do início ao fim.

> [!NOTE]
> Este é o ramo `main`, que guarda o launcher anterior. **O trabalho de recompilação nativa está no
> ramo [`native-recomp`](https://github.com/celsomatosjunior/GOWPS3/tree/native-recomp).**

> [!IMPORTANT]
> **Nenhum arquivo do jogo, firmware ou chave está neste repositório.** Cada pessoa usa a própria
> cópia do jogo, tirada do próprio disco. Projeto sem vínculo com a Sony Interactive Entertainment
> ou o Santa Monica Studio.

---

## Sumário

- [O que estamos construindo](#o-que-estamos-construindo)
- [Qual é a relação com o RPCS3?](#qual-é-a-relação-com-o-rpcs3)
- [Onde estamos](#onde-estamos)
- [Avanços recentes](#avanços-recentes)
- [Em que estamos trabalhando agora](#em-que-estamos-trabalhando-agora)
- [A trajetória até aqui](#a-trajetória-até-aqui)
- [Nosso objetivo](#nosso-objetivo)
- [Como funciona](#como-funciona)
- [Como verificamos as mudanças](#como-verificamos-as-mudanças)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Como acompanhar ou compilar](#como-acompanhar-ou-compilar)
- [Arquivos do jogo e dados do usuário](#arquivos-do-jogo-e-dados-do-usuário)
- [Créditos e agradecimentos](#créditos-e-agradecimentos)
- [Licença e aviso](#licença-e-aviso)

---

## O que estamos construindo

Estamos fazendo a **recompilação estática do código do jogo**, com base no
[ps3recomp](https://github.com/sp00nznet/ps3recomp).

O PlayStation 3 usa o processador Cell: um núcleo principal PowerPC, o **PPU**, e processadores
auxiliares, os **SPUs**. O projeto traduz esse código para C/C++, que é compilado para Windows x64.

O processo exige muito mais do que gerar um executável. É preciso reproduzir corretamente:
- os serviços do sistema que o jogo usa;
- o gerenciamento de tarefas dos SPUs (SPURS e os jobs Wws/EDGE);
- a memória e a sincronização entre os processadores;
- os controles, os vídeos e os saves;
- a comunicação com o renderizador.

**O resultado em desenvolvimento executa no PC o código PPU e SPU recompilado.** O objetivo é
transformar essa base numa experiência estável, fiel e acessível.

## Qual é a relação com o RPCS3?

O projeto tem identidade e engenharia próprias. Não é uma cópia do [RPCS3](https://rpcs3.net) nem
apenas uma interface para abrir o jogo no emulador. Ao mesmo tempo, aproveita componentes e
ferramentas existentes, com os respectivos créditos e licenças:

- O **ps3recomp** fornece a base de tradução e o runtime.
- O **renderizador RSX do RPCS3** desenha os gráficos do PS3, integrado por uma ponte adaptada do
  trabalho de Arnaldo Lima.
- O RPCS3 também serve de **referência** para comparar comportamento, imagem e desempenho.
- Algumas etapas de preparação usam ferramentas da instalação do RPCS3 do próprio usuário, como a
  conversão do EBOOT.

Usar o renderizador do RPCS3 não significa rodar o jogo pelo emulador completo. Nesta versão, o código
dos processadores do jogo é recompilado, e só a parte gráfica reaproveita o trabalho existente sobre o
RSX.

Este repositório também guarda um **launcher anterior baseado no RPCS3**. Ele pertence a uma etapa
distinta do projeto e não deve ser confundido com a recompilação nativa. Veja
[docs/GOW3_PS3_PC.md](docs/GOW3_PS3_PC.md).

---

## Onde estamos

**Resumo atualizado em 11/12/2026**, com os testes de desenvolvimento registrados até esta data.

| Área | Estado atual |
|---|---|
| Recompilação PPU | ✔ Todo o executável traduzido e compilado para PC (11.482 funções) |
| Recompilação SPU | ✔ Os programas e módulos de trabalho usados nas cenas testadas funcionam |
| Inicialização | ✔ Abertura, vídeos e menu principal |
| Gráficos | ✔ Ponte com o RSX do RPCS3 como renderizador padrão (Vulkan) |
| Gameplay | ◐ Combate na fase inicial, contra Poseidon |
| Controles | ✔ Entrada de controle funcionando nos testes |
| Saves | ✔ Carregar, salvar manualmente, continuar depois de morrer e reabrir um save conferidos |
| Desempenho | ◐ Cerca de **38–39 quadros reais por segundo** nas cenas de referência de Gaia, com cache de shaders quente (~19 em 01/12) |
| Estabilidade | ◐ Baterias de inicialização e execuções de 20 minutos sem travar; casos raros em observação |
| Campanha completa | ○ Ainda não validada de ponta a ponta |
| Instalação para terceiros | ○ Ainda depende de tornar reproduzíveis etapas e dados gerados localmente |
| Beta público | ○ Ainda não disponível |

Os resultados dependem da cena e das condições de teste. As medições usam o computador de
desenvolvimento, com **Ryzen 9 5950X e Radeon RX 9070 XT**.

### Evolução do desempenho

Quadros reais por segundo na mesma luta da fase inicial (1% low e quadros ≥ 50 ms como definidos em "Como medimos"; "não medido" = medidas anteriores a 09/12, sem os intervalos por quadro):

| Data | Quadros reais/s | 1% low | Quadros ≥ 50 ms | Principal mudança |
|---|---|---|---|---|
| 17/11/2026 | ~13 | não medido | não medido | integração da ponte do RSX e do executor Wws |
| 21/11/2026 | ~15,2 | não medido | não medido | "caminho direto" do GOW3 dentro do job de geometria EDGE |
| 23/11/2026 | ~15,7 | não medido | não medido | mais uma etapa da geometria no caminho direto |
| 25/11/2026 | ~19,2 | não medido | não medido | listas EDGE em até três SPUs |
| 26/11/2026 | ~19,7 | não medido | não medido | registradores do PPU em variáveis locais nas funções mais usadas |
| 02/12/2026 | ~22,3 | não medido | não medido | as cópias de memória do antisserrilhado (MLAA) voltaram a ser feitas |
| 02/12/2026 | ~24,2 | não medido | não medido | RenderJobs e BatchJobList em até dois SPUs; fusão de laços SPU ligada |
| 03/12/2026 | ~27,7 | não medido | não medido | instruções vetoriais AVX2/FMA no código traduzido do PPU |
| 03/12/2026 | ~28,3 | não medido | não medido | sementes dos desvios indiretos SPU que falhavam |
| 03/12/2026 | ~28,9 | não medido | não medido | entrada enxuta do desvio indireto nos jobs SPU |
| 04/12/2026 | ~31 | não medido | não medido | módulo SPU da BatchJobList, que rodava todo no interpretador, traduzido |
| 06/12/2026 | ~33 | não medido | não medido | a instância SPURS secundária ("Little") com dois SPUs em vez de um |
| 06/12/2026 | ~34 | não medido | não medido | operações vetoriais de ponto flutuante do PPU em SSE + RenderJobs em até três SPUs |
| 07/12/2026 | ~34,5 | não medido | não medido | comparações e conversões float do SPU pelas instruções do PC + registradores do PPU em locais em mais funções |
| 07/12/2026 | ~35,5 | não medido | não medido | runtime recompilado com perfil de execução (PGO) |
| | | | | **Protocolo v1.3 a partir de 09/12: outra cena, outro roteiro e outra métrica. Os números abaixo não se comparam com os de cima.** |
| 09/12/2026 | 38,97 | 23,1 | 8 | média de 32 rodadas do A/A (aa3) no benchmark atual: save congelado do combate da horda em Gaia, roteiro com guarda e giro. É a referência do protocolo v1.3, não um ganho |
| | | | | **Protocolo v1.4 a partir de 10/12: janela inteira do combate (0 a 120 s, sem descarte), cache de shaders quente e dois cenários. Os números abaixo não se comparam com os de cima.** |
| 10/12/2026 | 38,06 | 16,0 | 20,5 | horda de Gaia, cache quente: média de 15 rodadas da série cc1. Referência do protocolo v1.4, não um ganho |
| 10/12/2026 | 38,27 | 23,7 | 5,4 | início de Gaia em Novo Jogo (dificuldade God), cache quente: média de 15 rodadas da série cc1. Referência do cenário, não um ganho |
| 10/12/2026 | 38,83 | 23,6 | 5,8 | início de Gaia em Novo Jogo na dificuldade Titan (a mais alta disponível), cache quente: média das 32 rodadas do A/A aa5t. Foi o cenário principal do Gaia de 10 a 11/12; como o peso ficou igual ao do God dentro da resolução, desde 11/12 o principal volta a ser o God (linha acima). Referência, não um ganho |

### Sobre os números de FPS

Em 11/11 descobrimos que o contador antigo do renderizador *live draw* contava cada quadro duas vezes.
Por isso, alguns registros históricos mostram ~19-20 FPS quando o valor real era próximo de 10.

As medições atuais usam contadores de quadros reais. Os ~35 FPS de hoje não devem ser confundidos com
aqueles números antigos.

A medição anterior do RPCS3 na cena de referência deu ~22 FPS. Essa comparação precisa ser repetida
nas mesmas condições sempre que for usada para avaliar uma versão nova.

**Como medimos desde 10/12/2026 (protocolo v1.4).** Muda em relação à v1.3, descrita logo abaixo:
- **Dois cenários**, alternados a cada par e analisados separadamente (nunca comparados entre si):
  - a horda de Gaia, do save congelado;
  - o início de Gaia num Novo Jogo na dificuldade God, de um caminho reproduzível pelo menu (de 10 a 11/12 foi
    usada a Titan, que pesou igual).
  Desde 11/12 a rodada da horda dura 170 s (a janela termina por volta dos 159 s) e a do Gaia, 200 s; uma janela
  cortada torna o par inválido.
  Uma mudança só conta como ganho se ganhar nos dois, ou com explicação de por que ganhou em um.
- **Janela:** do início dos ataques até 120 s depois, sem descartar os primeiros segundos, que são os mais pesados.
  No início de Gaia, a fala do Kratos e os primeiros 30 s do combate também são relatados à parte.
- **Cache de shaders quente:** cada rodada, dos dois lados, começa de uma cópia congelada do cache (conferida por
  hash). O cache frio é medido à parte, como "primeira partida". Os caches do driver de vídeo e do Windows não são
  zerados entre rodadas; a alternância ABBA equilibra os dois lados.
- **Toda tabela informa:** o estado do cache, a média, o 1% low, o p99 e o total de quadros ≥ 50 ms.
- Uma diferença entre protocolos nunca é apresentada como ganho.

**Como medimos de 09/12 a 10/12/2026 (protocolo v1.3).**
- **Cena:** o benchmark principal é o combate com dezenas de mortos-vivos em Gaia, carregado sempre da mesma cópia
  congelada do save, com roteiro de guarda, ataques e giro do analógico, sem mexer em vida, dano ou lógica.
- **Fonte dos números:** cada número sai dos intervalos entre os quadros reais apresentados, um por flip do jogo,
  medidos com o relógio de alta resolução.
- **FPS médio** = número de intervalos / soma dos intervalos.
- **1% low** = 1000 / média, em ms, do 1% de intervalos mais lentos. É mais exigente que o "1000 / p99" usado por
  outros projetos.
- **Também reportados:**
  - mediana, desvio padrão, p99 e maior intervalo;
  - número de quadros de 50 ms ou mais (travadinhas visíveis);
  - quadros e duração da amostra.
- **Amostra:**
  - começa depois do aquecimento: no mínimo 10 s de combate, e 5 s sem nenhum shader compilando;
  - termina 120 s depois do início do combate, ou na morte do Kratos;
  - travadinhas dentro da amostra contam.
- **Resultados anteriores a 09/12:** não têm esses dados. Nas tabelas, o 1% low deles aparece como "não medido".

### Publicado e local

O ramo `native-recomp` contém as ferramentas, o código de integração, os patches do ps3recomp e os
registros do desenvolvimento.

Parte do desempenho alcançado no computador de desenvolvimento depende de arquivos gerados localmente
a partir da cópia do jogo: as sementes dos módulos de job, as constantes do executor Wws, os ganchos
nativos do EDGE, a especificação do `--spu-pic`, a lista de funções do PPU e o perfil do PGO. Esses
arquivos não são distribuídos.

Sem esses dados, a instalação limpa roda, mas a ~1 quadro por segundo. Desde 02/12, passos opcionais
do build (`sementes`, `executor` e `ciclos`) geram a maior parte deles no computador do usuário: no
teste, a instalação limpa foi de ~1,9 para ~19 quadros reais por segundo, e os ganhos seguintes
(sementes dos desvios que falhavam, fusão de laços) também se reproduzem por esses passos. O perfil do
PGO também pode ser gerado pelo usuário. **Ainda falta gerar os ganchos nativos do EDGE, a especificação do
`--spu-pic` e a lista de funções do PPU**, e o conjunto ainda não foi conferido de ponta a ponta numa
máquina de terceiros.

---

## Avanços recentes

### Antisserrilhado (MLAA) e o quadro (02–03/12)

O quadro do jogo só avança quando as cinco tarefas do MLAA, o antisserrilhado feito nos SPUs, liberam
um sinal para a geometria e para o RSX. Descobrimos que **todas as cópias de memória dessas tarefas
eram descartadas**: o runtime tratava como inexistentes as páginas que o RSX protege, e cada cópia
pagava uma chamada cara ao Windows sem transferir nada. Corrigido, o jogo foi de ~18,6 para
**~22,3 FPS reais** e o MLAA passou a ser aplicado de verdade na imagem.

Na sequência entraram, cada um medido em pares alternados e validado com 30 inicializações, uma
execução de 20 minutos e os saves: RenderJobs e BatchJobList em até dois SPUs (+1,3), a fusão de laços
SPU (+0,6), instruções AVX2/FMA no PPU, bit a bit iguais às originais (+2,9), sementes dos desvios
que falhavam (+0,7) e uma entrada enxuta para os desvios indiretos dos jobs SPU (+0,6). Total:
**~18,6 → ~28,9 FPS reais em dois dias**.

Em 04/12 apareceu a causa de a `BatchJobList` rodar quase toda no interpretador SPU: o job copia um
pequeno módulo de código (1,5 KB, guardado no executável) para um endereço diferente da memória local a cada
vez, e nenhuma tradução feita para um endereço fixo casava com ele. Uma ferramenta nova traduz esse tipo de
módulo com o endereço como parâmetro e o reconhece pelo conteúdo. Ganho de **+2,2 a +3,1 FPS reais** em pares
alternados (~28,3 → ~31), com as mesmas validações.

Em 06/12, uma sonda na espera do processador principal mostrou o que o segurava antes de publicar a
`ModelServerPrep`: um lote de jobs da instância SPURS secundária ("Little"), que o jogo cria com um SPU só,
dividido entre duas listas. Com dois SPUs nessa instância (cada lista continua num SPU por vez) a espera some
e o jogo foi de ~31 para **~33 FPS reais** (+1,96 em pares alternados, 7 de 7), com 51 inicializações,
20 minutos, imagem e saves conferidos. Na mesma noite, com essa espera fora do caminho, três elos passaram a
chegar juntos (a lógica do processador principal, a `RenderJobs` e esse lote): operações vetoriais de ponto
flutuante do PPU feitas quatro de uma vez em SSE, com resultado bit a bit igual, mais a `RenderJobs` em até três
SPUs, levaram a **~34 FPS reais** (+0,86 em 16 pares; cada uma sozinha não movia o quadro).

Em 07/12 entraram mais dois ganhos, cada um medido em 16 pares e com as mesmas validações: comparações e
conversões de ponto flutuante do SPU feitas pelas instruções do PC, junto com registradores do PPU em variáveis
locais em 337 funções (+0,6), e o runtime compilado com perfil de execução, PGO (+1,1). O jogo chegou a
**~35,5 FPS reais**.

A tentativa de dividir a `ModelServerPrep` entre dois SPUs chegou a 32 FPS, mas deixou a imagem
errada, porque cada job dessa lista depende do anterior. Foi descartada.

### Execução paralela dos jobs EDGE

As listas EDGE, a geometria do jogo calculada nos SPUs, passaram a usar até três SPUs ao mesmo tempo.

Em dez pares de testes alternados, o resultado foi de ~14,9 para **~19,2 FPS reais**, um ganho médio
de **4,2 FPS**.

A investigação também achou e corrigiu uma condição de corrida na inicialização dos núcleos nativos
locais, que corrompia o estado quando duas SPUs os usavam ao mesmo tempo.

### Registradores PPU em variáveis locais

Um passe novo mantém registradores do PPU em variáveis locais dentro das funções traduzidas, em vez de
ler e gravar a estrutura de contexto a cada instrução. Uma ferramenta própria confere cada função
transformada contra a original, a partir dos mesmos estados.

Aplicado às 58 funções mais usadas, deu um ganho médio de ~0,5 FPS em oito pares de testes; desde 07/12
são 337 funções. A
ferramenta e os testes estão publicados; a lista de funções usada no jogo fica local.

### Caminho direto da geometria

Parte do job EDGE passou a ser feita por código nativo escrito para o GOW3, conferido byte a byte
contra o job original em 63.819 de 63.819 casos: -7,2% no tempo de cada job.

### Fusão de laços SPU

Uma ferramenta experimental passou a reunir, dentro de uma mesma função, laços que antes atravessavam
várias funções traduzidas. Nas capturas comparadas não houve diferença nos resultados, e alguns jobs
ficaram bem mais rápidos. Em 01/12 o ganho no jogo não se confirmou; depois da correção do MLAA, em
02/12, passou a render **+0,6 FPS reais** e foi ligada. O passo `ciclos` do build gera as
especificações da fusão no computador do usuário.

### Saves

Carregar o autosave, salvar manualmente, continuar depois de morrer e reabrir o jogo funcionam. A
lista de saves segue a ordem pedida pelo jogo, e a hora do sistema no Windows foi corrigida: antes, os
saves novos recebiam nomes com data errada.

### Sincronização e gráficos

Houve correções na comunicação entre SPUs e RSX, na publicação dos comandos da FIFO e na coerência das
operações de memória. A mais importante: os comandos gráficos que os SPUs gravam passaram a ser
publicados na mesma ordem que o hardware do PS3 garante. Antes, o RSX às vezes lia uma linha de
comandos pela metade.

Cada correção foi acompanhada de diagnósticos e testes repetidos. Problemas raros continuam
monitorados, porque uma sequência sem falhas não prova que todos os casos foram resolvidos.

---

## Em que estamos trabalhando agora

O foco continua no **caminho crítico de cada quadro** (~26 ms hoje, a ~38,5 FPS; a meta de 60 pede ~17 ms).

Em 07/12, desacelerar de propósito cada lista de jobs, uma por vez, mostrou que a geometria **EDGE** e a cadeia
serial da `ModelServerPrep` são as listas de SPU que mais pesam no quadro.

Em 10 e 11/12 olhamos o **trecho mais pesado** que medimos: os primeiros 30 s do combate no início de Gaia, cerca de
36 q/s contra ~39 no resto da luta.
- Ali o limite é a **thread principal do PPU**: com 3 ms a mais por quadro nela, esses 30 s caem de 35,8 para 32,6 q/s,
  a queda inteira de um caminho crítico.
- O que cresce nesse trecho são **três funções do jogo** traduzidas, de ~0,45 para ~2,1 ms por quadro, quase toda a
  diferença. Duas delas parecem um teste de colisão por triângulo.
- Shaders, a lista de jobs da wid 6 e a permutação de bytes do VMX (`vperm`) foram descartados como causa.

O próximo passo é entender o custo dessas três funções. Cada mudança continua sendo confirmada no jogo, em pares
alternados.

Também está em observação uma travada rara na inicialização (cerca de uma em centenas), da mesma
família já registrada em 17/11, sem relação demonstrada com as mudanças recentes.

Também estão na fila:

- corrigir e ampliar a validação automática no Windows;
- manter a documentação atualizada junto com o código;
- gerar no computador do usuário os dados locais que faltam (ganchos do EDGE, `--spu-pic` e lista de funções do PPU);
- comparar com o RPCS3 uma sombra de borda reta vista no chão em algumas capturas;
- validar a progressão por outras áreas e situações do jogo;
- ampliar os testes de controles, saves, imagem e estabilidade;
- preparar uma instalação e execução adequadas para outras pessoas.

---

## A trajetória até aqui

| Quando | Marco |
|---|---|
| Outubro de 2026 | Launcher sobre o RPCS3; auditoria do ps3recomp; analisador com teste diferencial contra o PowerPC original e captura de estados reais do jogo |
| 28/10 | O jogo inteiro traduzido e compilado num executável de PC |
| 29/10 | Primeira imagem: logo da Santa Monica, abertura com legendas em português e menu principal |
| 29/10 (noite) | A fase do Poseidon na tela, com o Kratos em combate |
| Novembro | Gravação e reprodução de jobs SPU; ponte do RSX do RPCS3; executor Wws próprio; correção do desync da FIFO; saves |
| Final de novembro | Paralelismo das listas EDGE e otimizações conferidas: de ~10 para ~19,7 quadros reais por segundo |

Os detalhes de cada passo, com as medidas e os experimentos descartados, estão em
[native/game/HISTORICO.md](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/game/HISTORICO.md).

---

## Nosso objetivo

Queremos preservar a experiência original e construir uma base que permita evoluir no PC.

### Primeiro: fidelidade e funcionamento

- Lógica do jogo correta.
- Imagem fiel nas áreas testadas.
- Controles confiáveis.
- Vídeos e áudio funcionando corretamente.
- Saves e checkpoints preservados.
- Progressão validada ao longo da campanha.
- Instalação reproduzível fora do computador de desenvolvimento.

### Depois: desempenho e recursos modernos

A meta de desempenho é avançar para **30, 45 e 60 FPS reais**, conforme a engenharia e os testes
permitirem.

A visão de longo prazo inclui resoluções maiores, opções gráficas e de controle, outras proporções de
tela e melhorias de uso no Windows.

**Esses itens são objetivos, não recursos já entregues.** Cada melhoria precisa respeitar o
comportamento do jogo. Aumentar a taxa de quadros, por exemplo, exige verificar física, animações,
scripts e temporização.

O sonho é levar essa base aos demais God of War do PS3. Neste momento, porém, **o título
efetivamente em desenvolvimento e teste é o God of War III**.

---

## Como funciona

```
Cópia do jogo do usuário (EBOOT.BIN cifrado)
        │  RPCS3 do próprio usuário: rpcs3 --no-gui --decrypt  (o projeto não contém chaves)
        ▼
EBOOT.ELF (PowerPC 64) ─ versão conferida por SHA-256: BCES00510 01.00
        │
        ├─► Analisador (native/analyzer)
        │     funções, importações do firmware, programas SPU; cada função traduzida é
        │     comparada com o PowerPC original (Unicorn) em estados sintéticos e reais
        │
        └─► Build do jogo (native/game/gow3_build.py)
              tradução do PPU e dos SPUs ─► runtime do ps3recomp com os patches do projeto
              (SPURS, executor Wws, GCM, ponte do RSX do RPCS3) ─► GOW3Native.exe
```

Tudo acontece no computador do usuário, com os arquivos dele.

---

## Como verificamos as mudanças

O projeto usa vários níveis de validação:

- **Testes diferenciais:** comparação entre implementações a partir dos mesmos estados iniciais.
- **Captura e reprodução de jobs SPU:** comparação das transferências e dos resultados de cada
  execução.
- **Modo de conferência:** a implementação candidata roda ao lado da referência e é comparada com ela.
- **Testes A/B alternados:** base e variante em condições equivalentes, com A/A para medir o ruído.
- **Testes de inicialização e de longa duração.**
- **Conferência de saves e capturas de imagem.**
- **Compilação em ambiente limpo.**

Cada resultado vale para os casos efetivamente testados. Compilar não prova que o jogo inteiro
funciona, e a ausência de diferenças numa captura não substitui a validação de outras cenas.

Os experimentos neutros ou incorretos ficam registrados, para não repetir trabalho e para entender os
limites de cada abordagem.

---

## Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| [`native/game/`](https://github.com/celsomatosjunior/GOWPS3/tree/native-recomp/native/game/) | Orquestrador de build, integração do GOW3, executor Wws, ponte do RSX e diagnósticos |
| [`native/analyzer/`](https://github.com/celsomatosjunior/GOWPS3/tree/native-recomp/native/analyzer/) | Analisador do executável e ferramentas de comparação |
| [`native/ppu_diff/`](https://github.com/celsomatosjunior/GOWPS3/tree/native-recomp/native/ppu_diff/) | Corpus sintético e testes diferenciais PowerPC |
| [`native/tools/`](https://github.com/celsomatosjunior/GOWPS3/tree/native-recomp/native/tools/) | Ferramentas de análise, preparação e verificação |
| [`native/docs/`](https://github.com/celsomatosjunior/GOWPS3/tree/native-recomp/native/docs/) | Auditorias, pesquisas, comparação com o ps3kit e origem dos componentes |
| [`native/ps3recomp-*.patch`](https://github.com/celsomatosjunior/GOWPS3/tree/native-recomp/native) | Alterações aplicadas sobre a base fixada do ps3recomp |
| [`app/`](app/), [`cmake/`](cmake/), [`packaging/`](packaging/), [`tools/`](tools/) | Launcher anterior baseado no RPCS3 |
| [`docs/`](docs/) | Documentação do launcher anterior |
| [`.github/workflows/`](.github/workflows/) | Compilação, testes e verificação dos arquivos publicados (os da recompilação estão no ramo `native-recomp`) |

### Ramos

- **`native-recomp`:** o trabalho de recompilação nativa.
- **`main`:** a etapa anterior do projeto, o launcher sobre o RPCS3.
- **`ci-logs`:** relatórios publicados pelas execuções de integração contínua.

Para acompanhar o port recompilado, use o ramo **`native-recomp`**.

---

## Como acompanhar ou compilar

O projeto ainda é voltado ao desenvolvimento. Não há um pacote beta do jogo recompilado pronto para
uso geral.

Comece pelos documentos:

- [Instalação, comandos e problemas conhecidos](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/game/LEIA-ME.md)
- [Histórico técnico e resultados dos experimentos](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/game/HISTORICO.md)
- [Origem dos componentes de terceiros](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ORIGEM_COMPONENTES.md)
- [Visão geral da pasta native](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/README.md)
- [Analisador](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/analyzer/README.md)

A base do ps3recomp está fixada em [native/PS3RECOMP_COMMIT.txt](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/PS3RECOMP_COMMIT.txt).

A preparação exige a cópia do jogo e o firmware do próprio usuário, além das ferramentas de
compilação indicadas no guia.

> [!NOTE]
> Algumas etapas e otimizações ainda dependem de arquivos locais. Leia as limitações antes de tentar
> reproduzir os resultados.

---

## Arquivos do jogo e dados do usuário

Este repositório não distribui:

- arquivos comerciais dos jogos;
- firmware do PlayStation 3;
- chaves;
- saves pessoais;
- executáveis ou fontes gerados a partir do código do jogo.

A tradução e a preparação desses dados acontecem no computador do usuário, com os arquivos dele.

O verificador [`check_no_game_data.py`](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/tools/check_no_game_data.py) roda a cada envio e ajuda a
impedir a publicação acidental de arquivos proibidos pelas regras do projeto. Ele é uma proteção a
mais e não substitui a revisão do que é enviado.

---

## Créditos e agradecimentos

Este trabalho só é possível graças a ferramentas abertas, a pesquisas e à colaboração de outras
pessoas.

- **[ps3recomp](https://github.com/sp00nznet/ps3recomp)**: base de recompilação, runtime e ferramentas.
- **Arnaldo Lima**: parceria, contribuições, compartilhamento autorizado de código e referências dos
  projetos `ps3kit` e `ascension-native`.
- **[God of War: Ascension para PC](https://github.com/arnaldolima1/gow-ascension-pc)**: referência
  importante para o desenvolvimento.
- **[RPCS3](https://github.com/RPCS3/rpcs3)**: o renderizador RSX reaproveitado pela ponte, as
  ferramentas e a referência de comportamento.
- **[Unicorn](https://www.unicorn-engine.org/) e [QEMU](https://www.qemu.org/)**: execução de referência
  nos testes.
- **[SpartanPort](https://github.com/FelipePrado0/SpartanPort)**, de Felipe Prado: referência de
  arquitetura e de experiência de uso.
- **Os colaboradores e autores das demais dependências**, identificados nos arquivos e no
  [inventário de componentes](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ORIGEM_COMPONENTES.md).

Desenvolvimento auxiliado pelo **Claude, da Anthropic**, sob direção e acompanhamento do autor do
projeto.

A autorização de uso e publicação dos componentes do Arnaldo incorporados ao GOW3 não inclui
republicar o `ps3kit` original completo como espelho. Autoria, créditos e licenças são preservados.

---

## Licença e aviso

O código deste repositório é distribuído sob **GPL-2.0-only**, conforme o arquivo [LICENSE](LICENSE),
respeitadas as licenças e os avisos dos componentes de terceiros.

A licença do projeto não abrange os jogos, o firmware nem outros conteúdos dos respectivos titulares.

Este é um projeto independente de fã, sem vínculo, patrocínio ou aprovação da Sony Interactive
Entertainment ou do Santa Monica Studio.

**God of War e suas marcas pertencem aos respectivos titulares.**
