# GOW3 Native: o God of War III inteiro, traduzido e compilado

`gow3_build.py` faz, no computador do usuário e sobre a cópia dele do jogo:

| Passo | O que faz |
|---|---|
| `elf` | Acha o EBOOT.ELF: `--elf`, o que o GOW3_Native_Analyzer já gerou (pasta `cache` dele) ou pede ao RPCS3 do usuário |
| `carregar` | `ppu_loader.py` do ps3recomp: funções (.opd), importações do firmware, segmentos, TOC |
| `traduzir` | `ppu_lifter.py --hle-stubs --chunks N`: todo o código PPU em C++ (as importações viram chamadas ao HLE do runtime) |
| `projeto` | Copia `templates/project` do ps3recomp e configura com CMake (Windows: clang-cl do Visual Studio + Ninja) |
| `compilar` | Compila `GOW3Native.exe` |
| `rodar` | Roda o executável por `--segundos`, com a pasta do jogo como `/dev_bdvd`, e resume o log |

Cada passo grava `logs/<passo>.log`; o andamento vai para `resumo.txt` e o estado para `estado.json`. Um passo
pode ser repetido sozinho: `--passos compilar,rodar`.

O histórico completo (decisões, medidas, experimentos descartados e seus motivos) está em
[HISTORICO.md](HISTORICO.md). A origem e a licença de cada componente de terceiros estão em
[../docs/ORIGEM_COMPONENTES.md](../docs/ORIGEM_COMPONENTES.md).

## Estado atual (11/12/2026)

- **Roda:** abertura, menus e a fase do Poseidon com combate, com imagem completa. Testes de 1.200 s
  rodam sem travar (parte em combate; depois o Kratos morre e o teste segue na tela de morte). Carregar (o autosave no topo da lista, como o jogo pede), salvar no ponto de save,
  continuar depois de morrer e reabrir funcionam; um save do RPCS3 abre a Tumba de Ares.
- **Velocidade:** ~35,5 quadros reais/s na luta de referência (~19,7 em 26/11, ~13 em 17/11). O RPCS3 fez ~22 na
  mesma cena (medida de 05 e 11/11, a repetir com o roteiro `roteiro_medida_rpcs3.md`).
  - Ganhos de 02–03/12: DMAs das tarefas do MLAA de volta (`SPU_DMA_PROT_OK`, +3,7 q/s), RenderJobs e
    BatchJobList em até 2 SPUs (+1,3), fusão de laços SPU (+0,6), AVX2/FMA no PPU (+2,9), sementes dos desvios
    que falhavam (+0,7) e entrada enxuta do desvio indireto SPU (`SPU_IB_LEAN`, +0,6).
  - 04/12: o módulo SPU independente de posição da `BatchJobList` (copiado pelo job para um endereço
    diferente da LS a cada vez, por isso interpretado) traduzido por `--spu-pic` (ps3recomp `tools/spu_pic_lift.py`):
    +2,2 a +3,1 q/s. A especificação do módulo (endereço no EBOOT e faixas das funções) é local, como as listas de
    laços; sem ela o build não gera o `spu_pic.c` e o jogo roda como antes.
  - 06/12: a instância SPURS "Little" (wid 2 SysMisc e wid 6) com 2 SPUs (`SPURS_NSPUS=Little:2`, padrão no
    `rodar`; vazio desliga): o PPU esperava um lote da wid 2 antes de publicar a `ModelServerPrep`. +1,96 q/s.
  - 06/12 (noite): VMX de ponto flutuante do PPU em SSE (ps3recomp `ppu_vmx.h`, bit a bit igual; teste
    `tests/test_vmx_fast.c`) + RenderJobs em até 3 SPUs (`7:3`): +0,86 q/s em 16 pares (cada um sozinho, ~0).
  - 07/12: comparações e conversões de ponto flutuante do SPU pelas instruções do PC (`SPU_FCMP_HOST`, `SPU_CFL_CVT`)
    + registradores do PPU em locais em 337 funções (lista local; antes 58): +0,61 q/s em 16 pares, medidos juntos
    (sem a lista, só a primeira parte: +0,41, inconclusivo).
  - 07/12 (tarde): PGO do runtime (`--runtime-pgo`, opcional; o perfil é local): +1,11 q/s em 16 pares.
  - Teste de sensibilidade de 07/12 (cada lista desacelerada de propósito, 3 rodadas): a EDGE é a que mais pesa no
    quadro, seguida da cadeia serial da `ModelServerPrep` (wid 4). Dividir a wid 4 entre 2 SPUs (`4:2`) deixa a imagem errada: os jobs dependem do anterior.
  - 09–11/12: protocolo de medida v1.4 (dois cenários de Gaia, horda e início em Novo Jogo, janela de 120 s sem
    descarte, cache de shaders quente): ~38–39 q/s reais nos dois. O sk3, o runtime com AVX2 e o `vperm` por PSHUFB
    não mostraram ganho. Nos 30 s iniciais do combate o limite é a thread principal do PPU (três funções do jogo).
    O `PAD_FILE` aceita linhas de analógico (`S lx ly rx ry n`), para o guia da campanha.
