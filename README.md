# God of War: recompilação nativa do PS3 para PC

Projeto independente de fã, idealizado e conduzido pelo **Dr. Celso Matos Junior**, com desenvolvimento auxiliado
por inteligência artificial e contribuições da comunidade.

O projeto nasce de um sonho: trazer os **God of War do PlayStation 3 para execução nativa no PC**, preservando os
jogos e, aos poucos, aproveitando os recursos dos computadores atuais. O trabalho começou pelo **God of War III**.

> [!WARNING]
> **Em desenvolvimento experimental.** Abertura, menus, combate e saves já funcionam no GOW3 recompilado, nas áreas
> testadas. Ainda não existe uma versão beta para jogar do início ao fim.

> [!IMPORTANT]
> **Nenhum arquivo do jogo, firmware ou chave está neste repositório.** Cada pessoa usa a própria cópia do jogo.
> Projeto sem vínculo com a Sony Interactive Entertainment ou o Santa Monica Studio.

## Onde estamos (23/12/2026)

| Área | Estado |
|---|---|
| Tradução do PPU | ✔ todo o executável (11.482 funções) |
| Tradução dos SPUs | ✔ os programas e módulos de job usados nas cenas testadas |
| Abertura, vídeos e menu | ✔ |
| Gráficos | ✔ ponte com o RSX do RPCS3 (Vulkan) |
| Jogo | ◐ testado no início de Gaia e no combate da horda; um save do RPCS3 abre a Tumba de Ares |
| Saves | ✔ carregar, salvar, continuar depois de morrer e reabrir |
| Desempenho | ◐ ~39,5–39,9 quadros reais por segundo nos dois benchmarks de Gaia, no computador de desenvolvimento (23/12) |
| Progressão contínua pela campanha | ○ não testada |
| Instalação a partir do repositório | ◐ compila e roda; ainda não alcança o desempenho do desenvolvimento |
| Beta público | ○ não disponível |

**Atenção:** os ~39–40 quadros por segundo foram medidos no computador de desenvolvimento (Ryzen 9 5950X e Radeon
RX 9070 XT), com dados que hoje só são gerados lá. Quem compila a partir deste repositório ainda não chega a esse
número: o último teste de instalação limpa (02/12/2026, outro protocolo, uma só máquina) chegou a ~19. O que falta
está em [Reprodutibilidade](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/REPRODUTIBILIDADE.md).

**Em que estamos trabalhando agora (23/12/2026):** a sincronização entre o PPU e o renderizador (RSX). Medimos onde
vai o tempo quando o jogo lê de volta as imagens que a GPU desenhou: a cópia em si custa quase nada; o custo era a
GPU receber o passe inteiro de uma vez e a leitura ter de esperar. Agora os comandos vão para a GPU a cada 250
desenhos (`PS3_RSX_SUBMIT_DRAWS`, `=0` volta ao antigo): no A/B oficial, +0,9 q/s na horda e +1,3 q/s no início de
Gaia, p99 menor nos dois e 29% menos quadros ≥ 50 ms em Gaia. Em seguida: os travamentos de 10–40 ms na chegada de
inimigos, causados pelo mapeamento repetido da memória de vídeo a cada textura nova (candidato em validação,
desligado por padrão), e uma travada rara na abertura (label 0x51), que vira frente própria.

Números, componentes ligados, experimentos em andamento e problemas abertos: [Estado atual](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ESTADO_ATUAL.md).

## O que estamos construindo

