# Validação: o que foi testado e o que falta

**Atualizado em 17/12/2026.** Testes do computador de desenvolvimento (Ryzen 9 5950X, RX 9070 XT). Os números de
desempenho estão em [ESTADO_ATUAL.md](ESTADO_ATUAL.md); como medimos, em [MEDICOES.md](MEDICOES.md).

| Área | O que foi testado | Quantas vezes / quanto tempo | Versão | O que falta |
|---|---|---|---|---|
| Inicialização | boots em série até o menu e a fase | 200/200 sem travar (17/11); 30 boots a cada integração (desde 26/11); 40 boots com as listas EDGE em 3 SPUs (25/11) | versões da época de cada integração | a travada rara do primeiro zero do flag do RsxSync segue aberta (1 em ~400) |
| Menu e vídeos | abertura com narração em português, vídeos (pular com X), menu, Novo Jogo, escolha de dificuldade | em todas as rodadas de benchmark (centenas desde 09/12) | padrão de cada data | o diálogo de escolha de save do sistema não é desenhado |
| Fase inicial (Poseidon) | combate e progressão até a Tumba de Ares | testes de 1.200 s a cada integração; 12 combates de 600 s (15/11); combates de 420 e 600 s (20/11) | padrão de cada data | — |
| Gaia, início | Novo Jogo até o combate (God e Titan) | 3 conferências por cenário novo; séries de 16 pares (10–11/12) | est10 e variantes | — |
| Gaia, horda | combate com dezenas de inimigos (save congelado) | séries de 16 pares desde 09/12 | est10 e variantes | — |
| Saves | carregar o autosave, salvar no ponto de save, continuar depois de morrer, reabrir | 18/11, 21/11, 25/11 (com cópias dos saves do RPCS3) e a cada integração | padrão de cada data | — |
| Controles | controle (Switch 2 Pro via Steam Input, XInput) e roteiros pelo `PAD_FILE` (botões e, desde 10/12, analógico) | uso contínuo nos roteiros | — | — |
| Áudio | narração e sons ouvidos durante o uso | sem teste específico | — | teste dedicado |
| Imagem | capturas a cada 10 s nas rodadas de benchmark; sombra dos núcleos nativos (0 diferenças) | todas as rodadas | — | a sombra de borda reta no chão (comparar com o RPCS3) |
| Estabilidade | testes de 1.200 s; caçadas de travadas (centenas de boots e cenas) | 15–20/11 e a cada integração | — | duas quedas Vulkan do RSX (24/11) sem causa |
| Instalação limpa | compilar e rodar a partir do repositório numa cópia limpa (`instala18`, `limpo15`) | 17/11, 18/11, 21/11, 02/12 | — | conferência de ponta a ponta numa máquina de terceiros; geradores que faltam ([REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md)) |
| **Campanha depois da Tumba de Ares** | **nunca testada** | — | — | suspensa (11/12/2026) até chegarem saves novos |

## Validação da E4 (executor nativo do ModelServerPrep, 16–17/12/2026)

Mudança de sincronização (o executor faz as atômicas, esperas e despertares do gerenciador): por isso 50
inicializações em vez de 30. Tudo com o mesmo binário, só com a chave mudando (`GOW3_WWS_EXEC_WIDS=710` x 700).

| O que | Como | Resultado |
|---|---|---|
| Divergências no jogo | o executor confere cada leitura de canal e o estado esperado; diverge = registro | 0 nas rodadas de 16/12 e 17/12 (ex.: 290.333 execuções nativas em 120 s, 0 divergências) |
| Validação diferencial isolada | `SPU_PMREPLAY` (diagnóstico local, patch não publicado): um processo à parte restaura o contexto gravado de cada execução e serve as entradas externas do despejo (GETs, leituras atômicas, eventos, decrementador), sem tocar na memória do jogo; compara gerenciador traduzido x executor nativo com as mesmas entradas: LS, registradores, e cada DMA (com os bytes), canal e atômica | 3.300 execuções em 7 momentos dos dois cenários de Gaia. Efeitos idênticos em 1965/1965 execuções nativas, exceto 3 escritas no canal 21 do atalho dos GETs do módulo (os GETs saem iguais; sem o atalho, idênticas em 432/432) |
| Estado que o nativo deixa diferente | pilha do gerenciador acima do job e registradores de rascunho; reprodução da execução seguinte a partir desse estado (encadeada) e com esse estado envenenado | 1962/1962 e 2300/2300 com efeitos iguais |
| Nativo no jogo x nativo isolado | despejos com a chave ligada | iguais em 848/848; o fim de cada execução = o início seguinte gravado |
| Divergência achada | o registro de rastreio da entrada do job saía antes de ligar a interrupção | corrigida (ordem de duas linhas); o job sempre rodou com ela ligada |
| Inicializações | 70 s, sinais de menu, créditos, Novo Jogo e carregamento | 50/50 sem falha; + 5/5 com o exe dos fontes integrados |
| Combate | rodadas de Gaia (horda e God) com e sem a chave | 20+20 por cenário sem ocorrência |
| Saves | 6 saves de pontos diferentes da campanha, com e sem a chave, 150 s cada | 12/12 carregaram e rodaram sem ocorrência |

**Limites.** Os eventos externos são servidos na ordem gravada; a disputa entre SPUs não é reproduzida, só a
sequência observada. Em 6 de 2.800 execuções do gerenciador traduzido, a gravação do GETLLAR perdeu uma escrita de
outra SPU entre o registro e a leitura (corrida da captura, explicada pelos números; não é diferença do executor).
A amostra cobre 7 momentos de Gaia, não outras fases do jogo. Nos testes de saves o log não registrava a máscara
ativa (a chave foi passada pela mesma variável do A/B); desde 17/12 o log de inicialização registra as chaves.
