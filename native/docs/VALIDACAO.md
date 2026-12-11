# O que foi validado

O que foi testado, quanto e com qual versão. Um teste vale só para o que cobriu; "nenhuma falha vista" não prova que
a falha não existe. Atualizado em 11/12/2026.

| Área | Testado | Quando | Falta |
|---|---|---|---|
| Boot e abertura | inicializações em série a cada integração (30 a 51 por integração); 200 seguidas em 17/11 | integrações de 02 a 07/12 | — |
| Vídeos | logo, abertura e cinemática dos deuses, com e sem `--pular-videos` | desde 29/10 | os vídeos do resto da campanha |
| Menu | carregar, Novo Jogo, escolha de dificuldade | 10/12 | opções e extras |
| Início de Gaia | a fala, a chegada dos inimigos e 120 s de combate, em dezenas de rodadas | 10 e 11/12, `est10` | — |
| Horda de Gaia | 120 s de combate a partir do save congelado, em dezenas de rodadas | 09 a 11/12, `est10` | — |
| Execução longa | 1.200 s de execução sem travar, a cada integração: parte em combate; depois o Kratos morre e o teste segue na tela de morte. O tempo em combate não foi registrado à parte | integrações de 02 a 07/12 | um teste longo só em combate, com controle por roteiro |
| Saves | carregar o autosave, salvar no ponto de save, continuar depois de morrer, reabrir | 18/11 em detalhe; conferidos de novo nas integrações de 02 a 07/12 | o diálogo de escolha de save |
| Controles | botões e analógico por roteiro (`PAD_FILE`) | 11/12 | jogo manual completo com controle real, sem registro no repositório |
| Imagem | capturas a cada integração | até 11/12 | comparação sistemática com o RPCS3; sombra de borda reta no chão |
| Exatidão | sombra nos núcleos EDGE (milhões de chamadas, 0 diferenças), reprodução de jobs, testes diferenciais | até 11/12 | — |
| Áudio | sem teste específico registrado | — | um teste de áudio, inclusive acima de 30 q/s |
| Campanha | ver abaixo | — | ver abaixo |
| Instalação limpa | clone novo completo (18/11); passos `sementes` e `executor` gerados do zero (02/12) | 18/11 e 02/12 | refazer com a versão atual; uma máquina de terceiros |

## Campanha: o que foi verificado

- **Abertura e início de Gaia:** Novo Jogo pelo menu, até o combate do início de Gaia.
- **Horda de Gaia:** a partir de um autosave do RPCS3, não por progressão contínua desde o início.
- **Tumba de Ares:** um save do RPCS3 carrega no altar "Tomb of Ares" e o Kratos chega à grade logo depois. A grade
  não abriu com o roteiro; frente suspensa em 11/12 ([ESTADO_ATUAL §8](ESTADO_ATUAL.md#8-frentes-suspensas)).
- **Não testado:** a progressão contínua do início do jogo até a Tumba de Ares, as transições entre essas áreas e tudo
  depois da grade.