- **Missão (18/11):** 60 q/s reais, com 30 e 45 como marcos. Detalhes no [HISTORICO](HISTORICO.md).
- **Ligado por padrão:**

  | O quê | Como desligar |
  |---|---|
  | RSX do RPCS3 (ponte `gpu/`) | `PS3_RSX=live` volta ao live draw D3D12 |
  | Executor Wws próprio nas listas EDGE | `GOW3_WWS_EXEC=0` |
  | GETs do módulo EDGE sem o caminho do canal | `GOW3_WWS_ATALHO=0` |
  | Módulo SPU independente de posição traduzido (com `--spu-pic`) | `SPU_PIC=0` (`SPU_PIC=2` = sombra) |
  | Listas EDGE e RenderJobs em até 3 SPUs, BatchJobList em até 2 (`SPURS_MAXCONT_WID=8:3,9:3,10:3,7:3,5:2`, passado pelo `gow3_build.py rodar`) | valor vazio |
  | Instância SPURS "Little" com 2 SPUs (`SPURS_NSPUS=Little:2`, passado pelo `gow3_build.py rodar`) | valor vazio |
  | DMA de SPU em página protegida pelo RSX, mas existente (MLAA) | `SPU_DMA_PROT_OK=0` |
  | Entrada enxuta do desvio indireto nos jobs SPU | `SPU_IB_LEAN=0` |
  | AVX2/FMA no código PPU (bit a bit igual) | `--sem-ppu-avx2` |
  | Relatórios e labels do RSX dentro do lock de linha (corrige a travada do label 0x51) | `PS3_RSX_STORE_LOCK=0` |
  | PUT de SPU na FIFO com o salto-para-si da linha por último (corrige o desync da FIFO) | `SPU_PUT_HOLE_ORDER=0` |
  | Diagnóstico automático de FIFO, flag do RsxSync e travamento | `GOW3_DIAG=0` |
  | No tradutor SPU: RZ, `--spu-vivos seguro`, `shufb-inv`, `SPU_CFLT_INT`, `SPU_FCMP_HOST`, `SPU_CFL_CVT`, rotações e gather vetoriais | — |
  | No tradutor SPU: recarga após chamadas | `--no-spu-recarga` |
  | No tradutor SPU: folha 912f:4C48 fundida | `--sem-fundir-folha` |
  | Núcleos EDGE nativos e caminho direto do GOW3 (locais, `edge_nativo`) | — |
  | PGO do runtime (perfil local) | sem `--runtime-pgo` |
  | Registradores do PPU em variáveis locais (lista local de funções) | sem `--ppu-reg-locais` |

- **Versão funcional:** o ramo `native-recomp`. O ps3recomp de trabalho é o ramo local `integra-17nov`; o
  que vai para o repositório são os patches.
- **Envio:** aos dois repositórios (GOWPS3 e o compartilhado com o Arnaldo), uma vez por semana.

