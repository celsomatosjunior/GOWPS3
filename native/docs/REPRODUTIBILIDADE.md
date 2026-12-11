# Reprodutibilidade: o que é publicado, o que é gerado e o que falta

Objetivo: quem instala, partindo só deste repositório e da própria cópia do jogo, chega ao mesmo executável usado nas
medidas, sem receber nenhum dado do jogo. Este documento substitui o antigo `PLANO_BUILDER.md` (09/12/2026). As
ideias de método vindas do Longshot estão em [IDEIAS_LONGSHOT.md](IDEIAS_LONGSHOT.md).

## Onde estamos (11/12/2026)

- **Publicado:** ferramentas, código de integração, patches do ps3recomp e scripts do build.
- **Gerado no PC do usuário:** EBOOT.ELF, tradução do PPU e dos SPUs, libsre, sementes dos módulos de job, constantes
  do executor, especificações da fusão de laços e perfil do PGO.
- **Só no PC de desenvolvimento, sem gerador:** a especificação do `--spu-pic`, a lista de funções do PPU para
  `--ppu-reg-locais` e os ganchos EDGE nativos.

**Testes de instalação limpa** (na máquina de desenvolvimento; não são medição atual, não garantem o resultado em
outro PC e não se comparam com os números da v1.4):

| Data | Teste | Resultado |
|---|---|---|
| 18/11 | clone novo completo do GOWPS3 (`88ceab7`) + ps3recomp 4e8f3ca8 + patches, numa pasta nova; cena de 330 s | os patches aplicam e tudo compila; o jogo roda boot, menu, Novo Jogo, fase e autosave. ~1,1 q/s só com o repositório; ~9,9 com as sementes; ~12,2 com o executor e os ganchos locais (então iguais aos do desenvolvimento) |
| 02/12 | passos `sementes` e `executor` gerados do zero, com os módulos traduzidos sem sementes e sem os ganchos EDGE | ~1,9 → ~18,6 q/s com as sementes; ~19,0 com o executor (0 divergências) |

Depois de 02/12 entraram no padrão mudanças que dependem dos itens sem gerador (`--spu-pic`, a lista do PPU, os
ganchos). Uma instalação limpa com a versão atual ainda não foi refeita.

## Implementado

| Artefato | Gerador | Desde | Resultado observado (data, base da época) |
|---|---|---|---|
| EBOOT.ELF | passo `elf` (RPCS3 do usuário) | 10/2026 | — |
| Sementes dos módulos de job | passo `sementes` | 02/12 | ~1,9 → ~18,6 q/s (02/12) |
| `wws_exec/gow3_wws_const.h` (executor) | passo `executor` (`wws_gera_const.py`, `wws_dump.py`, `wws_sim.py`) | 02/12 | → ~19,0 q/s, 0 divergências (02/12) |
| Sementes das falhas de despacho | capturadas pelo passo `sementes` | 03/12 | +0,7 q/s (03/12) |
| Especificações da fusão de laços (`ciclos.txt`) | passo `ciclos` (`ciclos_specs.py`) | 02/12 | ~+0,6 q/s (02/12) |
| Perfil do runtime (`rt.profdata`) | `--runtime-pgo gerar` + uma rodada jogada | 07/12 | ~+1,1 q/s (07/12) |
| Compilação incremental | o passo `projeto` troca só os `.cpp` cujo conteúdo mudou | 09/12 | um build de 5 min → 1 min 42 s (medido uma vez) |
| Rotação do log de compilação | a cada 200 MB | 09/12 | — |

Os ganhos não se somam e não valem igual sobre a base de hoje.

## Parcial

| Artefato | O que existe | O que falta |
|---|---|---|
| Pasta dos módulos de job (`--spu-jobs`) | os módulos saem de uma rodada (`wws_dump.py`) | um passo `jobs` que roda o jogo pelo roteiro, recolhe os módulos e confere a cobertura |
| Rodada de perfil do PGO | o benchmark tem roteiro | ligar o roteiro fixo ao `--runtime-pgo gerar` |

## Planejado

| Artefato | Plano | Ganho medido na época |
|---|---|---|
| Especificação do `--spu-pic` | passo `spupic`: achar no EBOOT do usuário os módulos SPU independentes de posição (assinatura da entrada + tamanho) e escrever a especificação; a ferramenta genérica (`spu_pic_lift.py`) já existe | +2,2 a +3,1 q/s (04/12) |
| Lista de funções do PPU | passo `perfil-ppu`: rodada com amostragem; as N funções mais quentes que passam no `ppu_rl_diff` | ~+0,5 q/s (26/11, 58 funções) |
| Ganchos EDGE nativos (`edge_nativo/`: `ganchos.json` + núcleos `gow3_edge_*.h`) | ver abaixo | +1,49 q/s só o skinning (08/12) |

