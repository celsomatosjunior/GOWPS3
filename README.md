# God of War: recompilação nativa do PS3 para PC

Projeto independente de fã, idealizado e conduzido pelo **Dr. Celso Matos Junior**, com desenvolvimento auxiliado
por inteligência artificial e contribuições da comunidade.

O projeto nasce de um sonho: trazer os **God of War do PlayStation 3 para execução nativa no PC**, preservando os
jogos e, aos poucos, aproveitando os recursos dos computadores atuais. O trabalho começou pelo **God of War III**.

> [!WARNING]
> **Em desenvolvimento experimental.** Abertura, menus, combate e saves já funcionam no GOW3 recompilado, nas áreas
> testadas. Ainda não existe uma versão beta para jogar do início ao fim.

> [!NOTE]
> Este é o ramo `main`, que guarda o launcher anterior. **O trabalho de recompilação nativa está no
> ramo [`native-recomp`](https://github.com/celsomatosjunior/GOWPS3/tree/native-recomp).**

> [!IMPORTANT]
> **Nenhum arquivo do jogo, firmware ou chave está neste repositório.** Cada pessoa usa a própria cópia do jogo.
> Projeto sem vínculo com a Sony Interactive Entertainment ou o Santa Monica Studio.

## Onde estamos (11/12/2026)

| Área | Estado |
|---|---|
| Tradução do PPU | ✔ todo o executável (11.482 funções) |
| Tradução dos SPUs | ✔ os programas e módulos de job usados nas cenas testadas |
| Abertura, vídeos e menu | ✔ |
| Gráficos | ✔ ponte com o RSX do RPCS3 (Vulkan) |
| Jogo | ◐ testado no início de Gaia e no combate da horda; um save do RPCS3 abre a Tumba de Ares |
| Saves | ✔ carregar, salvar, continuar depois de morrer e reabrir |
| Desempenho | ◐ ~38–39 quadros reais por segundo nos dois benchmarks de Gaia, no computador de desenvolvimento |
| Progressão contínua pela campanha | ○ não testada |
| Instalação a partir do repositório | ◐ compila e roda; ainda não alcança o desempenho do desenvolvimento |
| Beta público | ○ não disponível |

**Atenção:** os ~38–39 quadros por segundo foram medidos no computador de desenvolvimento (Ryzen 9 5950X e Radeon
RX 9070 XT), com dados que hoje só são gerados lá. Quem compila a partir deste repositório ainda não chega a esse
número. O que uma instalação limpa alcançou, e o que falta, está em
[Reprodutibilidade](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/REPRODUTIBILIDADE.md).

Números, componentes ligados e problemas abertos: [Estado atual](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ESTADO_ATUAL.md).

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
recompilação nativa. Veja [docs/GOW3_PS3_PC.md](docs/GOW3_PS3_PC.md).

## A trajetória até aqui

| Quando | Marco |
|---|---|
| Outubro de 2026 | Launcher sobre o RPCS3; auditoria do ps3recomp; analisador com teste diferencial contra o PowerPC original |
| 28/10 | O jogo inteiro traduzido e compilado num executável de PC |
| 29/10 | Logo, abertura com legendas em português, menu e a primeira fase na tela |
| 11/11 | Descoberta de que o contador do renderizador antigo contava cada quadro duas vezes: eram ~10 quadros reais por segundo |
| Novembro | Ponte do RSX do RPCS3, executor Wws próprio, núcleos EDGE nativos, correções de sincronização, saves |
| 17/11 → 08/12 | De ~13 para ~35,5 quadros reais por segundo na luta de referência da época |
| 09–11/12 | Benchmark novo e congelado, com dois cenários de Gaia: ~38–39 quadros reais por segundo (outro protocolo; não se compara com a linha de cima) |

Cada passo, com as medidas e os experimentos descartados: [Histórico](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/game/HISTORICO.md).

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
| [Pasta native](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/README.md) | índice da recompilação nativa |

### Ramos

- **`native-recomp`:** o trabalho de recompilação nativa.
- **`main`:** o launcher anterior sobre o RPCS3 (este README é espelhado nele).
- **`ci-logs`:** relatórios da integração contínua.

## Arquivos do jogo e dados do usuário

Este repositório não distribui arquivos do jogo, firmware, chaves, saves, nem executáveis ou fontes gerados a partir
do código do jogo. Tudo isso é preparado no computador do usuário, com os arquivos dele. O verificador
[`check_no_game_data.py`](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/tools/check_no_game_data.py) roda a cada envio e ajuda a impedir uma publicação
acidental; ele não substitui a revisão do que é enviado.

## Créditos

- **[ps3recomp](https://github.com/sp00nznet/ps3recomp)**: base de recompilação, runtime e ferramentas.
- **Arnaldo Lima**: parceria, contribuições e código compartilhado com autorização (`ps3kit`, `ascension-native`).
- **[God of War: Ascension para PC](https://github.com/arnaldolima1/gow-ascension-pc)**: referência importante.
- **[RPCS3](https://github.com/RPCS3/rpcs3)**: o renderizador RSX da ponte e a referência de comportamento.
- **[Unicorn](https://www.unicorn-engine.org/) e [QEMU](https://www.qemu.org/)**: execução de referência nos testes.
- **[SpartanPort](https://github.com/FelipePrado0/SpartanPort)**, de Felipe Prado: referência de arquitetura e de
  experiência de uso.
- Os autores das demais dependências, no [inventário de componentes](https://github.com/celsomatosjunior/GOWPS3/blob/native-recomp/native/docs/ORIGEM_COMPONENTES.md) e em
  [CREDITS.md](CREDITS.md).

Desenvolvimento auxiliado pelo **Claude, da Anthropic**, sob direção e acompanhamento do autor do projeto.

A autorização de uso e publicação dos componentes do Arnaldo incorporados ao GOW3 não inclui republicar o `ps3kit`
original completo como espelho.

## Licença e aviso

O código deste repositório é distribuído sob **GPL-2.0-only** ([LICENSE](LICENSE)), respeitadas as licenças dos
componentes de terceiros. A licença não abrange os jogos, o firmware nem outros conteúdos dos respectivos titulares.

Projeto independente de fã, sem vínculo, patrocínio ou aprovação da Sony Interactive Entertainment ou do Santa
Monica Studio. **God of War e suas marcas pertencem aos respectivos titulares.**