## Instalação

### Pré-requisitos (Windows)

- Python 3.12 e Git.
- Visual Studio 2022 Build Tools, com "Desenvolvimento para desktop com C++" e "Ferramentas C++ do Clang":
  `winget install Microsoft.VisualStudio.2022.BuildTools --override "--quiet --wait --add Microsoft.VisualStudio.Workload.VCTools --add Microsoft.VisualStudio.Component.VC.Llvm.Clang --includeRecommended"`
- CMake e Ninja: `winget install Kitware.CMake Ninja-build.Ninja`.
- Vulkan SDK, para a ponte do RSX. Foi testado com o 1.4.363.0.
- FFmpeg LGPL compartilhado, da série das DLLs, para os vídeos (`--ffmpeg <pasta com include/ e bin/>`).
- 16 GB de memória ou mais. Com menos memória, aumente `--arquivos`.
- O RPCS3 do usuário, para gerar o EBOOT.ELF e converter a libsre do firmware dele.

### ps3recomp com os patches

Base: ps3recomp 4e8f3ca8 (v0.18.0), o commit de `native/PS3RECOMP_COMMIT.txt`. Os três patches já contêm o
`ps3recomp-elfv1.patch`; não o aplique à parte.

```powershell
git clone https://github.com/sp00nznet/ps3recomp; cd ps3recomp; git checkout 4e8f3ca8
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gow3.patch    # runtime, SPURS, executor Wws, GCM, ferramentas
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gpu-1.patch   # gpu/rsx/Emu (RSX do RPCS3, GPL-2.0)
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gpu-2.patch   # o resto de gpu/ (ponte do ps3kit, GPL-2.0)
# dependências da ponte (os patches só registram os commits):
git clone https://github.com/KhronosGroup/glslang gpu\third_party\glslang; git -C gpu\third_party\glslang checkout f0bd0257c308
git clone https://github.com/asmjit/asmjit gpu\third_party\asmjit;       git -C gpu\third_party\asmjit checkout 416f7356967c
```

Notas:

- Num clone já usado, limpe também os arquivos ignorados antes de aplicar (`git clean -fdx`). Um
  `gpu/ps3rsx.cmake` velho faz o `gpu-2` falhar.
- Sem LF/CRLF uniformes, o `rsx_live_draw.c` pode diferir só no fim de linha. Isso não afeta a compilação.

### A ponte do RSX (MSVC; o código do RPCS3 não compila com clang-cl)

Num prompt "x64 Native Tools", com o `VULKAN_SDK` definido:

```bat
cmake -S ps3recomp\gpu -B <trabalho>\gpu-build -G Ninja -DCMAKE_C_COMPILER=cl -DCMAKE_CXX_COMPILER=cl -DCMAKE_BUILD_TYPE=Release
ninja -C <trabalho>\gpu-build ps3rsx_flip_smoke
```

**Toda mudança em `ps3recomp/gpu` exige compilar a ponte de novo.** O `gow3_build.py` liga a `ps3rsx.lib` pronta
e não percebe uma ponte velha.

### SPUs (programas embutidos, policy module e módulos de job)

1. Programas SPU embutidos (8). O Edge Zlib tem texto de assert depois do código, por isso recebe `--code-end`:
   ```powershell
   python ps3recomp\tools\build_spu_workloads.py --input <trabalho>\EBOOT.ELF --lifted <trabalho>\spu --out <trabalho>\spu\spu_workloads.c --constructor --code-end spu_83b0bc054de1b6ecba6f7dfa763ea2f2bcf2535183c567607bedbeeeb037ed9a=0xAA80
   ```
2. Policy module "Wws_Job": é um binário SPU cru, de 12.032 bytes em 0x49FF80, carregado em LS 0xA00.
   ```powershell
   python native\game\lift_pm.py <trabalho>\EBOOT.ELF --ps3recomp ps3recomp --ea 0x49FF80 --size 12032 --fp 0x7AE3FE49074DF128 --name pm_wwsjob --out <trabalho>\spu_pm
   python native\game\monta_spu_dir.py --programas <trabalho>\spu --pms <trabalho>\spu_pm --out <trabalho>\spu_dir
   ```
