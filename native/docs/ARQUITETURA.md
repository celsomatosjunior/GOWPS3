# Arquitetura do GOW3 nativo

**Escrito em 11/12/2026.** Como o sistema funciona. O estado e os números ficam em
[ESTADO_ATUAL.md](ESTADO_ATUAL.md); o porquê de cada decisão, no [HISTORICO](../game/HISTORICO.md).

## Visão geral

O PS3 tem um processador principal (PPU, PowerPC) e seis coprocessadores (SPUs) com memória local própria (LS,
256 KB). O GOW3 nativo traduz o código das duas arquiteturas para C/C++ e compila para x86-64. O firmware é
substituído por implementações do runtime (HLE), com uma exceção ligada ao firmware do usuário (LLE seletivo da
libsre). A imagem sai pelo RSX do RPCS3, usado como biblioteca.

Tudo é gerado no PC de quem instala, a partir da cópia do jogo dessa pessoa (`gow3_build.py`). Nada do jogo vai
para o repositório.

## PPU

- **Tradução por função** (`ppu_lifter.py` do ps3recomp): cada função do EBOOT vira uma função C++ que recebe o
  contexto (`ppu_context`: registradores, CR, CTR, XER, VR). São 11.482 funções.
- **Importações do firmware** viram chamadas ao HLE do runtime (`--hle-stubs`), identificadas pelo NID.
- **Registradores em variáveis locais** (`ppu_reg_locals.py`, `--ppu-reg-locais`): nas funções mais quentes, os
  registradores ficam em locais e só voltam ao contexto nas saídas e chamadas. Um teste diferencial
  (`ppu_rl_diff.py`) roda as duas versões nos mesmos estados.
- **VMX** (vetores do PPU) em SSE, bit a bit igual (`ppu_vmx.h`); AVX2/FMA no código traduzido onde é exato.
- **Modelo de memória:** cada função traduzida toma no início uma cópia dos parâmetros da memória (`PPU_MM_SNAP`) e
  faz as leituras e gravações por ela. O endereço do PS3 vira deslocamento sobre `vm_base`.

## SPUs

- **Programas embutidos** no EBOOT (8) e o **policy module** `Wws_Job` (binário cru) são traduzidos à parte.
- **Módulos de job** (os programas que as listas de trabalho enviam às SPUs) são traduzidos por
  `lift_jobmods.py`. As **sementes** (pontos de entrada vistos numa rodada) completam a tradução; o que não foi
  traduzido roda no interpretador SPU, bem mais lento.
- **Módulo independente de posição** (`--spu-pic`): código copiado a endereços variáveis da LS, que antes rodava
  todo no interpretador.
- **Tradutor SPU:** registradores em locais, só os vivos gravados nas saídas (`--spu-vivos seguro`), recarga após
  chamadas, fusão de laços e de folhas, arredondamento como a SPU (RZ), limites de float exatos.
- **Executor Wws próprio:** a execução do gerenciador das listas EDGE em C, em vez do código SPU traduzido dele.
- **Núcleos EDGE nativos e "caminho direto"** (locais, `edge_nativo`): funções quentes do job de geometria EDGE
  (skinning, normais, normalização, iluminação, índices) e a montagem direta de alguns formatos de vértice, escritas
  à mão e conferidas no modo sombra (rodam junto com o traduzido e comparam).

## SPURS e as listas de trabalho

- O jogo usa duas instâncias SPURS ("principal" e "Little"). Cada **workload** (wid) é uma lista de jobs: EDGE
  (geometria, wids 8–10), RenderJobs (7), ModelServerPrep (4), BatchJobList (5) e outras.
- **Contenção** (`SPURS_MAXCONT_WID`): quantas SPUs podem rodar a mesma lista ao mesmo tempo. EDGE e RenderJobs
  rodam em até 3, a BatchJobList em até 2; a wid 4 não pode (os jobs dependem do anterior). Esses valores e o
  `SPURS_NSPUS=Little:2` são aplicados pelo `rodar`.

## Memória, coerência e sincronização

- A memória do PS3 é uma faixa contínua do processo. As SPUs acessam por DMA (cópias entre LS e memória principal).
- **Reservas e lock de linha:** operações atômicas de SPU (GETLLAR/PUTLLC) e do PPU (lwarx/stwcx) usam um lock por
  linha de 128 bytes; o `dcbz` do PPU grava de forma coerente com elas.
- **Proteção de página** (prot-ovl): páginas dos módulos SPU já conferidos ficam protegidas; uma escrita marca o
  módulo para ser conferido de novo.
- **RSX:** o PPU e as SPUs escrevem comandos na FIFO e usam labels e relatórios para sincronizar com a GPU. Duas
  correções importantes: os relatórios e labels do RSX são gravados dentro do lock de linha (travada do label 0x51),
  e o PUT de SPU grava o salto-para-si de cada linha por último (desync da FIFO).

## O caminho de um quadro

O quadro não é uma sequência fixa. Os rastros por quadro (`PS3_FTRACE`) e os testes de sensibilidade mostram listas
que rodam ao mesmo tempo e esperas entre elas. O que foi observado, com a data de cada medida:

| Observação | Medida |
|---|---|
| O PPU principal girava à espera da `BatchJobList` (módulo que rodava no interpretador) antes de seguir com a lógica | rastro, 02/12/2026 |
| A EDGE é a lista que mais pesa; acelerá-la sozinha muda a espera de lugar | sensibilidade, 07/12/2026 |
| O fim da EDGE fica preso à cadeia da `ModelServerPrep` (wid 4), cujos jobs dependem do anterior; o PPU espera por ela | rastro, 02–03/12/2026 |
| Antes de publicar a `ModelServerPrep`, o PPU esperava um lote da instância "Little" (resolvido com 2 SPUs nela) | rastro e sonda, 06/12/2026 |
| A RenderJobs (wid 7) está no caminho crítico o tempo todo (+2 µs por DMA custam ~18% em todo o combate) | sensibilidade, 11/12/2026 |
| No início do combate de Gaia, a thread principal do PPU limita o quadro | sensibilidade, 11/12/2026 |

Dependência demonstrada: os jobs da `ModelServerPrep` dependem do anterior (dividi-la entre 2 SPUs deixou a imagem
errada). As demais relações vêm de rastros de cenas específicas e podem mudar com a cena e com as otimizações; acelerar
um elo costuma só mudar a espera de lugar. Ver também [MEDICOES.md](MEDICOES.md), §6.

## Gráficos

- **Padrão (desde 13/11/2026):** a ponte do RSX do RPCS3 (`gpu/`, trazida do ps3kit do Arnaldo Lima, GPL-2.0),
  compilada à parte com MSVC (`ps3rsx.lib`).
- **Alternativa:** o "live draw" D3D12 próprio (`PS3_RSX=live`), mais simples.

## LLE seletivo da libsre

O ps3recomp não implementa a fila lock-free do SPURS usada pelo jogo. A libsre do firmware do usuário é convertida
pelo RPCS3 dele, traduzida e ligada só para essa fila. Sem ela o título não passa da inicialização.

## Organização dos patches

- O GOWPS3 guarda as ferramentas de build (`native/game`, `native/tools`) e o código de integração do jogo.
- As mudanças no ps3recomp vão como patches sobre o commit `4e8f3ca8`: `ps3recomp-gow3.patch` (runtime, SPURS,
  executor, GCM, ferramentas), `ps3recomp-gpu-1.patch` e `ps3recomp-gpu-2.patch` (a pasta `gpu/`, dividida pelo
  limite de tamanho).
- Licenças: [ORIGEM_COMPONENTES.md](ORIGEM_COMPONENTES.md).