### Ganchos EDGE

- Os núcleos são código nosso, mas cada gancho é ancorado num endereço de função de um módulo do jogo e foi validado
  contra o traduzido daquele módulo.
- Para gerar no PC de quem instala:
  1. identificar o módulo pelo hash do conteúdo (o mesmo que nomeia `jobmod_<hash>`);
  2. achar a função por uma assinatura de instruções, não por endereço fixo;
  3. rodar o modo sombra numa rodada curta: 0 diferenças é condição para ligar o gancho.
- Publicar os núcleos depende de decisão do Celso. Até lá, o builder funciona sem eles e avisa o que perde.

## Etapas do builder (planejado)

1. **Ferramentas:** VS/clang-cl, Python, ninja e Vulkan conferidos.
2. **Leitura:** EBOOT e PRX do disco do usuário, hashes conferidos contra a versão suportada.
3. **Sementes, executor, módulos:** precisam de uma rodada do jogo pelo roteiro.
4. **Projeto:** tradução.
5. **Compilação.**
6. **Perfil e ajustes opcionais:** PGO, lista do PPU, ganchos.
7. **Verificação:** rodada curta com capturas e sinais de vida e estado.

- Progresso em JSON por linha, como no Longshot: `{"etapa":..., "texto":..., "fracao":..., "restante_s":...}` no
  stdout, e o texto legível no log.
- O tempo restante só depois de uma etapa medida.
- O `estado.json` já existente guarda, por etapa: entradas (hashes), saída e duração.

## Cancelamento seguro e retomada (planejado)

- Cada etapa escreve em `<saída>.novo` e troca no fim. Cancelar no meio deixa a versão anterior intacta e jogável.
  Hoje o build escreve direto em `build/`.
- Uma trava (`.gow3_build.lock` com o PID) impede dois builds na mesma pasta e é liberada se o processo morreu.
- Ctrl+C ou o botão "parar" encerram o ninja e as rodadas do jogo pela árvore de processos (lição de 09/12: parar só
  o processo pai deixou o laço e o jogo rodando).
- Uma etapa é pulada quando os hashes das entradas batem com os do `estado.json`.
- Uma falha descarta o que a causou, para a próxima tentativa não repetir o mesmo erro.

## Validação das entradas e ferramentas (planejado)

- Disco do jogo: versão (BCES00510) e hash dos executáveis; outra versão → mensagem clara, sem tentar.
- Compilador: o clang-cl tem que casar com a STL do Visual Studio (o CI quebrou em 12/2026 com a STL do VS 18 e o
  clang 20 avulso). Usar o clang-cl do próprio VS e compilar um `<vector>` de teste antes.
- Espaço em disco estimado por etapa antes de começar.

## Aviso de driver (planejado)

- Fundamentado, não por lista inventada: a ponte do RSX registra a versão do driver e a GPU. Uma falha na criação do
  dispositivo Vulkan, ou uma queda conhecida, vira aviso com a versão observada e o que fazer.
- Um driver só vai para a lista "incompatível" com uma falha reproduzida e registrada, com a evidência no HISTORICO.

## Pacote de logs (planejado)

- Uma pasta `relatorio_<data>/` com: os logs do build e da última rodada (o começo e os últimos MB), `estado.json`,
  versão do repositório e dos patches, GPU, driver e Windows, e as variáveis `PS3_*`, `SPU_*` e `GOW3_*` usadas.
- Censura: caminhos do usuário viram `<jogo>`, `<trabalho>` e `<home>`; o nome do usuário e o e-mail saem.
- Nunca entram: saves, EBOOT, PRX, memória, código traduzido ou endereços do jogo (o mesmo critério do
  `check_no_game_data.py`, aplicado também ao pacote).
- Nada é enviado: o usuário anexa os arquivos se quiser.

## Menos cópias de dados (planejado)

- Hoje há cópias completas do trabalho em pastas separadas (trabalho, cópia limpa, exes por rótulo de ~100 MB).
- Plano: objetos por conteúdo, num repositório único com hard links (como o Longshot); os exes de teste guardados por
  hash; os dados do jogo lidos no lugar (sem cópia) quando o disco permite.

## Instalação e execução fora do ambiente de desenvolvimento (planejado)

- Pacote final: o exe, as DLLs da ponte, a licença e um manifesto SHA-256 (para verificar e reparar), com a pasta de
  saves do usuário fora do que o builder toca.
- Os padrões que hoje só o passo `rodar` aplica ([ESTADO_ATUAL §5](ESTADO_ATUAL.md#5-ligado-por-padrão)) passam a
  valer no executável, sem variáveis de ambiente.
- O roteiro de medida fica como ferramenta à parte.