3. Módulos de job Wws (24, nativos):
   ```powershell
   python ps3recomp\tools\lift_jobmods.py --engine-elf <trabalho>\EBOOT.ELF --base-zero --out <trabalho>\spu_jobs --register <trabalho>\spu_jobs\jobmods_register.c
   ```
   **Sementes (recomendado, ~1 -> ~18 q/s reais):** depois do primeiro `compilar`, o passo opcional `sementes` roda
   o jogo com `SPU_INTERP_PCLOG`, divide os pcs por módulo (`native/tools/jobmod_seeds.py`) e retraduz os módulos de
   job com `--module-funcs`; as sementes ficam em `<trabalho>\seeds` (dados do jogo: não vão ao repositório).
   ```powershell
   python native\game\gow3_build.py <mesmas opções> --passos sementes --segundos-sementes 300
   python native\game\gow3_build.py <mesmas opções> --passos projeto,compilar
   ```
   Quanto mais do jogo a execução passar (abertura, fase, combate), mais entradas; rodar de novo junta as novas às
   anteriores. Teste de 02/12 (módulos traduzidos sem sementes, sem os ganchos da EDGE): 1,88 -> 18,55 q/s reais.

   **Executor nativo das listas EDGE (recomendado):** o passo opcional `executor` roda o jogo com o executor
   desligado e `SPU_WWSDUMP`, tira das execuções gravadas do gerenciador Wws o estado estável
   (`native/tools/wws_gera_const.py`, que confere as regras simulando o executor) e grava
   `<trabalho>\wws_exec\gow3_wws_const.h` (dados do jogo: não vão ao repositório); o despejo (~400 MB) é apagado.
   ```powershell
   python native\game\gow3_build.py <mesmas opções> --passos executor
   python native\game\gow3_build.py <mesmas opções> --passos projeto,compilar
   ```
   Teste de 02/12 (sementes do passo anterior, cabeçalho gerado do zero, sem os ganchos da EDGE): 18,97 q/s reais,
   executor com 0 divergências.

   **PGO do runtime (opcional, ~+1,1 q/s reais):** compile com `--runtime-pgo gerar`, rode ~310 s jogando a fase com
   `GOW3_PGO=170,290` e `LLVM_PROFILE_FILE=<trabalho>\pgo_rt\rt-%p.profraw`, junte com
   `llvm-profdata merge -o <trabalho>\pgo_rt\rt.profdata <trabalho>\pgo_rt\*.profraw` e recompile com
   `--runtime-pgo <trabalho>\pgo_rt\rt.profdata`.

   **Ciclos (opcional, ~+0,6 q/s reais):** o passo `ciclos` (precisa de `--ppu-reg-locais`/`--spu-jobs`, como o
   build normal) instrumenta os saltos entre as funções dos módulos de job, compila, roda o jogo e grava
   `<trabalho>\ciclos\ciclos.txt` (dados do jogo: não vão ao repositório). O `projeto` seguinte usa esse arquivo
   sozinho (fusão de laços SPU, `--spu-fundir-ciclo`) e regrava as fontes sem a instrumentação. Jogue durante a
   execução (combate): as contagens vêm do que rodar.
   ```powershell
   python native\game\gow3_build.py <mesmas opções> --passos ciclos --segundos-ciclos 300
   python native\game\gow3_build.py <mesmas opções> --passos projeto,compilar
   ```

### libsre (LLE seletivo da LFQueue)

O ps3recomp não tem `_cellSpursLFQueuePushBody`, e o consumidor da fila é o código SPU do jogo. Por isso a libsre
do firmware do usuário é recompilada e só a LFQueue é ligada a ela:

