# Plano do builder (só documentação, 09/12/2026)

Objetivo: quem instala, partindo só do repositório e do próprio disco do jogo, chega ao mesmo executável que usamos
nas medidas, sem receber nenhum dado do jogo. Esta etapa é só o plano; a interface não é implementada agora.
Ideias de método vindas do Longshot em [IDEIAS_LONGSHOT.md](IDEIAS_LONGSHOT.md).

## 1. Artefatos locais de hoje

| Artefato | Uso | Gerador hoje | Falta |
|---|---|---|---|
| Sementes dos módulos de job | sem elas o job EDGE custa ~950 us (~1 q/s) | **passo `sementes`** (02/12) | — |
| `wws_exec/gow3_wws_const.h` | executor Wws nativo | **passo `executor`** (`wws_gera_const.py`, `wws_sim.py`) | — |
| Especificações da fusão de laços (`ciclos.txt`) | `--spu-fundir-ciclo` | **passo `ciclos`** (`ciclos_specs.py`) | — |
| Perfil do runtime (`rt.profdata`) | `--runtime-pgo` (+1,1 q/s) | **`--runtime-pgo gerar`** | um roteiro fixo para a rodada de perfil (o mesmo do benchmark) |
| Pasta dos módulos de job (`--spu-jobs`) | retradução dos jobs Wws | parcial: os módulos saem de uma rodada (`wws_dump.py`) | um passo `jobs` que roda o jogo pelo roteiro, recolhe os módulos e confere a cobertura |
| Especificação do `--spu-pic` (`módulo:tamanho:...:faixas`) | módulo da BatchJobList traduzido (+2,2 a 3,1 q/s) | ferramenta genérica `spu_pic_lift.py` (ps3recomp); a especificação foi escrita à mão | um passo `spupic` que acha no EBOOT do usuário os módulos SPU independentes de posição (assinatura da entrada + tamanho) e escreve a especificação |
| Lista de funções do PPU (`--ppu-reg-locais`, 337 funções) | registradores em locais (+0,5 q/s) | não: veio de perfis feitos aqui | um passo `perfil-ppu`: rodada com amostragem e as N funções mais quentes que passam no `ppu_rl_diff` |
| Ganchos EDGE nativos (`edge_nativo/`: `ganchos.json` + núcleos `gow3_edge_*.h`) | skinning, luz, normais, índices (+1,5 q/s só o skinning) | não; ficam só locais por decisão (não publicados) | ver 1.1 |

### 1.1 Ganchos EDGE

- Os núcleos são código nosso, mas cada gancho é ancorado num endereço de função de um módulo do jogo e foi
  validado contra o traduzido daquele módulo.
- Para gerar no PC de quem instala:
  1. identificar o módulo pelo hash do conteúdo (o mesmo que nomeia `jobmod_<hash>`);
  2. achar a função por uma assinatura de instruções, não por endereço fixo;
  3. rodar o modo sombra numa rodada curta: 0 diferenças é condição para ligar o gancho.
- Publicar os núcleos depende de decisão do Celso. Até lá, o builder funciona sem eles (perde ~1–2 q/s) e diz isso.

## 2. Etapas e progresso

Ordem (cada etapa com o seu cache e o seu teste de "já está pronta"):

1. **ferramentas:** VS/clang-cl, Python, ninja e Vulkan conferidos.
2. **leitura:** EBOOT e PRX do disco do usuário, hashes conferidos contra a versão suportada.
3. **sementes, executor, módulos:** precisam de uma rodada do jogo pelo roteiro.
4. **projeto:** tradução.
5. **compilação.**
6. **perfil e ajustes opcionais:** PGO, lista do PPU, ganchos.
7. **verificação:** rodada curta com capturas e sinais de vida e estado.

Para isso:
- Progresso em JSON por linha, como o Longshot: `{"etapa":..., "texto":..., "fracao":..., "restante_s":...}` no
  stdout, e o texto legível no log.
- O tempo restante só depois de uma etapa medida.
- O `estado.json` já existente guarda, por etapa: entradas (hashes), saída e duração.

## 3. Cancelamento seguro e retomada

- Cada etapa escreve em `<saída>.novo` e troca no fim (renomear). Cancelar no meio deixa a versão anterior intacta
  e jogável. Hoje o build escreve direto em `build/`.
- Uma trava (`.gow3_build.lock` com o PID) impede dois builds na mesma pasta e é liberada se o processo morreu.
- Ctrl+C ou o botão "parar" encerram o ninja e as rodadas do jogo pela árvore de processos. Lição de 09/12: parar só
  o processo pai deixou o laço e o jogo rodando.
- Retomada: uma etapa é pulada quando os hashes das entradas batem com os do `estado.json`.
- Uma falha descarta o que a causou (os objetos da etapa que não compilou), para a próxima tentativa não repetir o
  mesmo erro.

## 4. Validação das entradas e ferramentas

- Disco do jogo: versão (BCES00510) e hash dos executáveis; outra versão → mensagem clara, sem tentar.
- Compilador: o clang-cl tem que casar com a STL do Visual Studio. O CI quebrou em 12/2026 com a STL do VS 18 e o
  clang 20 avulso. Usar o clang-cl do próprio VS e compilar um `<vector>` de teste antes.
- Espaço em disco estimado por etapa antes de começar.

## 5. Aviso de driver

- Fundamentado, não por lista inventada: a ponte do RSX registra a versão do driver e a GPU. Uma falha na criação do
  dispositivo Vulkan, ou uma queda conhecida (a sonda de VRAM já existe), vira aviso com a versão observada e o que
  fazer.
- Um driver só vai para a lista "incompatível" com uma falha reproduzida e registrada, com a evidência no
  HISTORICO.

## 6. Pacote de logs

- Uma pasta `relatorio_<data>/` com:
  - log do build e da última rodada, cortados (o começo e os últimos MB);
  - `estado.json`, versão do repositório e dos patches;
  - GPU, driver e Windows;
  - variáveis `PS3_*`, `SPU_*` e `GOW3_*` usadas.
- Censura: caminhos do usuário viram `<jogo>`, `<trabalho>` e `<home>`; o nome do usuário e o e-mail saem.
- Nunca entram: saves, EBOOT, PRX, fotos de memória, código traduzido ou endereços do jogo (o mesmo critério do
  `check_no_game_data.py`, aplicado também ao pacote).
- Nada é enviado: o usuário anexa os arquivos se quiser.

## 7. Compilação incremental pelas dependências reais

- O passo `projeto` regera todo o código traduzido. Ele passaria a escrever num diretório temporário e a substituir
  só os `.cpp` cujo conteúdo mudou; o ninja então recompila só esses.
- Mudar uma opção que afeta a geração (ex.: `--ppu-reg-locais`) muda o hash da etapa. Mudar só o runtime não
  regera a tradução.

## 8. Menos cópias de dados

- Hoje há cópias completas do trabalho em pastas separadas (trabalho, cópia limpa, exes por rótulo de ~100 MB).
- Plano:
  - objetos por conteúdo, num repositório único com hard links (como o Longshot);
  - os exes de teste guardados por hash;
  - os dados do jogo lidos no lugar (sem cópia) quando o disco permite.

## 9. Instalação e execução fora do ambiente de desenvolvimento

- Pacote final: o exe, as DLLs da ponte, a licença e um manifesto SHA-256 (para verificar e reparar), com a pasta de
  saves do usuário fora do que o builder toca.
- Execução sem as variáveis de desenvolvimento: os padrões já embutidos (instâncias SPURS, executor, flags) valem sem
  `env`.
- O roteiro de medida fica como ferramenta à parte.
