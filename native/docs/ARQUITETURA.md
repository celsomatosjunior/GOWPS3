# Arquitetura do GOW3 nativo

Como o God of War III roda recompilado no PC. O estado atual está em [ESTADO_ATUAL.md](ESTADO_ATUAL.md); a instalação,
no [LEIA-ME](../game/LEIA-ME.md).

## 1. Visão geral

```
Cópia do jogo (EBOOT.BIN cifrado)
      │  RPCS3 do usuário: --decrypt (o projeto não contém chaves)
      ▼
EBOOT.ELF (PowerPC 64, BCES00510 01.00, conferido por SHA-256)
      │
      ├─► tradução do PPU (ppu_lifter): 11.482 funções em C++
      ├─► tradução dos SPUs: programas embutidos, policy module "Wws_Job", 24 módulos de job
      ├─► libsre do firmware do usuário (só a LFQueue, por LLE)
      ▼
runtime do ps3recomp + patches do projeto
      (HLE do firmware, SPURS, executor Wws, GCM, memória, ponte do RSX do RPCS3)
      ▼
GOW3Native.exe (Windows x64)
```

Tudo é gerado no computador do usuário, a partir da cópia dele do jogo.

## 2. PPU

- Cada função do EBOOT vira uma função C++. As chamadas ao firmware viram chamadas ao HLE do runtime.
- **Registradores em variáveis locais** nas funções mais usadas (lista feita por perfil), conferidas contra a versão
  original pela ferramenta `ppu_rl_diff`.
- **VMX:** operações de ponto flutuante em SSE e AVX2/FMA, com resultado bit a bit igual ao original.
- **Memória:** endereços efetivos de 32 bits, como no PS3; `dcbz` coerente com os SPUs.

## 3. SPUs

### 3.1 Como o código SPU roda

- **Programas embutidos** (8, como o Edge Zlib) e o **policy module** "Wws_Job" são traduzidos antes.
- **Módulos de job** (24): traduzidos com **sementes**, os pontos de entrada vistos numa rodada do jogo. O que não foi
  traduzido roda no interpretador.
- **Módulos independentes de posição** (`--spu-pic`): o job os copia para endereços diferentes da memória local a
  cada vez; são traduzidos com o endereço como parâmetro e reconhecidos pelo conteúdo.
- **Tradutor SPU:** registradores vivos, RZ (arredondamento como o SPU), recarga após chamadas, fusão de laços,
  entrada enxuta do desvio indireto.

### 3.2 SPURS e Wws

- O jogo usa duas instâncias SPURS: "Big" e "Little" (o jogo pede um SPU para a "Little"; o `rodar` dá dois).
- Cada lista de trabalho tem um identificador (**wid**):

| wid | Lista |
|---|---|
| 2 | SysMisc |
| 4 | `ModelServerPrep` (serial: cada job depende do anterior) |
| 5 | `BatchJobList` |
| 6 | `BrBDblBufWrkld` |
| 7 | `RenderJobs` |
| 8, 9, 10 | geometria EDGE (EDGE0/1/2) |

  Na instância "Little" ficam a wid 2 e a wid 6.

- **Contenção:** quantos SPUs uma lista pode usar ao mesmo tempo (`SPURS_MAXCONT_WID`). O jogo registra as listas EDGE
  com contenção 1, mas monta três anéis de saída, e a ordem de execução dos jobs EDGE não importa.
- **Executor Wws próprio** (C) nas listas EDGE, no lugar do gerenciador traduzido.

### 3.3 EDGE

- A geometria do jogo, calculada nos SPUs.
- **Núcleos nativos** escritos à mão (skinning, normalização, iluminação, normais, índices) e o **caminho direto** do
  GOW3, conferidos byte a byte contra o job traduzido (modo sombra). Ficam no PC de desenvolvimento
  ([REPRODUTIBILIDADE](REPRODUTIBILIDADE.md)).

## 4. Sincronização com o RSX

- **FIFO:** os SPUs gravam comandos do RSX na memória. A cópia grava o salto-para-si do começo de cada linha de 128
  bytes por último, como garante o hardware do PS3.
- **Labels e relatórios** do RSX são gravados dentro do lock de linha, para um PUTLLC da SPU não apagar o que o RSX
  acabou de gravar (o flag do RsxSync).
- **MLAA:** as tarefas de antisserrilhado gravam em páginas protegidas pelo RSX; o DMA é permitido quando a página
  existe.

## 5. Gráficos

- **Ponte do RSX do RPCS3** (padrão desde 13/11), em `gpu/` do ps3recomp, vinda do ps3kit do Arnaldo Lima (GPL-2.0).
  Compilada com MSVC.
- **Live draw** (D3D12, `PS3_RSX=live`): o renderizador anterior, mantido como alternativa.
- **Cache de shaders** em disco (`PS3_SHADER_CACHE`), com pré-carga.

## 6. Firmware

- HLE do ps3recomp para quase tudo.
- **LLE seletivo da libsre:** só a LFQueue usa a libsre real do firmware do usuário, recompilada no PC dele.
- Vídeos: `cellVdec` com o FFmpeg.

## 7. Organização dos patches

| Patch | Conteúdo |
|---|---|
| `ps3recomp-gow3.patch` | runtime, SPURS, executor Wws, GCM, tradutores e ferramentas |
| `ps3recomp-gpu-1.patch` | `gpu/rsx` e `gpu/Emu` (RSX do RPCS3, GPL-2.0) |
| `ps3recomp-gpu-2.patch` | o resto de `gpu/` (ponte do ps3kit, GPL-2.0) |
| `ps3recomp-experimental-vperm-sse.patch` | experimental, fora do build |
| `ps3recomp-elfv1.patch` | só para o `ppu_diff` (já contido nos três primeiros) |

## 8. O caminho de um quadro

O quadro não é uma sequência fixa. Os rastros mostram listas que rodam ao mesmo tempo e esperas entre elas. O que
foi observado, com a data de cada rastro:

| Observação | Rastro |
|---|---|
| O PPU principal espera a conclusão de trabalho da `BatchJobList` antes de seguir com a lógica do quadro | 01/12 |
| As `RenderJobs` rodam nos primeiros ~10 ms do quadro, em dois SPUs (desde 06/12, até três) | 03/12 |
| A EDGE ocupa três SPUs até perto do fim do quadro | 03/12 |
| O fim da EDGE fica preso à cadeia da `ModelServerPrep` (~230 jobs, cada um dependente do anterior), e o PPU espera por ela | 03/12 |
| Antes de publicar a `ModelServerPrep`, o PPU esperava um lote da wid 2, na instância "Little" (resolvido com 2 SPUs nela) | 06/12 |
| O fim da `RenderJobs`, a lógica do PPU no começo do quadro e o lote da wid 2 convergem ~9–10 ms antes da publicação da `ModelServerPrep` | 06/12 |
| Desacelerar a EDGE pesa mais no quadro; depois, a `ModelServerPrep`; as outras listas testadas pesam menos | 07/12, sensibilidade |
| No início do combate em Gaia, a thread principal do PPU limita o quadro | 11/12, sensibilidade |

Dependência demonstrada: os jobs da `ModelServerPrep` dependem do anterior (dividi-la entre dois SPUs deixou a imagem
errada). As demais relações vêm de rastros de cenas específicas e podem mudar com a cena e com as otimizações;
acelerar um elo costuma só mudar a espera de lugar.