```powershell
# <lle> = <trabalho>\firmware\libsre_lle
# 1. o RPCS3 do usuário converte uma cópia da libsre do firmware (gera <trabalho>\firmware\rpcs3_conversao\libsre.prx)
copy <RPCS3>\dev_flash\sys\external\libsre.sprx <trabalho>\firmware\
python native\tools\converte_sprx.py <trabalho>\firmware\libsre.sprx <RPCS3>\rpcs3.exe
# 2. imagem, funções e importações
python ps3recomp\tools\lift_prx.py <trabalho>\firmware\rpcs3_conversao\libsre.prx --base 0x30000000 --output <lle>
# 3. as importações viram a lista [{library,nid,stub}] de --hle-stubs
python -c "import json,sys; d=json.load(open(sys.argv[1])); json.dump([{'library':l,'nid':n,'stub':s} for l,m in d.items() for n,s in m.items()], open(sys.argv[2],'w'))" <lle>\libsre_imports.json <lle>\libsre_hle_stubs.json
# 4. tradução
python ps3recomp\tools\ppu_lifter.py <lle>\libsre_image.bin --raw --base 0x30000000 --toc 0x30039AB0 --functions <lle>\libsre_functions.json --hle-stubs <lle>\libsre_hle_stubs.json --symbol-prefix libsre_ --single-file --header-name libsre_recomp.h --source-name libsre_recomp.cpp --output <lle>\lifted
```

`gow3_libsre_lle.cpp` carrega `libsre_image.bin` de junto do `.exe`, sem embutir a imagem. Sem a libsre o título
vira BLES00000 e o jogo não passa da inicialização. Nada derivado do firmware vai para o repositório.

### Compilar

```powershell
python native\game\gow3_build.py --jogo "<pasta do jogo>" --ps3recomp <ps3recomp> --trabalho <trabalho> --pular-videos --spu-jobs <trabalho>\spu_jobs --spu-dir <trabalho>\spu_dir --ffmpeg <ffmpeg> --rsx-rpcs3 <trabalho>\gpu-build
```

O build acha `<trabalho>\firmware\libsre_lle` sozinho. `--pular-videos` aplica a uma cópia local do EBOOT o patch
que deixa o X pular os vídeos, como no RPCS3.

### Save e cache

- **Save:** o jogo lê `BCES00510-USERDATA` em `<trabalho>/gamedata/dev_hdd0/home/00000001/savedata/`. Copie-o do
  RPCS3. Sem ele, o boot segue o caminho de "primeira vez". O save é do usuário e fica só no PC dele.
- **Saves do jogo** (validado em 18/11 com cópias dos saves do RPCS3 do Celso; os do RPCS3, `BCES00510-<data>`,
  podem ser copiados para a mesma pasta, com `cp -p`/`robocopy /COPY:DAT` para manter as datas):
  - O GOW3 pede a lista por data de modificação, decrescente, com o foco no topo. O primeiro item é o
    `BCES00510-AUTOSAVE`, que o próprio jogo atualiza a cada checkpoint ("(Guardar Automaticamente) <área>").
  - **Carregar** mostra essa lista para o jogador escolher. Aqui o runtime não desenha o diálogo do sistema e vale
    o foco inicial pedido pelo jogo (o autosave). `PS3_SAVEDATA_ESCOLHA=<diretório, sufixo da data ou índice>`
    simula outra escolha nos testes; não substitui a escolha pela interface.
  - **Morrer e "Reiniciar a partir do último ponto de verificação"** volta ao checkpoint sem ler arquivo (o jogo
    o guarda na memória).
  - **Salvar manualmente** é no ponto de save (R1), como no console: cria `BCES00510-AAMMDDhhmmss`.
  - O log mostra a lista ordenada, o foco, o diretório carregado (`LOAD dir=`) e o atualizado (`SAVE dir=`).
- **Cache:** o runtime guarda `/dev_hdd1` em `<pasta do jogo>\cache`. Um cache FIOS incompleto, deixado por uma
  execução interrompida, faz o jogo reabrir `cache.idx` sem parar. Para começar limpo, tire essa pasta dali.

## Comandos e variáveis úteis

### Execução