O PlayStation 3 usa o processador Cell: um núcleo principal PowerPC, o **PPU**, e processadores auxiliares, os
**SPUs**. O projeto traduz esse código para C/C++, que é compilado para Windows x64, sobre o
[ps3recomp](https://github.com/sp00nznet/ps3recomp).

Isso exige muito mais do que gerar um executável. É preciso reproduzir os serviços do sistema que o jogo usa, o
gerenciamento de tarefas dos SPUs (SPURS e os jobs Wws/EDGE), a memória e a sincronização entre os processadores, os
controles, os vídeos, os saves e a comunicação com o renderizador.

Como tudo isso se encaixa: [Arquitetura](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ARQUITETURA.md).

## Qual é a relação com o RPCS3?

O projeto tem engenharia própria e não é uma interface para abrir o jogo no emulador. O código dos processadores do
jogo roda **recompilado**. Do [RPCS3](https://rpcs3.net) vêm:

- o **renderizador RSX**, ligado por uma ponte adaptada do trabalho de Arnaldo Lima;
- a **referência** de comportamento, imagem e desempenho;
- na instalação do usuário, a **conversão do EBOOT** e de bibliotecas do firmware dele.

O ramo `main` deste repositório guarda uma etapa anterior: um launcher que roda o jogo no RPCS3. Ele não é a
recompilação nativa; só este README é espelhado nele. Veja [docs/GOW3_PS3_PC.md](docs/GOW3_PS3_PC.md).

## A trajetória até aqui

| Quando | Marco |
|---|---|
| Outubro de 2026 | Launcher sobre o RPCS3; auditoria do ps3recomp; analisador com teste diferencial contra o PowerPC original |
| 28/10/2026 | O jogo inteiro traduzido e compilado num executável de PC; primeira execução |
| 29/10/2026 | Logo, abertura com a narração em português, menu e a primeira fase na tela |
| 11/11/2026 | Descoberta de que o contador do renderizador antigo contava cada quadro duas vezes: eram ~10 quadros reais por segundo |
| Novembro de 2026 | Ponte do RSX do RPCS3, executor Wws próprio, núcleos EDGE nativos, correções de sincronização, saves |
| 17/11 → 08/12/2026 | De ~13 para ~35,7 quadros reais por segundo na luta de referência da época |
| 09–11/12/2026 | Benchmark novo e congelado, com dois cenários de Gaia: ~38–39 quadros reais por segundo (outro protocolo; não se compara com a linha de cima) |
| 17/12/2026 | Executor nativo do ModelServerPrep (wid 4): +0,53 q/s na horda (t 2,99) e +0,65 no início de Gaia; ~39,2 quadros reais por segundo nos dois cenários |
| 23/12/2026 | Comandos enviados à GPU a cada 250 desenhos: +0,9 q/s na horda (t 2,01) e +1,3 no início de Gaia (t 3,42), p99 menor nos dois; ~39,5–39,9 quadros reais por segundo |

Cada passo, com as medidas e os experimentos descartados: [Histórico](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/game/HISTORICO.md). A evolução por
protocolo: [Medições](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/MEDICOES.md).

## Nosso objetivo

**Primeiro, fidelidade e funcionamento:** lógica correta, imagem fiel, controles confiáveis, vídeos e áudio, saves e
checkpoints preservados, progressão validada em toda a campanha e instalação reproduzível fora do computador de
desenvolvimento.

**Depois, desempenho e recursos modernos:** 30, 45 e 60 quadros reais por segundo; mais tarde, resoluções maiores,
opções gráficas e de controle e outras proporções de tela. Esses itens são objetivos, não recursos entregues. Subir a
taxa de quadros, por exemplo, exige conferir física, animações e tempo do jogo.

O sonho é levar essa base aos demais God of War do PS3. Hoje, o título em desenvolvimento é o God of War III.

## Como verificamos

Cada mudança passa por testes diferenciais, reprodução de jobs SPU gravados, modo de conferência ("sombra"), A/B no
jogo em pares alternados com critério fixado antes, testes longos e conferência de saves e de imagem. Compilar não é
funcionar; um resultado vale só para o que foi testado; e "nenhuma diferença detectada" não prova igualdade.
Detalhes: [Medições](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/MEDICOES.md) e [Validação](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/VALIDACAO.md).

## Documentação

| Documento | Para quê |
|---|---|
| [Estado atual](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ESTADO_ATUAL.md) | versão funcional, números, o que está ligado, problemas abertos |
| [Instalação e uso](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/game/LEIA-ME.md) | compilar e rodar |
| [Reprodutibilidade](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/REPRODUTIBILIDADE.md) | o que é publicado, o que é gerado no PC do usuário e o que falta |
| [Arquitetura](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ARQUITETURA.md) | como o sistema funciona |
| [Medições](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/MEDICOES.md) | como medimos e decidimos |
| [Validação](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/VALIDACAO.md) | o que foi testado e o que falta |
| [Histórico](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/game/HISTORICO.md) | o diário do projeto |
| [Origem dos componentes](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ORIGEM_COMPONENTES.md) | código de terceiros e licenças |
| [Pasta `native`](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/README.md) | índice da recompilação nativa |

### Ramos

- **`native-recomp`:** o trabalho de recompilação nativa.
- **`main`:** o launcher anterior sobre o RPCS3; só este README é espelhado nele.
- **`ci-logs`:** relatórios da integração contínua.

## Arquivos do jogo e dados do usuário

Este repositório não distribui arquivos do jogo, firmware, chaves, saves, nem executáveis ou fontes gerados a partir
do código do jogo. Tudo isso é preparado no computador do usuário, com os arquivos dele. O verificador
[`check_no_game_data.py`](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/tools/check_no_game_data.py) roda a cada envio e ajuda a impedir uma publicação
acidental; ele não substitui a revisão do que é enviado.

## Créditos e agradecimentos

Este trabalho só é possível graças a ferramentas abertas, a pesquisas e à colaboração de outras pessoas.

- **[ps3recomp](https://github.com/sp00nznet/ps3recomp)**: base de recompilação, runtime e ferramentas.
- **Arnaldo Lima**: parceria, contribuições, compartilhamento autorizado de código e referências dos projetos
  `ps3kit` e `ascension-native`.
- **[God of War: Ascension para PC](https://github.com/arnaldolima1/gow-ascension-pc)**: referência importante para o
  desenvolvimento.
- **[RPCS3](https://github.com/RPCS3/rpcs3)**: o renderizador RSX reaproveitado pela ponte, as ferramentas e a
  referência de comportamento.
- **[Unicorn](https://www.unicorn-engine.org/) e [QEMU](https://www.qemu.org/)**: execução de referência nos testes.
- **[SpartanPort](https://github.com/FelipePrado0/SpartanPort)**, de Felipe Prado: referência de arquitetura e de
  experiência de uso.
- **Os colaboradores e autores das demais dependências**, identificados nos arquivos e no
  [inventário de componentes](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ORIGEM_COMPONENTES.md).

Desenvolvimento auxiliado pelo **Claude, da Anthropic**, sob direção e acompanhamento do autor do projeto.

A autorização de uso e publicação dos componentes do Arnaldo incorporados ao GOW3 não inclui republicar o `ps3kit`
original completo como espelho. Autoria, créditos e licenças são preservados.

## Licença e aviso

O código deste repositório é distribuído sob **GPL-2.0-only**, conforme o arquivo [LICENSE](LICENSE), respeitadas as
licenças e os avisos dos componentes de terceiros. Um executável que liga a ponte do RSX é GPL-2.0 (ver
[Origem dos componentes](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ORIGEM_COMPONENTES.md)).

A licença do projeto não abrange os jogos, o firmware nem outros conteúdos dos respectivos titulares.

Este é um projeto independente de fã, sem vínculo, patrocínio ou aprovação da Sony Interactive Entertainment ou do
Santa Monica Studio. **God of War e suas marcas pertencem aos respectivos titulares.**