| Variável | Efeito |
|---|---|
| `PS3_RSX=live` | live draw D3D12 no lugar da ponte |
| `PS3_JANELA_FUNDO=1` | a janela não toma o foco; use em medidas |
| `GOW3_PPU_PRIO` | prioridade da thread principal do PPU (padrão: acima do normal) |
| `GOW3_WWS_EXEC=0` | desliga o executor Wws próprio |
| `GOW3_WWS_EXEC_STATS=<s>` | imprime as estatísticas do executor a cada s segundos |

### Medida

- **Benchmark principal (regra do projeto desde 09/12/2026):** o autosave de Gaia que leva direto ao combate com
  dezenas de mortos-vivos. É o padrão de desempenho até o fim do projeto; todos os A/B usam o mesmo roteiro, as
  mesmas configurações e os mesmos critérios.
  - Guarde uma cópia congelada desse save, identificada (manifesto SHA-256) e somente leitura. Antes de **cada**
    rodada, confira o manifesto e restaure dela a cópia de trabalho dos saves. Nunca grave na referência nem nos
    saves originais.
  - Roteiro: menu → Carregar → autosave; bloqueio periódico (L1) e ataques roteirizados, sem mexer em vida, dano ou
    lógica do jogo. Só as janelas em combate entram na conta, separadas por sinais verificáveis (vida do Kratos lida
    da memória, marcas do roteiro), não por um limite de q/s.
  - Referência inicial desta cena: ~37,5 q/s reais (08/12/2026). Não compare esse número com medidas de outros
    cenários. Pela avaliação de quem joga, é a cena mais pesada do jogo; isso é uma indicação, não uma comparação
    medida em todas as fases.
  - Os outros saves servem para testes rápidos (pelo menos 15 s de jogo depois de carregar: a área abre, responde aos
    comandos, imagem certa, sem falha evidente; se houver problema, o caso é registrado e testado mais a fundo). Eles
    não substituem a validação de progressão ou de estabilidade, e as decisões de desempenho saem só do benchmark.
- **Quadros reais:** use os flips do GCM (`[flip]`) ou o título da janela com a ponte. O `[fps]` antigo do live
  draw conta cada quadro duas vezes.
- **Velocidade do EDGE:** `SPURS_PM_STATS=10` mais o resumo `us/job(60s)`. O ruído é de ±0,7 us/job por execução.
  Compare sempre execuções alternadas, 12+12.
- **Exatidão de uma mudança no tradutor:**
  1. Grave os jobs com `SPU_JOBCAP`.
  2. Reproduza com `SPU_JOBREPLAY=<captura>,3,0,512` e `SPU_JOBREPLAY_CODE=<ea:tam:...>`.
  3. Compare os DMAs gravados (devem ser iguais) antes de qualquer A/B no jogo.
- **Mudanças de uma lista que não é EDGE** (por exemplo a fusão da folha, na lista 4): meça em ms de SPU por
  quadro por lista. O `us/job` das EDGE não as vê.

### Diagnóstico

Desde 17/11, quatro diagnósticos baratos vêm ligados por padrão: `PS3_RSX_FIFO_DIAG=1`,
`GOW3_FLAGWATCH=70038CEC`, `SPU_FLAGGUARD=70038CEC` e `GOW3_STALL=20`.

- `GOW3_DIAG=0` desliga os quatro.
- Uma variável definida no ambiente ou no `.env` prevalece sobre o padrão.
- O custo foi medido num A/B de 6+6 cenas e ficou dentro do ruído: us/job(60s) -0,22% (EP 0,34).

Os demais diagnósticos começam desligados.

| Variável | O que mostra |
|---|---|
| `PS3_RSX_FIFO_DIAG=1` | no erro de FIFO: os últimos 64 cabeçalhos, os últimos 32 saltos do get, e a memória na origem e no destino |
| `GOW3_STALL=<s>` | quando o jogo para: dump do SPURS, do flag e das listas |
| `SPU_FLAGGUARD=<ea>`, `GOW3_FLAGWATCH=<ea>` | escritas de SPU e do RSX numa palavra (ex.: o flag do RsxSync, 0x70038CEC) |
| `SPURS_FLAG_DBG=1` | cada mudança do workload flag |
| `SPURS_PM_TRACE=1` | cada execução de policy module |
| `SPU_SIG_TRACE_TS=<taskset>` | cada despertar de tarefa |
| `SPU_ATOM_EA=<ea>` | atômicos SPU numa linha |
| `GOW3_FIND=<valores>` | onde um u32 aparece na memória |
| `GOW3_DUMP=<ea:len>` | despejo de uma faixa de memória |
| `GOW3_PROF=<...>` | perfil por amostragem (use o exe e o `.map` do mesmo build) |

Os roteiros de teste usados no desenvolvimento ficam fora do repositório:

- inicializações em série;
- caçadas de travada;
- A/B alternado;
- combate com botões roteirizados.

## Problemas conhecidos

| Problema | Taxa | Estado |
|---|---|---|
| **Desync do FIFO do RSX:** o leitor da FIFO via a primeira palavra nova de uma linha (um salto-para-si trocado) e o resto ainda velho | Antes: 2 em ~340 cenas, depois 2 em 60 (caçada 7); 1 virou travada ("Dead FIFO") | Corrigido em 18/11: o PUT de SPU em memória mapeada para o RSX grava o salto-para-si da linha por último (`spu_put_copy`; `SPU_PUT_HOLE_ORDER=0` desliga). 0 em 40 cenas + 12 do A/B. O diagnóstico automático continua ligado |
| **Primeiro zero do flag do RsxSync perdido** (label 0x51 parado em 1, ~13 s) | 1 em ~400 execuções com o lock; 0 em 200 inicializações seguidas | Aberto, com diagnóstico automático. **Não** é o mecanismo antigo do label 0x51, já corrigido pelo lock |
| **"Patamares" de us/job ~2x**, agrupados no tempo, nos dois executáveis de um A/B (15/11) | não se repetiram | Causa desconhecida. `maquina.ps1` agora registra o estado da máquina durante as medidas |
| O Kratos morre em testes longos sem comando ("Estás morto") | — | É o jogo, não um erro |
| `--passos compilar` falha ("PAROU") se o exe ainda estiver aberto | — | Feche o exe e repita |
| Nome dos saves novos com data errada (`BCES00510-18446743773817603022`) | sempre, no Windows | Corrigido em 18/11: a syscall 145 (`time()`) dava o tempo desde que o PC ligou, não a hora real |
| Lista de saves na ordem alfabética do Windows: "Carregar" abria um save manual em vez do autosave | sempre | Corrigido em 18/11: a lista segue `sortType`/`sortOrder` e o foco (`focusPosition`) pedidos pelo jogo |
| O diálogo de escolha de save do sistema não é desenhado (vale o foco inicial do jogo) | — | Aberto; `PS3_SAVEDATA_ESCOLHA` para testes |
| **Instalação só a partir do repositório roda lenta:** compila e joga (boot, menu, fase, autosave), mas a ~1 q/s | sempre (18/11) | Em parte resolvido. O caminho rápido usa dados gerados aqui e que não vão ao repositório: as sementes dos módulos de job (sem elas o job EDGE custa ~950 us, quase tudo no interpretador), `wws_exec\gow3_wws_const.h` (executor) e `edge_nativo\` (ganchos). Instalação limpa + sementes: 35,5 us/job, 9,9 q/s; + executor e ganchos: 29,0 us/job, 12,2 q/s (= o nosso). **02/12: os passos `sementes` e `executor` geram as sementes e o `gow3_wws_const.h` na máquina do usuário (1,88 -> 18,97 q/s reais no teste, sem os ganchos).** Falta gerar os ganchos da EDGE (`edge_nativo`), hoje pouco relevantes no quadro |
| Progressão além da Tumba de Ares | — | Na fila |

Nada do que é gerado (código traduzido, executável, logs com endereços do jogo) deve ir para o GitHub. A guarda
do repositório (`native/tools/check_no_game_data.py`) bloqueia.
