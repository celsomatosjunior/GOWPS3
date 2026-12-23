# Histórico do GOW3 nativo

O diário do projeto: decisões, medidas, experimentos descartados e o porquê. O estado atual está em
[ESTADO_ATUAL](../docs/ESTADO_ATUAL.md); a instalação, no [LEIA-ME](LEIA-ME.md).

Reorganizado em 11/12/2026: as entradas estão por mês, em ordem cronológica (do mais antigo para o mais novo), com
o texto original. Cada número segue a medida da sua época ([MEDICOES](../docs/MEDICOES.md), "Histórico dos
protocolos"). Até a correção da métrica (11/11/2026, noite), os q/s e "fps" vindos do contador `[fps]` do live draw
contam cada quadro duas vezes; as entradas desse período que citam essas taxas levam a marca **[contador duplo]**
(valores ditos "reais" ou contados por `[flip]` não devem ser divididos). Os demais valores não devem ser divididos.

## Índice

### [Outubro de 2026](#outubro-de-2026)
- 28/10 — Onde está (28/10/2026)
- Compilar sobre o ps3kit (ramo `gow3`)
- Estado em 29/10/2026, 20h55: o Novo Jogo chega ao PSDNINT.M2V (fase do Poseidon) em 330 s, sem SPU parado.
- Feito em 29/10 à noite:
- Fase com imagem (29/10, 21h40): os volumes 64x32 FP16 (formato 0xBA, linear, 3D) da fase não eram
- 30/10 à tarde: perfil da fase com imagem igual ao anterior: a SPU da frente da fila fica no código de
- Controle (31/10): o Celso testou; a ~5 quadros/s não dá para jogar. O teste do controle fica para quando a

### [Novembro de 2026](#novembro-de-2026)
- 02/11 (trabalho autônomo; commits só locais desde 01/11, à espera do envio de terça):
- 03/11 (terça; envio semanal feito aos dois repositórios às 8h50):
- Próxima ação exata (05/11): o fps depende do tempo de SPU das listas EDGE por quadro (`edge_ms.py`,
- 05/11 à tarde: ideias do Arnaldo (repositório público arnaldolima1/gow-ascension-pc, MIT, e o plano dele no
- 11/11: código do Arnaldo e gravação/reprodução de jobs (em andamento).
- 11/11 (tarde): ponte do RSX do RPCS3 (do ps3kit), em andamento. O Arnaldo autorizou usar e publicar todo o
- 11/11/2026 (noite): ponte do RSX do RPCS3 e correção da métrica de quadros.
- 11/11/2026 (noite, 2): contadores de quadros, validação do reprodutor de jobs e onde vai o tempo do EDGE.
- 12/11/2026: ascension-native do Arnaldo (acesso dado hoje) aplicado ao EDGE do GOW3.
- 12/11/2026 noite: executor Wws próprio para as listas EDGE (ramo `wws-exec` aqui, `gow3-wws` no ps3recomp;
- 13/11/2026 tarde: geração de código SPU (ramo `tradutor-spu` aqui e no ps3recomp; autorizado pelo Celso;
- 15/11/2026: pacote fundido; fronteira das chamadas (ramos `tradutor-spu-2` aqui e no ps3recomp).
- 17/11/2026: integração validada (`integra-17nov` aqui e no ps3recomp, autorização do Celso de 17/11).
- 17/11/2026 noite: fila nova do Celso (FIFO até 2 dias, módulo 218, origens, LEIA-ME condensado, RPCS3).
- 18/11/2026: causa do desync da FIFO encontrada (ramos `fifo-buraco` aqui e no ps3recomp).
- 18/11/2026 (tarde): carregar e salvar com saves reais; hora do sistema no Windows.
- 18/11/2026 (fim de tarde): validação da instalação limpa (pasta `Projetos\instala18`).
- 18/11/2026 (noite): missão 60 q/s -- perfil da versão funcional e escolha do alvo.
- 21/11/2026 (madrugada): RZ no padrão; saves e instalação conferidos; mapa do caminho direto em curso.
- 21/11/2026 (manhã): caminho direto do GOW3 no padrão.
- 23/11/2026: registro 03 18 no caminho direto, no padrão.
- 24/11/2026: recarga do módulo EDGE sem o caminho do canal, no padrão.
- 25/11/2026: listas EDGE em até 3 SPUs, no padrão (+4,2 quadros reais/s).
- 26/11/2026: registradores do PPU em variáveis locais nas funções quentes (+0,5 quadro real/s).

### [Dezembro de 2026](#dezembro-de-2026)
- 01/12/2026: mapa do caminho crítico do quadro; fusão de laços SPU (exata, sem ganho de q/s, desligada).
- 02/12/2026: a instalação limpa gera os próprios dados locais (passos `sementes` e `executor`): ~1 -> ~19 q/s r…
- 02/12/2026 (tarde): MLAA com os DMAs de volta — ~18,6 -> ~22,3 q/s reais (INTEGRADO).
- 02/12/2026 (noite): RenderJobs e BatchJobList em 2 SPUs — ~22,6 -> ~23,9 q/s reais (INTEGRADO).
- 02/12/2026 (noite): fusão de laços SPU passa a render — +0,6 q/s reais (padrão local).
- 03/12/2026: VMX rápido no PPU por padrão — ~24,8 -> ~27,7 q/s reais (INTEGRADO).
- 03/12/2026 (manhã): sementes das falhas de despacho — +0,7 q/s reais; captura automática no passo sementes.
- 03/12/2026 (tarde): entrada enxuta do desvio indireto SPU — +0,57 q/s reais (INTEGRADO, `SPU_IB_LEAN=1`).
- 04/12/2026 (madrugada): medições — quanto valem os ganchos EDGE locais e onde está o quadro agora.
- 04/12/2026 (tarde): módulo SPU independente de posição da BatchJobList traduzido — +2,2 q/s reais (~28,3 -> ~3…
- 06/12/2026: instância SPURS "Little" em 2 SPUs por padrão — +1,96 q/s reais (~31 -> ~33).
- 06/12/2026 (noite): VMX em SSE no PPU + RenderJobs em até 3 SPUs — +0,86 q/s reais (~33 -> ~34).
- 07/12/2026: comparações/conversões float do SPU pelo host + 337 funções PPU em locais — +0,61 q/s reais (media…
- 07/12/2026 (tarde): PGO do runtime — +1,11 q/s reais (medianas).
- 08/12/2026: skinning da EDGE mais rápido — +1,49 q/s reais (medianas). Núcleo só local, não publicado.
- 09/12/2026: série ak3 iniciada fora da ordem pela retomada automática, e a correção (reserva da tarefa).
- 10/12/2026: resultado da série ak3 e sombra no combate.
- 10/12/2026: segundo cenário de medida (início de Gaia) e A/A nos dois cenários.
- 10/12/2026: protocolo v1.4 e cache de shaders frio contra quente (série cc1).
- 10/12/2026 (noite): janela de 60 s avaliada e reprovada; passagem automática de bloco na reserva.
- 11/12/2026 (madrugada): sk3 e o pacote sk3 + runtime AVX2 sem ganho; sensibilidade no Gaia em Titan.
- 11/12/2026 (manhã): o trecho pesado do início do combate é trabalho do PPU; vperm por PSHUFB sem ganho.
- 11/12/2026 (tarde): decisões do Celso sobre a medida e envio extra.
- 11/12/2026 (noite): pacote por acúmulo pa1 inconclusivo; documentação reorganizada
- 11/12 — Trechos movidos do LEIA-ME
- 12/12/2026: a colisão do início do combate pesa pelo número de chamadas; 0x247E5C sem série própria.
- 15/12/2026: onde vai o tempo da EDGE e do ModelServerPrep; um único chat responsável.
- 16–17/12/2026: executor nativo do ModelServerPrep (wid 4) validado e integrado.
- 17/12/2026: proteção do módulo reenviado (O1 arquivada, O2 desligada) e o GOW3_PROF diante de travas.

### [Instruções antigas](#instruções-antigas-outubro-de-2026-mantidas-como-registro)
- Guia de instalação de outubro de 2026 (não vale mais)

---

## Outubro de 2026

### Onde está (28/10/2026)

- Recompilação: 11.060 funções reais, nenhuma instrução sem tradução. Os TODO restantes estão só nas
  7.855 "funções" extras, que são dados lidos como código. `GOW3Native.exe` (117 MB), compilado com
  clang-cl em cerca de 5 minutos.
- Inicialização: módulos do sistema, SPURS "Big"/"Little", threads FIOS, abertura dos PSARC, GCM e
  janela D3D12. Os 8 SPUs e o PM foram resolvidos.
- LFQueue resolvida com LLE seletivo da libsre (abaixo): o Edge Zlib descompacta (1.510 blocos em 77 s),
  o jogo cria as threads de áudio, adiciona 12 workloads Wws_Job e abre `CINEMATICS/SMLOGO.M2V`.
- FIFO do RSX fluindo: o jogo grava `put` e o drenador o consome (o `put` alterna entre dois buffers).
  Duas correções no `cellGcmSys` (no `ps3recomp-gow3.patch`): a cópia da tabela de offsets que
  `cellGcmGetOffsetTable` entrega fica viva a cada map/unmap (antes o GOW3 lia uma cópia velha e gravava
  `put = 0xFFFFFFFF`), e um `put` sem IO mapeado não é perseguido (antes a varredura de get..put com 4 GB
  travava a thread da janela, e o Windows a fechava por Application Hang).
- Laço de quadros rodando: ~80 flips/s (`IntroLoaderThread` envia um CLEAR, o marcador de flip 0xFEAD e um
  SEMAPHORE_ACQUIRE por quadro). A tela é preta: só limpezas.
- Tela de boot (``IntroLoaderThread``, ``/INTRO/BOOT0_BCES00510.GTF``): termina sozinha em ~16 s, como no RPCS3
  sem patches (~13 s). Precisou do título correto (PARAM.SFO) e de um save ``BCES00510-USERDATA``.
- **Atenção ao comparar com o RPCS3:** o RPCS3 do usuário tem patches da comunidade ligados para o GOW3
  ("Skip intro", "Skip any videos with X", "Disable MLAA" etc.). Para um gabarito fiel, rodar sem o
  ``config/patch_config.yml`` (guardar uma cópia e restaurar depois), como faz a sessão de 28/10.
- Depois da tela de boot: o jogo registra os tratadores de vblank e de usuário, lê o controle e desenha
  (shaders do jogo, render-to-texture 1280x720). ``ps3recomp-gow3.patch`` traz ``_cellSpursTaskAttribute2Initialize``,
  ``cellSpursCreateTask2``, ``cellSpursGetWorkloadFlag`` e ``_cellSpursWorkloadFlagReceiver`` (receptor 0xFF no init).
  A tela de boot termina aos ~13 s em todas as execuções (o receptor do workload flag usa uma troca atômica;
  com o lock global do lock-line a thread principal travava dentro dele).
- **Laço principal fechando quadros (29/10/2026).** A cadeia de cada quadro, achada com o gabarito do
  RPCS3 lido pela sonda GDB (`native/tools/rpcs3_gdb_amostra.py`):
  1. o RSX grava um `GET_REPORT` em memória principal cujo campo de preenchimento (zero) cai em cima do
     workload flag do SPURS (`spurs+0x6C`), e outros três em `0x7003ACB0/C0/D0`, um por buffer;
  2. o flag em zero dispara o workload `Wws_Job/RsxSync` (wid 11), cujo job (código SPU em 0x426B80) sinaliza
     as 5 tarefas MLAA do taskset 0x70041A80;
  3. cada tarefa MLAA desconta 1 de um contador Wws (`0x64AA78/7C/80`, começa em 5; `0x0000FF00` = livre);
  4. com ele livre, os jobs `Wws_Job/EDGE0..2` rodam e zeram o contador do buffer triplo (`S+0x40+i*4`) que
     `func_0028DA14` espera.

  Três correções:
  - o kernel do SPURS travava ao consumir o flag (`vm_write32` dentro do lock-line, que ele mesmo pega);
  - o RSX precisa esperar os SPUs como no hardware: `GCM_SEMA_ACQUIRE=1` e `GCM_PARK_GRACE_MS` longo, que o
    passo `rodar` agora liga por padrão. Sem isso o RSX terminava dois quadros de uma vez, os dois sinais do
    RsxSync se fundiam e duas tarefas MLAA pulavam um quadro;
  - o WAIT_SIGNAL do runtime consome o bit `signalled` no mesmo instante em que o vê, como o kernel do SPURS.

  Resultado, em 3 de 3 execuções de 70 s: o jogo sai da espera, abre `CINEMATICS/SMLOGO.M2V` no `cellVdec`
  (330 unidades decodificadas) e os flips continuam.
- Depois do logo, em execuções de 2–3 min, aparece uma imagem do jogo (nuvens, relevo e raios, com cores
  erradas, rosadas), mas ela fica parada. O jogo segue a ~38 quadros/s (o label 0x480 do RSX sobe ~190 a
  cada 5 s), porém o backend recebe só ~3 desenhos de tela inteira por quadro, sem geometria
  (`PERF=1`: "0k verts"). Pontas a seguir:
  - as tarefas MLAA leem e gravam o quadro na memória principal (EA 0x70A80000, 5120 bytes por linha;
    `SPU_DMA_IMG=315634988` mostra as listas DMA), mas o backend D3D12 não grava nessa memória o que a GPU
    desenha, nem relê o que os SPUs escreveram;
  - os jobs Wws (Edge e os outros) são carregados em tempo de execução e rodam no interpretador SPU.
- **Vídeo (29/10/2026):** `--ffmpeg <pasta>` liga a decodificação real no `cellVdec`. A pasta é um FFmpeg
  LGPL compartilhado da série das DLLs (9.0: `avcodec-63`, `avutil-61`; por exemplo
  `ffmpeg-n9.0-latest-win64-lgpl-shared-9.0` do BtbN). O build passa os cabeçalhos ao CMake e copia as DLLs
  para junto do .exe; nada disso vai para o repositório. Duas correções no `cellVdec`
  (`ps3recomp-gow3.patch`):
  - com a fila de imagens cheia, o AU fica guardado e recebe o AUDONE quando o jogo tira uma imagem; antes o
    runtime respondia BUSY sem AUDONE e o player parava no quadro 18;
  - o "idle drain" fica desligado para o GOW3 (`VDEC_IDLE_DRAIN_MS=0`): o flush dele apagava as referências
    e as AUs seguintes não davam imagem.

  Com isso o `SMLOGO.M2V` decodifica inteiro, e as imagens corretas chegam à memória (0x75200000, RGBA). Na
  tela, porém, ainda não aparecem.
- **Imagem na tela (29/10/2026): o logo da Santa Monica e a abertura da história, com as legendas em
  português.** O que mudou:
  - o passo `rodar` liga o motor "live draw" (`RSX_LIVE_DRAW=1`); `gow3_rsx.cpp` escolhe o motor em tempo de
    execução e o `gow3_build.py` (`use_gow3_rsx`) troca os `rsx_backend_*` do `main.cpp` do modelo;
  - com o fim do código pelas seções executáveis (PR #1 do Arnaldo), a tradução caiu de 1,3 GB para 73 MB de
    C++ (11.482 funções, nenhuma instrução sem tradução), o executável de 119 para 58 MB e a compilação do zero
    para ~3,5 min.

  Numa execução de 120 s: 4.430 flips (~37/s) e 1.314 AUs de vídeo, sem erros. `LD_FRAME_DUMP=<pasta>`
  (com `LD_FRAME_DUMP_EVERY`) salva os quadros do live draw.
- **Menu principal (29/10/2026).** O caminho até ele:
  1. compilar com `--pular-videos`, que aplica numa cópia local do EBOOT (`EBOOT.pular_videos.ELF`) o patch
     "Skip any videos with X button" dos patches da comunidade do RPCS3 (autor: illusion; EBOOT 1.00:
     `be16 0x0026FD18 = 0x901F`, ou seja, `stw r6,0xF5C(r31)` vira `stw r0,0xF5C(r31)`). O build confere a
     instrução original antes de trocar;
  2. rodar apertando X a cada 4 s (`PAD_SCRIPT`), o que fecha o `SMLOGO.M2V` e o `OPENINGCREDITS.M2V`.

  Por volta de 1 min 40 s aparece o menu em português: "Novo Jogo, Carregar, Opções, Tesouros", com
  "X – Seleccionar". O fundo do menu ainda sai quase branco. Sem o patch, a abertura completa leva vários
  minutos, até a cena desenhada em tempo real de Gaia escalando o Olimpo.
- **Fundo do menu (29/10/2026).** O passe final de composição amostra uma LUT de color grading de 32×32
  (`u1[1:0x021AD900]`, uma textura 3D). O live draw só decodifica texturas 2D: no lugar dela entrava a
  textura branca (`SRV_WHITE`), e a imagem estourava. Com o patch "Disable Color Grading (Speedboost)" o
  fundo aparece: o rosto do Kratos, as lâminas e o fogo. **Corrigido no mesmo dia:** o live draw passou a
  decodificar texturas 3D lineares (`decode_guest_texture_3d`, SRV `TEXTURE3D`, unidades 3D declaradas
  `Texture3D` no shader via `vol_mask`, que também entra na chave do PSO e na do cache de shaders). Com isso o
  fundo aparece com a LUT verdadeira, sem o patch. O patch continua disponível como alternativa.
- **Patches de terceiros do RPCS3:**
  - `--patch-rpcs3 "<nome>"` (repetível) aplica patches PPU do `patch.yml` que o RPCS3 do usuário baixa
    (`native/tools/rpcs3_patches.py --patch-yml <rpcs3>\patches\patch.yml --listar` mostra os 9 do GOW3 1.00);
  - o build lê só o arquivo do usuário, e nenhum patch é copiado para o repositório;
  - cada aplicação é registrada no log do passo `elf`, com os bytes antes e depois.
- **Receita reproduzível do menu:**
  1. compilar com `--pular-videos` (o patch "Disable Color Grading" já não é necessário);
  2. rodar com `PAD_SCRIPT` apertando X a cada 4 s entre 15 e 75 s.

  O menu aparece com o fundo, e X leva até "Escolher Dificuldade". Com `cellSpursJoinTask2` implementado (o
  jogo junta as 5 tarefas de um Taskset2 que reinicia a cada quadro; o import faltava) e os toques espaçados
  de 15 s, a dificuldade é aceita e o jogo abre o `OPENINGINT.M2V`, a abertura do Novo Jogo. Atenção ao
  `PAD_SCRIPT`: cada toque dura 40 leituras do controle, uns 6 s a 7 quadros/s; toques mais próximos que isso
  viram um botão segurado, sem aperto novo. Numa execução de 9 min a abertura do Novo Jogo segue com a narração em
  português ("Uma vitória que acabou com a 'Grande Guerra'...", "Nascido das profundezas do submundo"); numa
  execução de 15 min ela termina (close do Kratos desenhado pelo motor), vem a tela de carregamento e o jogo
  abre o `PSDNINT.M2V`, a introdução do Poseidon que abre a primeira fase. Nesse ponto o ritmo cai para ~3
  quadros/s; o próximo alvo é o desempenho (os jobs Wws ainda rodam no interpretador SPU).
- **Plano para o desempenho (jobs Wws nativos).** O EBOOT traz 25 módulos de job SPU, ~2,3 MB de LS no
  total. Cada módulo começa com 4 instruções `ila` (a assinatura), seguidas de `entryOffset` e do tamanho na LS,
  com bss. Não há a marca `C0DEC0DE` que o `extract_jobmods.py` do LBP procura. Passos:
  1. extrair os módulos do EBOOT (tamanho real = até o próximo cabeçalho);
  2. achar o endereço de carga na LS que o PM `pm_wwsjob` usa para o código do job (ver as listas DMA e os pcs
     do microstep do interpretador);
  3. traduzi-los com o `tools/lift_jobmods.py`, um prefixo de símbolo por módulo;
  4. generalizar no `spu_channels.c` o reconhecimento do módulo residente pela assinatura `ila`, que hoje só
     vale para o PM do LBP (`image_id == 2`).

  **Feito (29/10/2026):** o `tools/lift_jobmods.py --engine-elf <EBOOT.ELF> --out <trabalho>\spu_jobs
  --symbol-prefix gow3` acha 5 módulos embutidos no EBOOT, entre eles os dois que o PM carrega em LS 0x4000
  (de 0x4B5C00 e 0x4EFA80), e os traduz sem perda (3 instruções sem suporte num deles). `gow3_build.py
  --spu-jobs <pasta>` os compila no executável; eles se registram como regiões verificadas pelo EA de origem.
  O jogo chega à abertura do Novo Jogo como antes, mas o ritmo não muda: o job do módulo de 0x4B5C00 salta
  para código depois do `code_end` calculado (0x1EC00), alcançado só por salto indireto, e roda dali no
  interpretador. Semear 0x1EC0C (`LBP_JOBMOD_EXTRA_FUNCS`) só levou o fim a 0x1EC28. Próximo passo: registrar
  no runtime todos os pcs em que o interpretador entra e passá-los como sementes ao `lift_jobmods.py`.

  Referência de como o Ascension resolveu: `libs/spu_hle/gowa_drawcmd` e `GOWA_WWS_EXEC`, no ps3kit
  (ver `native/docs/PS3KIT_COMPARACAO.md`). Versões: `gow3-menu-v1` (menu sem fundo),
  `gow3-menu-v2` (fundo com o patch de color grading) e `gow3-menu-v3` (fundo com a LUT 3D verdadeira).
- Diagnóstico novo do live draw:
  - `LD_DRAWLOG=<quadro>,<n>`: o alvo e as texturas de cada desenho;
  - `LD_DRAW_DUMP_FROM=<quadro>`;
  - `LD_BLIT_LOG=1`: as cópias NV3089 feitas na GPU;
  - `LD_BLIT_READBACK=1`: copia para a memória do jogo o que a GPU copiou para a memória principal;
  - `PS3_JANELA_FUNDO=1`: a janela abre minimizada e sem roubar o foco, para testes sem ninguém no PC.

  O live draw passou a decodificar texturas D8R8G8B8 (0x9E).
- Comparação com o ps3kit do Arnaldo: `native/docs/PS3KIT_COMPARACAO.md`.
- Controle sem ninguém no PC: `PAD_SCRIPT="<s>:<máscara>,..."` aperta botões em segundos dados (START 0x0008,
  CROSS 0x4000, CIRCLE 0x2000, DOWN 0x0040, UP 0x0010), e `PAD_FILE=<arquivo>` aperta o que for escrito no
  arquivo. Os dois são do `cellPad` do ps3recomp.

### Compilar sobre o ps3kit (ramo `gow3`)

O ps3kit (`arnaldolima1/ps3kit`, privado) tem um ramo `gow3`, tirado do `master`, e cinco ramos de correção
com PR para ele. Cada ramo traz uma correção que o ps3kit não tinha:

| Ramo | O que traz |
|---|---|
| `gow3-spurs-workload-flag` | workload flag, receptor e disparo no kernel |
| `gow3-wait-signal-take` | WAIT_SIGNAL consome o sinal ao vê-lo |
| `gow3-spu-workloads-code-end` | `--code-end` no `build_spu_workloads.py` |
| `gow3-spurs-taskset-find` | taskset de um (spurs, wid, task), para o LLE da LFQueue |
| `gow3-template-live-draw` | `RSX_LIVE_DRAW=1` no `main.cpp` do modelo |

Sobre o ps3kit não se aplica nenhum dos nossos `.patch`: o `ppu_lifter.py` dele já tem `--toc`, e as
correções vão nos ramos. Para testar tudo junto, junte os cinco ramos num ramo local (aqui,
`gow3-integracao`) e passe o checkout como `--ps3recomp`. O `gow3_build.py` reconhece o modelo do ps3kit: não
mexe no `main.cpp` se ele já escolhe o live draw, e define também `GCM_PARK_WAIT_MS`, o nome do ps3kit para a
espera do park.

```powershell
python <ps3kit>\tools\build_spu_workloads.py --input <trabalho>\EBOOT.ELF --lifted <trabalho>\spu --out <trabalho>\spu\spu_workloads.c --constructor --code-end spu_83b0bc054de1b6ecba6f7dfa763ea2f2bcf2535183c567607bedbeeeb037ed9a=0xAA80
python native\game\lift_pm.py <trabalho>\EBOOT.ELF --ps3recomp <ps3kit> --ea 0x49FF80 --size 12032 --fp 0x7AE3FE49074DF128 --name pm_wwsjob --out <trabalho>\spu_pm
python native\game\monta_spu_dir.py --programas <trabalho>\spu --pms <trabalho>\spu_pm --out <trabalho>\spu_dir
# libsre: lift_prx.py e ppu_lifter.py --raw do ps3kit, como na seção do LLE abaixo
python native\game\gow3_build.py --ps3recomp <ps3kit> --trabalho <trabalho> --spu-dir <trabalho>\spu_dir --lle-libsre <lle> --ffmpeg <ffmpeg> ...
```

**Resultado (29/10/2026):**
- as ferramentas do ps3kit traduzem tudo: os 8 programas SPU registrados (com `--code-end`), o PM e a
  libsre, e 11.482 funções PPU sem nenhuma instrução sem tradução;
- o executável compila (81 MB) e roda 120 s sem erros nem NIDs faltando, com o live draw ligado pelo modelo e
  a LFQueue na libsre real (os sinais chegam à tarefa Edge Zlib);
- **ainda não chega ao logo**. Os flips param aos ~17 s, o receptor do workload flag não é chamado e o
  `SMLOGO.M2V` é reaberto várias vezes. Há também um desvio do policy module Wws para LS 0x9D4 (o serviço
  "select workload" do kernel fica em 0x9D0), que na v0.18 não acontece. O ponto provável é a resposta
  nova do poll do ps3kit (`spu_branch_service`) ou o microstep do interpretador. Na v0.18 o mesmo jogo
  mostra o logo e a abertura, então a v0.18 continua sendo a base do dia a dia.
- **Com o backend D3D12 antigo (sem live draw) o quadro passava pela memória do PS3 e não aparecia:** Por quadro, o jogo:
  1. desenha no buffer de tela (local 0x0 / 0x384000 / 0x708000);
  2. copia-o com o NV3089 para a memória principal (0x70A80000), onde as tarefas MLAA filtram;
  3. compõe a tela a partir de uma textura em 0xC1194000.

  O backend D3D12 desenha na GPU do PC e não grava o resultado na memória do PS3, então essas cópias movem
  zeros. Falta ler os alvos de render de volta da GPU antes das cópias, e subir de novo as texturas que os
  SPUs reescrevem.
- Diagnóstico: `SPURS_PM_TRACE=1` (cada execução de policy module), `SPURS_FLAG_DBG=1` (mudanças do workload
  flag), `SPU_SIG_TRACE_TS=<taskset>` (cada despertar de tarefa), `SPU_ATOM_EA=<ea>` (atômicos SPU numa linha,
  com a thread), e no `gow3_diag.cpp` `GOW3_FIND=<valores>` (onde um u32 aparece na memória) e
  `GOW3_DUMP=<ea:len>`.
- Título: `gow3_libsre_lle.cpp` chama `cellGame_init_from_paramsfo` (antes o HLE respondia BLES00000).

### Estado em 29/10/2026, 20h55: o Novo Jogo chega ao PSDNINT.M2V (fase do Poseidon) em 330 s, sem SPU parado.

Estado em 29/10/2026, 20h55: o Novo Jogo chega ao PSDNINT.M2V (fase do Poseidon) em 330 s, sem SPU parado.
Pasta de trabalho principal: `Projetos\GOW3_trabalho`.

### Feito em 29/10 à noite:

**[contador duplo]**

**Feito em 29/10 à noite:**
- Os 24 módulos de job Wws do EBOOT são nativos: `lift_jobmods.py --engine-elf ... --base-zero` (19 deles têm
  base 0 no cabeçalho e rodam em LS 0x4000, confirmado pelo cabeçalho em 0x4000 no `SPU_INTERP_PCLOG`).
- Sementes por módulo: `native/tools/jobmod_seeds.py --trabalho <pasta> --manifesto <manifesto com --base-zero>
  pcs1.txt pcs2.txt` divide os pcs do interpretador pelo módulo residente e imprime os `--module-funcs`. Duas
  rodadas levaram de 504 para 407 pcs no interpretador; o que resta é quase todo do `jobmod_baf5d88ebb3b`:
  cópias de 3 rotinas curtas (EA 0x52B720..0x52B860, logo antes do módulo) postas pelo job em vários endereços
  de LS. Traduzir por endereço não resolve; ficou para depois (não é o gargalo, ver perfil).
- Código SPU com SIMD do host (`--spu-simd avx2`, padrão): fase de ~1,7 q/s para ~3 q/s (picos de 4,2).
- `GOW3_PROF=<início>,<segundos>` (perfil por amostragem do RIP). Resolver com o `.map` do build.
- Atenção: sem `--lle-libsre` o título vira BLES00000 e o jogo não passa da inicialização; o `gow3_build.py`
  agora usa `<trabalho>\firmware\libsre_lle` sozinho quando existe.

### Fase com imagem (29/10, 21h40): os volumes 64x32 FP16 (formato 0xBA, linear, 3D) da fase não eram

**Fase com imagem (29/10, 21h40):** os volumes 64x32 FP16 (formato 0xBA, linear, 3D) da fase não eram
decodificados e caíam no SRV branco, e a tela inteira ficava de uma cor só. Com o `decode_guest_texture_3d` em
R16G16B16A16_FLOAT a fase aparece (Kratos em combate, com o HUD), `decodefail=0`, e os flips subiram para ~14/s
no mesmo teste de 330 s. Versão preservada: tag `gow3-fase-v1` e `Projetos\versoes\gow3-fase-v1\rodar_fase.ps1`.

**Perfil da fase (AVX2, antes da correção dos volumes):** a thread principal do PPU fica ~81% esperando em
`func_0028DA14` (o buffer triplo que os jobs EDGE liberam); uma thread SPU fica ~80% ocupada no código do
`jobmod_14561cbb02eb` (o resto: `spu_coh_notify_write`, despacho indireto). Cada workload Wws tem
maxContention=1, então a fila de um job chain é serial, como no PS3.

**Controle na fase:** o teste A/B (mesma receita com e sem `PAD_STICK` de 295 a 325 s) não decide: as duas
execuções já divergem antes do comando (o jogo não é determinístico entre execuções), então os quadros não isolam
o efeito do analógico. O controle chega ao jogo (os menus respondem ao X do `PAD_SCRIPT`).

### 30/10 à tarde: perfil da fase com imagem igual ao anterior: a SPU da frente da fila fica no código de

**30/10 à tarde:** perfil da fase com imagem igual ao anterior: a SPU da frente da fila fica no código de
`jobmod_14561cbb02eb` (função 0x10E20: leituras de LS, fm/fma e shufb em sequência, transformação de vértices).
O passo `rodar` liga `SPU_MFC_LOOKUP_CACHE=1` (tirou o `mfc_for` do perfil, sem regressão). O próximo ganho grande
de SPU pede mudar o tradutor para manter os registradores SPU em variáveis locais em vez de `ctx->gpr` na
memória (trabalho maior).

### Controle (31/10): o Celso testou; a ~5 quadros/s não dá para jogar. O teste do controle fica para quando a

**[contador duplo]**

**Controle (31/10):** o Celso testou; a ~5 quadros/s não dá para jogar. O teste do controle fica para quando a
fase estiver mais rápida.

---

## Novembro de 2026

### 02/11 (trabalho autônomo; commits só locais desde 01/11, à espera do envio de terça):

**[contador duplo]**

**02/11 (trabalho autônomo; commits só locais desde 01/11, à espera do envio de terça):**
- Registradores SPU em variáveis locais: `ps3recomp/tools/spu_reg_locals.py` (`spu_lifter.py --reg-locals` e
  `lift_jobmods.py --reg-locals`, desligado por padrão no ps3recomp, com `tools/test_spu_reg_locals.py`). O
  `gow3_build.py` aplica a reescrita às cópias dos módulos de job no projeto (`--spu-reg-locais`, padrão ligado). Só
  entram funções de até 600 linhas e 8 escapes. Ganho pequeno sozinho (a 0x10E20 passou de 7,8% para 6,6% das amostras).
- Armadilha: no clang-cl o `-Wall` do modelo vale `-Weverything`, e a análise dos avisos levava mais de 30 min
  por módulo. As fontes SPU agora compilam com `-w`; o build todo leva ~3 min.
- **Ponto flutuante aproximado** (`--spu-float aprox`, padrão; `SPU_FLOAT_APPROX` no `spu_helpers.h`): fa/fs/fm/fma/
  fms/fnms viram operações nativas do host, como o "approximate xfloat" padrão do RPCS3. Valores com expoente 255
  (máscaras 0xFFFFFFFF, faixa estendida) saturam em ±FLT_MAX, e zeros/denormais viram +0. Sem a saturação a tela
  da fase ficava amarela (NaN). Fase: média de **~4,6 para ~6,1-6,4 quadros/s** (picos de 15-18), imagem correta,
  sem "identical transfers", `decodefail=0`. Versão preservada: tag `gow3-fase-v2` e `Projetos\versoes\gow3-fase-v2`.
  `--spu-float exato` volta à emulação bit a bit.
- SPURS: a escolha do workload segue o peso do kernel (prioridade por SPU, `SPURS_PRIO_SELECT=0` desliga);
  `SPURS_PM_STATS=<s>` imprime por workload o tempo, as rodadas e as SPUs; `SPURS_IDLE_BACKOFF=0` piora (5,25 q/s).
  Retrato da fase: em 10 s os workloads Wws somam ~22 s de SPU (wids 8, 9 e 10 ~2,8 s cada nas SPUs 0-2; o wid 6
  ~4 s numa instância SPURS de uma SPU só; os wids 3 e 4 ~3 s). Não há SPU livre fácil de aproveitar: o ganho
  está no código traduzido.
- Perfil (`GOW3_PROF` agora imprime até 4000 posições por thread): a SPU mais ocupada passa ~49% no jobmod_14561,
  ~18% no runtime (`spu_lifted_lookup`, `spu_indirect_branch`, `spu_coh_notify_write`, `spu_drain_call`). A thread
  principal do PPU e a do RSX ficam ~20% ocupadas.

- **Onde o quadro espera (02/11, manhã):** com `PS3_FTRACE=250:10:<arquivo>` e `ps3recomp/tools/ftrace_report.py`,
  a thread principal passa ~257 ms de cada quadro de ~326 ms em usleep dentro de `func_0028DA14`: espera o halfword
  em 0x649EC8 + 4*slot zerar, slot = (quadro+2) % 3. A PPU o põe em 1 ao enviar a lista (`func_0028E178`) e uma SPU
  o zera por operação atômica quando a lista termina. As três listas são os workloads **Wws_Job/EDGE0, EDGE1 e EDGE2**
  (wids 8, 9 e 10; nomes no log: `AddWorkloadWA ... name=`). Cada EDGE fica só ~28% ocupado, ou seja, as listas mais
  esperam do que calculam. Mudar o código SPU (shufb, `--merge-chunks` em `spu_jobs_mc`) não mexe nos quadros/s,
  e o A/B do `GCM_SEMA_SPIN` também não (~6,3 q/s nos dois). Workloads: 0 CollisL, 1 General, 2 SysMisc,
  3 ModelServer, 4 ModelServerPrep, 5 BatchJobList, 6 BrBDblBufWrkld, 7 RenderJobs, 11 RsxSync.
- Execuções às vezes entram, depois de ~280 s, num estado a ~115-140 q/s (outro estado do jogo, sem ninguém
  jogando); o `fps_fase2.py` da pasta de trabalho descarta trechos acima de 40 q/s.

- **A cadeia do quadro, medida (02/11, fim da manhã):**
  - `GCM_DRAIN_MS=1` (o `gow3_build.py` agora liga): a thread de apresentação olha a FIFO a cada 1 ms em vez de
    4 ms. Fase ~6,1 -> **~7,2 q/s** (A/B de três execuções). Versão `gow3-fase-v3` (tag e `Projetos\versoes`).
  - `GCM_DRAIN_STATS=10`: o andador do RSX está **sempre estacionado** num auto-JUMP, o buraco que o Edge
    reserva na FIFO e um job SPU preenche. Com `PS3_FTRACE` cada buraco vira um trecho "acquire wait" (a=get).
    Com `GCM_DRAIN_MS=0` um buraco dura ~86 us (mediana) e em 65% desse tempo uma lista EDGE está rodando.
  - O quadro é, portanto, (jobs EDGE por quadro) x (custo de cada rodada do policy module Wws). As listas EDGE
    do quadro N só começam depois que o RSX alcança o flip do quadro N-1 (ver o desenho por workload em
    `GOW3_trabalho\scratch\ft_wid.py <trace> <início ms> <duração ms> <ms por coluna>`).
  - Quem marca e libera o slot do quadro: `SPU_ATOMIC_WATCH=649EC8` (RenderJobs põe 1, EDGEn zera).
  - O que o EDGE lê sem parar: `SPU_GET_HIST=<wid>` (GETLLAR na própria lista e em 0x72FC2280, que uma SPU
    reescreve por atômica a cada ~0,3 ms: `GOW3_WATCH_EA` agora registra só a linha de 128 bytes, com o RIP).
  - Não ajudaram (medidos): `SPURS_PASS_US` (100 us: 5,5 q/s; 250: 3,7), `SPURS_IDLE_BACKOFF` 6/8 (igual),
    `GCM_SEMA_SPIN` (igual), `LD_FLUSH_STATS` mostra os flushes da GPU em ~4% do tempo.

- **Código dos jobs mais rápido (02/11, tarde):** o perfil da SPU que roda as EDGE mostra 57% no código dos
  jobs (quase tudo `jobmod_14561`, a 0x10E20 sozinha ~10%) e ~15% no policy module e no runtime. Então:
  - float aproximado com caminho rápido: a operação direto nos operandos e só um resultado Inf/NaN vai ao
    caminho saturado (~8 instruções por fa/fm/fma em vez de 17-23): mediana 7,0 -> 7,3 q/s;
  - `SPU_LS_NODIAG` (padrão no `gow3_build.py`; `--spu-ls-diag` volta): sem o teste das sondas de LS em cada
    lqd/stqd: **mediana 8,6 q/s, média ~8,9**. Versão `gow3-fase-v4` (tag e `Projetos\versoes`);
  - `--spu-opt=-O3;-march=znver3`: sem efeito.

  - `GCM_DRAIN_MS=0` passou a ser o padrão (a thread de apresentação só cede a CPU): ~8,3 -> ~8,8 q/s.
    Versão `gow3-fase-v5`. Neutros: LS por ponteiro local (`SPU_LSR/SPU_LSW`), `--merge-chunks` (`spu_jobs_mc`),
    atalho do shufb sem seletores especiais, hash de texturas em quatro faixas.
  - Cada buraco do Edge: ~65% do tempo o job EDGE roda na SPU, ~35% o RSX processa os comandos até o próximo
    buraco (no RSX: `texture_content_hash`, decodificação de vértices na CPU `rsx_vertex_*`, `sink_end_impl`).

  - A thread de apresentação passava 64% em `win32u` (PeekMessage a cada volta do giro); agora as mensagens da
    janela saem no máximo a cada ~16 ms. Com isso a thread do RSX fica ~70% só cedendo a CPU, esperando os
    buracos do Edge: o caminho crítico é a SPU das listas EDGE (~73% ocupada; 57% no código dos jobs, ~7% no
    despacho indireto `spu_indirect_branch`/`spu_lifted_lookup`). Fase: **~8,8-9,2 q/s** (antes de hoje: ~4,6).
  - No laço da 0x10E20 (~990 instruções x86 por ~120 SPU) sobram: derramamento de registradores (~20%),
    testes de Inf/NaN do float aproximado (~6%), inversão de bytes da LS (~4%).
  - O estado de 115-140 q/s que algumas execuções alcançam depois de ~280 s deve ser a tela de morte: sem
    ninguém jogando, o Kratos apanha cercado e com pouca vida (quadros de `LD_FRAME_DUMP` no fim da fase).

### 03/11 (terça; envio semanal feito aos dois repositórios às 8h50):

**[contador duplo]**

**03/11 (terça; envio semanal feito aos dois repositórios às 8h50):**
- **Fase de pé:** a cena 3D saía de ponta-cabeça sob o HUD certo (notado pelo Celso). O live draw não passava ao
  shader a origem do `SET_SHADER_WINDOW` (fp_alpha.y/.z do `_rsx_wpos`), e os passos de tela cheia que montam a UV
  a partir do WPOS espelhavam a cena. Corrigido; versão `gow3-fase-v6` (tag e `Projetos\versoes\gow3-fase-v6`).
- Atalho no `spu_indirect_branch` para saltos de policy module dentro de código de job residente
  (`SPU_IB_RESIDENT_FAST=0` desliga): neutro a levemente positivo (~8,6 -> ~9,9 q/s em duas execuções, no ruído).
- Medidos e descartados como caminho crítico: hash de textura (`RSX_NO_TEX_REFRESH=1`: 8,8 q/s), a CPU por desenho
  do live draw (`LD_SPIN_US=10`, +23 ms por quadro no RSX: 9,0 q/s, igual) e o `Sleep(1)` das sondagens de DMA
  (`SPU_DMA_REPEAT_BACKOFF_MS` enorme: igual). **O caminho crítico é o lado das SPUs.**
- Perfil da SPU das EDGE (`prof_cat.py` no scratchpad da sessão, por categoria): 48% código dos jobs, 23% runtime
  (despacho ~7%, canais/DMA ~6%, coerência ~2%), 23% esperando (ntdll), 5,5% memcpy. O laço da 0x10E20 tem >50
  vetores vivos para 16 registradores AVX2: o derramamento é inevitável nesta CPU (sem AVX-512).
- O estado de ~115 q/s depois de ~280 s é a tela de morte ("Estás morto"), confirmado por `LD_FRAME_DUMP`.

- **Retorno direto do policy module (`SPURS_PM_STICKY=64`, padrão no `gow3_build.py`): ~9 -> ~12,3 q/s.** O
  `PS3_FTRACE` mostrou a SPU 0 (a das listas EDGE) com ~29 mil execuções de ~52 us em 3 s e intervalos de ~19 us
  entre elas (25% do tempo): cada execução devolvia a SPU à thread do kernel do SPURS, que a devolvia ao mesmo
  workload (duas acordadas de thread). Agora o worker repete o workload quando o kernel o escolheria (ver
  `spurs_pm_sticky_take` no `cellSpurs.c`). A SPU 0 passou a 90% ocupada. Versão `gow3-fase-v7`.
- O policy module Wws reenvia o código do job a cada job (`SPU_OVL_STATS=10`: ~80 mil GETs e ~1,2 GB/s, ~20 mil
  verificações de ~58 KB). `SPU_OVL_INCREMENTAL=1` compara só o trecho reenviado: corta as verificações a ~1/3,
  mas a fase não muda; ficou desligado.
- Perfil da SPU 0 com o retorno direto: 65% código dos jobs, 21% runtime, 9% ntdll, 5% memcpy.

- **Estabilidade (15 min, 03/11):** X a cada 20 s depois de 240 s (ataca na fase, e na tela de morte escolhe
  "Reiniciar a partir do último ponto de verificação"): a fase recarregou duas vezes (PSDNINT.M2V aberto 3 vezes),
  nenhum erro, nenhuma SPU parada; memória estável (~1,1 GB em uso, privada 2,2-2,9 GB, sem crescer), 55-58
  threads; 10-13 q/s na fase. O áudio sai pelo WASAPI em tempo real (`AUDIO_RATE=1`: 187,5 blocos/s, sem
  perdas; `AUDIO_PEAK=1`: picos de até 0,4).
- `SPURS_PM_STICKY=1024` em vez de 64: igual (11,9-13,7 q/s, no ruído).

- **Float aproximado sem chamada fria (03/11, tarde): ~12,0 -> ~13,4-14,9 q/s de mediana** (médias 13,9 e 16,6 em
  duas execuções; antes 12,8). O caminho saturado de cada fa/fm/fma era uma função fora de linha (`noinline, cold`),
  e no Win64 um u128 vai por ponteiro: cada operação de float num laço era um ponto de chamada, e os vetores vivos
  através dela só podiam ficar em xmm6-15. Agora o caminho saturado fica em linha num bloco frio
  (`SPU__AX_SATFN` no `spu_helpers.h`; `-DSPU_AX_SAT_CALL=1` volta à chamada). Resultados idênticos bit a bit
  (2 milhões de operações aleatórias com expoente 255, máscaras e denormais). As leituras de LS já eram
  `vmovdqu` + `vpshufb` (conferido no assembly). Versão `gow3-fase-v8` (tag e `Projetos\versoes\gow3-fase-v8`).
- `GOW3_PROF` agora desenrola a pilha das amostras fora do exe e imprime `chamador 0x...` (quem no exe levou a
  thread ao ntdll). Na SPU das EDGE: ~21% esperando trabalho no `spurs_pm_worker` e ~7% no `Sleep`/
  `SwitchToThread` do `mfc_submit` (sondagem por DMA repetido de uma palavra que outro agente escreve). A SPU 0
  deixou de estar saturada: o resto do quadro (PPU, RSX, outras listas) volta a pesar.

- **Estimativas nativas (03/11, fim da tarde):** com `SPU_FLOAT_APPROX`, `frest`/`frsqest` viram 1/x e 1/sqrt|x| do
  host e o `fi` devolve a estimativa, como no "approximate xfloat" do RPCS3 (a tabela exata custava ~35 instruções e o
  `fi` ~20; `-DSPU_EST_EXACT` volta à tabela). O `shufb` perdeu duas instruções (índice e máscara do "vem de b" sem
  and/cmpeq). A/B de duas execuções cada, com `edge_ms.py` (pasta de trabalho: ms de SPU das listas EDGE por
  quadro, do `SPURS_PM_STATS=10`): **~72 ms (nativas) contra ~74,5 ms (exatas)**, mediana 13,4-13,7 contra
  11,9-12,9 q/s. Imagem conferida por `LD_FRAME_DUMP`.
- `SPU_OVL_INCREMENTAL=1` agora funciona e é padrão no `rodar`: o reenvio do código com o cabeçalho do módulo
  registrava o slot de novo como pendente e desfazia a verificação incremental; agora um reenvio idêntico do
  mesmo módulo no mesmo lugar mantém o slot verificado. Verificações completas: ~7 mil -> ~700 por segundo.
- **Retrato da fase agora:** as listas EDGE (wids 8-10) somam ~9,75 s de SPU a cada 10 s, ou seja uma SPU inteira,
  e o quadro é ~1000 / (ms das EDGE por quadro). O jogo registra cada lista com maxContention=1 e nunca muda
  (como no PS3): não dá para dividir uma lista entre SPUs. As SPUs 1-4 ficam quase paradas.
- Por dentro da SPU das EDGE: ~63% código dos jobs (espalhado: a 0x10E20 ~9%, dezenas de funções de 1-3%), ~22%
  runtime (`spu_indirect_branch` ~5%, `spu_coh_notify_write` ~3%, `spu_lifted_lookup_full` ~2%, `spu_drain_call`
  ~2%), ~7% memcpy (o reenvio do código, ~1,5 GB/s) e ~7% ntdll (sondagem por DMA repetido, `Sleep`/
  `SwitchToThread` do `mfc_submit`).

- **Sondagens (`SPU_DMA_POLL_STATS=1`, tempo de parede por thread e por workload com o contador de desempenho):** as
  listas EDGE (wids 8-10) não sondam nada; quem espera por DMA repetido são General, ModelServer, MSPrep e
  RenderJobs nas outras SPUs (semáforos que o RSX libera em 0x7010E4xx/0x7012E5xx, via `gcm_3d_method`; o PPU os
  reinicia com 0xFFFFFFFF). A SPU das EDGE só calcula.
- Assembly do laço da 0x10E20: cada fa/fm/fma termina num teste e desvio (o caminho saturado), o que faz de cada
  operação de float um bloco básico. `-mllvm -pre-RA-sched=list-burr` tira só ~5% dos derramamentos. A CPU
  (Ryzen 9 5950X, Zen 3) não tem AVX-512. O custo das fronteiras entre funções (`ctx->gpr`) é ~5-8%.
- Testado e descartado: float aproximado **sem desvio** (o resultado saturado direto, NaN -> 0, sem refazer a
  operação com os operandos saturados). O laço executa quase as mesmas instruções (~900), mas as EDGE subiram para
  **~85 ms por quadro** (antes ~72; 11-12 q/s) em duas execuções. Código removido.

- **A cadeia EDGE é serial por natureza:** no rastreio de 3 s há sempre exatamente uma lista EDGE ativa (2952 ms
  de 3000) e duas nunca se sobrepõem; a lista do quadro seguinte só começa quando a anterior termina.
- **Medir velocidade por µs por job, não por fps:** o `edge_ms.py` agora imprime ms por quadro, jobs por quadro e
  µs por job. As execuções variam entre ~1150 e ~1500 jobs EDGE por quadro conforme a cena da luta (por isso o fps
  oscila entre 13 e 16 q/s na mesma versão); o µs por job (~50-56) é o que mede o código.
- **Retorno direto sem a trava da instância:** o `spurs_pm_worker` repete o workload sem pegar `si->lock`, que a
  thread do kernel segura durante passadas inteiras (o perfil mostrava a SPU das EDGE ~8% no ntdll, chamada pelo
  `spurs_pm_worker`). µs por job: ~54,8 -> ~52,9 (quatro execuções contra duas).
- Afinidade (script `rodar_af.ps1` do scratchpad): só o CCD 0 (0xFFFF) não ajuda (52,8/56,3 µs por job); um
  processador lógico por núcleo (0x55555555) dá ~51,7, perto do ruído.
- `GOW3_PROF` agora guarda os handles das threads e roda com prioridade alta: ~400 amostras/s por thread (eram ~15).

- **PGO do código SPU** (`gow3_build.py --spu-pgo gerar`, rodar com `GOW3_PGO=230,290` e
  `LLVM_PROFILE_FILE=<trabalho>\pgo\spu-%p.profraw`, `llvm-profdata merge -o <trabalho>\pgo\spu.profdata`, depois
  `--spu-pgo <trabalho>\pgo\spu.profdata`): 52,1 e 50,3 µs por job contra ~52,9, no máximo ~3%. Fica opcional (o
  perfil envelhece a cada mudança do tradutor, e o .profdata fica só na pasta de trabalho).
- `spu_drain_call` em linha no caso comum (o chamado voltou ao endereço de retorno sem salto pendente): neutro
  (51,5/54,0 µs por job), mantido por ser simples.

- **O código dos jobs é limitado pela latência das cadeias de fma** (classificador de instruções amostradas,
  `insn_cls.py` do scratchpad: ~20% derramamento na pilha, ~17% desvios, ~15% testes de saturação do float, só ~2%
  as próprias operações de float). Por isso o float "sem desvio" piorou (64 µs por job: mais instruções
  dependentes depois de cada operação), e tirar do caminho crítico o zeramento de denormais/-0 ajudou:
  **`SPU_AX_NOFLUSH=1` (padrão do build no aproximado) com `SPU_FTZ=1` (padrão do `rodar`: FTZ/DAZ nas threads
  de SPU)**: 50,1/50,6/52,8 µs por job (média 51,2, contra ~52,9), imagem conferida. Única diferença para o SPU:
  um resultado zero pode sair -0.
- Ruído: o µs por job varia ±1,5 entre execuções (o tipo de job também muda com a cena); para efeitos de poucos
  por cento, três execuções por variante.

- **Banco de testes do laço quente** (scratchpad `bench\`, só local: código traduzido do jogo): a 0x10E20 isolada
  sobre dados sintéticos, mesmas opções do build, ±0,5% entre medições. 57 ns por iteração no esquema de teste e
  desvio; **26,9 ns sem nenhum tratamento** de Inf/NaN; 29,6 ns só limitando a saída (maxps/minps); 44 ns na
  versão "sem desvio" antiga. Com poucas iterações por chamada (o caso do jogo) a entrada e a saída da função
  (~75 cargas e ~60 gravações de `ctx->gpr`, ~70 ns) dominam.
- **O caminho saturado dispara ~700 mil vezes por segundo no jogo** (`-DSPU_AX_STATS=1`): a semântica dele importa.
  Por isso o NaN -> 0 deixou os jobs mais lentos (mais trabalho por job).
- **`SPU_AX_CLAMP=1`** (padrão do build com registradores locais): sem teste e desvio; a saída de fa/fs/fm/fma/fms/
  fnms é limitada a ±FLT_MAX e um operando só é limitado onde `ps3recomp/tools/spu_float_inputs.py` o marcou com
  `SPU_AXI()` (não veio de outra dessas operações no mesmo trecho reto). Mesma semântica do caminho saturado,
  menos um NaN positivo como operando (vira -FLT_MAX). Laço do banco: 57 -> 36 ns por iteração; no jogo 51,8 µs
  por job (neutro sozinho: o custo por chamada domina).
- **Fusão do trecho seguinte** (`ps3recomp/tools/spu_inline_fallthrough.py`, padrão; `--sem-fundir` desliga): uma
  função que termina num `SPU_DIRECT` para o trecho logo depois dela (preâmbulo -> laço) recebe o corpo dele, até 4
  trechos e 500 linhas; 2099 fusões no módulo quente, 910 funções com registradores locais (eram 860). Exe de 70
  para 93 MB. 51,2/50,3/51,0 µs por job (média 50,8).
- A SPU das EDGE fica ~7% bloqueada em `ZwWaitForAlertByThreadId` entre execuções (o `ntdll_cat.py` do scratchpad
  resolve as amostras do ntdll pela exportação); é a devolução ao kernel a cada 64 repetições. Isso não entra no µs
  por job; pelo `SPURS_PM_STATS` a cadeia EDGE ocupa ~97,5% do tempo de parede.

- **Canais de parâmetro do MFC em linha** (`SPU_INLINE_WRCH=1`, padrão do build nas fontes SPU): LSA/EAH/EAL/Size/
  TagID/WrTagMask gravados direto no contexto, sem o despachante `spu_wrch`. 49,6/49,4/50,5 µs por job (média 49,8,
  contra 50,8). No dia: ~54,8 -> ~49,8 µs por job (-9%).
- `GOW3_PROF` imprime todas as posições (ordenadas), não só as 4000 primeiras.

- `shufb` sem desvio para os seletores especiais (os dois pshufb já zeram os bytes com o bit 7; 110/111 viram um
  OR): o perfil mostrava 8% da função mais quente no caminho especial. Banco: 6-12% mais rápido com controles que
  têm bytes especiais; jogo 50,9/50,4/49,9 µs por job (no ruído). `test_spu_shufb.c` ok.

- Fusão mais funda (`--fundir-trechos 8 --fundir-linhas 1200`): 50,6/50,2/48,5 µs por job, igual à padrão (4/500), com
  exe de 103 MB. Fica a padrão.
- **Patamar:** ~50 µs por job EDGE. O que resta é estrutural: a entrada/saída de cada função traduzida (cargas e
  gravações de `ctx->gpr`, ~40% das amostras do código dos jobs entre derramamentos e movimentações), o despacho
  indireto (~6%) e o resto do runtime por job (~15%).

- **Estabilidade (04/11, 0h55, build da v10):** 15 min com X a cada 20 s depois de 240 s: nenhuma falha, memória
  plana (~1,1 GB em uso, privada ~2,5 GB, 55-59 threads), fase a 10,6-16 q/s em ciclos de 20 s (a luta), média 13,7;
  o Kratos durou até o fim. Versão **`gow3-fase-v10`** (tag e `Projetos\versoes\gow3-fase-v10\rodar_fase.ps1`).
- Candidato menor: o micro-interpretador dos trechos de salvar/restaurar registradores que o tratador de
  interrupção do Wws gera na LS (`spu_smc_microstep`, ~3% da SPU das EDGE dentro do `spu_indirect_branch`):
  guardar o trecho já decodificado enquanto os bytes não mudam.

- **Métrica melhor:** `edge_ms.py` agora imprime também `us/job(60s)`, a média dos blocos de ~10-70 s depois de a fase
  abrir; entre execuções da mesma versão ela varia ~±0,5 (o µs por job de toda a fase, ~±1,5).
- **Retorno direto sem limite** (`SPURS_PM_STICKY=100000`, padrão do `rodar`; era 64): a cada devolução ao kernel a
  cadeia EDGE podia ir para outra thread/núcleo, com a LS e o código frios no cache. us/job(60s) 48,2/47,9/48,0 contra
  ~49,2-50,2. Versão **`gow3-fase-v11`** (mesmo exe da v10, roteiro com o novo valor).
- Testado e revertido: guardar decodificados os trechos de salvar/restaurar do tratador de interrupção
  (`spu_smc_microstep`): us/job(60s) 48,5-49,7, sem ganho.

- **Threads de SPU fixas em núcleos** (`SPURS_PM_AFFINITY=1`, padrão do `rodar`; um processador lógico por núcleo
  físico, do segundo núcleo em diante): us/job(60s) 47,6/47,1/47,8 (contra ~48,0), medianas 14,7-15,5 q/s.

- **Reenvio idêntico do código sem cópia** (`spu_overlay_get_unchanged`, com `SPU_OVL_INCREMENTAL=1`): um GET que
  traz para um módulo verificado os mesmos bytes que já estão na LS não copia nem refaz a verificação (uma
  comparação em vez de cópia + comparação). Descartado antes pela métrica ruidosa; com a de 60 s: 47,2/46,7/46,8
  (contra ~47,5).

- **Travamento na abertura (04/11, madrugada):** 3 de ~18 execuções pararam de apresentar quadros aos 13-36 s (vídeos de
  abertura; a decodificação para, as tarefas do taskset dormem em WAIT_SIGNAL e o vigia de DMA repetido derruba as
  listas Wws, `halting the SPU` no pc 0x2554). Causa: **o retorno direto sem teto (`SPURS_PM_STICKY=100000`)**. Ele
  seguia sempre que havia alguma SPU livre, mas a prioridade é por SPU (um workload que só roda naquela SPU ficava sem
  vez) e o kernel também sonda de tempos em tempos as listas sem chute. Corrigido: a checagem do
  `spurs_pm_sticky_take` exige que cada outro workload chutado que pode rodar aqui possa rodar numa SPU livre, e o
  teto voltou a 1024 (~50 ms). Bissecção com inicializações de 55 s (`boot.sh` do scratchpad): 0 travadas em 10 com
  a configuração atual, com `SPURS_PM_AFFINITY=0`, com `SPURS_PM_STICKY=64` e com `SPU_OVL_INCREMENTAL=0`. O
  roteiro da `gow3-fase-v11` foi corrigido para 1024.
- Também testados nesta madrugada (us/job(60s), três execuções): `SPU_EST_HOSTEST=1` 46,5/45,8 (neutro);
  `list-burr` 47,7/46,8/47,0 (neutro); fusão 8/1200 47,2/47,3 (neutro).

- Teto 1024 medido: us/job(60s) 45,8/47,3/47,0, medianas 14,9-16,1 q/s (o ganho de cache do teto maior se mantém).
- **Versão `gow3-fase-v12` (04/11, 5h20; tag e `Projetos\versoes\gow3-fase-v12\rodar_fase.ps1`):** tudo da noite,
  com `SPURS_PM_STICKY=1024`, `SPU_OVL_INCREMENTAL=1` e `SPU_FTZ=1` (a afinidade saiu às 7h, ver abaixo). Teste de 15 min (X a cada
  20 s): quadros até o fim, nenhuma SPU derrubada, a fase recarregou 3 vezes depois de mortes, memória plana (~1,1 GB
  em uso, privada 2,1-2,7 GB), **mediana 15,05 q/s** (a v10 dava 13,1 no mesmo teste); us/job 46,7.
- No dia 03->04/11: ~54,8 -> ~46,7 µs por job EDGE (-15%); fase de ~12 para ~15 q/s.

- **Correção da causa do travamento (04/11, 7h):** a culpada era **a afinidade (`SPURS_PM_AFFINITY=1`)**, não o teto.
  Inicializações de 55 s com `SPURS_PM_STATS=10` (que muda o tempo e expõe a corrida): 2 travadas em 12 com
  afinidade, 0 em 12 sem. No total, 6 travamentos em 34 execuções com afinidade e 0 em 22 sem; o teste com teto de
  100000 que travou 1 em 12 também estava com afinidade. Fixar cada thread de SPU num processador lógico só deixava
  alguma sem CPU e as listas Wws paravam. Afinidade fora do padrão (continua opcional, não usar); teto 1024 mantido
  por precaução (mesmo desempenho). Roteiro da `gow3-fase-v12` corrigido (sem afinidade).

- **Teste final da v12 sem afinidade (04/11, 7h20, 15 min, sem `SPURS_PM_STATS`):** quadros até o fim, nenhuma SPU
  derrubada, a fase recarregou 4 vezes depois de mortes, **mediana 15,6 q/s** (média 16,0). A cópia da v12 recebeu
  este exe.

- **Laços que voltam ao começo da própria função (04/11, manhã):** o tradutor começa uma função nova no cabeçalho de
  um laço que também é entrada de função, e o salto de volta virava `SPU_DIRECT` para ela mesma: o clang o
  transformava num laço, mas cada volta gravava e recarregava todos os registradores pelo `ctx->gpr` (na 0x6C10,
  ~200 acessos ao contexto e ~300 à pilha por volta, sem nenhum desvio no corpo). O perfil mostrava 18% de
  derramamento e 18% de movimentações no código dos jobs. Agora o `spu_reg_locals.py` põe o rótulo da entrada e
  troca esse salto (e os saltos para a entrada de um trecho fundido, que o `spu_inline_fallthrough.py` agora rotula)
  por `if (SPU_DIRECT_LOCAL_OK(ctx, PC)) goto loc_PC;` antes da gravação: as mesmas verificações do `SPU_DIRECT`
  (interrupção pendente, dica de reinício da pilha), senão grava e segue como antes. 170 saltos no módulo quente,
  27 funções que voltam a si mesmas. **us/job(60s) 44,0/42,6/43,8 (contra ~46,7), medianas 16,7/15,9/18,05 q/s.**
  Imagem conferida por `LD_FRAME_DUMP`; testes do `test_spu_reg_locals.py` (com o clang no PATH, os de interrupção
  também rodam).
- **Cadeias de float sem o limite no meio (04/11, manhã):** com os laços nos locais, a função mais quente ficou presa à
  latência das cadeias de fma, e cada elo pagava o max/min do `SPU_AX_CLAMP`. O `spu_float_inputs.py`
  (`unclamp_chains`, padrão; `--sem-cadeias` desliga) segue o grafo da função (rótulos, gotos) e usa
  `spu_fma_u`/`spu_fm_u`/... (sem limite) num resultado que, em todo caminho até ser regravado, só é lido como
  operando de outra operação de float, que limita o próprio resultado. Diferença possível só quando um intermediário
  estoura para ±Inf/NaN no host, e mesmo assim a cadeia sai em ±FLT_MAX. 648 das 2327 operações do módulo quente.
  **us/job(60s) 43,6/41,9/41,5 (contra ~43,5), medianas 16,5/17,7/18,9 q/s**; imagem conferida; 10 inicializações sem
  travar (também 10 com os laços locais). Versão **`gow3-fase-v13`** (tag e `Projetos\versoes\gow3-fase-v13`).
- Perfil depois das duas mudanças: o código dos jobs tem ~22% derramamento na pilha (laços com ~80 vetores vivos
  para 16 registradores), ~14% movimentações; o runtime ~19% (`spu_indirect_branch`, `spu_lifted_lookup`,
  `spu_coh_notify_write`).
- Medidos de novo sobre a v13 e descartados: `-DSPU_EST_HOSTEST=1` (rcpps/rsqrtps no lugar da divisão; a 0x9040
  tem ~16% das amostras em vdivps/vsqrtps) 42,2/42,5/41,8, neutro; nenhum resultado de float limitado (só os
  operandos `SPU_AXI`) 44,6/44,8/44,7, **pior** (como o "sem desvio": Inf/NaN espalhados custam mais trabalho).
  Uma análise de definições pelo grafo inteiro não tiraria nenhum `SPU_AXI` além dos do trecho reto (0 de 3905).
- Testar `ctx->irq_saved` antes de chamar `spu_irq_regs_maybe_restore` no despacho indireto: 42,2/42,4/43,3, neutro
  (revertido).
- `SPURS_PM_STICKY=8192` (em vez de 1024): 43,0/42,8/42,4, neutro; fica 1024.
- **Teste de 15 min da v13 (04/11, 11h40; X a cada 20 s depois de 240 s):** quadros até o fim (899 s), nenhuma SPU
  derrubada, a fase abriu 6 vezes (recargas depois de mortes), memória plana (~1,1 GB em uso, privada 2,0-2,7 GB,
  55-66 threads), mediana 15,85 q/s (a v12 deu 15,6 no mesmo teste; o teste mistura telas de morte e recargas, o
  us/job é a métrica do código).
- No `spu_lifted_lookup`, ~47% das amostras são a carga da entrada do cache de despacho por thread (falta de cache:
  a cadeia EDGE muda de thread a cada 1024 repetições e o código dos jobs ocupa o L1/L2).

- **O exe abre sozinho (`GOW3Native.env`, 04/11, 13h):** o `GOW3Native.exe` lê, antes de tudo, o arquivo
  `GOW3Native.env` ao lado dele (uma variável `NOME=valor` por linha, `#` comenta; o que já estiver no ambiente vence)
  e `GOW3_PASTA=<pasta>` vira a pasta atual (a do save). Testado aberto direto de `C:\`: leu as 13 variáveis e chegou à
  fase. Serve para o Steam: o Steam Input só traduz o controle (o Switch 2 Pro do Celso, **só por USB**) para o
  processo que ele mesmo abre. No Steam: *Jogos -> Adicionar um jogo não Steam*, escolher o `GOW3Native.exe` da
  `Projetos\versoes\gow3-fase-v14` e pôr nas opções de inicialização o caminho do `EBOOT.pular_videos.ELF` da mesma
  pasta, entre aspas. Versão **`gow3-fase-v14`** (mesmo código SPU da v13).
- Contagem de entradas por função (PGO, `--spu-pgo gerar`, 60 s da fase): ~6 milhões de entradas de função traduzida por
  segundo na cadeia EDGE (~160 ns de trabalho por entrada). As folhas chamadas por `brsl` direto são só ~2% das
  entradas. Salvar/restaurar xmm6-15 e push/pop (convenção do Win64) são ~4,5% das amostras do código dos jobs:
  candidato a `sysv_abi` nas funções traduzidas (todos os ponteiros de função SPU teriam de mudar).

- **Comparação com o RPCS3 (04/11, tarde).** Meta do projeto: 60 q/s, como o RPCS3 do Celso.
  - Os patches que ele liga para o 1.00 (Disable MLAA, Disable Layered Fog, Disable Color Grading, além dos vídeos),
    com `--patch-rpcs3` (agora com `--elf <trabalho>\EBOOT.ELF`, porque o `--jogo` sozinho pede o `unicorn` do
    analisador; o build completo com a tradução do PPU leva ~4 min): us/job(60s) 40,9/41,7/41,8, medianas
    19,45/16,8/18,0 q/s, os mesmos ~1300-1400 jobs EDGE por quadro. Quase neutros: não são eles que dão os 60 q/s do RPCS3.
    O build voltou sem patches.
  - RPCS3 1 (`rpcs3_medir.ps1` do scratchpad: aperta J, o Cross do teclado dele, nos tempos do `PAD_SCRIPT`, e mede o
    título da janela e o tempo de CPU por thread): 38-45 q/s entre 260 e 300 s (cena não confirmada; a captura falhou),
    seis threads a 82-85% de um núcleo (SPUs, com espera ativa) e uma a 99%. Se for a mesma luta, a cadeia EDGE dele
    leva ~22-26 ms por quadro contra os nossos ~55: ~2x por job. Repetir com captura quando o PC estiver livre (o
    script toma o foco da janela).

- **Comparação com o port do Ascension (04/11, noite).** O port `otavix010/gow-ascension-pc` (MIT; clone de
  referência fora dos repositórios) tem 14 laços do job EDGE do Ascension em código nativo. O job EDGE do GOW3
  (`jobmod_14561`, EBOOT 0x444600) é o mesmo job (Ascension 0x6FB300), de outra versão: um alinhamento instrução a
  instrução dos dois módulos casa 61% e leva os laços deles aos nossos endereços (skinning E550/EC08 -> 0x10760/
  0x10E20, a nossa função mais quente; transformação F538 -> 0x11740; projeção D250 -> 0xF428; descarte de triângulos
  D640 -> 0xF898; normais A880 -> 0xC0C0; BBC8 -> 0xDD50, idêntica). Os registradores mudam de uma versão para a
  outra, então os núcleos têm de ser reescritos para o nosso código. No Ascension as três listas EDGE rodam em
  paralelo em 4 SPUs; no GOW3 a lista do quadro seguinte depende do flip do anterior (serial de verdade).
- **Ganchos nativos** (`gow3_build.py --spu-ganchos <pasta>`): `<pasta>/ganchos.json` lista
  `{modulo, funcao, cabecalho, chamada}`; o build inclui o cabeçalho na fonte do módulo e põe a chamada como primeira
  linha da função traduzida (antes dos rótulos, uma vez por entrada), antes da fusão e dos registradores locais.
  Os cabeçalhos são reescritas de código do jogo e ficam só na pasta de trabalho (`<trabalho>\edge_nativo`), com um
  modo sombra que roda também o corpo do laço traduzido (extraído do código gerado por `gera_ref.py` da mesma pasta)
  e compara LS e registradores.

- **RPCS3 na mesma luta (05/11, madrugada; `rpcs3_medir.ps1` com capturas no começo e no fim da janela):** Kratos
  cercado pelos esqueletos no início da fase do Poseidon, com a configuração e os patches do Celso: **20,7-23,4 q/s**
  entre 280 e 320 s (duas threads a ~99% de um núcleo, três a ~91%, três a ~54%). O nativo faz ~17-19 q/s nessa
  luta: **~85% do RPCS3**. Os 38-45 q/s da primeira medida eram de outro trecho; os 60 q/s do RPCS3 são de cenas
  mais leves.
- **Núcleo nativo do skinning** (`<trabalho>\edge_nativo\gow3_edge_skin.h`, gancho no topo do laço 0x10E20; o
  build usa `<trabalho>\edge_nativo` sozinho quando existe, `--sem-ganchos` desliga; `GOW3_EDGE_NATIVO=0` desliga
  na execução): pares 0..n-2 em AVX2 (A e B no mesmo registrador), mesmas operações e limites do traduzido, o par 0
  pelos registradores vivos. Modo sombra: **0 diferenças em mais de 4,19 milhões** de execuções (antes de copiar o
  limite da 3a conta da linha r37 do vértice B, 3 diferenças em lixo perto de -FLT_MAX). Ganho medido pequeno:
  us/job(60s) 41,4/41,2/41,5 ligado contra 43,2/40,4/42,3 desligado (~1,4%).

- **Mais dois núcleos nativos (05/11):** a 0xDD50 (normaliza vetores no lugar; função folha inteira, gancho na
  entrada que volta com `SPU_RET`; 0 diferenças em mais de 2,09 milhões no modo sombra) e a iluminação 0x9040 (8
  vértices por vez contra as luzes da lista, atenuação suave, em SoA com 8 vértices por registrador AVX2; limites
  depois de toda conta; 0 diferenças em mais de 262 mil execuções). A referência do modo sombra para uma função
  inteira sai do `gera_ref_fn.py` da pasta local. **Os três juntos: us/job(60s) 39,4/40,4/39,5 contra 42,4/41,8/42,0
  desligados (-5,5%), medianas 18,3/17,55/18,6 contra 16,4/15,7/16,1 q/s (+13%).** 10 inicializações sem travar com os
  ganchos. Uma execução no modo sombra (cópias de 768 KB a cada chamada) travou na abertura do mesmo jeito que a
  afinidade travava: a corrida antiga aparece quando o tempo das threads muda. Versão **`gow3-fase-v15`**
  (`Projetos\versoes\gow3-fase-v15`, com cópia dos núcleos em `edge_nativo`).

- Atalho no núcleo do skinning (as máscaras de shufb que só permutam palavras viram vpermilps; o último par segue o
  caminho genérico): 0 diferenças no modo sombra, us/job(60s) 40,1/39,7/40,2 (neutro, fica). **Teste de 15 min da v15
  (05/11, 11h):** quadros até o fim (899 s), nenhuma SPU derrubada, a fase abriu 3 vezes, memória plana (~1,1 GB em
  uso, privada 2,0-2,6 GB), **mediana 17,8 q/s** (a v13 deu 15,85 no mesmo teste). A cópia da v15 recebeu este exe.
- Olhados e deixados para depois: a 0x9F90 (segundo laço da 0x9A68) já é SoA (4 luzes por vetor, luz hemisférica com
  12 acumuladores); a 0x6C10 empacota os vértices com dezenas de máscaras e rotações calculadas; o módulo 912f são
  testes de caixas cheios de desvios.

- **Quarto núcleo: as normais 0xC168** (produto vetorial de dois fluxos, troca de componentes pela máscara de LS
  0x12680, normalização com passo de Newton; 8 vetores por volta em SoA; a chamada salta para a 0xC520, que põe
  r3 = r45 e faz o epílogo). Primeira sombra: 137 mil diferenças de sinal no zero em vetores de enchimento (L = 0):
  o traduzido não limita y*y em 6 das 8 cadeias (y = FLT_MAX, y*y = Inf, L*y*y = NaN -> -FLT_MAX), e o núcleo
  limitava tudo. Copiado o padrão (limite só nos vetores 5 e 6, sem limite nos dois intermediários fm_u/fa_u):
  0 diferenças em mais de 524 mil. **Os quatro: us/job(60s) 40,6/40,2/39,5 contra 42,9/43,1/42,5 desligados
  (-6,4%).** 10 inicializações sem travar. Versão **`gow3-fase-v16`** (`Projetos\versoes\gow3-fase-v16`). Lição: copiar o padrão de limites do código gerado vale mesmo onde parece só lixo.

### Próxima ação exata (05/11): o fps depende do tempo de SPU das listas EDGE por quadro (`edge_ms.py`,

**[contador duplo]**

**Próxima ação exata (05/11):** o fps depende do tempo de SPU das listas EDGE por quadro (`edge_ms.py`,
`us/job(60s)`); o RPCS3 faz ~22 q/s na mesma luta e o nativo ~18 (v15). Caminho que está rendendo: núcleos nativos
do job EDGE (`<trabalho>\edge_nativo`, ganchos.json, sempre com o modo sombra `GOW3_EDGE_SOMBRA=1` até 0 diferenças,
depois A/B `GOW3_EDGE_NATIVO=0`). Perfil da v15 (`logs\rodar_05nov_prof21.log` com `logs\prof21.map`): 0x9A68 6,9%
(dois laços de luz, 0x9C48/0x9F90, ~130 contas por volta), 0x6C10 4,9% (empacotamento dos vértices: muitas máscaras,
difícil), 0xFA78 3,7% (descarte de triângulos, D640 no port), 0xF428 3,3% (projeção com códigos de recorte, pipeline
de 2 voltas; D250 no port, outra versão), o próprio núcleo do skinning 3,5% (atalho de permutação das máscaras em
teste), módulo 912f ~14% (testes de caixas, cheio de desvios). Os laços do port do Ascension se acham pelo
`alinha_edge.py` (cópias dos scripts de medição em `<trabalho>\scripts_locais`: ab.sh, boot.sh, prof_*.py, rpcs3_medir.ps1...). O teste do controle (Switch 2 Pro pelo Steam,
v14+) fica para o Celso.

### 05/11 à tarde: ideias do Arnaldo (repositório público arnaldolima1/gow-ascension-pc, MIT, e o plano dele no

**[contador duplo]**

**05/11 à tarde: ideias do Arnaldo (repositório público arnaldolima1/gow-ascension-pc, MIT, e o plano dele no
ps3kit) e do port otavix010, cada uma em A/B no GOW3** (notas em `F:\Quadrado do Claude\referencias\
ascension_publico_notas.md`; nada de código do ps3kit copiado):
- `spu_float_inputs.mark_body_flow` (ps3recomp, nosso): um operando de float fica sem `SPU_AXI` também depois de
  rótulos e cópias (`ori/shlqbyi/rotqbyi` por 0) quando todo caminho o traz de outra operação de float (fluxo
  para a frente, interseção). -4,4% de SPU_AXI no job EDGE; us/job(60s) 38,6 contra 39,4. Padrão no build
  (`--sem-fluxo-float` desliga).
- `SPU_LS_VEC` (spu_context.h, ideia do PR #637 do upstream): quadword de LS num load/store de 16 bytes + pshufb.
  Neutro (38,4); fica.
- `GOW3_PPU_PRIO` (gow3_diag.cpp, padrão 1): a thread principal do PPU acima do normal. Mediana 18,0 -> 18,9 q/s,
  EDGE 54,4 -> 51,7 ms/quadro. Padrão.
- `GOW3_TIMER_RES=1` (NtSetTimerResolution máximo, sem power throttling): neutro; desligado (no Ascension piorou).
- `SPURS_IDLE_BACKOFF=0` (padrão do Ascension): **o GOW3 trava no carregamento** (3 de 3). Não usar.
- Não se aplicam: um worker de SPU a menos (este PC tem 32 CPUs lógicas); interrupções do gerenciador Wws dentro
  dos jobs (no Ascension custam tanto quanto o código dos jobs; aqui pm_wwsjob 2,5% + irq 0,4% da SPU).
- `preserve_none` entre funções traduzidas (2b.10 do otavix010): o clang 19 aceita no Windows, mas os
  `musttail` para o runtime (`spu_indirect_branch_mt`) e para ponteiros do registro exigem a mesma convenção;
  ficou de fora.
- A 0x9A68 é o começo do laço 9A68 -> A110 -> 9A68 (saída em 0xA270 -> 0xD620): um núcleo exato precisa
  substituir o laço inteiro e reproduzir os registradores na saída. Fica para depois.
- PPU no caminho crítico (perfil prof22: a SPU do EDGE 20,8% parada à espera da próxima lista; a thread principal
  56,7% em `sys_timer_usleep(30)`). Três opções de build do PPU, medidas intercaladas (3 rodadas, base/pgo/avx2/
  pgoavx2 alternados, `ab_inter.sh` local): `--ppu-avx2` (VMX_FAST_FP em `ppu_vmx.h`: vaddfp/vsubfp/vmaddfp/
  vnmsubfp com SSE/FMA, mesmos bits em 4 milhões de casos), `--ppu-pgo <profdata>` e as duas juntas. **Nenhuma
  ganhou fora do ruído**: nas execuções com a luta inteira medida (<=3 janelas "fora") a mediana fica em 17-20 q/s
  para todas, us/job(60s) 38,5-39,7. A mediana sobe junto com o número de janelas "fora" (o jogo nem sempre chega
  à luta no mesmo ponto), então só comparar execuções com fora baixo. As opções ficam no build, desligadas.
- `--ppu-restrict` (`__restrict` no ctx do PPU): o jogo fica preso antes da fase. Não usar.
- Onde o PPU espera na luta (`PS3_POLLTOP=20`): ~10,5 s de cada 20 s em `func_0028DA14` (lr 0x2622EC), o slot
  0x649EC8 que a lista EDGE zera ao terminar (o mesmo de 02/11). Ou seja, a espera do PPU é a cadeia EDGE.
- **v18 (`gow3-fase-v18`): menos CPU na thread do RSX** (ps3recomp, sem mudar os bytes):
  - o live draw busca os vértices com `rsx_vertex_fetch_many` (já testado como igual ao `fetch_one`): de 14,2% para
    4,3% da thread do RSX (prof23);
  - `rsx_vertex_remap_build` com tabela direta quando as referências têm um só base_index e faixa estreita (mesma
    ordem e mapa do hash; `libs/video/tests/test_vertex_remap.c`, 20 mil listas, 0 falhas): de 6% para 3% (prof24);
  - a thread do RSX fica ~44% parada (antes ~33%); o fps da fase não muda (o RSX não está no caminho crítico).
  - 10 inicializações: 1 travada aos 12 s com a assinatura antiga (`identical transfers` img 278921217 pc 0x2554 em
    4 SPUs, como st1e5_11 e stats_aff1_10 em 04/11); mais 10: 0. É um impasse raro do policy module, a investigar.
- `GCM_FLIP_NOW=1` (main.cpp do modelo: conclui o flip logo após a drenagem, sem esperar o tick de 16 ms): A/B
  intercalado 3x3, base 19,6/20,2/17,5 contra 17,5/17,6/18,6. Sem ganho: o tick não está no caminho crítico.
  O fps segue jobs EDGE por quadro x us/job (1270-1480 jobs conforme a cena); desligado.
- Linha do tempo (`PS3_FTRACE=170:3:...`, `scratch\ft_wid.py`): as listas EDGE rodam uma atrás da outra sem
  buraco entre quadros (EDGE1 -> EDGE2 -> EDGE0) e a cadeia fica 94% ocupada (buracos entre jobs ~6%). Os ~21%
  de ntdll da thread de SPU no perfil são de outros workloads que dividem a thread (ModelServer, MSPrep e
  RenderJobs sondam por DMA ~5 s a cada 10 s, `SPU_DMA_POLL_STATS=1`); as EDGE quase não sondam.
- `SPURS_MAXCONT_WID=8:2,9:2,10:2` (cellSpurs.c, novo, desligado): uma lista EDGE em duas SPUs. Mediana 9,5 q/s,
  "jobs" por quadro 1350 -> 4741: o policy module Wws não divide a lista. Confirmado: só o us/job conta.
- `--fundir-trechos 6 --fundir-linhas 700`: a 0xA110 entra na função da 0x9A68 e o laço externo inteiro fica em
  locais (`goto loc_00009A68`, 10 acessos ao ctx). us/job(60s) 38,6/39,0/39,4: neutro (o custo está nos laços de
  dentro, 0x9C48/0x9F90). Padrão continua 4/500.
- Travada rara da abertura: novo `[spurs-dump]` (cellSpurs.c `spurs_debug_dump`, chamado pelo vigia de DMA do
  `spu_dma.h` quando um job repete a mesma transferência por 5 s; até 3 por execução): lanes e workloads. Em 30
  inicializações com ele, 0 travadas (agora 1 em 50). O dump que saiu (sem trava) mostra as 5 lanes no PM Wws
  sondando as mesmas EAs da trava (0x70A6E100, 0x7150D800, 0x70A74480, 0x70A68200) e nenhum workload sem lane
  pronto: não é falta de lane. Na trava quem não entrega trabalho está fora das SPUs (PPU/RSX): próximo passo é
  pegar uma com `PS3_POLLTOP=5` junto (onde o PPU está).
  - Pegamos uma (poll50_19, 23 s): o PPU principal em `func_0028DA14` (lr 0x2622EC, à espera da lista EDGE zerar o
    slot do quadro) e as 5 lanes no PM Wws (wids 1, 7, 8, 3, 4) relendo suas listas, nenhum workload pronto sem
    lane. Impasse "PPU espera o fim da lista / a lista espera o PPU". O vigia agora também imprime o wid (LS
    0x1DC), o LSA e os 128 bytes da linha relida, para a próxima.
- **v19 (`gow3-fase-v19`): `-pre-RA-sched=list-burr` nas fontes SPU** (padrão do `--spu-opt`). Instruções nos jobs
  (`scratchpad\spillcnt.py`, 8 funções quentes): 32,5% acessos à pilha -> 30,6%. A/B intercalado 3x3: us/job
  39,6/38,9/37,2 contra 39,9/38,8/38,8, medianas 17,85/19,0/19,65 contra 16,2/18,8/17,1 (~2%). 50 inicializações:
  0 travadas. Sem efeito: `-enable-misched=false` (pior), `-regalloc=pbqp` (41,5% de pilha), `-misched=ilpmin`
  (31,0%), `-enable-ipra`, `-exhaustive-register-search` (iguais). O derramamento é estrutural: 16 registradores
  AVX2 no Ryzen 9 5950X (sem AVX-512), 25% das amostras dos jobs na pilha e 12% em cópias de registrador.
- **v20 (`gow3-fase-v20`): `--spu-vivos seguro` (padrão)**: o `spu_reg_locals.py` gravava de volta em `ctx->gpr`
  todo local escrito em cada saída, o que mantinha vivos temporários de laço até o teste de saída. A passagem nova
  (ps3recomp `tools/spu_live_flush.py`, testes em `tools/test_spu_live_flush.py`) faz vivacidade de trás para frente
  sobre o módulo inteiro e só grava os registradores vivos no destino (`SPU_DIRECT` para função do módulo: o que está
  vivo na entrada dela; retorno: tudo). Instruções nas 8 funções quentes: 15.160 -> 13.872, acessos à pilha
  4.632 -> 4.193. A/B intercalado 3x3 (06/11): us/job(60s) 37,9/39,1/39,8 (v19) contra 38,1/37,5/38,1 (~-2,5%);
  medianas misturadas (cenas com mais jobs por quadro nas execuções da v20).
  - O modo `abi` (num retorno só r0-r3 e r80-r127 vivos) corta mais (pilha 3.617), mas **trava a abertura sempre**,
    com a mesma assinatura da travada rara (img 278921217 pc 0x2554, 5 lanes relendo 0x70A6E100 etc.): algum
    retorno do PM Wws/EDGE usa registrador volátil como saída. Pista para a travada rara: ela pode ser um valor de
    registrador perdido nesse caminho, não uma corrida do agendador.
  - 50 inicializações da v20: 0 travadas. `--spu-vivos abi-jobs` ("abi" só nos módulos de job) também trava (6/6);
    bissecção por módulo (`GOW3_VIVOS_ABI_MODS`, `scripts_locais\bissec_*.sh`): só o job baf5d88 trava, mas a análise
    mostra chamadas que leem registradores voláteis (r4-r79) depois do retorno em todos os módulos (código à mão
    do EDGE devolve resultados fora da ABI): o "abi" fixo é inseguro mesmo onde abre. `abi-auto` (por função: tudo
    vivo nos retornos de quem tem chamador que lê volátil, `spu_live_flush.abi_returns`) corta quase nada a mais
    (pilha 4.193 -> 4.127) e ainda trava (retorno das entradas do job ao PM). Fica o "seguro"; os outros modos só
    para estudo.
  - Perfil da v20 (`logs\rodar_06nov_prof25.log`, mapa `logs\vivseguro.map`, us/job(60s) 37,3): plano, o maior é
    0x6C10 com 4,5%; depois 0x9A68 4,2%, 912f:0x52A4 3,3%, 0xFA78 3,3%, 0xF428 3,3%, 912f:0x4C48 2,5%, 0x7D78 2,3%.
    Módulos: 14561 44,6%, 2be92eb 27,6% (espalhado), 912f 14,9%. Cada núcleo nativo novo rende 1-2%.
  - Núcleo do laço de luzes 0x9C48 (local: `edge_nativo\gow3_edge_luzpt.h`, AVX com os dois grupos de 4 vértices,
    faz as voltas menos a última e deixa a última ao traduzido): exato no modo sombra (2,1 milhões, 0 diferenças), mas
    neutro no A/B (us/job 38,2 contra 38,3): a maioria das chamadas tem 2-3 luzes (n=1..4) e o gancho grava e relê
    ~80 registradores locais na entrada. Fora do ganchos.json. Lição: núcleo só vale para laços longos ou com o
    gancho fora do caminho dos registradores locais.
- `spu_shufb` (ps3recomp `spu_helpers.h`): os seletores especiais (0xC0-0xDF -> 0xFF, 0xE0-0xFF -> 0x80) saem
  de um `pshufb` numa tabela de 16 bytes indexada pelo nibble alto (4 instruções e 2 constantes no lugar de 7 e 3;
  `SPU_SHUFB_SPECIAL_CMP` volta à forma antiga). `tests/test_spu_shufb.c`: 200 mil casos iguais, SSE4.1 e AVX2.
  `shufb` é a operação mais frequente nas funções quentes (167 nas seis maiores; ~12 instruções x86 cada com
  máscara variável). A/B 06/11: us/job(60s) 37,6/37,3/37,6 contra 37,6/37,2 (v20): neutro; fica (exato e menor).
  - Na mesma série, uma travada rara na v20 (`rodar_06nov_sl_vivseguro_2`): mesma assinatura (img 278921217 pc
    0x2554, wids 5 e 7 em lsa 0x00D00), e a linha de 128 bytes relida está **toda em zero**: o PM espera a lista
    que o PPU ainda não escreveu. Sem `PS3_POLLTOP` nessa execução, não se sabe onde o PPU estava.
- **`dcbz` do PPU coerente** (ps3recomp `tools/ppu_lifter.py`): era traduzido como `memset(vm_base+ea, 0, 128)`,
  por fora do `VM_WRITE_COH`. Numa linha que uma SPU reservou (GETLLAR), não tomava a trava de linha nem avisava a
  SPU (evento LR), e um PUTLLC em andamento podia gravar sua cópia velha por cima: uma escrita perdida, compatível com
  a lista toda em zero da travada rara. Agora são 16 `vm_write64(ea + k, 0)` (caminho rápido em linha sem reserva).
  O jogo tem 4 (`ppu_recomp_073.cpp`, 0x2E9290/0x2E98A0/0x2E98E0). 100 inicializações de 55 s: **0 travadas** (antes
  ~1 em 50-70; 100 limpas por acaso teriam ~19% de chance). Não prova, mas fica no padrão.
- **Limites do float aproximado (07/11): o custo aparente era falso.** Builds de estudo (`spu_helpers.h`,
  `-DSPU_AX_TESTE_SEMCLAMP/SEMAXI/SEMRES=1` via `--spu-opt=`): sem nenhum limite ou sem os das entradas (`SPU_AXI`)
  o us/job(60s) cai de ~37 para ~31,7 e a mediana sobe a ~23 q/s, **mas a fase fica amarela** (NaN; quadro 9600 em
  `quadros_semaxi`): o EDGE usa float sobre máscaras inteiras (0xFFFFFFFF, resultados de comparação; p.ex. `fnms`
  na 0xFA78) e, sem o limite, joga fora trabalho de verdade. Sem os limites dos resultados: pior (39,7).
  - `-DSPU_AX_TESTE_CONTA=1` (conta os operandos que o limite muda, por linha; `spu__axi_hit` em spu_coherency.c):
    ~21 milhões em 192 pontos numa execução (EDGE 0x14561 linha da 0xFA78 com as 4 faixas, 6 milhões). Esses
    builds travam a abertura sempre aos ~13 s, com a assinatura da travada rara (também com o dcbz corrigido):
    a travada é uma corrida que certas mudanças de tempo tornam determinística.
  - `spu_float_inputs.py`: `and`/`andc` com um operando na faixa e constantes `il/ilh/ilhu/fsmbi` sem expoente
    255 passam a contar como "na faixa" (exato): limites do EDGE 3.802 -> 3.473; A/B neutro (37,6/37,9 contra
    38,4); fica no padrão. `--float-ls` (estudo, desligado): leituras da LS e movimentos de palavras
    (`shufb/selb/rot*`) marcados `SPU_AXL` (assumidos na faixa; `-DSPU_AXL_NOCLAMP=1` tira o limite): 1.560 a
    menos e nenhum ganho (37,7/37,9). Conclusão: os limites não são o gargalo.
- **Travada rara: a cadeia, com um build que trava sempre (07/11).** Os builds com `-DSPU_AX_TESTE_CONTA=1`
  travam a abertura aos ~13 s em toda execução (ferramentas novas: `PS3_PEEK=<ea>[,...]` imprime 16 bytes de cada
  endereço no relatório do `PS3_POLLTOP` e no `[spurs-dump]`, sem mexer no tempo como os vigias de leitura/escrita).
  1. As SPUs do PM Wws relêem a linha da lista do workload Wws_Job/ModelServerPrep (dados em 0x70A74400), toda em
     zero: quem a preenche é a thread principal do PPU (0x2E91FC chamada de 0x2EA494; vigia `PPU_WWATCH`). Reler
     5 s também acontece em aberturas normais: sozinho não é a trava.
  2. A thread principal (tid 1) fica no laço 0x1E5264 (`usleep(1000)` enquanto o byte 0x588E51 != 0; o `lr` 0x1E53B0
     do POLLTOP é velho). Esse byte é o "ocupado" de um pedido de carga (`/INTRO/...`), que a thread de carga (tid 11)
     zera em 0x1E65C8 ao terminar (~12,8 s numa abertura normal).
  3. A tid 11 fica na sondagem de 30 us da 0x1E5894: espera o GET do RSX (`[0x20002004]`, registrador de controle)
     ser **igual** ao fim do pedaço de comandos que ela escreveu (dois buffers alternados, `r31` 0xD005DDB8/DDC8,
     alvo = PUT). O GET fica sempre 0x10 antes do PUT, parado no fim do pedaço: `0x00040064 0x10` (SEMAPHORE_OFFSET)
     `0x00040068 0` (SEMAPHORE_ACQUIRE do label 0x10 == 0).
  4. Mas o label 0x10 (0x20000010) já vale 0, e com `GCM_SEMA_ACQUIRE_MS=100` o acquire nunca desiste: o andador
     do FIFO não está bloqueado no semáforo por tempo. Falta saber por que ele para 16 bytes antes do PUT (park,
     buraco do Edge ou outra regra do `gcm_rsx_process_fifo_unlocked`).
  5. `GCM_STOPWHY=1` (cellGcmSys.c, novo): toda passada para com `why=flip` -- a regra "um flip por passada" deixa o
     OFFSET/ACQUIRE depois do flip para a passada seguinte. Isso acontece igual no build normal (a thread de carga
     também sonda ali a abertura inteira, 420 mil voltas), então não é o que distingue a trava.
  6. `GCM_FLIP_SYNC_TAIL=1` (novo, desligado): depois do flip, consome os métodos de sincronização (0x64/0x68/0x6C/
     0x50/NOP) e para no primeiro de desenho. O GET passa a chegar ao PUT, mas ao PUT do pedaço seguinte, e a trava
     continua (3 de 3): a thread de carga espera o GET **igual** a uma posição já ultrapassada. Hipótese para a
     próxima: no RSX real o GET aponta para depois do ACQUIRE enquanto ele espera (o comando já foi buscado), e o
     protocolo da carga é "o RSX parou no meu marcador -> eu libero o label"; aqui um ACQUIRE bloqueado publica o
     GET no próprio comando. Mas o label 0x10 estava em 0 nas espiadas: falta pegar quem grava esse label.
  7. Build padrão atual (v20 + dcbz coerente + limites exatos de and/constantes): **50 inicializações, 0 travadas**
     (somadas às 100 do dcbz: 0 em 150; antes ~1 em 50-70). A trava ainda existe nos builds com tempo alterado.
  8. `GCM_SYNC_LINGER_MS=<ms>` (novo, desligado; com `GCM_FLIP_SYNC_TAIL=1`): o GET fica parado N ms no fim da
     cauda de sincronização depois do flip. Com 2 ms o build de teste ainda trava (3 de 3). **Correção do passo 3**:
     a 0x1E5894 é chamada de dentro da própria 0x1E65C8 (retornos 0x1E6794 e 0x1E68D8), antes do `stb 0` que zera
     o "ocupado" de 0x588E51 (perto de 0x1E69AC): a sondagem do GET **é** o bloqueio na trava; no build normal ela
     também gira muito e acaba acertando a igualdade. Hipótese para a próxima rodada: o jogo grava os pedaços dos
     dois fluxos (r31 0xD005DDB8/DDC8) antes de esperar o primeiro, e o GET já passou do alvo quando a espera
     começa; no RSX real algo o segura ali (o ACQUIRE do label 0x10 com outro valor inicial do label, ou o GET
     publicado depois do ACQUIRE enquanto ele espera). Testar: label 0x10 inicial != 0 e quem o libera.
  9. **O ciclo (08/11)**, com `GCM_FLIP_SYNC_TAIL=1`, `GCM_STOPWHY=1` e a impressão da espera: uma só thread (a de
     carga) grava os pedaços e espera; o alvo é sempre o PUT atual, e o GET fica no fim do pedaço anterior. No fim
     de cada pedaço há um JUMP para o seguinte (0x25802B00), mas o andador está noutro lugar: no anel principal
     (IO 0x1BCxxx, PUT 0xA4E800), `why=parked` em JUMPs para si mesmo, um após o outro -- os buracos do Edge que
     um job de SPU remenda depois de escrever a geometria. Ciclo provável: RSX espera o buraco (SPU) -> o job
     (Wws ModelServerPrep) espera a lista da thread principal -> a thread principal espera o "ocupado" da carga
     -> a carga espera o GET chegar ao pedaço dela, que está atrás dos buracos. No hardware a ordem do tempo
     evita isso; aqui um atraso da SPU (os builds de teste mudam o tempo do job 732253) basta. Próximo passo:
     qual job deveria remendar o buraco em 0x1BCxxx e por que ele ainda não rodou (lista vazia ou job atrasado).
  10. `GCM_PARK_GRACE_MS=2000` (o padrão do `rodar` é 1 h) também trava (3 de 3): o buraco não é o elo fixo, o
     andador sai dele. Contradição a resolver: o GET que a thread de carga lê (0x20002004) fica no fim do pedaço
     anterior (0x058xxxxx) enquanto o andador (`STOPWHY`) está no anel principal (0x1BCxxx, PUT 0xA4E800). Parece
     haver dois fluxos de comando (o anel principal e os pedaços da carga, cada um com seu PUT) dividindo um
     registrador de controle no nosso HLE. Próximo passo: `GCM_PUTLOG` com a função que grava o PUT (anel
     principal x carga) e como o libgcm do jogo troca de contexto (`cellGcmSetCurrentBuffer`/contexto próprio).
  11. (08/11) A sequência do PUT na abertura: só a thread de carga, dois pedaços alternados, cada um
     `FLIP` + `SEMAPHORE_OFFSET 0x10` + `ACQUIRE 0` -- a espera de flip do driver do libgcm. `GCM_FLIP_LABEL=1`
     (cellGcmSys.c, novo, desligado): ao executar o flip do FIFO arma o label X do OFFSET/ACQUIRE seguinte com um
     valor != V, solta no próximo vblank (`cellGcmTickVBlank`) e, enquanto o ACQUIRE espera, publica o GET já
     depois dele. Funciona como mecanismo (a carga passa da sondagem do GET e o andador anda um pedaço por
     vblank), mas o build de teste **ainda trava** (3 de 3), agora com a carga noutro ponto (0x1E69AC / buffer
     cheio 0x2AB778 -> 0x2A4BA8). `FC_WATCH=1` (main.cpp do modelo, novo): o laço do `frame_clock` não fica preso.
     O modelo agora liga o amostrador (`PS3_SAMPLE=<ms>`, `PS3_SAMPLE_DRAIN=1`). Sem um depurador com pilha, esta
     linha custa muito; a travada não aparece no build padrão (0 em 150).
- **v21 (`gow3-fase-v21`, 08/11): v20 + `dcbz` coerente + limites exatos de and/constantes.** A/B contra o build
  do dia 7: us/job(60s) 37,2/36,3 contra 38,4/39,3 (ruído). 0 travadas em 160 inicializações somadas. Teste de
  15 min na fase (`logs\rodar_08nov_15min.log`): sem queda, mediana 19,0 q/s, us/job(60s) 37,6, `identical=0`.
  Cópia em `Projetos\versoes\gow3-fase-v21` (exe trocado sobre a v20).
  Mais 50 inicializações da v21: 0 travadas (0 em 210 desde o dcbz). No build de teste que trava sempre,
  `GCM_FLIP_LABEL=1 GCM_FLIP_SYNC_TAIL=1 GCM_SYNC_LINGER_MS=2` juntos: ainda trava (3 de 3).
  Nas fontes SPU da v21, `-mtune=znver3` e `-O3` (com o list-burr): neutros (us/job(60s) 38,1/37,7 e 37,8/38,0 contra 38,2/37,8).
  `GCM_FLIP_LABEL=1` no build normal da v21 (`scripts_locais/ab_env.sh`): us/job(60s) 36,3/37,3 contra 37,9/37,7,
  0 travadas em 20 inicializações, mas numa rodada a fase começou tarde (20 janelas "fora"): a espera de vblank
  em cada flip pode atrasar a abertura. Fica desligado; candidato a padrão se uma série maior não mostrar atraso.
  Mais 3 rodadas: 38,1/38,2/37,6 contra 36,7/37,5/37,9, "fora" 0/3/0 (sem atraso): neutro. Continua desligado
  (não há prova de que evite a travada no build normal).
  Teste de 30 min da v21 na fase (`logs\rodar_08nov_30min.log`): sem queda (quadros até 1.799 s), mediana
  19,9 q/s, us/job(60s) 37,0, `identical=0`.
  Mais 100 inicializações da v21: 0 travadas (0 em 310 desde o dcbz; antes ~1 em 50-70).
  Teste de 60 min da v21 (`logs\rodar_08nov_60min.log`): sem queda (quadros até 3.599 s), mediana 19,2 q/s,
  us/job(60s) 38,1, `identical=0`.
- **09/11 (dois experimentos neutros, nada mudou no build padrão):**
  - **Ruído do A/B:** A/A da v21 (o mesmo exe dos dois lados, 3 rodadas): 38,3/37,0/37,0 contra 37,7/37,6/37,6.
    Sem viés de ordem, mas ~±0,7 us/job por execução: diferença menor que ~1 us/job entre médias de 3 é ruído.
    Para um efeito pequeno, repetir com a ordem invertida (`GOW3_X=0 bash ab_env.sh N pre exe "GOW3_X=1"`).
  - Cache dos trechos `lqd/stqd` do micro-interpretador (`spu_smc_microstep`, os stubs de salvar/restaurar
    registradores que a interrupção do WWS gera em 0x3FEC0; é a parte quente do `spu_indirect_branch` no perfil):
    decodificar uma vez por thread e repetir enquanto as palavras da LS forem iguais. Sem ganho (38,7/38,7/38,4
    contra 36,7/36,6/38,2, só na ordem direta); código desfeito. O laço é ~1% da thread.
  - Núcleo nativo da **0xFA78** (descarte de triângulos; local: `edge_nativo\gow3_edge_tri.h`, referência
    `ref_fa78.inc` de `gera_ref_fa78.py`, sonda `gow3_edge_tri_sonda.h`). O laço trata 4 triângulos por volta em
    pipeline de 3 estágios + 2 voltas de aquecimento: índices (no lugar: a saída r35 é o próprio buffer r11),
    12 vértices, arestas, produto vetorial 2D, face (sinal por r53), área zero, códigos z (or/and) e w (ceqh),
    máscara por `gb`, compactação por tabela e 3 quadwords mesclados no ponteiro, com desvio para a área de
    sobra r63 (0x3F630) quando passa do fim (r61 = fim-0x11/fim-0x21; acontece no fim de quase toda chamada).
    Depois do laço só r43 é lido (0xFD78 e 0xD620 leem r43, r81, r1, r0, r3, r4). O núcleo calcula as máscaras
    sem o pipeline, grava só os bytes mantidos e refaz exatamente a janela de enchimento de trás para frente
    (gravações desviadas deixam o enchimento de gravações anteriores). Modo sombra: 262 mil chamadas, 0 diferenças.
    A/B nas duas ordens: genérico (as mesmas operações SPU) ~2% **pior**; com as máscaras conhecidas (SoA com
    transposta, verificadas a cada chamada) 37,05 contra 37,28 (4 execuções cada): neutro. As chamadas são curtas
    (muitas com 1 grupo) e o custo fixo come o ganho, como na 0x9C48. Fora do ganchos.json.
    Perfil com o núcleo (`logs\rodar_09nov_prof_tri2.log`, mapa `logs\tri2.map`): 1,4% da thread contra 1,5% da
    função traduzida, sem ponto quente (clamps, compares, extrações espalhados). As duas versões parecem presas às
    mesmas 12 leituras de vértices espalhados por grupo, não às contas.

### 11/11: código do Arnaldo e gravação/reprodução de jobs (em andamento).

**11/11: código do Arnaldo e gravação/reprodução de jobs (em andamento).**
- Revisados: ps3kit `ascension-perf` (130 commits novos até 10/11, quase todos no motor Vulkan próprio dele), o
  README novo do gow-ascension-pc dele (três módulos de geometria do EDGE inteiros em código nativo, conferidos
  contra jobs gravados do jogo) e o otavix010. Desde 11/11 o código do ps3kit pode ser copiado (permissão do
  Arnaldo, via Celso), mas fica só local até ele permitir publicar: arquivos `runtime/spu/*_ps3kit.c`, que o
  `gow3_build.py` põe direto no exe quando existem e que não entram no `ps3recomp-gow3.patch`.
- `SPU_IB_HIST=1` (spu_channels.c): desvios indiretos por (imagem, destino). Na fase ~2 milhões/s, quase todos do
  gerenciador Wws (imagem 1: 0x3FEC0, 0xA2C/0xA60, 0x1Bxx-0x2Fxx), não dos módulos de job: o atalho local de
  desvios indiretos do Ascension (`SPU_IBL`) não renderia aqui. Na thread do EDGE o código dos jobs é ~49%, o
  despacho ~5% (com cache).
- Gravação de jobs `SPU_JOBCAP=<dir>,<imagem>,<entrada>[,max[,pular]]` (`runtime/spu/spu_jobcap.c`, formato GJC1)
  e reprodução `SPU_JOBREPLAY=<dir>[,reps[,primeiro[,quantos]]]` (`spu_jobreplay.c`, chamada pelo main.cpp do
  modelo antes do jogo). Achados: no despacho o `image_id` é composto (406522816) e o `resident_ovl` é 0, então o
  job é reconhecido pela função de entrada (`spu_lookup(0xD200, 206)` para o EDGE `jobmod_14561`); os jobs entram
  pelo atalho `SPU_IB_RESIDENT_FAST` e voltam ao gerenciador por desvio indireto ao endereço de retorno. 64 jobs
  gravados na fase (só 0-2 GETs cada: as entradas já estão na LS). A reprodução **ainda não é válida** (o job
  não faz nenhum DMA e para cedo); em correção com o preparo do ps3kit (policy_mode, retorno pela drenagem).
  - Fim do job: no despacho para `pc == retorno` no mesmo contexto (o job volta por desvio indireto). Estado
    inicial de eventos/interrupções/tags/listas (tag 8) copiado do ps3kit, só local (`spu_jobcap_state_ps3kit.c`).
  - Reprodução com `policy_mode=1`, `status=RUNNING`, retorno original e entrada como o `bisl` do gerenciador
    (`host_depth++`, chamada, `spu_drain_call(retorno)`), como no ps3kit: o job passa a fazer DMAs e o primeiro
    bate com a gravação, mas depois diverge (GET de EA 0x6B00/0x3410; no 3º job sonda o EA 0 na rotina de DMA do
    EDGE em 0x81A0, para a LS 0x3F5A0, sem fim). Comparação DMA a DMA: `[jobreplay]   dma: record N, replay M,
    same K, first: ...`. Hipótese a testar: o decrementador (no ps3kit ele conta leituras na reprodução, para
    duas execuções concordarem) ou o tratador de interrupção do gerenciador disparando com o estado gravado.
  - Envio de 10/11 feito em 11/11 (origin 646f835, novo 39f0167), pelo Celso no terminal (o push automático foi
    bloqueado pelo modo automático do Claude Code).
  - **Reprodução válida nos DMAs (11/11, 13h):** faltavam (1) as transferências atômicas na gravação (o EDGE
    reserva a saída num anel com GETLLAR/PUTLLC; agora gravadas como GET/PUT, como no ps3kit), (2) o decrementador
    (gravado e restaurado) e (3) o código do job como residente: sem `SPU_JOBREPLAY_CODE=444600:4000:D97C` (a região
    verificada do módulo 206) o código ia pelo micro-passo de SMC e pelo interpretador, 300-3.900 us por job. Com
    isso, 12 jobs da fase: **todos os DMAs gravados se repetem na mesma ordem e com os mesmos dados** (PUTs com 0
    bytes diferentes em 11, 8 bytes num), 14-77 us por job (mediana ~19 us; no jogo a média é ~37 us). Resta: 2
    DMAs a mais no fim (do gerenciador, depois do fechamento da gravação), ~750 bytes na LS baixa do gerenciador,
    registradores voláteis e 4-5 entradas curtas no interpretador por job (0x8768, 0xE5A4, 0x5458, 0xA68).
  - **Variabilidade e cobertura (11/11, 14h):** as entradas (GETs gravados) são restauradas antes de cada
    repetição (os PUTs de uma execução, no alocador do anel de saída, mudavam a seguinte e a levavam a esperar um
    label do RSX para sempre) e um job com mais que 2x+16 DMAs da gravação é interrompido (`STALL`). Os 64 jobs
    gravados, 50 repetições, duas execuções: 0 STALL; todos os DMAs iguais à gravação em 55 de 64 (9 com alguns
    bytes de PUT diferentes, a investigar); média 39,6 us por job (o us/job do jogo é ~37); soma das medianas
    2.538 contra 2.527 us (0,4%), diferença por job mediana 1,3%, p90 4,1%. Uso:
    `SPU_JOBREPLAY=<pasta>,50,0,64 SPU_JOBREPLAY_CODE=444600:4000:D97C` (exe com `build_var.sh jobcap`).
  - **`--spu-pn` medido pela reprodução (11/11):** `tools/spu_cc_pn.py` (a partir do `spu_cc_interno.py` do
    otavix010, MIT, e do `SPU_LIFT_PN` do Arnaldo): corpos preserve_none + invólucros; no módulo 206, 1.930 corpos.
    Resultado idêntico ao da base (DMAs e PUTs) em todos os jobs comparados. Tempo, ordem alternada (pn, base, pn,
    base; 64 jobs, 30 repetições): pn/base 0,995 e 0,993 (~0,6%); a primeira medida em ordem fixa dava 0,948 --
    viés de ordem (a primeira execução sai mais lenta): na reprodução também vale alternar. Neutro; fica desligado.

### 11/11 (tarde): ponte do RSX do RPCS3 (do ps3kit), em andamento. O Arnaldo autorizou usar e publicar todo o

**11/11 (tarde): ponte do RSX do RPCS3 (do ps3kit), em andamento.** O Arnaldo autorizou usar e publicar todo o
código dele (créditos e licenças preservados; a ponte é GPL-2.0, como o RPCS3). Ramos: ps3recomp `gow3-v21`
(501ea679, retrato local da v21 sobre a v0.18.0 4e8f3ca8) e `gow3-rsx` (a ponte); GOWPS3 `rsx-rpcs3`. Com o
ps3recomp em ramo, o patch passa a ser exportado contra a base: `git -C ps3recomp diff 4e8f3ca8`.
- `gpu/` copiada do ps3kit 2e972569 (RSX do RPCS3 1b336f41f recortado, shim, bridge/ps3rsx.h, ps3rsx.cmake),
  submódulos glslang f0bd0257 e asmjit 416f7356. Compila com MSVC + Ninja + Vulkan SDK (instalação pelo winget
  `KhronosGroup.VulkanSDK` precisa da aprovação do UAC pelo Celso). Seleção em tempo de execução: `PS3_RSX=rpcs3`;
  o live draw continua o padrão. No ps3kit a ligação com o runtime fica no main do port (boot_main.cpp).
- Plano do porte (do ps3kit 2e972569 para o nosso ps3recomp, ramo gow3-rsx):
  1. `libs/video/cellGcmSys.c/.h`: o "RSX externo" -- `CellGcmRsxHooks`/`cellGcm_set_rsx_hooks`, `s_rsx` (~31
     pontos: labels em `GCM_RSX_REPORTS` e controle em `CELL_GCM_RSX_CONTEXT+0x40` com a ponte, iomap/iounmap,
     partida no cellGcmInit, o andador de FIFO do runtime desligado, flips por `cellGcm_rsx_event`, buffers de
     exibição, relatórios por `gcm_rsx_report_ea`, `g_spu_put_hook = spu_put_hold_check`); cópia do arquivo dele em
     `scratchpad\ps3kit_cellGcmSys.c`; comparar trecho a trecho com o nosso (o nosso tem os ajustes do GOW3).
  2. `templates/project/main.cpp`: o `ps3rsx_select` do `boot_main.cpp` dele (memória do RPCS3 antes do ELF,
     tratador de falhas `ps3rsx_handle_fault`, `ps3rsx_start` com os callbacks e a janela).
  3. CMake do projeto: `include(gpu/ps3rsx.cmake)` + `ps3rsx_link(GOW3Native <gpu-build> SOURCES main.cpp ...)`
     por uma opção do gow3_build (`--rsx-rpcs3 <pasta do build de gpu/>`).
  4. Compilar gpu/ (MSVC x64, `ninja ps3rsx_flip_smoke`) depois do Vulkan SDK; então os marcos.
  - Feito (11/11, 15h20; ps3recomp `gow3-rsx` affda8fe): passo 1 completo -- `CellGcmRsxHooks` no cellGcmSys.h;
    no cellGcmSys.c `s_rsx`, labels/controle no contexto do RSX, `gcm_rsx_report_ea`, iomap/iounmap, partida no
    cellGcmInit, `g_spu_put_hook` nulo com RSX externo, tick de flip desligado, `cellGcm_rsx_event` (o flip também
    iguala `s_flip_tick_seq`, que o nosso pump exige), andador de FIFO desligado, reciclagem do anel pelo get do RSX,
    buffers de exibição, flip direto e flip na FIFO pelo método 0xE920, 7 funções de relatório. Build normal
    (sem a ponte) compila. glslang/asmjit como submódulos (falta o `.gitmodules`).
  - Passo 2 (a fazer): `GOWPS3/native/game/gow3_rsx_rpcs3.cpp` adaptado do `boot_main.cpp` do ps3kit
    (`ps3rsx_select`: VEH com `ps3rsx_handle_fault`, `vm_base = ps3rsx_init_memory()` NO LUGAR do `alloc_guest_vm()`
    do main.cpp, RSX_LIVE_DRAW=0, `cellGcm_set_rsx_hooks(&hooks)`; `rpcs3_rsx_start`: janela do
    `rsx_null_backend_get_hwnd()` (a mesma do live draw), `ps3rsx_params` com renderer Vulkan, context_addr,
    local_size, `on_event = cellGcm_rsx_event`; flip por `ps3rsx_flip`). Ganchos do runtime dele que o nosso não
    tem e ficam de fora no começo: `g_rsx_hold_kick`, `g_spu_dma_put_copy_hook` (PUTs de SPU com as travas da
    FIFO do RSX), `g_vm_protected_page_hook` (DMA de SPU em página protegida: o VEH cobre). O gow3_build, com
    `--rsx-rpcs3 <build de gpu/>`, põe o arquivo no exe, troca `alloc_guest_vm()` por `ps3rsx_select()` no main.cpp
    gerado e liga por `ps3rsx_link`.

### 11/11/2026 (noite): ponte do RSX do RPCS3 e correção da métrica de quadros.

**11/11/2026 (noite): ponte do RSX do RPCS3 e correção da métrica de quadros.**
- **Métrica:** o `[fps]` do live draw conta 2 por quadro do jogo (`rsx_live_draw_present` roda no flip da FIFO e
  de novo pelo relógio de quadros). O contador de quadros do próprio jogo (0x649ED8, +1 por volta do laço
  principal) e o contador de flips do GCM (`[flip]`) dão exatamente a metade: os "~19 q/s" da v21 são ~10
  quadros reais por segundo. O RPCS3 (título da janela, que conta flips) faz ~21-23 na mesma luta. A/B entre
  builds do live draw continuam válidos (o fator é o mesmo); para quadros reais, `GOW3_trabalho\fps_real.py`.
- **Ponte do RSX do RPCS3** (ramo `rsx-rpcs3` aqui, `gow3-rsx` no ps3recomp; código do ps3kit de Arnaldo Lima,
  GPL-2.0): `gow3_build.py --rsx-rpcs3 <pasta do build de gpu/>` e rodar com `PS3_RSX=rpcs3`. Sem a variável o
  exe é o de sempre (live draw). Marcos: compila, o RSX inicia (Vulkan), primeiro quadro, abertura e fase com
  imagem completa (Kratos em combate, HUD, tela de morte). Correções que precisou: `vm_commit` aceita a memória
  já mapeada do RPCS3 (do ps3kit; sem ela o malloc da libc gravava em 0xFFF18FFC), a ponte aloca as pilhas de
  callback em 0xDF000000, a janela é a do backend nulo sem apresentar, restaurada do minimizado (a swapchain do
  Vulkan não monta sem área).
- Com a ponte: ~10 quadros reais/s, como a v21. O PPU espera o slot do anel de 3 quadros (0x649EC0) que a lista
  EDGE zera por PUTLLC; o RSX fica ~81% ocioso (`RSX_FIFO_TIMELOG`). Os jobs EDGE por quadro e o us/job são os
  mesmos nos dois renderizadores: o limite continua sendo a cadeia EDGE nos SPUs.

### 11/11/2026 (noite, 2): contadores de quadros, validação do reprodutor de jobs e onde vai o tempo do EDGE.

**11/11/2026 (noite, 2): contadores de quadros, validação do reprodutor de jobs e onde vai o tempo do EDGE.**
- **O que cada contador mede** (fase, roteiro de X dos A/B, 330 s):
  - `[fps] N (frames a..b over Ts)` do live draw: `g_ld_frames` sobe em cada `rsx_live_draw_present`. Ele roda duas
    vezes por flip do jogo: no método de flip da FIFO (`sink_flip`) e pelo relógio de quadros do main.cpp
    (`present_guest_frame` -> `gow3_rsx_present`, uma vez por flip pedido). Mede **apresentações, o dobro dos
    quadros**. Foi a base dos "~17-19 q/s" desde 04/11.
  - `[flip] N at T ms` (`gcm_flip_request`, cellGcmSys.c): um por flip pedido pelo jogo. `fps_real.py` usa este.
  - contador de quadros do próprio jogo: a palavra 0x649ED8 (+1 por volta do laço principal, func_0028DA14);
    medido com `PPU_WWATCH=0x00649ED8 PPU_WWATCH_MAX=0`: igual ao `[flip]` e metade do `[fps]` em todas as janelas.
  - `[fps]` com a ponte do RSX do RPCS3: os flips que o RSX dele fez (eventos FLIP), quadros reais.
  - RPCS3: "FPS" do título da janela (flips por segundo do RSX dele), lido pelo `rpcs3_medir.ps1` (mesmo roteiro de
    X, título lido a cada 5 s): 20,7-23,4 em 05/11 (8 leituras, 280-320 s); **refeito em 11/11 com o PC livre:
    `-Medir 120 -Janela 200`, 40 leituras, mediana 22,06, média 21,82, faixa 17,8-24,3** (uma leitura de 60, tela de
    morte, fora). As capturas aos 120 e 320 s mostram a tela de morte: com só X, o Kratos morre e reinicia pelo
    checkpoint, então a linha do tempo não é a mesma do nativo; as leituras ~22 são do combate. Nativo nas mesmas
    condições (A/Bs de 11/11): 9,2-10,8 quadros reais/s, ~2,3x abaixo.
  - Estimativa (não medida): se o RPCS3 tivesse os mesmos ~2.700 jobs EDGE por quadro e o EDGE fosse todo o quadro
    como aqui, os seus ~22 q/s dariam ~16 us por job. Não há medida direta do us/job do RPCS3.
- **Reprodutor de jobs (amostra representativa):** `SPU_JOBCAP=<pasta>,206,D200,512,3000000` com
  `SPU_JOBCAP_STRIDE=11` grava 1 job em 11 ao longo de ~2 quadros da fase (`GOW3_trabalho\jobcap206s`, 266 MB).
  Reprodução de 512 jobs, 30-200 repetições: 0 interrompidos; 477 com todos os DMAs iguais à gravação; a
  reprodução é determinística (duas execuções, as mesmas diferenças byte a byte). As diferenças que restam:
  (1) ~40 registradores voláteis e a LS baixa do gerenciador (0x00-0xC0), estado do gerenciador depois do fim do
  job; (2) 2 DMAs do gerenciador depois do fim do job (fora da gravação); (3) em ~35 jobs, 1-8 palavras de PUT
  diferentes (valores de ponto flutuante e palavras de comando do RSX no anel de saída) -- deterministas na
  reprodução, iguais com e sem os núcleos nativos: no jogo o job viu uma entrada diferente da gravada (a hipótese
  é atividade assíncrona do gerenciador durante o job: listas paradas e retomadas, interrupções); a gravação é do
  nosso próprio código, não do PS3. `SPU_JOBREPLAY_PUTDIFF=1` lista cada byte.
- **Onde vai o tempo** (`SPU_JOBTIME=206,D200`, no jogo, fase): ciclo entrada->entrada 41 us/job (~2 us da própria
  medida), **28,5 us dentro do job** (código, DMAs e canais; ~70%), ~12,5 us fora (gerenciador Wws, kernel do
  SPURS, passagens e espera da próxima lista). Reprodução da amostra: 32-33 us/job (média das medianas). Perfil da
  reprodução (tempo medido): código traduzido ~55%, skinning nativo ~12%, despacho (desvio indireto, busca,
  drenagem) ~11%, canais/MFC ~4%. No jogo, a thread mais ocupada do SPURS: código dos jobs 47%, espera no kernel
  22%, despacho ~7%, coerência/lock-line ~3%.

- **Fusão maior de trechos SPU** (`--fundir-linhas 1500 --fundir-trechos 12`, padrão 500/4): reprodução -3,3%
  (33,28 -> 32,20 us/job, duas rodadas alternadas, saídas idênticas à base); 4000/40 piora. No jogo (2 rodadas
  alternadas, 330 s): us/job(60s) 37,8/38,7 (base) x 37,8/37,9; quadros reais 9,70/9,27 x 9,21/9,21: dentro do
  ruído, sem ganho confirmado -- fica desligada.

- **GOW3_PIN=1** (gow3_diag.cpp; ideia do PS3_HOST_PIN do Arnaldo): PPU principal e as 6 threads do SPURS, cada
  uma num núcleo físico próprio. A/B 3 rodadas: us/job(60s) 38,2/37,7/38,5 (sem) x 37,9/37,3/38,6 (com), -0,5%,
  ruído; quadros reais iguais. Fica desligado.

- **Fora do job, por job EDGE (11/11 noite):** execução do policy module (pmstats) 39,4 us x 28,1 us dentro do job ->
  ~11 us do gerenciador Wws dentro da execução, ~1,3 us entre execuções (kernel do SPURS, com SPURS_PM_STICKY).
  Interrupções do gerenciador (`SPU_IRQTIME=1`): ~61 mil/s, 0,77 us cada, ~48 ms/s ao todo (~0,2 us por job EDGE).
  Leituras de canal (`SPU_POLLTRACE`): ~2,6 milhões/s (estado de tags 33%, atômico 27%, máquina 23%, decrementador
  10%). Nenhuma espera em canal >= 20 us dentro das execuções do EDGE (`PS3_FTRACE`). Desvios indiretos
  (`SPU_IB_HIST`): ~1,75 milhão/s, quase todos do gerenciador (0x3FEC0/0xA2C/0xA60 das interrupções, a tabela
  interna 0x1B4C/0x1B90/0x1C68, serviços chamados pelos jobs 0x1778/0x1B00/0x2F38). Perfil do jogo por instrução
  (thread do SPURS mais ocupada): nenhum ponto passa de ~1%; os maiores são a carga da entrada do cache de despacho
  (spu_lifted_lookup), o laço do spu_coh_notify_write por todos os contextos e o spu_lockline_lock; funções de job
  ~1% cada. Conclusão: o tempo é processamento espalhado; não há uma espera ou custo isolado grande.

- **SPU_IBL no gerenciador Wws** (`--spu-ibl` + `SPU_IBL=1`; tools/spu_ibl.py do ps3recomp, do SPU_IBL do Arnaldo):
  desvios indiretos de cauda e chamadas do gerenciador às próprias funções direto. A regra copiada recusava tudo
  com `irq_saved`, e o código quente do gerenciador roda dentro do tratador de interrupção: agora só o retorno da
  interrupção (pc == irq_resume_pc) fica de fora. Desvios pelo caminho genérico -31% (281 -> 193 milhões no mesmo
  tempo). No jogo, 3 rodadas: us/job(60s) 38,9/38,9/38,5 x 37,6/39,1/38,4 (-1,0%, ruído), quadros reais iguais.
  Fica desligado: o caminho genérico de desvio é barato.
- `-march=znver3` nas fontes SPU, na reprodução: 32,0/32,7 x 32,7/32,6 us/job, neutro (como em 08/11).
- Custo dos limites de float (`-DSPU_AX_TESTE_SEMAXI=1`, só medida): reprodução média 33,2 -> 25,7 us/job, mas
  mediana 24,8 -> 23,2 e só 350 de 512 jobs com as mesmas saídas: sem os limites os jobs pesados fazem outro
  trabalho (o "ganho" de 07/11 de novo). O custo real dos limites fica perto de ~6%.

- **Ponte do RSX do RPCS3, 30 min na fase** (`scripts_locais
sx_longo.sh`, X a cada 15 s: o Kratos morre, volta pelo
  checkpoint e luta de novo): flips até 1.798 s, nenhuma falha de página fora do RSX, nenhum erro fatal, 697 janelas
  de 2 s com mediana de 9,93 quadros reais/s; capturas a cada 5 min com o combate e o HUD inteiros. Menu principal
  também confirmado (captura dos 30 s). A luta do Poseidon em si não é alcançável só com X (precisa jogar ou save).

- **Inicializações com a ponte (boot.sh, 55 s):** 1 travada em 20 (aos 13 s, na rajada de ~5 mil flips/s do
  carregamento); v21 nas mesmas condições: 0 em 20 (0 em 180 no total). Na travada, o RSX do RPCS3 registrou
  `nv406e::semaphore_acquire has timed out. semaphore_address=0x2E200510 value=0xE expected=0xF`: esperou >1 s
  (driver_recovery_timeout) o label 0x51, que um job SPU escreve com um PUT de 4 bytes por quadro (pc 0x59A0; o
  PPU só o zera, 0029A430) -- candidato: o workload Wws_Job/RsxSync (wid 11). Hipótese: o ritmo de flips sem
  limite (no live draw os flips andam a 60 Hz pelo relógio de quadros) expõe uma corrida que o console não vê.
  Teste (12/11, 120 inicializações alternadas em blocos de 10, mais as anteriores): sem limite 1 travada em 100,
  com `PS3_FRAME_LIMIT=60` 0 em 90. Diferença indistinguível do acaso (um único evento); a hipótese do ritmo de
  flips não se confirmou nem se descartou. O padrão segue sem limite (o limitador fica como opção, não muda os
  quadros reais da fase, ~10 q/s). Taxa da ponte ~1%, contra 0 em 180 na v21: se voltar, investigar o RsxSync
  (wid 11) e quem deveria escrever 0xF no label 0x51 (`GCM_RSX_EVDBG`, `SPU_JOBCAP` no img do pc 0x59A0).

### 12/11/2026: ascension-native do Arnaldo (acesso dado hoje) aplicado ao EDGE do GOW3.

**12/11/2026: ascension-native do Arnaldo (acesso dado hoje) aplicado ao EDGE do GOW3.**
- **Descompressão de índices nativa (no padrão, ganchos locais):** o módulo 206 do GOW3 usa o mesmo formato de
  índices comprimidos do EDGE que o 218 do Ascension (decodificador em Python a partir do `indices.h` dele: índices
  = PUT do job nas gravações). A 0x106E0 do GOW3 é a 0xE4D0 de lá (contexto r3, fluxo r4; prólogo r80/r81/r0/r1 na
  pilha; contagem no u16 de +0x190; formato no nibble alto do byte 6; +0x50 = fluxo; a cauda 0xD620 grava o fim em
  +0x58), achada com uma sonda em todas as funções do módulo (qual recebe o endereço do fluxo). O gancho chama o
  `gowa_decode_indexes_ls` dele (`indices.c`, cópia com crédito em `GOW3_trabalho\edge_nativo\gow3_edge_idx*.h`).
  Reprodução (jobcap206s, 512 jobs): PUTs e registradores idênticos à base em todos; a LS só difere num byte de
  pilha que já oscila entre execuções da base (valor do decrementador). Velocidade: -2,3% us/job (3 rodadas
  alternadas, 32,5 -> 31,8). No jogo, 6+6 rodadas alternadas: us/job(60s) 38,0 -> 37,6 (-1%, dentro do ruído; o
  ganho esperado no jogo é ~1,6%). Quadros reais iguais no ruído. 0 travadas em 20 inicializações.
  `GOW3_EDGE_IDX=0` desliga.
- **Gerador de nativos dele (`gen_native_from_lift.py`): mais lento aqui.** Roda no nosso lift (adaptação em
  `edge_nativo\gera_nativos.py`: mesmos limites de float do build, LS pelo ponteiro guardado), saídas idênticas,
  mas 13 raízes quentes deram +20% a +40% us/job: o nosso build já põe os registradores em locais com vivacidade e
  funde os trechos; o código gerado grava ~100 registradores num vetor a cada desvio de cauda. Descartado.
- **Perfil da reprodução refeito com exe e .map do mesmo build** (o de antes usava um .map de outro build e
  atribuía 16% a um módulo que nem roda): o tempo do job 206 é plano, a maior função 8% (0x9A68, luzes).
- Não se aplicam direto: `vertices.c`/`lighting*.c` (regra de float deles: fator zero -> zero; a nossa limita a
  +-FLT_MAX), e o executor Wws paralelo (as listas EDGE do GOW3 saem uma por vez). Inventário em
  `GOW3_trabalho\ps3kit_integrado.md`.
- **Empacotador de vértices de 54 bytes (0x66F0 -> epílogo 0x5DE8): exato, mas neutro, fora do padrão.** O mesmo
  registro do `output_vertex_packer.c` do Ascension, com os tipos renumerados (1, 3, 4, 29, 30, 31, 32; lá 27-30
  no lugar de 29-32) e as mesmas constantes; a contagem é r4 - 1. Achado com uma sonda que grava LS e registradores
  na entrada do 0x66F0 e na chegada ao 0x5DE8 (6 casos, LS inteira igual à simulação em Python). Núcleo em
  `edge_nativo\gow3_edge_pack.h` (ganchos em `GOW3_trabalho\edge_pack`): 0 recusas, PUTs e registradores
  idênticos, mas a reprodução não muda (30,7-31,3 x 31,0-31,3 us/job no mesmo exe, `GOW3_EDGE_PACK=0/1`): o
  traduzido já faz 2 vértices por volta com operações vetoriais.
- **Coerência (ps3recomp, `spu_coherency.c`):** `SPU_COH_STATS=1` mostrou que cada aviso de escrita numa linha
  reservada (todo PUTLLC bem-sucedido, sob a trava global) percorre **52 contextos** SPU e custava ~1.180 ciclos;
  ~245 mil avisos/s no jogo. Agora o percurso usa um vetor de ponteiros que espelha a lista (reconstruído sob a
  mesma trava a cada mudança; mesma ordem, mesmo teste): ~920 -> ~745 ciclos por aviso. Partes que ficam:
  `ppu_resv_break_line` ~176, barreira ~104, vigílias ~72 ciclos. No jogo (3 rodadas alternadas, mesmo exe):
  us/job(60s) 38,0 (lista, `SPU_COH_LIST=1`) -> 37,5 (vetor), -1,3%, no ruído; quadros reais iguais.
- Reprodutor: `SPU_JOBREPLAY_LSFROM=<hex>` lista as faixas da LS que diferem a partir de um endereço (ps3recomp
  a14d01bb, ramo gow3-rsx).

### 12/11/2026 noite: executor Wws próprio para as listas EDGE (ramo `wws-exec` aqui, `gow3-wws` no ps3recomp;

**12/11/2026 noite: executor Wws próprio para as listas EDGE (ramo `wws-exec` aqui, `gow3-wws` no ps3recomp;
autorizado pelo Celso, desligado por padrão até validar).**
- **Medidas antes de começar:** índices nativos + coerência por vetor juntos contra a base (mesmo exe, 6+6 rodadas
  alternadas, `ab_amb.sh`): us/job(60s) 37,90 -> 37,63 (-0,7%; nenhuma rodada pareada pior), quadros reais
  9,34 -> 9,56 (ruído). Perfil da fase (`prof_wws.py`, thread do SPURS mais ocupada): job 67% do tempo ocupado
  (traduzido 59 + núcleos 8), gerenciador traduzido 5-9%, despacho 11-13%, memcpy 5,5-8%, DMA 4,5%, coerência
  3,5-5%, canais 2%. Com o tempo medido (41 us de ciclo por job, 28,5 dentro do job) o teto de tirar o gerenciador e
  o kernel é -30% por job; estimativa realista -13 a -19% (~11,5-12 q/s reais).
- **O gerenciador do GOW3 (pm_wwsjob, 12 KB em 0xA00; `SPU_WWSTRACE`/`SPU_WWSDUMP` do ps3recomp, leitor em
  `GOW3_trabalho\wws_exec\dump.py`):** cada execução do policy module roda UM job e volta ao kernel. Passos: GETLLAR
  da linha de estado (r4) em LS 0x80; GET de 0x80 bytes de entradas (lista em +0x3C, 8 bytes cada: `00900001 EA` =
  job com cabeçalho de 0x90) em 0xD00; PUTLLC com +0x70 (dois u16) +1 e a lane +0x74+2*spu = índice; GET do
  cabeçalho em 0xC00 (comandos de carga; parâmetros a partir de 0xC40); GETL de sinal (lista em 0x1540, elemento
  de tamanho 0 com stall-notify); GET do módulo 0x444600 (0xF000 bytes) em 0x4000, em 4 pedaços; GET da lista de
  22 entradas (0xB0) em 0x1EF50 e GETL dela em 0x13000; contexto em 0x1330 (spu, wid, 0, SPURS; `0x0008<<16|índice`,
  0, linha|3...; 0xC40 x4; serviços 0x16B0 0x2F38 0x1720 0x1778 0x1780 0x17A0 0x1A98 0x1AB8 0x1A38); `bisl $0,$5`
  em 0x32AC (r5 = cabeçalho do módulo D200/EB50/130/10, r3 = 0x1330, r1 = 0x3F990); retorno em 0x32B0; GETLLAR e
  PUTLLC da linha com a lane de volta a 0xFFFF; GETL de sinal (tag 5); sai com r3 = 0xB00.
- **A recópia do módulo a cada job é necessária:** em ~7% das execuções o job escreve na área do próprio módulo
  (0x4000-0x4BFF e 0x12600-0x12C00), e a recópia a restaura.
- **O que o job lê do estado do gerenciador** (reprodução com `SPU_JOBREPLAY_POISON`/`REGKEEP`): a pilha do
  gerenciador (0x3F9A0-0x3FE80) não; registradores além de r0/r1/r3, a LS baixa (0-0xA00) e o cabeçalho (0xC00)
  sim (refinando).
- **Executor feito (etapa 1, `gow3_wws_exec.c`, `GOW3_WWS_EXEC=1`; `_STATS=<s>`, `_DEBUG=<n>`):** as três listas.
  Regras tiradas das gravações (`GOW3_trabalho\wws_exec\gera_const.py`, que gera o `gow3_wws_const.h` LOCAL com o
  molde da região do gerenciador): LS na entrada do job e no fim idênticas ao gerenciador traduzido em 100% das
  execuções estáveis (listas 8, 9 e 10: 389, 400, 600); execuções nativas gravadas: 884/884 com a LS igual às
  regras e 591/591 com a mesma sequência de comandos MFC e canais. O job lê do gerenciador só r0/r1/r3/r4/r5/r8, LS
  0-0x80, 0x100-0x200, 0xC40+, 0xD00 e 0xDF0-0x1700 (reprodução com `SPU_JOBREPLAY_POISON`/`REGKEEP`). r4 e 0x13F0 =
  par de entradas >> 28 (0 quando a vizinha não foi publicada). Ganchos no ps3recomp: `g_spurs_pm_native` e
  `g_spu_stop_pc` (sem ele o retorno do job seguia direto para o fim traduzido do gerenciador -- a reprodução de jobs
  também faz isso: os "2 DMAs do gerenciador depois do job"). Um job que redefine a pilha volta pelo laço de cima do
  `spu_run_with_halt`: a volta roda numa segunda chamada. Primeira medida (1 rodada): us/job(60s) 33,0 x ~37,6,
  quadros reais 11,5 x ~9,5. **A/B alternado 6+6 (`ab_exec.sh 6`, mesmo exe, só a variável):** us/job(60s) base
  38,8/37,9/37,9/39,0/38,3/38,7 (média 38,4) x executor 32,8/31,2/31,9/33,5/31,8/33,0 (média 32,4) = **-15,8%**,
  executor na frente nos 6 pares (ruído ~+-0,7); q/s reais (mediana) base 10,0/9,9/9,7/9,2/9,1/9,1 x executor
  10,2/11,2/10,7/11,4/11,4/10,2 (médias 9,5 x 10,8). Por rodada de 330 s: ~7,3 milhões de execuções nativas,
  0 divergências; recusas ~140 mil "LS fora do molde" (~2%) e ~28 mil "entrada não é job" (tipos 2/3/4), que rodam
  o gerenciador traduzido. Estabilidade: **0 travadas em 25 inicializações** com `GOW3_WWS_EXEC=1` (boot.sh, todas até
  54 s). **Teste longo (960 s, `logs/rodar_exec1_longo.log`): rodou até o fim, 0 divergências, mas aos ~7 min (quadro
  16.475 do live draw) o [fps] pulou para 141 fixo e daí em diante TODAS as execuções foram recusadas "fora do molde"
  (~100 mil/min, 0 nativas).** Os testes longos anteriores sem executor (08/11 15 min, 30 min) passaram desse ponto
  sem isso. Investigação: `GOW3_WWS_EXEC_DEBUG_DESDE=<s>` (só mostra recusas depois de s segundos) e capturas
  `LD_FRAME_DUMP` em 10 min com e sem executor (`rodar_exec2_var/base.log`). **Resultado: é o jogo, não o executor
  -- sem comando, o Kratos morre e fica na tela "Estás morto" (o [fps] 141 é o menu); a base sem executor chega lá
  também (até antes, aos ~5-6 min).** Os testes longos antigos não morriam porque o jogo andava mais devagar. Na tela
  de morte as listas mudam (0xDF1/0x12C0 diferentes do molde) e tudo vai para o gerenciador traduzido, como deve.
  Teste longo válido: ~7 min de luta + tela de morte, sem travar, 0 divergências.
- **12/11 23h: LIGADO POR PADRÃO (autorizado pelo Celso).** `GOW3_WWS_EXEC=0` volta ao gerenciador traduzido; os
  estados não reconhecidos continuam indo sozinhos para ele. Conferência sem a variável (exe_exec3): 0 travadas em
  12 inicializações, executor ativo (~155 mil nativas nos 55 s, 0 divergências).
- **Integração ponte RSX + executor (ramo `integra-rsx-wws` nos dois repositórios, criado de `wws-exec`/`gow3-wws`,
  que já contêm `rsx-rpcs3`/`gow3-rsx`; os ramos antigos ficam como estão).** Com `PS3_RSX=rpcs3`, A/B alternado 4+4
  (`ab_integra.sh`, executor desligado x ligado): us/job(60s) 36,0/36,2/36,1/35,7 x 30,2/30,2/30,1/30,0 (**-16,4%**,
  4 de 4 pares); q/s reais (mediana) 9,8/9,6/11,2/13,6 x 12,6/12,3/12,2/12,0 (a cena varia mais com a ponte: no
  par 4 a base pegou uma cena leve, 2.325 jobs/quadro x 2.862). 6,5-7,4 milhões de nativas por rodada, 0
  divergências. **0 travadas em 30 inicializações** com ponte + executor (a ponte sozinha tinha 1 em 100).
  Live draw x ponte, os dois com o executor (`ab_rsx_exec.sh 3`): q/s reais 10,6/11,2/10,4 x 16,1/11,8/12,9 e
  us/job(60s) 33,0/32,6/31,3 x 29,1/30,7/29,5 -- a ponte na frente nos 3 pares (o live draw disputa CPU com as
  threads das SPUs). Teste prolongado ponte + executor (960 s, `rodar_integ_longo.log`): até o fim, 0 divergências,
  sem paradas nem timeouts do RSX; o Kratos morre aos ~5 min (daí em diante o fallback, como no live draw).
  Configuração mais rápida: ponte + executor, **os dois padrão desde 13/11** (`PS3_RSX=live` volta ao live draw); o build
  com ponte exige o ps3recomp no ramo `integra-rsx-wws` (ganchos `g_spurs_pm_native`/`g_spu_stop_pc`).
- **Perfil ponte + executor (13/11, `logs/prof_integ.log`, `prof_integ2.log` com chamadores):** as listas 8, 9 e
  10 rodam em paralelo, cada uma numa SPU (threads 62-77% ocupadas, o resto esperando trabalho no
  `spurs_pm_worker`); o PPU principal ~59% ocupado e ~39% em `sys_timer_usleep(30)` (lr 0x1E5978, sondagem do slot
  da lista; o runtime faz espera ativa com `SwitchToThread`, reação de ~30 us: não é atraso de timer). Na SPU mais
  ocupada: job 61% do ocupado, despacho 9% (`spu_indirect_branch` 2,7% + `spu_lifted_lookup` 1,9% do total), DMA 5%,
  coerência 4%, memcpy/memcmp ~6%; o gerenciador traduzido caiu para 1,9%. No PPU: código traduzido 46% do total e
  os helpers do VMX 7,3% (`vmx_vmaddfp` sozinho 5%): com o PPU mais no caminho crítico, o `--ppu-avx2` (neutro em
  06/11, quando a SPU dominava) medido de novo (`ab_exes.sh 4 avx2 exec3 avx2 PS3_RSX=rpcs3`): q/s reais
  12,0/11,9/12,7/11,4 x 12,7/12,1/12,0/12,4 (+2,5%, 3 de 4), us/job igual -- **neutro de novo, fica desligado**.
- **Outras listas Wws (13/11):** os wids 0-11 usam todos o mesmo gerenciador (image 278921217). Sem o executor, por
  10 s: wid 6 3,6 s (40 mil execuções, só na SPU 0), wid 7 2,2 s, wid 4 1,7 s (23 mil), wid 2 1,5 s, wid 5 1,0 s;
  wids 8-10 ~3,2 s cada (~90 mil execuções cada). A forma varia (despejos `wws_exec\w6.bin`/`w4.bin`, `forma.py`):
  o wid 6 tem 5 módulos de job (2 a 7 pedaços de 16 KB, 13-21 comandos antes do job, entrada 0x4080), o wid 4 três
  (entradas 0xC928/0x76E8/0xDD70, cauda maior). Estender o executor = interpretar o cabeçalho como o gerenciador e
  validar wid a wid (dias). Teto: ~6 us por execução economizados (o que o EDGE deu) -> ~0,46 s por 10 s no total
  (wid 6 ~0,24 s, wid 4 ~0,14 s), ~30% do que as listas EDGE deram e espalhado pelas SPUs: provavelmente abaixo do
  ruído dos quadros reais (~+-5%). Adiado; se for feito, começar pelo wid 6 (SPU 0, a mais carregada).
- Despacho (`spu_lifted_lookup` ~1,9%): já tem cache por thread (SPU_DISPATCH_CACHE); o resto é o caminho de acerto.
- **Módulo de 60 KB por job (analisado, não feito):** em 2.284 execuções (listas 8-10) a imagem em 0x444600 é sempre
  a mesma (fica no segmento de texto do EBOOT, só leitura) e o job escreve na área do módulo só em 0x126B0-0x12C80
  (dados). Com `SPU_OVL_INCREMENTAL=1` (padrão) cada GET já vira um memcmp e só a última parte é copiada: pular
  também o memcmp de 48 KB daria ~1-1,5% e exigiria provar que o job nunca escreve fora dos dados -- adiado.
- **13/11 tarde, onde está o tempo agora (ponte + executor):** wids 8+9+10 = 9,7 s de SPU a cada 10 s
  (`logs/prof_13b.log`): a cadeia EDGE continua o limite (quadro ~ jobs x us/job, ~30 us/job). Na thread que roda
  quase só EDGE, do ocupado: código dos jobs ~43%, núcleos nativos ~18% (`gow3_edge_skin_10e20` sozinho ~12%), despacho
  ~10%, memcpy/memcmp ~9% (2/3 dados de DMA, 1/3 o memcmp do módulo), coerência ~7% (`spu_lockline_lock` ~3,5%:
  trava global disputada por PPU e SPUs), DMA ~5%, canais ~3%, Wws ~2%. Funções de job: nenhuma acima de ~2,4% do
  ocupado (0x11310, 0x6130, 0x7D78: laços de descompressão de vértices) -- núcleo nativo novo renderia pouco.
  Por isso estender o executor a outras listas não muda o quadro (não estão no caminho crítico).
- **CPU por thread** (`scripts_locais\cpu_threads.ps1`, com `-ExecutionPolicy Bypass`): o processo usa ~9 núcleos;
  giram em espera ativa o `frame_clock` (100%, `GCM_DRAIN_MS=0`), o PPU (100%, `usleep(30)`), a `rsx::thread` do RPCS3
  (100%) e 5 threads "spu job" (~50% cada, sondando DMA em `mfc_do_transfer` e esperando sinal). A/B 3+3 com a ponte,
  `GCM_DRAIN_MS=4` (frame_clock dormindo): us/job 30,3/30,1/34,2 x 29,2/31,0/29,7, q/s reais 12,7/11,7/12,6 x
  12,2/12,3/11,0 -- **neutro**: os giros não atrasam o EDGE (sobram núcleos no 5950X). Padrão mantido.
- Tasks SPURS assíncronas (`SPU_ASYNC_PROF=<s>`, ps3recomp 55a2793e): ~60/s (imagem 402824896, 5 por lote), cada uma
  numa thread nova: ~325 us até começar, ~1,9 ms rodando. Fora do caminho crítico; um pool de threads daria < 1%.
- Título da janela com a ponte mostrava FPS 0 (ninguém contava os flips): corrigido no ps3recomp a1862ee3 (o flip do
  RSX do RPCS3 conta). Com `PS3_JANELA_FUNDO` a janela da ponte é empurrada para baixo nos primeiros 30 s (d113a8c).
- Núcleo de skinning (local, `edge_nativo\gow3_edge_skin.h`): o T de cada par (dois `shufb` por vértice) passa a ser
  um `shufb` de 256 bits para os dois vértices, com as mesmas operações. Sombra: 0 diferenças em 8 mil+ chamadas.
  Reprodução 3+3 (`ab_replay.sh 3 jobcap206s 50`): média 32,50 -> 32,27 us/job, mediana 24,0 -> 23,5, o novo à
  frente nas 3; mesmos 477 jobs com DMAs iguais. **Ganho só na reprodução, ainda não confirmado em A/B no jogo**
  (está no núcleo local que o build usa). Coerência e memcmp do módulo já estão no mínimo (só linhas reservadas
  avisam; `SPU_OVL_INCREMENTAL` padrão): o que sobra é a qualidade do código traduzido. A comparação "~2x por job"
  com o RPCS3 é estimativa (q/s do RPCS3 com o mesmo número de jobs suposto), não tempo por job medido.
- **Plano:** gancho nativo no `spu_run_policy_module` para os wids 8-10, que só toma uma execução cujo próximo item
  é um job tipo 1 de forma conhecida (o resto -- lista vazia, tipos 2/3/4, cabeçalho diferente -- roda o gerenciador
  traduzido); os mesmos comandos MFC pelo runtime (atômicas e coerência iguais), o estado que o job e os serviços
  leem, o job chamado direto, a liberação. Validação: as execuções gravadas (fora do jogo) e um modo sombra no jogo
  antes de ativar; depois A/B alternado e 20+ inicializações.

### 13/11/2026 tarde: geração de código SPU (ramo `tradutor-spu` aqui e no ps3recomp; autorizado pelo Celso;

**13/11/2026 tarde: geração de código SPU (ramo `tradutor-spu` aqui e no ps3recomp; autorizado pelo Celso;
a versão funcional segue em `integra-rsx-wws`/`native-recomp`).**
- **Demonstração no código de máquina** (relatório local `<trabalho>\relatorio_tradutor_13nov.txt`; ferramenta
  `scripts_locais\asm_laco.py`, que classifica cada instrução do laço mais amostrado). Perfil da reprodução de
  512 jobs EDGE: derramamento na pilha 18% das amostras de job, mov entre registradores 9%, pshufb 9%, endereço/acesso
  à LS 8%, float 5%, fronteira `ctx->gpr` só 1,6%. No laço mais quente (482 instruções por volta para 24 fm/fma,
  16 shufb, 16 lqd, 8 stqd): clamps 25% das instruções / 30% das amostras, pilha 36% / 29%, pshufb 9% / 17%. O
  excesso sobre um laço ideal (~266 instruções com a mesma semântica) é quase todo pilha: o laço SPU está em
  pipeline (~33 valores vivos na volta) e o x86 tem 16 xmm. Endereços da LS: `leal off(base)` + `andl $0x3fff0`
  por acesso (a máscara depois da soma impede [base+desloc]) e 12 endereços guardados na pilha.
  Já existente (não é novo): locais + vivacidade, fusão de trechos e laço local, preserve_none, clamps só nos
  operandos que podem vir fora da faixa, shufb por pshufb sem desvio, núcleos nativos com modo sombra.
- **Proposta 1, `--spu-shufb-inv`** (ps3recomp `tools/spu_shufb_inv.py` + `spu_shufb_k`): shufb cujo b e c o laço
  não escreve vira `pshufb(a, idxA) | K(b,c)`; o compilador tira idxA e K do laço (2 instruções e 2 registradores
  por shufb no laço, eram 3 e 4). Exata (5 milhões de casos contra a referência; na reprodução, PUTs e
  registradores idênticos nos 512 jobs). 318 shufb marcados; laço mais quente 482 -> 446 instruções. Reprodução:
  ~-1% us/job. **No jogo (4+4): us/job(60s) 29,8/31,7/29,3/30,5 x 30,1/30,8/30,9/30,1 -- neutro.** Desligada.
- **Proposta 2, `-DSPU_CFLT_INT`** (spu_helpers.h): csflt/cuflt sem o double para 29 <= i8 <= 251 (truncamento de
  24 bits no inteiro, conversão exata, escala por potência de 2). Exata (17,8 milhões de casos; reprodução com PUTs
  e registradores idênticos). Laço 0x7D78: 384 -> 321 instruções. Reprodução 4+4: média 32,31 -> 32,09 us/job,
  mediana 23,7 -> 23,2. Desligada até o A/B no jogo.
- **Pacote 1+2 no jogo** (mesmo build com as duas, contra a base com o mesmo reprodutor; `ab_exes.sh`, 330 s, duas
  rodadas de 6+6 alternadas): us/job(60s) base 29,5/30,4/30,4/30,7/30,3/29,7 + 30,5/30,6/30,5/30,0/30,6/29,8
  (média 30,25) x pacote 30,0/29,6/29,7/29,6/30,1/29,8 + 30,1/29,5/30,4/30,0/29,6/29,9 (média 29,86): **-1,3%**,
  ~2,9 erros-padrão, pacote à frente em 9 dos 12 pares. Executor Wws: 0 divergências nas 24. Quadros reais
  (mediana das medianas) 12,27 -> 12,72: dominados pela cena, não decidem. Ganho pequeno mas consistente; ligar
  por padrão só depois das inicializações sem travamento: 10+10 alternadas (`boot.sh`, 55 s), 0 travadas em cada,
  último quadro 52-54 s. **Ligado por padrão no ramo `tradutor-spu`** (`--spu-shufb-inv` padrão, `--no-spu-shufb-inv`
  desliga; `-DSPU_CFLT_INT` nas opções SPU padrão); o build padrão sai igual ao exe testado (só o carimbo de tempo
  do PE difere). **15/11: fundido em `native-recomp`** (decisão do Celso; merge do `tradutor-spu`, e no ps3recomp
  `integra-rsx-wws` avançou até o `tradutor-spu`, refletido em `native/ps3recomp-gow3.patch`). Versão anterior
  preservada nos ramos locais `native-recomp-antes-tradutor` (GOWPS3 b5eb23f) e `integra-rsx-wws-antes-tradutor`
  (ps3recomp a1862ee3); `--no-spu-shufb-inv --spu-opt "-O2;-mllvm;-pre-RA-sched=list-burr"` gera o build antigo.
  LS espelhada (`--spu-ls-espelho`) e atalho de despacho (`SPU_IB_ENTRY_FAST=1`) entram desligados.
- **Hipótese 3, LS espelhada (`--spu-ls-espelho`, desligada; ps3recomp a46aedb5/961d74b4, `tools/spu_ls_disp.py`):**
  os contextos que rodam jobs (residentes do policy module, reprodução) ganham uma LS com os últimos 64 KB antes e
  os primeiros 64 KB depois (as mesmas páginas mapeadas duas vezes); lqd/stqd com deslocamento viram
  `ls + d + (base & 0x3FFF0)`, exato para |d| <= 64 KB; cada função reescrita confere na entrada que o contexto tem
  a LS espelhada. Exata (reprodução: 0 de 512 jobs diferentes). Código: laço 0x11310 446 -> 383 instruções
  (inteiro 69 -> 28, pilha 88+65 -> 76+53). Reprodução 3+3: média -1%, mediana igual. **No jogo 6+6: us/job(60s)
  29,67 -> 30,55 (+3%, pior em 5 de 6), quadros reais piores.** Fica desligada. A primeira versão dava LS espelhada
  a todo contexto e parava na abertura (tabela cheia; o teste de segurança pegou antes de qualquer resultado errado).
  Diagnóstico (mesmo exe, 6+6, `SPU_LS_MIRROR_FORCE=1` dá a LS espelhada sem a reescrita): us/job(60s) 29,3 x 29,4
  nas 5 rodadas comparáveis -- o mapeamento é neutro; a piora vem do código reescrito (o exe cresce 3 MB, 99,3 ->
  102,3 MB, apesar do laço quente menor). Hipótese encerrada.
- **Onde está o caminho crítico (13/11 noite, exe padrão do ramo):** `SPURS_EDGE_READY=10` mostra que em 99,8% dos
  inícios de execução de uma lista EDGE nenhuma das outras duas está pronta nem rodando (havia 3+ SPUs livres):
  o jogo alimenta uma lista por vez (o PPU espera vaga na lista corrente). As listas rodam ~96,7% do tempo de
  parede; o quadro é a soma serial do tempo por job (~30 us). Perfil da SPU das EDGE (`prof_wws.py`, 40 s):
  código traduzido 59% do ocupado, núcleos nativos 9%, despacho 8,5%, memcpy 7% (quase todo `mfc_do_transfer`,
  dado necessário; `spu_overlay_get_unchanged` ~1,6%), DMA 5,5%, coerência 4%, canais 3%.
- **Desvios indiretos (`SPU_IB_HIST2=<s>`, novo, por thread, inclui o atalho residente):** a SPU das EDGE faz
  ~3,6 milhões por segundo, todos para slots residentes (alvos alinhados em 0x40: 0x1BB00, 0x1BC40, 0x0D140...;
  dezenas por job). `spu_indirect_branch` + `spu_lifted_lookup` ~7% da thread. Atalho na entrada
  (ps3recomp 4e4d6096/7531c997, desligado; `SPU_IB_ENTRY_FAST=1` liga): resolve pelo mesmo bloco residente quando
  as checagens anteriores não fariam nada. **A/B no jogo 6+6 (14/11): us/job(60s) 29,17 (base) x 29,20 (atalho),
  divergências 0 -- neutro.** Fica desligado; as checagens puladas já custavam pouco, o peso está na própria
  consulta (`spu_lifted_lookup`) e na chamada.
- **Perfil de 14/11 (exe padrão do ramo + atalho, `GOW3_PROF=100,40`, `scripts_locais/prof_top.py <map> <log>`):**
  SPU das EDGE, do ocupado: código traduzido 60%, núcleos nativos 8,4%, despacho 9,2% (`spu_indirect_branch` 3,7,
  `spu_lifted_lookup` 2,6, `spu_drain_call` 1,0, `spu_lifted_lookup_full` + `spu_lookup` 1,1, `spu_interp_run_until`
  0,55), memcpy (VCRUNTIME) 6,2%, DMA 4,9%, coerência 4,3%, canais 2,6%. Funções traduzidas: nenhuma acima de 3,5%
  (0x6C10 3,5, 0x9A68 2,9, 0xF428 2,1, 912f:0x4C48 1,8...): perfil plano.
- **Cache de despacho e interpretador (`SPU_DISPATCH_CACHE=shadow`, `SPU_INTERP_STATS=20`, `SPU_INTERP_PCLOG`):**
  ~45% das consultas erram (0 divergências na sombra); o interpretador roda 3-5 M passos/s e cada passo consulta
  a cache e volta NULL (NULL não é guardado). 829 pcs distintos, 745 deles na imagem 223 -- as 3 rotinas curtas que o
  job copia para ~245 endereços cada (já conhecido, 29/10). Na SPU das EDGE o interpretador é só ~0,55% e as
  consultas que erram ~1,1%: traduzir as cópias ou guardar o NULL renderia no máximo ~1,5%, abaixo do ruído do jogo.
  Não feito.
- Já medidos e não repetir: flags do compilador nos jobs (list-burr fica; misched, pbqp, ilpmin, -O3, znver3
  neutros ou piores), limites de float (~6%, tirá-los muda o resultado), laços com registradores locais do port do
  Ascension (só rendem com AVX-512; esta CPU não tem).
- **Hipótese 4 do relatório (reler da LS valores que atravessam a volta), protótipo à mão (14/11):** banco isolado
  em `GOW3_trabalho\scratch\h4` (`gera.py` gera do fonte traduzido a original e a nova; `banco.c`, mesmas flags do
  build). Laço 0x11310: as 16 cargas do fim da volta (3 matrizes + 4 vértices) e os 8 shufb delas passam para o topo
  da volta seguinte, relidas da LS; antes das gravações de cada volta, um teste de sobreposição (gravações em r62/r65
  contra o que foi lido por r40/r62, e nenhuma volta no fim da LS) desvia para a cópia original do laço no meio da
  volta, e na saída os valores são relidos. **Exata** (LS, registradores e pc iguais em 180 casos, com e sem
  sobreposição e perto do fim da LS) e **-15% por volta** (28,1 -> 23,9 ns). Levantamento (`levanta2.py`) dos
  laços quentes das EDGE: só 0x6C10 (14 cargas, com desvios internos), 0x11310 (16), 0x11038 (12), 0x72B8 (12),
  0x6130 (8) têm essa forma; 0x9C48, 0xF728, 0xFB58, 0x8DD0 não têm nenhuma (os derramamentos ali vêm de valores
  calculados). Teto estimado ~1% do total: um passe geral do tradutor (dias, risco de exatidão) não compensa.
  Hipótese encerrada com a medida.
- Reprodutor: o contexto de cada job ficava na lista da coerência depois do `free` (tombo intermitente em
  `spu_coh_notify_write`, rodadas cortadas); corrigido no ps3recomp d170fd53. Diferença de `ls_diff` (±1 byte em
  ~15-20 jobs) aparece até entre duas execuções do mesmo exe: não serve para comparar exatidão; PUTs e
  registradores sim.
- Conclusão parcial: ajustes por operação dão ~1% cada na reprodução, abaixo do ruído do jogo (±0,7 us/job por
  execução). O que pesa é a pressão de registradores nos laços em pipeline; próximas hipóteses (ver relatório):
  LS espelhada para tirar a segunda máscara dos endereços, e reler da LS valores que atravessam a volta.

### 15/11/2026: pacote fundido; fronteira das chamadas (ramos `tradutor-spu-2` aqui e no ps3recomp).

**15/11/2026: pacote fundido; fronteira das chamadas (ramos `tradutor-spu-2` aqui e no ps3recomp).**
- **Fusão** (pedido do Celso): `native-recomp` da20e77 = merge do `tradutor-spu` (shufb-inv + `SPU_CFLT_INT` ligados,
  -1,3% us/job; LS espelhada e atalho de despacho desligados). Versão anterior nos ramos locais
  `native-recomp-antes-tradutor` (b5eb23f) e, no ps3recomp, `integra-rsx-wws-antes-tradutor` (a1862ee3).
- **Cópia limpa** (`<Projetos>\limpo15`, `build_limpo.sh`): ps3recomp 4e8f3ca8 + os 3 patches. A primeira tentativa
  parou no CMake: `gpu/ps3rsx.cmake` nunca tinha sido versionado (a regra `*.cmake` do `.gitignore` o escondia).
  Corrigido (ps3recomp 2f2903e7, `ps3recomp-gpu-2.patch` em d66536b). Build completo (traduzir, projeto, compilar):
  exe igual ao do diretório de trabalho (`exe_integ15`) menos os 2 bytes do carimbo de tempo do PE.
- **Combate** (`scripts_locais\combate.sh <exe> <s> <prefixo>`: X nas telas iniciais, depois analógico para a frente
  e quadrado/triângulo/X a cada 2 s, captura da janela a cada 30 s): `exe_integ15`, 330 s: us/job(60s) 30,6,
  executor Wws 0 divergências, 14,1 q/s reais; luta na floresta, tela de carregamento aos 300 s.
- **Custo comum a várias rotinas** (`scripts_locais\insn_det.py`, `fronteira.py` no perfil do jogo `logs\prof_ibf.log`):
  **14,5% das amostras dos jobs são cópias de fronteira** entre `ctx->gpr` e a pilha (gravação antes de chamada ou
  saída 8,3%, derramamento na entrada 3,1%, leitura do ctx 2,2%), espalhadas por ~12 funções. Caso típico: `brsl`
  dentro de laço (912f:0x52A4 chama 0x4C48 a cada volta: 70 gravações + 70 releituras; a folha lê 14 registradores
  e escreve r2-r77). `vpinsrd` (3,2%) é quase todo da 0x6C10 (fluxo de bits), não é comum.
- **Proposta 3, `--spu-recarga`** (ps3recomp `tools/spu_call_reload.py`, testes `tools/test_spu_call_reload.py`):
  depois de uma chamada só relê o que quem chama lê antes de redefinir; o que a chamada escreve fica valendo em
  `ctx->gpr` e a gravação de volta do valor velho sai (dois conjuntos por linha: ctx certo / local certo). As
  gravações antes da chamada ficam (só saem as já certas no ctx), então um retorno não local ainda acha tudo no ctx.
  Estático no módulo 14561: releituras depois de chamadas 8.620 -> 919, 12.043 gravações a menos.
  Duas falhas achadas e corrigidas antes da medida (primeiras reproduções: 512 de 512 jobs errados): gravações
  dentro de `if (...) { ...; sai }` contavam no caminho que segue; ganchos de núcleo nativo (`gow3_edge_*(ctx)`)
  mudam registradores sem `ctx->gpr[N] =` visível. **Reprodução (jobcap206s, 512 jobs x 3): 0 diferenças** contra a
  base (gets, puts, registradores, bytes de PUT, DMAs). **Captura de combate** (`jobcap_comb`, 512 jobs logo depois
  de um carregamento, luta com muitos inimigos; gravada com `GOW3_WWS_EXEC=0`: com o executor Wws o `SPU_JOBCAP` não
  vê as entradas dos jobs): `rec3` x `integ15` 0 diferenças. Base nova `base2` (`spu_live_flush` corrigido) x
  `integ15`: 0 diferenças nas duas capturas; `rec4` (recarga sobre a `base2`) x `base2`: 0 diferenças nas duas
  (`scripts_locais\exatidao.sh <captura> <rótulos>`). A/B e inicializações no item seguinte.
- **Fragilidade no padrão (`spu_live_flush`)**: o bloco `{ _k = gancho(ctx); if (_k == 1) {...} }` era tomado por
  saída incondicional e as gravações antes dele eram cortadas (r0, r3, r80-r83, r126 nos dois pontos, 0xC158 e
  0xC168 do 14561). Hoje não erra: esses registradores não mudam entre a última sincronização e o gancho
  (`scratch\fronteira\ganchos_chk.py`). Corrigido no ps3recomp cc16df3a (ramo `tradutor-spu-2`), com teste; muda o
  build padrão só nesses dois pontos (mais gravações); entra no padrão com a próxima validação.
- **A/B no jogo** (`ab_exes.sh 12 rec base2 rec4`, 330 s, alternado; `logs\ab_rec.out`): us/job (execução inteira)
  base 29,40 x recarga 28,75 em média, **-2,2%** (~2,6 erros-padrão), recarga à frente em 9 de 10 pares;
  us/job(60s) -1,1% sem um ponto fora (34,2 na var_7; com ele, neutro). Executor Wws: 0 divergências em todas.
  Duas execuções sem medida: `base_4`, janela fechada de fora aos 26 s (`[quit] requested (window closed)`; as
  falhas de escrita no log são do encerramento) -- não é falha do exe; `var_1` (recarga), travamento conhecido da
  ponte aos 77 s (`semaphore_acquire has timed out`, label 0x51 em 0x2E200510, o mesmo de 12/11, ~1%).
  **Inicializações 10+10 alternadas (`boot.sh`, 55 s): 0 travadas em cada**, último quadro 53-54 s.
  **Ligada por padrão no ramo `tradutor-spu-2`** (`--spu-recarga` padrão, `--no-spu-recarga` desliga; inclui a
  correção do `spu_live_flush`); o build padrão sai igual ao `exe_rec4` (só o carimbo do PE). Não fundida no
  `native-recomp` (decisão do Celso).
- **Perfil depois da recarga** (`GOW3_PROF=100,40`, `fronteira.py`; logs `prof15_base2.log` / `prof15_rec4.log`):
  fronteira 14,8% -> 13,0% das amostras dos jobs (912f 0x52A4: 111 -> 50; 2be9 0xA288: 58 -> 23). O maior item que
  sobra é a saída da folha 912f 0x4C48 (66 amostras, ~1,1%): grava r2-r77 a cada volta, e a 0x52A4 relê só 22
  deles. Não dá para cortar essas gravações dentro da folha: quem chama pode ser alcançado por despacho indireto
  (retorno com tudo vivo) e, no laço, a última volta precisa dos valores. Só a fusão da folha na 0x52A4 (ou de
  modo geral, folhas quentes em quem chama) tiraria o custo; o par soma ~1,9% das amostras dos jobs na fronteira.
  **Fundir funções depende do Celso** (pedido de não fundir sem evidência nova; esta é a evidência).
- **Item (5) medido e descartado:** gravações de valores que o ctx já tem em funções sem chamada: 8.795 no 14561,
  12.274 no 912f e 17.613 no 2be9 (estático), mas **nenhuma nas funções quentes do perfil** -- peso ~0 no jogo.
- **Fila** (em ordem): (a) decisão do Celso: fusão das folhas quentes em quem chama (912f 0x4C48 na 0x52A4,
  ~1,9% de fronteira; exige exatidão nas duas capturas, A/B 12+12 e inicializações); (b) se o travamento da ponte
  (label 0x51) voltar, investigar o RsxSync (wid 11); (c) candidatos de 0,5-1% (MFC/canais, núcleo da 0x6C10)
  ficam para depois; (d) fusão do `tradutor-spu-2` no `native-recomp` só com o Celso.
- **Autorização do Celso (15/11 à tarde):** fusão experimental da 0x4C48 em ramo separado (`fusao-folha`, desligada
  por padrão), consolidar o A/B da recarga com todas as rodadas válidas, investigar o 0x51 sem atribuí-lo ao defeito
  antigo só pela assinatura, testes longos (> 77 s) com combate.
- **Combate longo** (`combate.sh`, 600 s, 6+6 alternados `base2`/`rec4`, `logs\rodar_comb15_<rótulo>_<k>.log`):
  **nenhuma travada em 12 x 600 s** (último quadro aos ~598 s em todas), executor Wws 0 divergências. O us/job por
  bloco de 10 s mostra **patamares** em que dobra (~30 -> ~45-80) por minutos e volta, nos dois exes, agrupados no
  tempo (16:55-17:35: pares 4 e 5; início do `rec4_1`); a cena (jobs por quadro) não muda junto, e a fase começa
  igual em todas (o roteiro é o mesmo até 100 s), então não é a cena. Nenhum evento do Windows no horário (Defender,
  Sistema). Sem causa objetiva, nenhuma rodada foi excluída. Para as próximas, `scripts_locais\maquina.ps1` grava a
  cada 10 s em `logs\maq_<rótulo>.txt` o CPU do jogo, o CPU total, o desempenho do processador (% da frequência) e
  os 3 outros processos que mais usaram CPU (ligado em `combate.sh` e `rodar_env.sh`).
- **Consolidação da recarga** (`scratch\consolida_rec.py`; mediana dos blocos por rodada, razão por par):
  cena 330 s, 10 pares válidos (2 sem medida, causas acima: janela fechada de fora, travada aos 77 s): recarga
  melhor em 9 de 10, -0,8% a -8,1%. Combate 600 s, 6 pares: +1,1, -1,2, +7,3, +49,4 (par 4 com patamar), -3,8,
  +1,2% -> média +7,7% (erro-padrão 6,7%): **inconclusivo** (o percentil 20 dos blocos, menos sensível aos
  patamares, dá +6,4% +- 7,2%, 3 de 6). **Todas as 16:** mediana -1,1%, recarga melhor em 11 de 16, média +1,1%
  (erro-padrão 2,7%, puxada pelo par 4). Leitura: ganho na cena de referência confirmado; no combate não dá para
  afirmar nem ganho nem perda enquanto os patamares não forem explicados. Antes de integrar a recarga ao
  `native-recomp`, repetir o combate com o amostrador ligado.
- **Fusão da folha 912f:0x4C48** (ramo `fusao-folha` aqui e no ps3recomp; `--spu-fundir-folha 912f:4C48`,
  desligada por padrão; ps3recomp `tools/spu_fuse_leaf.py` + `SPU_INL_RET` em `spu_context.h`): o corpo reto da
  folha entra no lugar das 10 chamadas (0x4FE8 x5, 0x5310 x2, 0x55E0 x3); a função original fica para os outros
  caminhos (despacho, desvio indireto). `SPU_INL_RET` mantém do colchete `ctx->pc = L`, o `spu_jobcap_ret` da
  captura/reprodução e a imagem do módulo; para (trap) se houver trampolim pendente. No código gerado não sobra
  gravação nem releitura em volta. Ritmo da imagem 208 no jogo (`SPU_JOBTIME=208,DD70`, executor Wws desligado):
  ~65 jobs/s de ~1,3 ms. **Duas capturas novas** (`SPU_JOBCAP_STRIDE=11`, `GOW3_WWS_EXEC=0`, base `exe_pad16`):
  `jobcap208s` (cena, pula 1500) e `jobcap208c` (combate, ~100-190 s do `combate.sh`, pula 5000). **Reprodução
  (512 jobs x 3, `SPU_JOBREPLAY_CODE=454C00:4000:9FB4`): `fus16` x `pad16` 0 diferenças nas duas** (gets, puts,
  registradores, bytes de PUT, DMAs, faixas da LS, entradas no interpretador). Tempo na reprodução: mediana
  890 -> 754 us/job (cena, -15%) e 1092 -> 905 (combate, -17%). Observação: na 208 a reprodução não bate com a
  gravação nem na base (bytes de PUT diferentes em ~1/3 dos jobs, código automodificável indo ao interpretador,
  `[spu-smc] microstep`); a comparação vale entre os dois exes com as mesmas entradas, como nas da 206.
- **A/B da fusão no jogo** (`ab_exes.sh 12 fus pad16 fus16`, cena de 330 s, `logs\ab_fus.out`): o us/job das listas
  EDGE deu +1,7% (EP 0,8%), mas **a 912f (imagem 208) não roda nas listas EDGE 8-10, e sim na lista 4**
  (ModelServer), que o `edge_ms.py` não conta. Por lista, em ms de SPU por quadro (`scratch\wid_ms.py`, mediana dos
  blocos por rodada, razão por par, 10 pares; 2 rodadas da base travaram, ver abaixo): **lista 4 -6,4%** (EP 1,8%,
  fusão menor em 8 de 10), listas EDGE 8-10 -1,2% (EP 1,8%), **SPU total -2,5%** (EP 0,8%, 8 de 10). Tempo do próprio
  job no jogo (`SPU_JOBTIME=208,DD70`, executor Wws desligado, 3+3 x 240 s): **1.224 -> 1.081 us/job (-11,7%,
  3 de 3)**. Conclusão: a fusão é ganho no job que ela muda; o us/job das EDGE não serve de medida para ela.
  Mesma lente na recarga (cena, 10 pares): lista 4 -9,5% (9 de 10); no total o ruído da cena pesa mais.
  **Inicializações 10+10 alternadas (`boot.sh`, 55 s, blocos de 5): 0 travadas em cada** (`pad16` e `fus16`).
  Pronta para ligar (`--spu-fundir-folha 912f:4C48`); ligar e fundir ramos é decisão do Celso.
- **Patamares do us/job x `GOW3_PIN`** (`scripts_locais\ab_pin.sh 4 ll1 600`, combate de 600 s, alternado, com o
  amostrador `maquina.ps1`): **nenhum patamar em 8 rodadas** (us/job ~29-30 do começo ao fim, com e sem o pin),
  nenhuma travada; máquina tranquila (desempenho do processador ~125% estável, jogo ~8,5 núcleos, nenhum outro
  processo acima de 0,33 núcleo). Os patamares das 16:55-17:35 não se repetiram, então o pin não pôde ser testado
  contra eles; fica a referência do amostrador para a próxima vez que aparecerem.
- **Travada do label 0x51 de novo, na base (`pad16`, sem a fusão):** `base_5` aos 17 s e `base_12` aos 87 s, mesma
  assinatura (`semaphore_acquire timed out`, 0x2E200510 = 0x657, espera 0x658). O vigia `GOW3_STALL=5` gravou:
  as threads do PPU em `sys_lwcond_wait`; depois da travada as listas 9, 10 e 11 (11 = RsxSync) nunca mais rodam e
  as 1, 3, 4 e 7 giram sem trabalho, como no `var_1`. No `base_12` o bloco antes da travada teve ~3x mais execuções
  nas listas 8-10. Investigação no ramo `ponte-lockline` (seção seguinte no LEIA-ME daquele ramo).
- **Ramo `ponte-lockline` (15/11 noite; aqui e no ps3recomp, a partir do `tradutor-spu-2`): travada do label 0x51.**
  As travadas de 15/11 (`var_1` do A/B da recarga; `base_5` e `base_12` do A/B da fusão, ver o LEIA-ME do ramo
  `fusao-folha`) têm a mesma assinatura: label 0x51 (0x2E200510) parado um abaixo do esperado, RsxSync (lista 11) e as
  listas 9-10 sem rodar depois. Achado no código: a ponte do RSX grava relatórios e labels na memória do PS3 **fora**
  do `spu_lockline_lock` e só depois chama o gancho que avisa as reservas das SPUs. O caminho antigo (live draw) grava
  com `vm_write32`, que passa pelo lock (`VM_WRITE_COH`): 0 travadas em 180 inicializações, contra ~1% da ponte.
  Mudança: `ps3recomp_guest_store` (`gpu/rsx/Emu/RSX/ps3recomp_store.h`) faz a gravação entre os ganchos
  `store_lock`/`store_unlock` do host (`gow3_rsx_rpcs3.cpp`: o lock de linha; o destrave avisa as reservas), nos
  relatórios (`get_report`, `RSXThread`, `RSXZCULL`) e nos labels (`nv47_sync.hpp`, labels adiados do zcull).
  `PS3_RSX_STORE_LOCK=0` volta ao antigo. **Não confirmado como causa:** o flag que dispara o RsxSync
  (`spurs+0x6C`) é consumido pelo kernel do SPURS do host (`cellSpurs.c`, já sob o lock), e alargar a janela do
  `PUTLLC` nas duas linhas do cabeçalho do SPURS (`SPU_PUTLLC_JANELA=50,70038C80,70039C80`, diagnóstico novo,
  desligado por padrão) não reproduziu a travada nem mudou a velocidade (quase nenhum `PUTLLC` de SPU nessas linhas).
  Inicializações de 55 s alternadas em blocos de 5 (`exe_ll1`): **0 em 30 com o lock, 0 em 30 sem** -- sem
  informação. Próximo: rodadas longas com `GOW3_STALL=5` e `GOW3_PEEK` do flag (`+0x6C`), receptor (`+0x74`), prontos
  (`+0x08`) e sinais (`+0x70`) das duas instâncias, para ver na próxima travada se o flag ficou em zero (RsxSync
  marcado e não escalado: falha do kernel do host) ou em 0xFFFFFFFF (zero perdido ou RsxSync rodou e a cadeia parou
  depois).
  **Caçada 1 (16/11 madrugada, `scripts_locais\caca51.sh 20 ll1`, cena de 330 s alternando `PS3_RSX_STORE_LOCK`
  1/0, `SPURS_FLAG_DBG=1`, vigia e PEEK):** **0 travadas em 40** (20 com o lock, 20 sem). O `[flagdbg]` confirma o
  flag do RsxSync na instância 0x70038C80 (`+0x6C`, receptor 11, `maxcont=1`): se o contador `active` da lista 11
  ficasse preso em 1 ela nunca mais seria escolhida -- candidato a conferir na próxima travada (a linha `[flagdbg]
  wid=11 ... active=` mostra). Somando a noite: 0 em 60 inicializações, 0 em 8 combates de 600 s, 0 em 40 cenas;
  contra 3 em 48 cenas do A/B da tarde (rec4 1, pad16 2). O `SPURS_FLAG_DBG` imprime a cada mudança do flag e pode
  mudar o tempo; caçada 2 sem ele (`caca51b.sh`, logs `caca2_*`).
  **Caçada 2 (03:35-07:15): 1 travada em 40, sem o lock** (`caca2_l0_7`, aos 92 s, label 0x6A7 esperando 0x6A8). No
  retrato o flag do RsxSync (0x70038CEC) está em **0xFFFFFFFF** e o receptor em 11 (0x70038CF4 = 0x50B): não é a
  lista 11 marcada e não escalada (o suspeito do `active` preso cai). Sobra: o zero do relatório se perdeu, ou o
  RsxSync rodou e a cadeia parou depois. Para separar: `GOW3_FLAGWATCH=70038CEC` (`exe_ll2`) conta os relatórios do
  RSX sobre o flag (e quantos o deixaram em zero) e os consumos pelo kernel do SPURS (ps3recomp 54554c80), com o
  tempo desde o último de cada, na linha `[GOW3-FLAG]` do retrato. Em operação normal são iguais (1.673 = 1.673 aos
  80 s). Caçada 3 com eles (`caca51c.sh`, logs `caca3_*`).
  **Caçada 3 (07:30-11:13, `exe_ll2`): 0 travadas em 40** (20 com o lock, 20 sem). Total das caçadas: com o lock 0
  em 60, sem 1 em 60; com as 3 em 48 da tarde (comportamento antigo), 4 em 108 sem o lock. A diferença ainda não é
  significativa (p ~ 0,3 com 0 em 60). Caçada 4 só sem o lock (`caca51d.sh 40 ll2`, logs `caca4_*`) para pegar uma
  travada com os contadores.
  **Caçada 4 (11:15-14:55): 0 travadas em 40, todas sem o lock.** Nas cenas de 330 s das caçadas: sem o lock 1 em
  100, com o lock 0 em 60 -- taxa ~1%, nada distinguível. Caçada 5 em inicializações de 60 s (mais baratas; a ponte
  tinha 1 em 100 delas em 12/11, aos 13 s, na rajada de flips do carregamento), sem o lock (`caca51e.sh 160 ll2 0`,
  guarda só os logs que param antes de 50 s ou têm `GOW3-STALL`, `caca5_*`).
  **Caçada 5 (15:00-17:40): 1 travada em 160** (`caca5_l0_105`, aos 18 s). Contadores: **125 relatórios do RSX com
  zero, 124 consumos pelo kernel**, o último relatório 32 ms depois do último consumo, e o flag em 0xFFFFFFFF -- o
  último zero foi apagado sem o kernel vê-lo (o receptor só foi armado uma vez; o kernel só grava 0xFF consumindo e
  contando). **Achado o apagador:** `SPU_FLAGGUARD=<ea>` (ps3recomp c116717d, diagnóstico desligado por padrão; conta
  e registra toda escrita de SPU -- `PUT`, `PUTLLC`, `PUTLLUC` -- que tira a palavra do zero, com a cópia da reserva;
  contador na linha `[GOW3-FLAG]`, GOWPS3 ae0f1f4; `exe_ll3`). Sempre o mesmo: **`PUTLLC` da spu0 (`pc=0x03050`) na
  linha 0x70038C80, 0 -> 0xFFFFFFFF, com a reserva em 0xFFFFFFFF**: o zero do RSX caiu entre a comparação e a gravação
  do `PUTLLC` e foi escrito por cima. **A/B (`guarda_ab.sh 10 ll3`, 120 s alternados): sem o lock 8 apagamentos em
  10 rodadas (6 com algum), com o lock 0 em 10** (p ~ 0,004). Nem todo zero apagado trava (só quando é o que o RSX
  espera a seguir), daí ~1% das rodadas. **Causa da travada do label 0x51 confirmada; o lock da ponte (padrão
  neste ramo) a corrige.** Velocidade nas mesmas rodadas (quadros apresentados): -1,0% (EP 1,0) com o lock,
  inconclusivo; A/B de velocidade próprio a seguir.
  **A/B de velocidade (`ab_env.sh 10 lockvel ll3 "PS3_RSX_STORE_LOCK=0"`, cena de 330 s, base = com o lock):** sem o
  lock -0,32% us/job (EP 0,54; 4/9 menores), 60 s -0,58% (EP 0,52) -- **o lock não custa velocidade mensurável.**
  O par 7 ficou fora: `base_7` (com o lock) parou aos 66 s num **laço de "FIFO error: possible desync event"** (88
  mil, `last cmd = 0x75807fa0`) e "Dead FIFO ... recovering anyway". Problema **diferente e anterior ao lock**:
  desyncs isolados (o RSX lendo dado como comando, recuperado) aparecem em 9 logs antigos, com e sem o lock e em exes
  sem ele (`rec_base_5`, `comb15_base2_4`, `pac_var_3`, `pin0_1`, caçadas 1 e 3), entre 28 e 67 s; só aqui a
  recuperação não saiu do laço (1 em ~1.235 logs). Fica para investigar à parte (coerência do buffer de comandos
  entre a PPU e o RSX).
  **Caçada do desync (`caca_fifo.sh 40 ll3`, cenas de 330 s, `PS3_RSX_FIFO_DIAG=1`, 16-17/11):** 2 cenas com desync
  (17 e 22), nenhuma travada. As duas são **idênticas**: o get do RSX estava andando NOPs (zeros) de io 0xFF24 a
  0xFFFC, entrou no bloco de inicialização em io 0x10000 (estado padrão, `FEED0001` etc.), achou em 0x10040 o salto
  antigo `0x25800300` e foi parar em io 0x5800300, onde o primeiro "comando" já é dado. Ou seja, não é leitura
  adiantada de um comando ainda não escrito: o get **saltou para fora do anel** (put em 0xA4E800) em algum ponto
  antes, e a janela de 64 cabeçalhos só mostrou os NOPs. Próximo passo (ramo ps3recomp `fifo-desync`, 3b325623):
  o diagnóstico guarda também os 32 últimos saltos do get (JUMP, CALL, RET, reset de get/put, recuperação) com a
  memória na origem e no destino; nova caçada de 40 cenas com `exe_ff1`.
  Com `exe_ff1`: 40 cenas, 0 desyncs; mais 60 cenas, 0 desyncs (2 em 180 no total). Mas a cena 30 da caçada de 60
  (`cfifo3_30`) **travou com o lock ligado**, aos ~13 s: label 0x51 parado em **1** (esperava 2), e o dump mostrou
  **0 consumos** do flag pelo kernel. É diferente das travadas antigas (label 0x63..0x6A7, consumos = relatórios - 1):
  quem se perdeu foi o **primeiro** zero do flag. Em uma inicialização normal (`SPURS_FLAG_DBG=1`), o primeiro
  0xFFFFFFFF -> 0 chega ~14 s após o início e é consumido no mesmo ms. Com o lock: 1 travada em ~200 cenas. Caçada
  com inicializações de 26 s (`caca_boot.sh 200 ff1`, `SPURS_FLAG_DBG` + `SPU_FLAGGUARD` + `GOW3_FLAGWATCH`) para
  ver quem leva o primeiro zero. Resultado (17/11, 09h-11h17): **200/200 sem travada**, 0 escritas de SPU sobre
  o zero (`SPU_FLAGGUARD`), 119-277 consumos por inicialização; o mecanismo da `cfifo3_30` não reapareceu (1 em
  ~400 execuções com o lock, causa ainda não achada; sem evidência nova, não há o que corrigir agora).
- **Classificação das travadas (17/11), por assinatura e não pelo label:**

  | log | lock | assinatura | instante | último progresso |
  |---|---|---|---|---|
  | `rodar_rec_var_1` | fora (exe anterior ao lock) | label 0x51 = 0x5B7 (esperava 0x5B8), disparos > 0 | 77 s | fase |
  | `rodar_fus_base_12` | fora (anterior ao lock) | label 0x51 = 0x657, disparos > 0 | 87 s | fase |
  | `rodar_fus_base_5` | fora (anterior ao lock) | label 0x51 = 0x63, disparos > 0 | 17 s | início |
  | `rodar_04nov_boot_ponte_rsx_14` | fora (anterior ao lock) | label 0x51 = 0xE, disparos > 0 | inicialização | primeiros relatórios |
  | `caca5_l0_105` | fora | label 0x51 = 0x7C, relatórios 125 / consumos 124 | inicialização | primeiros relatórios |
  | `caca2_l0_7` | fora | label 0x51 = 0x6A7, disparos > 0 | 92 s | fase |
  | `ib_hist` | fora (anterior ao lock) | label 0x51 = 0x180, disparos > 0 | não registrado | fase |
  | `cfifo3_30` | **dentro** | label 0x51 = **1**, 0 consumos, 0 disparos: **primeiro** zero perdido | ~13 s | antes do primeiro relatório |
  | `rodar_lockvel_base_7` | dentro | **desync do FIFO** (get fora do anel, 88748 desyncs, "Dead FIFO") | cena | fase |

  Os sete com o lock fora têm a assinatura compatível com o mecanismo antigo (zero do meio perdido, disparos > 0);
  a causa só foi comprovada pelo guarda (8 contra 0) nas caçadas com `SPU_FLAGGUARD`, não em cada log antigo. Execuções que passaram
  de 77 s: caca51 a caca51d 160/160 (330 s), caca_fifo1/2 80/80, caca_fifo3 59/60, guarda_ab 20/20 (120 s),
  ab_lockvel 19/20. Com o lock: ~200 cenas longas + 200 inicializações, 1 travada de primeiro zero e 1 desync.
- Comandos: `bash scripts_locais/build_exe.sh <rótulo> [--spu-recarga]`; reprodução `rodar_env.sh <rótulo> 300
  /dev/null "SPU_JOBREPLAY=<trabalho>\jobcap206s,3,0,512" SPU_JOBREPLAY_CODE=444600:4000:D97C` e
  `python scripts_locais/cmp_replay.py <base.log> <x.log>`.

### 17/11/2026: integração validada (`integra-17nov` aqui e no ps3recomp, autorização do Celso de 17/11).

**17/11/2026: integração validada (`integra-17nov` aqui e no ps3recomp, autorização do Celso de 17/11).**
- Conteúdo: `native-recomp` (recarga, padrão desde 15/11) + `ponte-lockline` (relatórios e labels do RSX dentro
  do lock de linha) + `fusao-folha` (folha 912f:4C48 fundida por padrão; `--sem-fundir-folha` desliga) +
  diagnóstico de saltos do FIFO (`PS3_RSX_FIFO_DIAG`, desligado por padrão). ps3recomp a90f632e; patches d9f6874.
- **Exatidão** (`exe_i17` x `exe_pad16`, `EXCODE=454C00:4000:9FB4`): 512 x 512 jobs, 0 diferentes em
  `jobcap208s` e `jobcap208c`.
- **A/B** (`ab_exes.sh 12 i17 pad16 i17`, 12+12 cenas de 330 s alternadas, `logs\ab_i17.out`): us/job(60s)
  +0,19% (erro padrão 0,71), us/job -0,13% (EP 0,68), q/s reais +5,6% (EP 4,3): **sem regressão** no agregado
  (os ganhos da fusão eram por lista: lista 4 -6,4%, SPU total -2,5%). 24/24 cenas sem travada, sem desync,
  0 divergências do executor Wws.
- **Combate** (`combate.sh i17 600 comb_i17_<k>`, 2 x 600 s): 0 travadas, 0 desyncs; capturas até 570 s com o
  Kratos lutando.
- **Achado:** `GOW3_trabalho\gpu-build\ps3rsx.lib` é de 15/11 21:02 (logo depois do lock, bd87a475) e não foi
  recompilado depois do 3b325623 (00:25 de 17/11). Portanto `exe_ff1` e `exe_i17` têm o lock mas **não** o
  diagnóstico de saltos do FIFO; as caçadas de FIFO com `ff1` (0 desyncs em 100 cenas) não perderam captura, mas
  a próxima precisa de `build_gpu.cmd` antes. A cópia limpa agora compila a própria ponte do RSX
  (`limpo15\build_gpu_limpo.cmd` -> `limpo15\gpu-build`), com glslang f0bd0257 e asmjit 416f7356 (os patches
  não levam submódulos).
- **Correção:** esse diagnóstico nunca tinha sido compilado e não compilava (as strings do `fprintf` tinham quebras
  de linha literais). Corrigido no ps3recomp 8287cda3 (`fifo-desync`), integrado em b9438a4e; patches b7bdc05.
  Custo com o diagnóstico desligado: um `static bool` em cache por `set_get`, como o rastro de cabeçalhos já fazia.
- **Cópia limpa** (`limpo15`: ps3recomp 4e8f3ca8 + os 3 patches, árvore igual a b9438a4e salvo CRLF; ponte do RSX
  compilada da cópia; `build_limpo.sh` do ELF ao exe): compilou, folha fundida em 10 chamadas, runtime e
  `ps3rsx.lib` todos de `limpo15`. No jogo (`exe_limpo17`, `combate.sh limpo17 600`): 0 travadas, 0 desyncs,
  combate até ~540 s e a tela de morte do Kratos aos 570 s (o roteiro de botões não defende).
- **Mesclado em `native-recomp`** (local; push só na terça, 24/11, aos dois repositórios; nunca ao origin do
  ps3recomp). O ramo `novo-main` deve ser atualizado no dia do push, como antes.
- **Caçada do FIFO 4** (`caca_fifo.sh 40 nr17`, `native-recomp` mesclado, agora COM o diagnóstico de saltos;
  `logs\caca_fifo4.out`, 14h20-18h): 40/40 sem desync e sem travada. Total do desync: 2 em ~260 cenas. Caçada 5
  (mais 40, logs `cfifo5_<k>`) em seguida.

### 17/11/2026 noite: fila nova do Celso (FIFO até 2 dias, módulo 218, origens, LEIA-ME condensado, RPCS3).

**17/11/2026 noite: fila nova do Celso (FIFO até 2 dias, módulo 218, origens, LEIA-ME condensado, RPCS3).**
- **LEIA-ME condensado:** estado, instalação, comandos e problemas conhecidos. O histórico foi para este arquivo.
  Na conferência da instalação: os 3 patches já contêm o `ps3recomp-elfv1.patch`, que não deve ser aplicado à
  parte.
- **`native/docs/ORIGEM_COMPONENTES.md`:** repositório, commit, caminho, licença (conferida no commit de origem)
  e adaptações de cada componente de terceiros. Os créditos já estavam nos arquivos.
- **Pista para o desync do FIFO.**
  - O `gpu/README.md` da ponte registra que, no Ascension, os PUTs de SPU precisavam copiar sob o
    `reservation_lock` do RPCS3 (`ps3rsx_dma_put` por `g_spu_dma_put_copy_hook`). Sem isso, o leitor da FIFO via
    blocos de comando meio trocados.
  - O nosso runtime não instala esse gancho (`gow3_rsx_rpcs3.cpp` diz "por enquanto").
  - Mas a ponte usa a busca direta (`PS3_RSX_FIFO` padrão "direct", `fast`), na qual o gancho não faz nada. Ele
    só age nos modos "atomic"/"ordered".
  - Hipótese a testar só com evidência do diagnóstico de saltos: um job SPU (o EDGE grava comandos do RSX por
    PUT) escreve no anel enquanto o RSX lê.
  - Teste possível: `PS3_RSX_FIFO=atomic` com o gancho instalado, que mede custo e taxa. Mas com 2 em ~300 cenas,
    provar exige centenas de cenas.
- **Módulo 218 do ascension-native** (`GOW3_trabalho\avaliacao_218.md`, `scripts_locais\corresp_218.py`).
  - A correspondência foi medida por sequência de operações do lift: só 28% das operações das funções do 218 têm
    par >= 0,8 no GOW3, todas em funções pequenas. As grandes e quentes não têm par.
  - O que era compatível já está em uso (índices) ou já foi medido como neutro (empacotador 0x66F0, luz 0x9C48).
  - A luz difusa 0x7ED8 equivale à nossa 0x9F90 (razão 0,82), mas usa o mesmo gancho que foi neutro no 0x9C48 e
    a regra de float deles.
  - As medidas do próprio Arnaldo mostram pouco ganho nos núcleos de job sozinhos (o glue e o chan, nada; pular o
    0x73E0, -4,5%).
  - **Não portar o 218.** O equivalente seria escrever o job EDGE do GOW3 nativo a partir das capturas (semanas).
    A sensibilidade já é conhecida (-16% us/job deu +14% de quadros com o executor). É decisão do Celso.
- **Roteiro da medida do RPCS3** (`GOW3_trabalho\roteiro_medida_rpcs3.md`, `scripts_locais\medida_justa.ps1`).
  - RPCS3 e nativo alternados na mesma cena.
  - Registra plano de energia (hoje "Equilibrado"), CPU, memória, Windows, driver, versão e config do RPCS3, e o
    `maquina.ps1` a cada 5 s.
  - Precisa do PC livre (toma o foco).
  - Os patamares de 15/11 continuam sem causa: não há evidência de uso do PC.
- **Caçada do FIFO 5** (`caca_fifo.sh 40 nr17`, logs `cfifo5_<k>`, 18h-21h45): 40/40 sem desync e sem
  travada. Total do desync: 2 em ~300 cenas; 0 em 80 desde que o diagnóstico de saltos compila.
- **Diagnóstico automático** (ramo `diag-padrao`, mesclado em `native-recomp`).
  - `gow3_diag.cpp` liga por padrão `PS3_RSX_FIFO_DIAG=1`, `GOW3_FLAGWATCH`/`SPU_FLAGGUARD=70038CEC` e
    `GOW3_STALL=20`. `GOW3_DIAG=0` desliga.
  - Custo medido num A/B 6+6 (`ab_exes.sh 6 dg nr17 dg17`):
    - us/job(60s) -0,22% (EP 0,34);
    - us/job -0,69% (EP 0,77);
    - q/s reais +2,9% (EP 5,9).
    É ruído. Wws com 0 divergências nas 12 cenas.
  - As caçadas seguem com o exe padrão (`exe_dg17`, prefixo `cfifo6_`).
- **Caçada do FIFO 6** (`caca_fifo.sh 40 dg17`, 22h55-02h35 de 18/11): 40/40 sem desync e sem travada. Total do
  desync: 2 em ~340 cenas; 0 em 120 desde que o diagnóstico de saltos compila. Caçada 7 (60 cenas, `cfifo7_`) em seguida.

### 18/11/2026: causa do desync da FIFO encontrada (ramos `fifo-buraco` aqui e no ps3recomp).

**18/11/2026: causa do desync da FIFO encontrada (ramos `fifo-buraco` aqui e no ps3recomp).**
- **Caçada 7** (`caca_fifo.sh 60 dg17`, 02h40-08h10): 2 desyncs, nas cenas 23 e 57 (logs `cfifo7_23_guardado`,
  `cfifo7_57_guardado`).
  - O mesmo padrão nos dois: o RSX parado num salto-para-si (`0x20000000|io`) viu a palavra trocada por um
    comando e leu, 0x20 e 0x4C bytes adiante, cabeçalhos inválidos (`0xC09A2311`, `0x60403FA4`).
  - No dump, logo depois, essas posições já eram comandos válidos: o leitor viu a palavra nova e o resto velho.
- **`SPU_HOLEGUARD=70000000`** (diagnóstico novo, desligado por padrão) conta as escritas de SPU que trocam um
  salto-para-si.
  - Os segmentos da FIFO vêm de PUTs de SPU de um job (img 0x10A00001, pc 0x0F24C), de 256 a 368 bytes, ~11
    milhões de buracos em 200 s.
  - O GOW3 deixa um salto-para-si no início de cada linha de 128 bytes ainda não escrita e no fim do segmento
    anterior. No hardware o DMA grava a linha inteira; o nosso `memcpy` grava a primeira palavra antes.
  - Os carimbos de reserva que o leitor da FIFO confere por linha não são atualizados por nenhuma escrita do
    nosso runtime.
- **Correção** (`spu_put_copy`): nas faixas mapeadas em IO (registradas pelo iomap do host), um pedaço do PUT
  que começa num salto-para-si é copiado com a primeira palavra por último, depois de uma barreira.
  - Os bytes são os mesmos, só a ordem muda. Nenhum label forçado, nenhum comando pulado.
  - `SPU_PUT_HOLE_ORDER=0` desliga.
- **Prova** com atraso de teste entre as duas escritas (`SPU_PUT_HOLE_DELAY`, cenas de 150 s):
  - ordem antiga: 13 desyncs com atraso 20 (travou aos 13 s) e 2 com atraso 3 (travou aos 28 s);
  - ordem nova: 0 com atrasos 20 e 100.
- A exatidão da reprodução não é afetada: a reprodução não registra faixas de IO, e a memória final é a mesma.
- Resumo para o Arnaldo: `GOW3_trabalho\resumo_fifo_arnaldo.md`.
- **A/B de custo 6+6** (`ab_exes.sh 6 fb dg17 fb18`, 330 s, `logs\ab_fb.out`): us/job(60s) +1,2% (EP ~1,0;
  o par 4 puxa sozinho, +1,6 us), us/job da cena +0,5%; q/s reais iguais no ruído. Executor Wws 0 divergências.
  **Custo no ruído.**
- **Caçada 8** (`caca_fifo.sh 40 fb18`, sem atraso): **0 desync e 0 travada em 40 cenas** (mais 0 nas 12 do A/B).
- **Integrada ao `native-recomp`** (ps3recomp `integra-17nov` 90d6a584, patches regenerados; cópia limpa limpo15
  conferida). O diagnóstico automático segue ligado e as caçadas continuam com o executável padrão: 40 cenas
  limpas não provam sozinhas a ausência (antes eram ~2 em 60 a 340).

### 18/11/2026 (tarde): carregar e salvar com saves reais; hora do sistema no Windows.

**18/11/2026 (tarde): carregar e salvar com saves reais; hora do sistema no Windows.**
- O Celso deu saves do RPCS3 (4 manuais na Tumba de Ares, um por dificuldade, 13-16 min de jogo). Copiados para
  `GOW3_trabalho\gamedata\...\savedata` (os nossos ficaram em `logs\savedata_backup_1118`).
- Roteiro guiado pela tela (`scripts_locais\guia_menu.ps1` + `carregar.sh`, locais): copia a janela a cada ~1 s,
  compara com uma captura do menu e aperta pelo `PAD_FILE` com toques curtos (o toque de 40 leituras do
  `PAD_SCRIPT` repete o movimento no menu). Um X a cada 4 s pula os vídeos até o menu aparecer.
- **Carregar:** menu -> Carregar -> `ListLoad2` -> `LOAD dir='BCES00510-211127001352'`. O jogo abre na Tumba de
  Ares, no ponto de save: **primeira área além da fase do Poseidon no executável nativo.**
- **Salvar:** R1 no ponto de save -> `ListSave2` -> save novo. O nome saiu `BCES00510-18446743773817603022`.
  - O jogo monta o nome com `time()` + `localtime()` (EBOOT 0x23F22C/0x26B4B8, formato `%s-%012llu` de
    AAMMDDhhmmss). `time()` é a syscall 145 (`sys_time_get_current_time`).
  - No Windows o ps3recomp respondia com o QPC (tempo desde que o PC ligou): 8/1/1970, menos 2000 anos.
  - Correção (ps3recomp `relogio` 45b6f809, em `integra-17nov`): `GetSystemTimePreciseAsFileTime`, como o
    `CLOCK_REALTIME` do Linux. O mftb e o `sys_time_get_system_time` seguem no relógio monotônico.
  - Depois: `BCES00510-261118160007`, e esse save carrega de volta (só ele na pasta).
  - 2 cenas de 330 s com a correção: 0 desync, 0 travada, us/job(60s) 29,1, 12,0 q/s reais.
- **Correção da leitura acima (observação do Celso):** no GOW3 o primeiro item da lista é o autosave (último
  checkpoint), e "Carregar" deixa o jogador escolher. O teste acima provou que um save carrega, mas não que o
  autosave era escolhido: o runtime ignorava `sortType`/`sortOrder`/`focusPosition` e listava em ordem alfabética,
  então pegou um save manual (`2111...` vem antes de `AUTOSAVE`).
- **Correção** (ps3recomp `savedata-lista` d26b19ed + 25050d6c, em `integra-17nov`): as listas (ListSave2,
  ListLoad2 e as fixed) seguem a ordem pedida, pelo PARAM.SFO (data de escrita ou subtítulo); numa carga sem
  fixedList nem newData vale o foco pedido; `PS3_SAVEDATA_ESCOLHA` simula outra escolha; o log mostra lista,
  foco, escolhido e a resposta do funcFixed. O GOW3 pede `sortType=0` (data), `sortOrder=0` (decrescente),
  `focusPosition=1` (topo). No boot, o `ListAutoLoad` passa a lista ao `funcFixed`, que só a examina (OK_LAST).
- **Validação** (`exe_sl18`, saves copiados com as datas originais):
  1. Carregar sem escolha: `escolhido 0` -> `BCES00510-AUTOSAVE`.
  2. Escolha de outro (`PS3_SAVEDATA_ESCOLHA=211127004312`): `escolhido 4 de 7` -> esse save; R1 no altar ->
     save manual `BCES00510-261118164007`.
  3. Novo Jogo: o autosave é regravado nos 2 checkpoints de Gaia ("(Guardar Automaticamente) Gaia", 0:02:11).
  4. Executável fechado e reaberto: Carregar -> `BCES00510-AUTOSAVE` -> volta ao checkpoint de Gaia.
  5. Morte ("Estás morto") -> X em "Reiniciar a partir do último ponto de verificação" -> volta ao checkpoint
     (sem leitura de arquivo).
  - Não feito: chegar a outro checkpoint a partir da Tumba de Ares (o roteiro de analógico às cegas não tira o
    Kratos do altar); fica para um roteiro guiado pela imagem.

### 18/11/2026 (fim de tarde): validação da instalação limpa (pasta `Projetos\instala18`).

**18/11/2026 (fim de tarde): validação da instalação limpa (pasta `Projetos\instala18`).**
- Clone do GitHub (GOWPS3 `native-recomp` 88ceab7) + ps3recomp 4e8f3ca8 + os 3 patches + glslang/asmjit nos commits
  do LEIA-ME: patches aplicam, a ponte do RSX compila (MSVC), SPUs, policy module, libsre e o build passam.
- Defeitos achados e corrigidos (GOWPS3 f18538f): `converte_sprx.py` esperava `.elf` (o RPCS3 grava `.prx` para
  `.sprx`); o passo `elf` sem `--elf` importava o pipeline do analisador, que exige o `unicorn`; os passos dos SPUs
  precisavam de `<trabalho>\EBOOT.ELF`, que agora o passo `elf` deixa; o LEIA-ME tinha a conversão da libsre e os
  módulos de job vagos (agora com comandos). Libsre traduzida igual à nossa (imagem e stubs idênticos).
- O jogo roda (boot, menu, Novo Jogo, fase, autosave), mas o caminho rápido depende de dados locais (cena de 330 s):

  | Instalação limpa | us/job EDGE | q/s reais |
  |---|---|---|
  | só o repositório | ~950 | ~1,1 |
  | + sementes dos módulos de job | 35,5 | 9,9 |
  | + executor Wws (`gow3_wws_const.h`) e ganchos (`edge_nativo`) | 29,0 | 12,2 |

- Pendência: gerar esses dados na máquina do usuário (passo do build), sem publicá-los.

### 18/11/2026 (noite): missão 60 q/s -- perfil da versão funcional e escolha do alvo.

**18/11/2026 (noite): missão 60 q/s -- perfil da versão funcional e escolha do alvo.**
- Meta do Celso (18/11): 60 q/s reais sustentados, com 30 e 45 como marcos; sem contagem dupla nem tela leve como
  prova; exatidão, A/B alternado, estabilidade e progressão antes de integrar.
- Perfil (`exe_sl18`, `GOW3_PROF=100,40`, `logs\prof_p18.*`): EDGE 76 ms/quadro (2.452 jobs x 30,4 us) de ~83 ms.
  - SPU das EDGE (mais ocupada): código traduzido dos jobs 45,5% do total, ntdll (espera) 22,7%, despacho 7,6%,
    núcleos nativos 6,2%, VCRUNTIME 4,6%, DMA 3,9%, coerência 3,2%, canais 2,4%. `spu_fifo_hole` 1,0% (a
    correção da FIFO de hoje; otimizada em ps3recomp `fifo-rapido` 770f19c6, A/B em curso).
  - PPU principal: 53% ocupado (~44 ms/quadro), 47% esperando; `vmx_vmaddfp` 5,2%, `func_0022F1CC` 8,9%.
- Conta: 30 q/s = 33 ms. O EDGE precisa de ~12 us/job (2,4x) e o PPU de ~1,35x. O EDGE é serial (uma lista por
  vez; `maxContention=1`, como no PS3), então o ganho tem de vir do tempo por job.
- O que já se sabe: núcleos nativos por função foram neutros (chamadas curtas, perfil plano); ~6 milhões de entradas
  de função por segundo na cadeia EDGE, quase todas por desvio indireto (a fusão de folhas cobre ~2%).
- **Alvo escolhido: o job EDGE inteiro nativo** (`jobmod_14561`, entrada 0xD200, 965 funções traduzidas, 60 KB), no
  modelo do caminho direto do Arnaldo no Ascension (`ps3kit/libs/spu_hle/gowa_drawcmd`: -31% de ciclos por job;
  lá as listas são paralelas e o fps quase não mudou; aqui a cadeia é serial e o EDGE é 92% do quadro).
  Etapas: (1) mapa dinâmico do job (contagens por função, `--spu-pgo gerar` + `GOW3_PGO`); (2) controle nativo de
  cima para baixo chamando o traduzido, reprodução idêntica (`jobcap206s`/`jobcap_comb`); (3) partes nativas; (4)
  o job sem LS, lendo e gravando a memória principal.
- **A/B `fifo-rapido`** (`ab_exes.sh 8 fr sl18 fr18`, 8+8 cenas alternadas, `logs\ab_fr.out`): us/job(60s)
  +0,44 us na variante (dp 0,60, t ~2,1), q/s reais sem diferença; 16/16 sem travada, 0 divergências. **Neutro ou
  regressivo: não integrado** (ramo fica no ps3recomp). A varredura da FIFO custa ~1% e não é onde está o ganho.
- **Os jobs EDGE não esperam** (ps3recomp `medida-espera`, `SPURS_PM_CPU=1`: ciclos de CPU da thread / ciclos de
  parede por execução de workload): wids 8, 9 e 10 a 99,1-99,4% de CPU. O tempo de ntdll das SPUs fica entre jobs;
  dentro do caminho crítico é só execução. Os três wids somam ~97% do tempo de parede, um de cada vez.
- **Perfil só do caminho crítico** (`g_spurs_edge_tid` no cellSpurs + balde EDGE no `GOW3_PROF`, ramo `perfil-edge`;
  `prof_jobfn.py <map> <log> N edge`; `logs\prof_pe18.log`, 12.764 amostras): job 14561 traduzido 43,5%, núcleos
  nativos 13,9% + `gowa_decode_indexes_ls` 3,9%, desvio indireto/busca ~6,4%, lockline 2,4%, MFC/DMA ~4,5%,
  coerência ~2,5%, canais ~3%, gerenciador traduzido 1,3%, fora do exe 10,9% (memcpy/memcmp; ntdll só 1%).
  Funções: nenhuma acima de 3,3% (0x6C10, 0x9A68, 0x11310, 0xDD50, 0x6130, 0xFA78, 0x7D78, 0x11740, 0xF428...).
- **Mapa PGO** (`--spu-pgo gerar`, `GOW3_PGO=100,160`, `scripts_locais\mapa_job.py`): ~275 entradas de função por
  job; os laços 0x5D70/0x8058/0x7D78 dominam os contadores de bloco (89 iterações por job na 0x5D70), mas não o
  tempo (0x5D70 = 1,5%). Contador de bloco não serve como peso.
- Conclusão: o perfil plano confirma que o ganho tem de vir do job inteiro (controle, gerenciador, runtime e código
  pequeno), não de mais núcleos por função -- a mesma conclusão do Arnaldo no Ascension. Próximo: reprodução do job
  206 e o caminho direto no modelo de `gowa_drawcmd/direct.c` para a forma de draw mais comum.
- **Rotações de bits vetoriais** (ps3recomp `rotqbi-vetor` dab6ea29; lição do otavix010: os maiores ganhos dele
  foram operações SPU que eram laços escalares). rotqbi/rotqbii/shlqbi/shlqbii/rotqmbi/rotqmbii viram 4 instruções
  SSE (deslocamento por palavra + vizinha); as versões antigas ficam como `*_ref`. Teste `test_spu_qbits.c`: 97,2
  milhões de comparações, 0 diferentes (AVX2 e SSE4.1). Reprodução `jobcap206s`: 512 x 512 jobs, 0 diferentes.
  A/B (`ab_exes.sh 8 qb sl18 qb18`, `logs\ab_qb.out`): us/job(60s) 29,46 -> 28,90 (-0,56, dp 0,54, t ~-2,9,
  ~-1,9%); q/s reais 11-15 nos dois (a cena varia mais que 2%); 16/16 sem travada. **Integrado.**
- **Igualdade SSE2 no módulo reenviado** (ps3recomp `cmp-rapido` 02909f77; ~3 -> ~1,1 us por 55 KB no banco
  isolado). A/B (`ab_exes.sh 8 cr sl18 cr18`, `logs\ab_cr.out`): +0,07 us/job (dp 0,57, t ~0,4). **Neutro: não
  integrado.** As estatísticas (`SPU_OVL_STATS=10`, `logs\ovl_sl18.log`) mostram ~42 mil reenvios por segundo
  (~12 KB cada, ~520 MB/s) que ainda passam por cópia + `note_get`: o atalho de igualdade não os pega. Ramo de
  diagnóstico `diag-reget` (motivo de cada GET não pulado) em fila.
- **gb/gbh/gbb/fsm/fsmh/fsmb/xswd/orx vetoriais** (ps3recomp `gather-vetor` 51416d71; `test_spu_gather.c`: 32
  milhões de comparações, 0 diferentes; reprodução 512 x 512, 0 diferentes). A/B contra qb18 (`logs\ab_gv.out`):
  -0,30 us/job; mais 8 pares (`logs\ab_gw.out`) -0,31. Nos 16 pares: -0,31 us/job (~-1%, dp 0,57, t ~-2,1,
  mediana -0,25). **Integrado.**
- **Diagnóstico dos reenvios** (`diag-reget` 6fa1ed1f, `logs\ovl_dg18.log`, por segundo): 120 mil GETs de 16 KB
  pulados pelo atalho (o módulo inteiro menos o fim); 40 mil GETs (~12 KB) que começam dentro da área verificada e
  passam do fim dela (o último pedaço, com os dados do job) -- copiados inteiros e comparados de novo; 480 mil GETs
  de dados (~1,2 KB). Correção: `reget-parcial` 45459b80 (a parte de dentro, se igual, fica; só o resto é copiado e
  anotado; `SPU_OVL_PARTIAL=0` desliga). Reenvios copiados: ~42 mil -> ~2,5 mil por segundo; reprodução
  512 x 512, 0 diferentes. A/B contra gv18: `logs\ab_rp.out` -0,11 us/job, `logs\ab_rq.out` -0,35; nos 16 pares
  -0,23 us/job (~-0,8%, t ~-2,1), 0 janelas fora, executor Wws sem divergências. **Integrado** (integra-17nov
  45459b80).
- **Tabela direta do despacho indireto nos módulos de job** (`slot-tab` a127893f): primeira versão ligada só em
  `spu_indirect_branch_mt`, que nenhum código usa -- os jobs chamam `spu_indirect_branch` direto (bisl), e o
  vinculador descartou o `_mt` (ausente do mapa). Exe idêntico em comportamento ao gv18 (0 tabelas montadas); A/B
  interrompido. Refeito em `slot-tab2` (sobre integra-17nov 45459b80): a tabela consultada na entrada de
  `spu_indirect_branch`; `SPU_SLOT_TAB_CHECK=1` compara cada resposta com a do resolvedor completo no jogo (o replay
  dos jobs roda fora do modo de política e não passa por ela).
  No jogo: 1,44 bilhão de consultas, 0 diferentes; 22 montagens por rodada (fixas). A/B st2 x rp18
  (`logs\ab_s2.out` -0,30, `logs\ab_s3.out` +0,05): nos 16 pares -0,13 us/job (t ~-0,6, mediana 0), 0 janelas
  fora. **Neutro: não integrado** -- o cache de despacho por thread já resolvia esses alvos quase de graça; o custo
  das ~3,5 milhões de chamadas por segundo não está na busca do alvo.
- **Módulo reenviado sem comparação, sob proteção de página** (ps3recomp `prot-ovl` 1eee4970 + 68c18017;
  `SPU_OVL_PROT=0` desliga). Perfil do rp18: ~6% da thread crítica no `memcmp` do reenvio (~2 GB/s); teto medido
  pulando a comparação (ramo de medida `medida-trust`, inseguro) ~-1,25 us/job. Depois de uma comparação igual, as
  páginas do slot no LS e da origem na memória do guest ficam só leitura; um tratador de exceção vetorizado,
  registrado antes do da textura do RSX, devolve a escrita, marca o slot ou a origem como sujos e deixa seguir.
  Reenvio de slot limpo: só o que passa da área protegida é comparado. Auditoria: 1 em cada 256 pulos compara tudo
  e, se achar diferença, desliga a proteção daquele slot. Faltas contadas por janela de 10 s (acima de 64, pausa de
  10 s). Escritas do kernel (ReadFile dentro do fread) em página só leitura falham sem exceção: `cellFs`,
  `sys_fs` e a leitura assíncrona agora tocam cada página do destino antes. No jogo: ~140 mil comparações puladas
  por segundo, 0 auditorias diferentes. A/B po18 x rp18 (`logs\ab_po.out` -0,86, `logs\ab_pq.out` -0,50): nos 16
  pares -0,68 us/job (~-2,4%, t ~-4,0, mediana -0,60), 0 janelas fora, executor sem divergências, máquina sem
  disputa. Sessão de 20 min (`logs\longo_po18.log`): 527 janelas, 0 fora, 9,8 milhões de execuções nativas sem
  divergência, 0 auditorias diferentes. **Integrado** (integra-17nov 68c18017).
- **Destino das chamadas computadas dos jobs** (ps3recomp `ib-sitios` 8fdbca2b, `SPU_IB_SITES=<s>`, diagnóstico):
  ~3,8 milhões por segundo na thread das EDGE, quase todas de pontos com um destino só (1CAC8->1BB00, 0E750->0D140,
  09978->0C380, 051C4->0CEC0...; os 16 primeiros pontos somam ~75%); 02DEC e 04480 vão a vários
  (`logs\ib_is19.log`).
- **Chamada computada resolvida no ponto de chamada** (ps3recomp `devirt` 7c9357dd: `spu_ib_site` devolve a função
  que o atalho residente do `spu_indirect_branch` chamaria, nas mesmas condições, e o ponto a chama; `spu_lifter.py
  --ib-site`; os 227 pontos dos módulos de job trocados por `scripts_locais\jobs_ib_site.py`; `SPU_IB_SITE=0`
  desliga). Ideia: uma chamada indireta do host por ponto, cada uma prevista à parte. Verificação 330 s sem
  divergências. A/B ds19 x po18 (`logs\ab_ds.out`, 8 pares): **+0,50 us/job** (t ~+1,7; 6 de 8 piores).
  **Regressivo: não integrado** -- a resolução fora do despachante (chamada extra + checagens repetidas) custa
  mais do que a previsão ganha; com o histograma e o atalho de 14/11 e o slot-tab, fica claro que o custo restante
  do despacho não está nem na busca nem no salto compartilhado.
- **Travada nova: falta do RSX dentro do lock de linha** (19/11). 2 das ~40 rodadas com o prot-ovl
  (`rodar_pq_var_8`, `rodar_ds_var_4`) pararam com a mesma assinatura: uma thread PPU em
  `VKGSRender::on_access_violation` (via `vm_rsx_veh`), esperando o thread do RSX esvaziar uma seção; o thread do RSX
  em `spu_lockline_lock` (de `texture_read_semaphore_release`: relatórios e labels gravados dentro do lock desde
  15/11); todas as SPUs em `spu_lockline_lock`. Ou seja, a PPU tomou a falta no meio de uma gravação coerente
  (`VM_WRITE_COH`, `vm_memcpy_to`, `stwcx`...), com o lock na mão. Nenhuma das ~1.100 rodadas anteriores tem essa
  assinatura (as travadas antigas eram o label 0x51 e o FIFO). Correção (ps3recomp `prefalta` 35008674):
  `spu_coh_prefault_w/_r` (`spu_coh_bitmap.h`) tocam cada página do acesso antes de pegar o lock -- escrita por
  OR atômico de zero (não grava nada), leitura por carga -- na PPU (gravações coerentes, `stwcx`/`stdcx`) e nas SPUs
  (GETLLAR, PUTLLC, PUTLLUC, conjuntos de tarefas); `SPU_COH_PREFAULT=0` desliga. Diagnóstico (967cc919 + GOWPS3):
  o lock guarda o id do dono e o `vm_rsx_veh` conta e nomeia as faltas tomadas dentro dele
  (`[ps3rsx] falta dentro do lock de linha`). A/B com e sem a pré-falta em curso (`logs\ab_pf.out`).
- **A pré-falta só estreita a janela; a correção é o RSX atender o flush enquanto espera o lock (INTEGRADAS,
  `integra-17nov` d7e63e1f).** A/B 6 pares com/sem pré-falta: faltas dentro do lock em 2/6 rodadas dos dois lados,
  custo nenhum (27,7 x 27,9 us/job). Caça com ela ligada (6 rodadas): 1 travada, mesma assinatura; o ponto é sempre
  `vm_write16+0xCE` (o `VM_WRITE_COH` do `ppu_loader.cpp`), escrita em guest 0x70A702Fx, memória IO do GCM
  (0x70000000, 0x4C00000 bytes) que o RSX lê e volta a proteger enquanto a PPU espera o lock, entre o toque e o
  `memcpy`. Correção (ps3recomp `rsx-atende` d7e63e1f): gancho `store_trylock` em `ps3rsx_params`
  (`spu_lockline_trylock`); a gravação de relatório/label do RSX (`ps3recomp_guest_store`) toma o lock tentando e, a
  cada 256 voltas, atende só os pedidos de flush pendentes (`ps3recomp_serve_flush_requests`, a parte de flush do
  `do_local_task` no VK e no GL; o ZCULL não roda de novo). GOWPS3 `gow3_rsx_rpcs3.cpp` liga; `PS3_RSX_STORE_SERVE=0`
  desliga. A/B 6 pares com/sem: atendimentos em todas as 6 rodadas com (1 a 8 por rodada), 0 travadas em 12,
  velocidade igual (+0,22 us/job, t 1,2, ruído). A pré-falta fica (custo zero, reduz as faltas no lock).
- **Perfil do ra19 (19/11 noite, `logs\prof_ra19*`):** na thread SPU mais ocupada, código traduzido 58% do ocupado,
  despacho 9,4%, nativos 7,9%, DMA/MFC 6%, VCRUNTIME 4,9%, coerência 4,6%, canais 3,4%; perfil plano (maior função
  traduzida 3%). Com chamadores (`GOW3_PROF=100,40,1`, `scripts_locais\prof_cham.py`): os ~21% em ntdll são o
  `spurs_pm_worker` ocioso esperando o próximo job (a soma dos jobs EDGE ~= o quadro: não é caminho crítico); o
  memcpy (~2%) é a cópia do próprio DMA. EDGE 2.561-2.666 jobs/quadro, ~13,6-13,8 q/s reais.
- **Gerador do Arnaldo (`ascension-native/tools/gen_native_from_lift.py`) sobre a nossa tradução:** funciona com
  `--channels --stops` a partir das funções quentes (a entrada 0xD200 chama o corpo por desvio indireto): 11 raízes
  (9A68, 6C10, FA78, F428, DD50, 11310, 7D78, 11740, 6130, ABF0, 8C50), 107 funções, ~17% do ocupado, sem chamadas
  indiretas dentro. Não testado no jogo: o ganho dele (-31%) vem de tirar os registradores do contexto ("the same
  code with the registers left in the context costs what the lift costs"), o que o nosso `spu_reg_locals` +
  `--spu-vivos` já faz, e as nossas chamadas diretas já são `musttail`/chamada C. Sem hipótese nova, não entra.
- **Índice de donos por linha no aviso de escrita (ps3recomp `coh-idx` 1d4d0791, INTEGRADO no `integra-17nov`
  em 20/11).** Medida antes (`SPU_COH_STATS=1`, ra19): ~290 mil avisos/s, 852 ciclos cada, ~500 só no percurso
  dos ~52 contextos SPU registrados (boa parte dentro do lock de linha). Agora cada reserva marca o seu bit num
  índice de 4.096 baldes por linha (falso positivo possível, falso negativo não), e o aviso visita só os bits do
  balde; cada candidato passa pela mesma checagem `spu_coh_holds`. Mais de 64 contextos ou `SPU_COH_IDX=0`: percurso
  antigo. O teste de coerência pegou um aviso duplicado depois do `spu_reset` (contexto ainda registrado pegava um
  segundo slot): corrigido, 195/195 com e sem o índice. Medida: 533 ciclos por aviso (ppu 175, fence 103, watches
  56). A/B 16 pares no mesmo exe (ci19 com x `SPU_COH_IDX=0`; `logs\cadeia_ci.out` + `logs\cadeia_cj.out`, a
  segunda metade com registro de contenção, limpo): **-0,60 us/job (t -2,69)**, 0 travadas em 32 rodadas.
- **Travada rara em combate com o índice (20/11) e auditoria.** 1 combate de 420 s em 5 parou aos ~336 s: aos
  ~265 s a tarefa 0 do taskset 0x7498C100 mandou 3 eventos de usuário SPURS à porta 1, que nunca foi ligada
  (`[spu-evt] ... unbound port 1 dropped`), e o bit 0x0002 do event flag 0x7498DA00 nunca chegou à thread que
  esperava. A mensagem só aparece nesse log entre 1.652. Caçada 5+5 combates alternados com/sem índice
  (`logs\cb_idx2.out`): 0 travadas, 0 eventos perdidos (placar: com índice 1/13, sem 0/8). Auditoria
  (ps3recomp `coh-idx-audit` 45ed9094, `SPU_COH_IDX_AUDIT=1`: a cada aviso pelo índice percorre também todos os
  contextos e conta os que seguram a linha sem estar no balde): **3 combates, ~350 milhões de avisos, 0 faltas,
  0 marcas atrasadas** (`logs\cadeia_au.out`). O índice fica. Suspeita restante, à parte: o HLE do event flag
  nunca grava a máscara de espera do PPU (+0x04), então a tarefa SPU só manda evento à porta se ler a linha
  corrompida ou se outro código gravou nela; `cellSpursEventFlagAttachLv2EventQueue` não liga porta nenhuma.
  Diagnóstico deixado no `integra-17nov` (ps3recomp 932d3782): ao descartar um evento SPURS numa porta sem fila,
  despeja as linhas de 128 bytes de todos os event flags vivos (8 primeiras vezes). 4 combates (ed20): limpos.
- **Reação do PPU à lista EDGE (`PS3_USLEEP_CAP_US`, ps3recomp `usleep-cap` 2df669f3, desligado):** limita as
  esperas curtas do `sys_timer_usleep` (o PPU sonda a lista com `usleep(30)`; o laço do jogo reconfere a condição a
  cada volta, nada é pulado). A/B 8 pares no mesmo exe (uc20, `logs\cadeia_uc.out`) sem x com `=5`: q/s reais
  +0,23 (t 0,5), us/job -0,06 (t -0,3): **neutro**. O tempo parado da SPU das EDGE entre listas não é atraso de
  reação do PPU; é trabalho do PPU. Não repetir.
- **PPU principal no perfil ci19:** 54% ocupado; `func_0022F1CC` 16,8%, `vmx_vmaddfp` 9,8% (sem `--ppu-avx2` é o
  laço escalar com `fmaf`, que sem FMA vira chamada de biblioteca: ucrtbase 2,1%), `vaddfp` 2,4%, `vsubfp` 0,9%.
  `--ppu-avx2` medido pela terceira vez, agora com poder (A/B 12 pares uc20 x av20, exes alternados,
  `logs\cadeia_av.out`, máquina limpa nos `maq_rodar_av_*`): us/job +0,81 (t 2,65, só 1 de 12 melhor), q/s reais
  -0,40 (t -0,8). **Regressivo: fechado, não repetir.**

  Cache negativa no despacho SPU (ps3recomp b6a4285a, `SPU_DCACHE_NEG=0` desliga): a busca do interpretador
  falhava quase sempre e era refeita a cada passo; agora a falta também fica na cache, com a mesma chave. Sombra
  em combate (cada resposta conferida contra a busca completa): 3,4 bi acertos, 0 divergências. A/B 10 pares
  (`logs\cadeia_dn.out`): us/job -0,42 (t -2,44; 6 melhores, 3 iguais, 1 pior), q/s reais +0,11 (ruído), 0
  travadas. **Integrada, ligada por padrão.**
  Perfil do in21 (integra b6a4285a, `logs\prof_in21.*`, `GOW3_PROF=100,40,1` com chamadores): us/job(60s) 28,9;
  a thread SPU mais ocupada passa 18% em `ZwWaitForAlertByThreadId` dentro do `spurs_pm_worker` (espera de
  workload pronto, não trava); o VCRUNTIME (5,2% do ocupado) é quase todo `mfc_do_transfer` (cópia de DMA
  necessária), `spu_overlay_get_unchanged` só 0,5%. `SPURS_EDGE_READY=10` de novo (`logs\edgeready_in21.log`):
  em 99,8% dos inícios de lista EDGE as outras duas não estão prontas; wids 8/9/10 ~32% cada, ~96% somados. A
  ociosidade é o revezamento das listas entre threads (13/11), não folga: **não repetir**. Sobra o custo por job.
  Teste longo do in21 (`combate.sh`, 1.200 s, `logs
odar_longo_in21.log`): sem travada, us/job(60s) 27,5, q/s
  reais mediana 16,1 (inclui telas de morte/carregamento; o roteiro morre e recarrega o ponto de verificação).
  Arredondamento para zero nas threads SPU (ps3recomp ramo ax-rz: `SPU_RZ=1` põe RC=RZ no MXCSR; as operações
  de precisão dupla e o frds rodam com o MXCSR padrão dentro dos helpers `SPU__DP_RN*`). A SPU trunca; com RZ +
  FTZ/DAZ um estouro finito dá FLT_MAX, sem Inf/NaN, então os limites dos resultados de fa/fm/fma do modo aprox
  podem sair (`SPU_AX_RZ`). Imagem conferida nas rodadas rzv/srv (sem amarelo de NaN). A/B 10 pares rz21 x sr21,
  ambos com `SPU_RZ=1` (`logs\ab_sr.out`): us/job -0,48 (t -4,1), us/job(60s) -0,69 (t -3,8); q/s reais na
  mediana dos pares +0,1 (o par 9 da base caiu numa cena leve, 24 q/s), executor Wws 0 divergências, 0 travadas.
  Sombra dos núcleos EDGE nativos sob RZ (sr21, `GOW3_EDGE_SOMBRA=1`): DD50, 9040, 10E20 e C168, 0 diferenças.
  Sonda do caminho direto do ascension-native (`edge_sonda`, só conta; `logs
odar_dsv.log`): 56% dos jobs EDGE
  têm a forma que ele leva (índices 2/3, sem normais nem segundo fluxo, com fragmento de posição; 71% deles com
  skin) e nenhum deles entra no laço de vértices 0x9530; 35% são recusados por normais/segundo fluxo.
  Pacote RZ contra o padrão anterior (A/B 10 pares, in21 com `SPU_RZ=0` x sr21 com `SPU_RZ=1`, `logs\ab_pk.out`):
  us/job -0,41 (t -1,8), us/job(60s) -0,58 (t -2,2), q/s reais mediana 13,5 -> 14,0 (+0,5, t 1,0), 0 divergências.
  Teste longo sr21 (1.200 s, `logs
odar_longo_sr21.log`): sem travada, us/job(60s) 27,6, q/s reais mediana 16,0.
  **Integrado (ps3recomp 35089848 em integra-17nov): `--spu-rz` padrão (`--no-spu-rz` desliga) e `SPU_RZ=1` no
  rodar; com `SPU_RZ=0` num build `--spu-rz` o rodar avisa.**
  Novo padrão pd21 (`logs
odar_pdv.log`): us/job 26,5, q/s reais mediana 14,0, igual ao sr21.
  Sonda com tempo por classe (ds22, `logs
odar_dsv2.log`, ciclos do TSC de uma entrada 0xD200 à seguinte da mesma
  thread): forma direta sem skin 54,9 mil ciclos/job (1,49 mi jobs), com skin 77,1 mil (3,28 mi), laço de vértices
  170 mil (1,28 mi), outros 102,5 mil (2,49 mi). A forma que o caminho direto leva é **41% do tempo EDGE**; se ela
  custasse metade (no Ascension um job com skin cai de 109 mil para 56 mil ciclos), o EDGE cairia ~20%.
  Regressão dos saves com o padrão pd21 (`scripts_locais\cadeia_rg.sh`, saves de trabalho com cópia antes):
  1. Carregar: `escolhido 0 de 8` -> `BCES00510-AUTOSAVE`.
  2. Escolher um manual (`PS3_SAVEDATA_ESCOLHA=211127004312`) -> carrega; R1 no altar -> `BCES00510-261121003001`.
  3. Executável reaberto: o save novo vem primeiro (data decrescente) e carrega; Kratos de volta ao altar da
     Tumba de Ares, imagem certa. A volta da morte ao checkpoint segue coberta pelo teste longo (o roteiro morre e
     recarrega).
  Patches conferidos: em 4e8f3ca8 os 3 aplicam e reproduzem o 35089848 (fora finais de linha e os submódulos).
  Instalação atualizada (`Projetos/instala18`: GOWPS3 05f23c7, ps3recomp 4e8f3ca8 com os patches antigos
  desfeitos e os novos aplicados, glslang/asmjit mantidos): ponte RSX compila (189 objetos), build passa com
  `SPU_AX_RZ=1`, rodada de 330 s com os dados locais: us/job 26,6, q/s reais mediana 13,2, executor Wws ligado.
  Mapeamento para o caminho direto (sondas ds23 e LS final de `jobcap_comb`): a tabela de entradas do GOW3 está em
  LS 0x12780 (no Ascension 0x106B0) e foi renumerada em parte: fluxo de índices 5 -> 2, vértices 11 -> 10,
  contagens 13 -> 13; paleta do skin 6 -> 4 (ou 6), ossos 10 -> 8 (sonda ds24 na 0x10760); parâmetros do job em
  LS 0x12730 (lá 0x10650); atributos 14 e estado RSX 17 iguais; registro de saída em 0x12A10 (lá 0x109A0; só
  posições em ~metade dos jobs); matriz da transformação 0x11740 em 0x126B0/0x126F0 (sonda ds25). Falta o anel de
  comandos (detalhes no caderno local). Anel: mesmo formato de linha do Ascension; a reserva que o caminho direto
  faria (índices + posições de 12 bytes, alinhada a 128) bate com o avanço real do anel em 4,16 mi jobs da forma
  direta e difere em 0,28 mi (exemplos: primeiro job da thread e volta do anel, artefatos da medida; sonda ds27).
  Comandos RSX do job (PUT em PARAMS+4): a mesma seqüência do caminho direto do Ascension sem o bloco de
  viewport/clip (1740 0xC32, 1680, 1714, 181C, 1808, 1824, 1808, 1D6C, 1D74, NOP até 16 x LS[T+1]).
  **Caminho direto, fase A (só conferência, `edge_direto` local, `GOW3_DIRECT_CHECK=50`):** na entrada da
  geometria 0x4BF0 o plano + índices nativos numa cópia da LS + comandos montados; no job seguinte compara com a
  memória principal. 84.626 jobs da forma conferidos: **86% iguais byte a byte** (índices, next do anel, comandos);
  os 14% restantes são o recorte de triângulos (parcial, máscara PARAMS+0xC = 0x0001FFFF, e total, geométrico).
  Custo do modo a 1/50: nenhum mensurável (us/job 26,5). Causas separadas (dc25-dc34): o recorte 0xF870 não
  roda nesses jobs; T+4 = 5 marca registros de 24 bytes (recusados); e o caminho 0x8470 -> 0x87D8 (reprocessa os
  índices) responde pelo resto. **Fora o 0x87D8: 74.112 iguais e 4 diferentes (99,995%).** Próximo: decidir o
  0x87D8 antes de tomar e computar as posições (fase B), depois tomar o job (fase C) e A/B. O 0x87D8 é o draw de
  estado de material: PARAMS+0x30 != 0 em 100% dos casos e em nenhum outro (dc35), como no Ascension; recusado.
  **Fase B (posições), sem skin:** num contexto clonado com cópia da LS, FE08 -> D658 -> 11740 (matriz 0x126B0, o
  r9 que a 0x45A0 passa à geometria) dá as mesmas posições que o job grava, byte a byte, em 20.428 jobs (dc38).
  Com skin (0x10760 com paleta = entrada 4, contagem = PARAMS+8, ossos = entrada 8): **63.819 jobs conferidos,
  63.819 iguais em tudo** (índices, next, comandos, posições; dc39). Próximo: tomar o job (fase C) e A/B.
  **Fase C (tomar o job, `GOW3_DIRECT=1`, dt21):** o gancho da 0x4BF0 faz posições e índices no próprio contexto,
  grava a linha do anel sob o lock de linha e os dados e comandos pelo caminho de cópia/coerência do DMA, e pula a
  geometria e a saída 0xB9A8. Uma rodada de 330 s: us/job 24,2 contra 26,5, q/s reais mediana 16,0 contra ~14,0,
  ~52% dos jobs tomados, sem travar, imagem certa; com conferência 1/50 ligada junto, 77.183 de 77.187 iguais.
  **A/B 10 pares (pd21 x dt21 com `GOW3_DIRECT=1`, `logs\ab_dt.out`): us/job 26,36 -> 24,45 (-1,91, -7,2%,
  t -10,0), us/job(60s) -2,02 (t -12,5), q/s reais +0,71 por par (t 2,3; 9 de 10 melhores; medianas 13,84 ->
  14,25)**, executor Wws 0 divergências, nenhum aborto. O ganho em q/s é menor que o do EDGE: outra parte do
  quadro (PPU/RSX) pesa junto. Teste longo (1.200 s, `GOW3_DIRECT_CHECK=200` junto): sem travada, us/job(60s)
  25,0, 12,6 mi jobs tomados, 62.786 de 62.787 conferidos iguais.
  **Integrado (21/11) nos ganchos locais (`<trabalho>\edge_nativo`, cópia anterior em
  `edge_nativo_antes_direto_21nov`): ligado por padrão, `GOW3_DIRECT=0` desliga.** O código fica só local: é o
  caminho direto do ascension-native (Arnaldo Lima, com a permissão dele) adaptado com constantes do jogo.
  Draw de material (PARAMS+0x30): plano e comandos exatos em modo conferência (6.982 de 6.982), mas o job grava
  também um bloco de estado no anel pequeno, que o caminho não reproduz; tomando, a imagem mostrou polígonos
  chapados. **Material continua recusado.** Os jobs tomados fazem só os 4 PUTs reproduzidos (254 de 254 nas
  capturas).
  Regressão dos saves com o padrão novo (pd22, caminho direto ligado; `cadeia_rh.sh`): carregar -> AUTOSAVE;
  escolher manual + R1 -> save novo; reabrir -> o save novo carrega; imagem certa no altar.
  Draw de material completo em conferência (bloco de estado copiado para o anel pequeno: w0 bytes de +0x80 do
  bloco no next2 antigo, next2 += round128(w0 + 0x180); 4.024 de 4.024 iguais), mas o A/B tomando (10 pares)
  deu q/s reais -0,73 (t -1,4) e us/job -0,06: **sem ganho, fica desligado** (`GOW3_DIRECT_MAT=2` liga).
- **Registro 03 18 (36 B) no caminho direto, integrado (23/11):** o segundo maior grupo recusado (~37% das
  tentativas). Lido no código traduzido da geometria: com a flag 0x10000 dos parâmetros o job grava a posição do
  quadro anterior (atributo 33); sem skin, duas transformações das posições (matriz atual e anterior), matriz das
  normais (linhas / |linha|²) aplicada aos buffers de normal e tangente e renormalização; com skin, o skin roda duas
  vezes (paleta anterior e atual). Registro = posição float + normal SNORM16 xyzw + tangente 11:11:10 + posição
  anterior, o mesmo empacotamento do registro de 54 B. O caminho chama as funções traduzidas na mesma ordem e
  empacota em C. Conferência (dc49): **27.903 de 27.903 registros iguais byte a byte** e, com a ordem dos
  comandos corrigida (um atributo por vez), 28.503 de 28.503 comandos iguais tomando (dc50). A/B 10 pares
  (`ab_r3`): **us/job -0,86 (-3,5%, t -8,1, 10 de 10)**, us/job(60s) -1,07; q/s reais +0,11 (t 0,7, ruído de cena).
  Teste longo 1.200 s: 3,4 mi jobs 03 18 tomados, sem travada, imagem certa. Ligado por padrão nos ganchos locais
  (`edge_nativo`, cópia anterior `gow3_direct.h.antes_r318_23nov`); `GOW3_DIRECT_R318=0` desliga, `=1` só confere.
  Próximo grupo: registro 07 36 (54 B, ~1,1 mi recusas), que passa pelo laço de vértices 0x9530 (luz).
- **Registro 07 36 (54 B) no caminho direto (23/11): exato, mas sem ganho; fica desligado.** Todos os 07 36 rodam o
  recorte de triângulos (0xF870, sem a flag 2048) e a luz (atributos 29-32, laço de vértices 0x9530). O caminho
  chama na ordem da geometria posições/normais, índices (0x106E0), recorte (que reduz e compacta os índices) e a
  luz, refaz a reserva e os comandos com o número de índices pós-recorte (7 atributos, passo 54) e empacota como o
  registro de 54 B; jobs recortados por inteiro (ou sem luz) voltam para a saída original. Conferência: 17.916 de
  17.916 registros, índices, reserva e comandos iguais (dc54). A/B 10 pares (`ab_r7`): us/job -0,20 (t -1,2),
  us/job(60s) -0,45 (t -1,8), q/s -0,07: **neutro** — o laço 0x9530 continua traduzido e domina esses jobs.
  `GOW3_DIRECT_R0736=2` liga, `=1` só confere.
  **Correção no 03 18 integrado:** a matriz das normais ia para r1+0x20 do chamador (64 bytes de locais do corpo
  do job, já mortos depois da geometria: nenhum efeito visto); as seqüências passam a usar r1-368, o quadro da
  própria geometria. Instalado em `edge_nativo` (cópia `gow3_direct.h.antes_quadro_23nov`); conferência do 03 18
  28.287 de 28.287 e 10 rodadas de base do `ab_r7` sem problema.
- **Perfil do ci19 (20/11, `logs\prof_ci19*`, us/job(60s) 28,1 nessa cena):** coerência 4,6% -> 3,6% do ocupado;
  o resto igual (traduzido 59%, despacho 9%, nativos 9%, DMA 5%). Funções traduzidas mais quentes: 14561:0x9A68
  3,5% (laço de luzes 0x9C48: núcleo nativo já tentado em 06/11, neutro por gancho caro e laços curtos), 0x6C10
  2,7%, 0xFA78 2,0%, 912f:0x52A4 1,8%. `spu_fifo_hole` 1,2% (ordem do buraco do FIFO: necessária).
  `ppu_resv_break_line` 0,6%: percorre ~35 contextos PPU; um índice como o das SPUs exigiria marcar em cada `lwarx`
  traduzido (regerar o PPU inteiro, uma gravação a mais por `lwarx`) para no máximo 0,6%: não vale.
- **Mistura de instruções do código traduzido (20/11, `scripts_locais\prof_ins.py <map> <log> <exe> [n]`:
  desmonta com o llvm-objdump do VS as 60 funções de job mais quentes do ci19 e soma as amostras por instrução,
  59% das amostras de job):** derramamento de registradores na pilha 27% (carga 14,7, gravação 12,2), ALU
  vetorial/escalar 19%, limites min/max 12%, outras cargas/gravações (LS, contexto) 17%, `vpshufb` 8%, constantes
  via rip 5%, contas de float só 2,7%, desvios 2,2%. A CPU (Ryzen 9 5950X, Zen 3) não tem AVX-512, então não dá
  para dobrar os registradores vetoriais pelo compilador.
- **Limite exato através de `shlqbyi`/`rotqbyi` por múltiplo de 4 (tentado e descartado, 20/11):** o
  `mark_body_flow` (`spu_float_inputs.py`) já segue cópias, constantes, and/andc e rótulos. A regra nova tiraria 8
  de 2.919 `SPU_AXI` no 14561, 14 de 1.594 no 912f e 0 no 2be92eb: os limites que sobram são de valores lidos da
  LS. Não entra.
- Já cobertos (não repetir): CCD/afinidade (`GOW3_PIN` põe tudo no CCD 0: neutro), limites de float (~6%, tirar
  quebra a imagem, 07/11), LS espelhada (pior, +3%), `spu_lifted_lookup` (cache por thread; slot-tab neutro).

### 21/11/2026 (madrugada): RZ no padrão; saves e instalação conferidos; mapa do caminho direto em curso.

**21/11/2026 (madrugada): RZ no padrão; saves e instalação conferidos; mapa do caminho direto em curso.**
- Padrão: `native-recomp` c2e4a5d+ com ps3recomp `integra-17nov` 35089848 (RZ: `--spu-rz` e `SPU_RZ=1`).
  Exe de referência local `exe_pd21` (us/job 26,5, q/s reais mediana 14,0 na cena de 330 s).
- Feito e registrado: A/B do RZ (-0,4..-0,6 us/job), teste longo, regressão dos saves, instalação atualizada,
  sondas do caminho direto (41% do tempo EDGE na forma que ele leva; tabela de entradas mapeada em parte).
- Próximo: terminar o mapa (registro de saída, matriz, anel) e escrever o plano do caminho direto do GOW3 em modo
  só-conferência contra os estágios traduzidos; só depois o A/B no jogo. Envio aos dois repositórios em 24/11.

### 21/11/2026 (manhã): caminho direto do GOW3 no padrão.

**21/11/2026 (manhã): caminho direto do GOW3 no padrão.**
- Padrão: ps3recomp 35089848 (RZ) + ganchos locais `<trabalho>\edge_nativo` com o caminho direto (`gow3_direct.h`;
  cópia anterior em `edge_nativo_antes_direto_21nov`). Exe local `exe_pd22`: us/job 24,0, q/s reais 15,2 (330 s).
- A/B do caminho direto: us/job -7,2% (t -10), q/s +0,7 (t 2,3); 1.200 s estável; saves conferidos.
- Próximo: registro 03 18 (dois arrays, laço de vértices) e o bloco de estado do draw de material; ambos com o
  modo conferência antes de tomar. Envio aos dois repositórios em 24/11 (os ganchos ficam locais).

### 23/11/2026: registro 03 18 no caminho direto, no padrão.

**23/11/2026: registro 03 18 no caminho direto, no padrão.**
- Padrão: ps3recomp 35089848 (RZ) + ganchos locais `<trabalho>\edge_nativo` (caminho direto com 12 B e 03 18;
  quadro r1-368). Exe local `exe_pd24`: us/job 22,8, q/s reais 15,7 (330 s). Saves conferidos com o pd24
  (carregar -> AUTOSAVE, salvar manual, reabrir carrega o save novo; saves de trabalho restaurados da cópia).
- 07 36 e 06 2E passam pela luz (0x9530) e não rendem só pulando a saída (07 36: A/B neutro). Perfil do pd24
  plano (nenhuma função traduzida acima de 2,8%); o próximo ganho estrutural seria o laço 0x9530 nativo.
- Envio aos dois repositórios em 24/11 (só o validado; os ganchos ficam locais).

### 24/11/2026: recarga do módulo EDGE sem o caminho do canal, no padrão.

**24/11/2026: recarga do módulo EDGE sem o caminho do canal, no padrão.**
- `gow3_wws_exec.c`: os quatro GETs do módulo por job chamam direto `spu_overlay_get_unchanged` /
  `spu_overlay_note_get` (GOW3_WWS_ATALHO, padrão ligado; 0 desliga). A/B no mesmo exe, 10 pares: us/job -0,71
  (-2,9%, t ~3,3), 0 divergências; 1.200 s limpo. Exe local `exe_pd25`.
- Avaliados e desligados: skin sem limites de resultado (A/B neutro); material e 07 36 (neutros, 23/11).
  Operações SPU genéricas (fm/fma sob RZ, shufb, fcgt) já enxutas. Porte da D640 do otavix010: laço só 35%
  casado com o do GOW3, adiado.
- Duas quedas do RSX em 24/11 (Vulkan: INVALID_EXTERNAL_HANDLE e OUT_OF_DEVICE_MEMORY), uma delas sem nenhuma
  mudança ligada: problema do RSX a investigar à parte.
- Próximo: o resto do custo fixo por job no executor (entradas e esperas ~4,8 mil ciclos, volta ~3,9 mil).
  Envio regular na terça 01/12.

### 25/11/2026: listas EDGE em até 3 SPUs, no padrão (+4,2 quadros reais/s).

**25/11/2026: listas EDGE em até 3 SPUs, no padrão (+4,2 quadros reais/s).**
- Linha do tempo do quadro (`PS3_FTRACE` + `RSX_FIFO_TIMELOG`): ninguém saturado; o RSX espera o label 0x51 ~93%
  do tempo, as três listas EDGE são seriais e cada uma dura ~o quadro inteiro, ocupada ~60%; o PPU dorme até ela
  acabar. Os buracos na lista são falta de job, nunca falta de SPU (as SPUs 3/4 ficam ociosas). O rabo de ~30 ms
  de fila EDGE depois que o PPU para de produzir é o que encurta com a lista em várias SPUs.
- O jogo registra as listas EDGE com maxContention 1, mas monta 3 anéis de saída (um por SPU 0-2, as únicas que a
  prioridade deixa) e o endereço dos comandos de cada job vem do produtor (PARAMS+4): 0 sobreposições em 750 mil
  jobs com 3 SPUs. `gow3_build.py rodar` passa a usar `SPURS_MAXCONT_WID=8:3,9:3,10:3` (vazio desliga).
- Os travamentos no boot que apareciam com isso (~6-10% das inicializações, ~13 s, RSX parado num buraco do
  FIFO) eram nossos, nos núcleos EDGE nativos locais: a configuração lida com `static on = -1, sombra = -1` na
  primeira chamada deixava uma segunda thread ver `sombra` ainda -1 e entrar no modo sombra, que restaura a LS de
  um buffer estático compartilhado (a LS de outro contexto). Achado com um vigia por registradores de depuração
  sobre o spuNum da LS e a pilha da escrita. Corrigido nos núcleos (sombra antes de on, com ordem); o flag por
  thread "job tomado" do caminho direto também virou uma tabela por EA de comandos.
- A/B no mesmo exe, 10 pares: quadros reais/s +3,9 +4,1 +3,1 +4,4 +4,4 +5,1 +4,5 +2,8 +4,3 +5,1 (média +4,2,
  ~14,9 -> ~19,2); 40 boots e 21 rodadas (uma de 1.200 s, imagem conferida) sem travamento nem erro do RSX.
  O us/job sobe (~23 -> ~26: os núcleos do host disputados); o que conta é o quadro real. Exe local `exe_pd27`.
- Medido e descartado: o laço de vértices 0x9530 nativo (só ~3% do EDGE).

### 26/11/2026: registradores do PPU em variáveis locais nas funções quentes (+0,5 quadro real/s).

**26/11/2026: registradores do PPU em variáveis locais nas funções quentes (+0,5 quadro real/s).**
- Onde o PPU principal gasta o tempo no combate (perfil por amostragem, janelas de 64 B do código host): ~43% do
  tempo "ocupado" é espera pelas SPUs — giros em contadores u16 (func_0022F1CC ~98% em dois laços, func_00218700
  ~98% num laço) e consultas de prontidão (002E53B8/7A8C/5358/5800). Do resto, ~19% são os auxiliares VMX de
  ponto flutuante; o `--ppu-avx2` já os acelerava e foi neutro. Acelerar o PPU sozinho tem teto baixo.
- `ps3recomp/tools/ppu_reg_locals.py` (`gow3_build.py --ppu-reg-locais <lista>`, desligado sem lista): nas
  funções listadas gpr/cr/xer/ctr/lr ficam em variáveis locais; só os sujos voltam ao contexto antes de chamadas,
  saídas para o runtime e retornos (fluxo de dados com os rótulos), e tudo é relido depois de cada chamada. Os
  campos de reserva (que outra thread limpa), fpr e vr ficam no contexto — o `--ppu-restrict` de novembro
  travava justamente por deixar o compilador guardar o contexto inteiro.
- `ps3recomp/tools/ppu_rl_diff.py`: as duas versões de cada função dos mesmos estados aleatórios (memória de
  4 GB preenchida sob demanda, chamadas simuladas que registram e embaralham os registradores); compara
  contexto, trampolim, chamadas e memória. Acusa mutantes injetados; achou dois defeitos do passo (o `--ctx->ctr`
  do bdnz não contava como escrita; rótulo na primeira instrução). 345 funções conferidas, 0 diferenças.
- A lista fica local (nomes de funções do jogo): as 58 `func_*` mais amostradas do PPU principal no combate
  (fora as que o teste não completa, giros). A/B pd27 x rl58, 8 pares: medianas +0,44 0 +0,72 +0,42 +0,44 +0,42
  +0,57 +1,01 (média +0,50; médias pareadas +1,07), 0 divergências; 30 boots, 1.200 s e saves (carregar, salvar
  novo, reabrir) certos. Ampliar para 337 funções (todas com >= 3 amostras) foi neutro contra o rl58.
  Exe local `exe_rl58` (lista `GOW3_trabalho/scripts_locais/ppu_rl_58.txt`).
- Medido depois, todos neutros e desligados: 337 funções em locais (contra 58), PGO do SPU sobre o rl58, a
  instância SPURS "Little" com 2 SPUs (`SPURS_NSPUS="Little:2"`, novo no runtime, desligado), sementes de
  despacho para os alvos indiretos que o microstep resolvia (~580 mil/s; -1% de us/job da EDGE, quadro igual) e
  `--ppu-avx2` sobre o rl58.
- Dependências provadas com um registro de GET/PUT por workload (sonda local): os jobs da `BrBDblBufWrkld`
  (wid 6) e da `ModelServerPrep` (wid 4) leem dados gravados pelo job imediatamente anterior — não dar mais SPUs
  a essas listas. A wid 6 nem está no caminho crítico (deixá-la mais lenta não muda o quadro).
- Linha do tempo com o rl58: a EDGE termina em ~39 ms do quadro e a `ModelServerPrep` em ~46 ms; quase todo o
  tempo "ocupado" dela é o gerenciador esperando job novo. Próximo: medir quem alimenta essa lista e onde o PPU
  principal está nessa fase (os giros em contadores somam ~24% dele).

---

## Dezembro de 2026

### 01/12/2026: mapa do caminho crítico do quadro; fusão de laços SPU (exata, sem ganho de q/s, desligada).

**01/12/2026: mapa do caminho crítico do quadro; fusão de laços SPU (exata, sem ganho de q/s, desligada).**
- Sondas locais (fora do código publicado): perfil do PPU por fase do quadro (ms desde o pedido de flip), pilha
  do PPU pelas back chains, perfil só de uma workload, linha dos slots de quadro por atômica, contador de saltos
  entre funções SPU, span no rastro em volta de uma espera do PPU.
- **Cadeia do quadro (~51 ms, combate, padrão rl58):** (1) de 0 a ~10 ms o PPU principal gira esperando o anel da
  `BatchJobList` (wid 5) esvaziar (50–78% das amostras dessas subfases); (2) ~10–18 ms trabalho da lógica, que
  libera os jobs finais da `RenderJobs`; (3) eles zeram um contador e a EDGE começa logo depois (mediana 0,06 ms);
  uma lista EDGE zera o slot do quadro anterior em ~27–33 ms e só então o PPU segue; (4) lotes do `ModelServer`:
  o PPU grava os jobs da `ModelServerPrep` (wid 4, 230 por quadro, cadeia serial) e gira até a wid 3 terminar;
  (5) apresentação. A sondagem do kernel SPURS não é atraso relevante (`SPURS_PASS_US`/`SPURS_IDLE_BACKOFF`
  medidos).
- **Dependências medidas (registro de DMAs, grão de 16 bytes):** RenderJobs = 30 jobs independentes + 5 de
  junção por ciclo (o gerenciador respeita a barreira com 2 SPUs: 0 violações); BatchJobList: 0 leituras entre
  jobs. Os jobs 912f da ModelServerPrep são junção no meio da lista (lêem dezenas de jobs anteriores).
- **Neutros no A/B (8 pares, desligados):** BatchJobList em 2 SPUs (o giro do PPU cai de 6,5 para 3,7 ms por
  quadro no rastro, mas o quadro não muda acima do ruído); RenderJobs em 2 SPUs (rastro); sementes de despacho
  na wid 4; fusão maior de trechos (`--fundir-linhas 1500 --fundir-trechos 12`: job 912f +5%, pior).
- **Fusão de laços SPU** (`ps3recomp tools/spu_fuse_cycle.py`, `gow3_build.py --spu-fundir-ciclo`, desligada):
  anexa a uma função os trechos de um laço quente que saltavam entre funções C (cada salto gravava e relia
  dezenas de registradores); as especificações saem de um contador de saltos no jogo (locais). Reprodução: EDGE
  mediana 29,8 -> 23,8 us/job (-20%), job 912f 911 -> 622 us (-32%), **0 diferenças em 512 x 512 jobs** nas duas
  capturas. No jogo: ModelServerPrep -10,2% por execução (8 de 8 pares), mas **quadros reais iguais** (-0,01): o
  tempo ganho vira espera do PPU. Em curso: A/B da fusão junto com a BatchJobList em 2 SPUs.
- Envio semanal de 01/12 feito (origin native-recomp ef56c61, compartilhado f2f55eb); README novo (edc7149)
  incorporado por merge.
- **Pendência para o Celso:** PRs #1 e #2 do Arnaldo no repositório compartilhado, abertos desde 29/10 (o #1 já
  incorporado; o #2 é um port de teste para macOS sobre o ps3kit). Não fechar nem mesclar sem a decisão dele.

### 02/12/2026: a instalação limpa gera os próprios dados locais (passos `sementes` e `executor`): ~1 -> ~19 q/s r…

**02/12/2026: a instalação limpa gera os próprios dados locais (passos `sementes` e `executor`): ~1 -> ~19 q/s reais.**
- `gow3_build.py --passos sementes`: roda o exe com `SPU_INTERP_PCLOG`, divide os pcs por módulo
  (`native/tools/jobmod_seeds.py`, juntando às sementes anteriores) e retraduz os módulos de job com
  `--module-funcs`. Teste com os módulos traduzidos sem sementes e sem os ganchos da EDGE: **1,88 -> 18,55 q/s
  reais**, 0 erros (as sementes novas têm mais entradas que as nossas antigas).
- `gow3_build.py --passos executor`: roda com o executor desligado e `SPU_WWSDUMP`, gera
  `<trabalho>\wws_exec\gow3_wws_const.h` (`native/tools/wws_gera_const.py`, `wws_dump.py`, `wws_sim.py`), exige que a
  simulação do executor bata com >= 90% das gravações e apaga o despejo. Teste com o cabeçalho gerado do zero:
  simulação 395/396 e 396/396, **18,97 q/s reais**, executor com 0 divergências.
- Fica faltando gerar os ganchos da EDGE (`edge_nativo`), hoje de pouco efeito no quadro.
- A/B estendido (16 pares) da fusão de laços SPU + BatchJobList em 2 SPUs: +0,31 q/s (erro padrão 0,19), 10 de
  16 positivos: provável ganho pequeno, não confirmado; segue desligado.

### 02/12/2026 (tarde): MLAA com os DMAs de volta — ~18,6 -> ~22,3 q/s reais (INTEGRADO).

**02/12/2026 (tarde): MLAA com os DMAs de volta — ~18,6 -> ~22,3 q/s reais (INTEGRADO).**
- Cadeia do quadro medida com sondas novas (ps3recomp, por variável: `GCM_LABEL_POLL`, `SPU_PUT_WATCH`,
  `SPURS_KICK_POLL`, `SPURS_RC_LOG`, `SPU_IMG_TEMPO`, `SPU_WWSTRACE_LEVE`): o label 0x51 que o RSX espera
  (~46 ms -> ~21 ms do quadro seguinte) é gravado pelas 5 tarefas MLAA, que logo depois põem readyCount=3 na lista
  EDGE A; a EDGE (e o RSX) só andam quando o MLAA termina. O MLAA ficava ativo de ~33 ms até ~23 ms do quadro
  seguinte, com ~48% do tempo no ntdll chamado de `mfc_do_transfer`.
- Causa: **todos os DMAs do MLAA no quadro em memória principal (0x70A80000..) eram descartados** (10,7 milhões de
  "SKIP ... EA not committed" numa rodada de 130 s): `mfc_ea_range_committed` recusava página comprometida com
  PAGE_NOACCESS/GUARD (o RSX protege essas páginas para vigiar escritas) e não guardava a resposta, então cada DMA
  pagava um VirtualQuery e não transferia nada.
- Correção (ps3recomp `integra-17nov` ecb2ec26 + 9d1c93f8): `SPU_DMA_PROT_OK=1` deixa passar a página comprometida
  e protegida (a cópia cai no mesmo tratador de faltas de um store do PPU) e a guarda no bitmap; o passo `rodar`
  liga por padrão (`SPU_DMA_PROT_OK=0` desliga).
- Validação: A/B 8 pares de 330 s (lb58 x lb58 + opção): **18,57 -> 22,25 q/s reais, +3,68 (t 15,6, 8/8), 0 erros**;
  combate de 1200 s (flips até 1199 s, 0 erros, 0 SKIPs); 30 boots de 55 s sem travar; saves em cópias de trabalho
  (autosave carrega; save manual carrega, grava um novo e o novo recarrega no templo, imagem certa; saves
  restaurados). Conferência do build integrado só com os padrões: 22,94 q/s reais, 0 SKIPs.
- Observação: os roteiros de menu precisam de toque curto (`0x0040:1`): com o jogo mais rápido um "baixo" de 4
  leituras desce duas linhas.

### 02/12/2026 (noite): RenderJobs e BatchJobList em 2 SPUs — ~22,6 -> ~23,9 q/s reais (INTEGRADO).

**02/12/2026 (noite): RenderJobs e BatchJobList em 2 SPUs — ~22,6 -> ~23,9 q/s reais (INTEGRADO).**
- Com o MLAA liberado, o rastro mostrou a RenderJobs (wid 7) sozinha numa SPU de 0 a ~22 ms e a EDGE presa à junção
  dela (0x649EEC); SPUs 1, 2 e 4 ociosas no meio. Com 7:2 e 5:2 a RenderJobs termina em ~12 ms e o quadro cai de
  ~47 para ~41-44 ms.
- A/B 8 pares de 330 s (padrão x `SPURS_MAXCONT_WID=8:4,9:4,10:4,7:2,5:2`): **22,57 -> 23,85, +1,28 (t 10,8, 8/8)**,
  0 erros; 40 boots sem travar; 1200 s (flips até 1199 s, 0 erros, 24,24 q/s); saves em cópias ok. A EDGE só roda
  nas SPUs 0-2 (rastro), então o padrão novo do `rodar` fica `8:3,9:3,10:3,7:2,5:2` (mesmo efeito; conferência
  24,06 q/s reais).

### 02/12/2026 (noite): fusão de laços SPU passa a render — +0,6 q/s reais (padrão local).

**02/12/2026 (noite): fusão de laços SPU passa a render — +0,6 q/s reais (padrão local).**
- `--spu-fundir-ciclo @<especificações>` (opção de 01/12, exata na reprodução de jobs) era neutra enquanto o MLAA
  segurava o quadro. Sobre o padrão novo: A/B 16 pares rl58p x cyp: **23,62 -> 24,21, +0,60 (t 3,6, 13/16)**, 0 erros;
  30 boots sem travar; 1200 s (0 erros, 24,43 q/s); saves em cópias ok.
- As especificações saem de uma contagem de saltos no jogo (dados locais, fora do repositório). Pendente: um passo do
  build que as gere na máquina do usuário. **Feito: passo `ciclos` (fa99091)**; na cópia limpa gerou 492 especificações e
  o build com elas empata com as locais (A/B 8 pares +0,16, t 1,2).

### 03/12/2026: VMX rápido no PPU por padrão — ~24,8 -> ~27,7 q/s reais (INTEGRADO).

**03/12/2026: VMX rápido no PPU por padrão — ~24,8 -> ~27,7 q/s reais (INTEGRADO).**
- Com MLAA e RenderJobs fora do caminho, o PPU principal virou o portão: ~95% ocupado, 20% girando à espera da
  ModelServer e ~14% nos auxiliares de float do VMX (`vmx_vmaddfp` 10%). O `--ppu-avx2` (AVX2/FMA no código PPU,
  `VMX_FAST_FP`, os mesmos bits do caminho por faixa: 4 milhões de casos conferidos), neutro em 01/12, agora rende.
- A/B 8 pares cyp x cypx: **24,81 -> 27,73, +2,92 (t 22,8, 8/8), +11,8%**, 0 erros; 30 boots sem travar; 1200 s
  (0 erros, 27,83 q/s); saves em cópias ok. O build liga por padrão (`--sem-ppu-avx2` desliga); o exe já exigia AVX2
  pelas SPUs.
- Dia 02-03/12: ~18,6 -> ~27,7 q/s reais (+49%).

### 03/12/2026 (manhã): sementes das falhas de despacho — +0,7 q/s reais; captura automática no passo sementes.

**03/12/2026 (manhã): sementes das falhas de despacho — +0,7 q/s reais; captura automática no passo sementes.**
- Retradução dos módulos de job com as 27 sementes do diagnóstico manual de 26/11 (alvos de desvio indireto sem
  função traduzida, resolvidos pelo microstep), neutra em novembro: A/B 8 pares cypx x cxsj **27,65 -> 28,33, +0,68
  (t 4,2, 7/8)**, 0 erros; 30 boots, 1200 s (28,02) e saves ok. Padrão local novo (~28,3 q/s reais).
- Para a instalação limpa: `SPU_MISS_PCLOG` (ps3recomp 5a14a32e) registra esses alvos no formato do
  `SPU_INTERP_PCLOG`; o passo `sementes` passa o arquivo ao `jobmod_seeds.py --falhas` (só pcs dentro da imagem do
  módulo). Captura de teste: 111 sementes, 26 das 27 manuais; o build com elas empata com o manual (A/B +0,12, t 0,9).
- Testados e neutros ou rejeitados sobre o padrão: PGO do PPU (-0,11), `SPU_IB_ENTRY_FAST` (+0,02), registradores PPU
  em 337 funções (+0,09), RenderJobs em 3 SPUs, ModelServerPrep em 2 SPUs (31,99 q/s, mas imagem toda borrada: os jobs
  consecutivos dependem um do outro; rejeitado).

### 03/12/2026 (tarde): entrada enxuta do desvio indireto SPU — +0,57 q/s reais (INTEGRADO, `SPU_IB_LEAN=1`).

**03/12/2026 (tarde): entrada enxuta do desvio indireto SPU — +0,57 q/s reais (INTEGRADO, `SPU_IB_LEAN=1`).**
- Perfil da ModelServerPrep (wid 4, a cadeia serial que segura o fim da EDGE): ~10% no despacho indireto
  (`spu_indirect_branch` 6,2% + `spu_lifted_lookup` 3,6%). A desmontagem mostrou o resolvedor completo abrindo quadro
  de 0x388 bytes, salvando xmm6–10 e gravando o cookie de pilha antes do primeiro teste — por isso o atalho interno
  `SPU_IB_ENTRY_FAST` dava neutro: o prólogo era pago de qualquer jeito.
- ps3recomp b01112dd: `spu_indirect_branch` virou uma entrada de 3 registros que faz as mesmas checagens e a mesma
  resolução do slot residente e salta (musttail) para o resolvedor completo nos outros casos.
- A/B 14 pares (mesmo exe, 0 x 1): nos 8 pares sem carga externa na máquina, **8/8 a favor, +0,57 q/s reais** (sem
  um ponto fora da curva); 0 divergências. 30 boots, 1200 s (28,65 q/s, 0 erros) e saves (autosave, manual, gravar e
  recarregar o novo) ok. Ligado por padrão no `rodar` (`SPU_IB_LEAN=0` desliga). Padrão local ~28,8 q/s reais.
- Caçada de travada no boot depois de uma ocorrência rara do label 0x51 (família conhecida, ~1 em 300–400): 120
  inicializações alternando `SPU_IB_LEAN` 1/0, nenhuma travada.
- Neutros no mesmo dia (medidos e deixados de fora): sonda inline da cache de despacho na entrada enxuta (15 pares,
  +0,03); PUTLLC sem reserva falhando sem o lock global de linha (8 pares, +0,11); ack de evento sem o lock (16 pares,
  +0,15, t 1,2). O lock global de linha tem ~1,3 milhão de aquisições/s (PUTLLC 55%, ack de evento 23%), mas tirar
  aquisições dele não move o quadro.

### 04/12/2026 (madrugada): medições — quanto valem os ganchos EDGE locais e onde está o quadro agora.

**04/12/2026 (madrugada): medições — quanto valem os ganchos EDGE locais e onde está o quadro agora.**
- Ganchos EDGE locais (núcleos nativos + caminho direto) desligados por variável no mesmo exe: A/B 4 pares, máquina
  limpa, **+1,05 q/s reais com eles** (−4,6 us por job EDGE, −15%). É o que falta à instalação feita só do
  repositório; os núcleos são portes à mão de rotinas do módulo EDGE do jogo e por isso seguem locais (decisão do
  Celso se e como publicar).
- Registro 07 36 pelo caminho direto (conferido de novo no padrão atual: 22.710 de 22.710 registros iguais), tomado:
  A/B 6 pares −0,5 us/job, mas q/s −0,28 → neutro como em 23/11, segue desligado. Só ganhos grandes por job passam
  ao quadro.
- Rastro do quadro (~33–38 ms): EDGE nas SPUs 0–2 o quadro inteiro, mas ~1,8 SPU ocupada em média; ModelServerPrep
  numa SPU por ~16 ms, ~13 ms ocupada, ~3 ms de buracos em que a SPU está livre e o próximo job ainda não existe
  (o PPU publicando). PPU principal: ~35% girando à espera das SPUs; o resto (~21 ms/quadro) é o trabalho dele.
- Perfil da ModelServerPrep: código dos jobs 50%, despacho 11,6% (metade do resolvedor completo é o
  microinterpretador dos stubs de salvar/restaurar gerados em tempo de execução, ~2% — abaixo do que o A/B mede),
  DMA 7%, coerência 6%. Perfil da EDGE: skin nativo 12,8% (já AVX2), lock global de linha 4,7%, decodificação de
  índices 4,4%, cópias de DMA 7%.
- Neutros da manhã (medidos e deixados de fora): threads quentes fixas em núcleos do CCD 0 (`GOW3_PIN=1`, 6 pares,
  −0,02 — de novo, agora com o PPU no caminho crítico); log verboso desligado (`PS3_VERBOSE=0`, 8 pares, +0,11/0,00:
  as ~1.000 linhas/s de log não pesam no quadro); threads reaproveitadas para as tarefas de taskset (a criação de uma
  thread do SO por tarefa custava ~315 us do despacho ao início; com reúso ~20 us, mas 8 pares ~0 q/s e 2 travadas
  de boot em ~53 com ele ligado — não entra).
- Pista da travada rara de boot do MLAA (~1 em 300): as cinco tarefas trocam sinais em rodadas; na travada, a tarefa
  3 espera um sinal que nenhuma outra envia na última rodada. A palavra de sinais não perde atualizações (PUTLLC
  compara a linha inteira sob o lock; o consumo também é sob o lock), então falta descobrir por que o remetente não
  sinaliza. Diagnóstico (anel em memória dos sinais) guardado localmente para retomar.

### 04/12/2026 (tarde): módulo SPU independente de posição da BatchJobList traduzido — +2,2 q/s reais (~28,3 -> ~3…

**04/12/2026 (tarde): módulo SPU independente de posição da BatchJobList traduzido — +2,2 q/s reais (~28,3 -> ~30,5).**
- A wid 5 (BatchJobList) rodava ~90% no interpretador SPU desde sempre. Um histograma de passos por pc exato e uma
  cópia da LS da SPU que interpretava mostraram a causa: um módulo de código de 0x5F0 bytes guardado no EBOOT, que o
  job copia para um endereço diferente da LS a cada vez. Nenhuma tradução registrada num endereço fixo casava com ele,
  então todo ele (um laço que monta matrizes 4x4 a partir de quatérnios, 64 bytes por elemento) passava pelo
  interpretador, ~7 milhões de passos por segundo. O PPU principal esperava essa lista no começo de cada quadro.
- ps3recomp: `tools/spu_pic_lift.py` traduz um módulo assim com o `spu_lifter.py` e reescreve o resultado para uma base
  dada em tempo de execução (leituras relativas ao pc viram base + deslocamento, o retorno volta ao chamador, saltos
  entre entradas do módulo viram chamadas com a mesma base; qualquer outra dependência do pc é recusada). Gera também
  um gancho para o interpretador (`g_spu_interp_hook`, novo em `spu_interp.c`): onde o controle chega por desvio, a
  entrada é reconhecida pela primeira palavra e depois pela comparação dos bytes do módulo na LS com o original na
  memória do PPU. `SPU_PIC=0` desliga; `SPU_PIC=2` roda a tradução e o interpretador a partir do mesmo estado e compara
  registradores e LS inteiros.
- gow3_build.py: `--spu-pic <especificação ou @arquivo>` gera o `spu_pic.c` do EBOOT.ELF da pasta de trabalho e o compila
  com as demais fontes SPU. A especificação (endereço do módulo no EBOOT e faixas das funções) fica local, como as
  listas de laços.
- Exatidão: na sombra, ~1.700 execuções por segundo reconhecidas, nenhum módulo com bytes diferentes, nenhuma
  execução incompleta; as diferenças são só do modelo de float (o interpretador usa os ajudantes exatos, o código
  traduzido do projeto inteiro usa o aproximado): sinal de zero e até 2 ULP na maioria, e resíduos de cancelamento em
  números minúsculos. Capturas em combate corretas (modelos e poses íntegros).
- Velocidade: A/B 8 pares no mesmo exe, desligado x ligado: **+2,21 q/s reais (medianas 28,3 -> 30,5), 8 de 8, t ~10**,
  0 divergências do executor; a wid 5 caiu de ~316 para ~56 ms de SPU por segundo. Validação: 30 inicializações sem
  travar, 1.200 s (mediana 30,9), saves (carrega o autosave, escolhe o manual, grava um novo e o reabre).
- Exe final pelo caminho genérico (`--spu-pic`, com os operandos de float marcados como no resto do código SPU):
  sombra igual, A/B 4 pares **+3,1 q/s** (~28,0 -> ~31,1), 15 inicializações sem travar, capturas corretas.
- Quadro depois disso (~33 ms): a BatchJobList caiu para ~1 ms; de 0 a ~12 ms o PPU principal executa a lógica do jogo
  (sem esperar), e só então publica a ModelServerPrep, que vai de ~12,5 a ~31 ms enquanto o PPU espera por ela. Esse
  é o caminho crítico agora. Registradores do PPU em variáveis locais em 337 funções (25% da fase de lógica) seguem
  neutros (4 pares +0,10); RenderJobs em 3 SPUs também (o fim dela não segura a ModelServerPrep).
- PGO no código SPU (perfil local refeito sobre o padrão novo): 16 pares +0,3 a +0,4 q/s (t ~2,5), com a EDGE ~1 us
  por job mais lenta. Fica como modo opcional para o executável final, como em 24/11.
- Próximo: o laço de teste de caixas da ModelServerPrep (7,9% dela) como núcleo nativo, validado pela reprodução das
  capturas de jobs, e o laço mais quente da lógica do PPU na fase 0–12 ms.
- Neutros desta manhã: re-sondar a ModelServerPrep na própria lane depois de uma rodada vazia
  (`SPURS_PM_EMPTY_SPIN`, 8 pares ~0 e EDGE pior) e o passe do kernel a cada 50 us (pior). A travada rara de boot do
  MLAA não se repetiu em 160 boots com os diagnósticos (taxa baixa demais para caçar assim).

### 06/12/2026: instância SPURS "Little" em 2 SPUs por padrão — +1,96 q/s reais (~31 -> ~33).

**06/12/2026: instância SPURS "Little" em 2 SPUs por padrão — +1,96 q/s reais (~31 -> ~33).**
- Quem segura a ModelServerPrep (wid 4): uma sonda local na espera em giro do PPU (func_002EAFB0: o mínimo dos 7
  contadores de progresso de um lote de jobs comparado a um alvo) mostrou, por quadro, a ordem dos lotes que o PPU
  espera antes de publicar a wid 4. Só um deles espera de fato: em ~43% dos quadros, mediana de 4,6 ms (até 25 ms), e no
  rastro a espera termina exatamente no fim do último job da wid 2 (SysMisc), que roda na instância "Little" — uma SPU
  só, dividida com a wid 6. A wid 4 começa ~1,2 ms depois.
- `SPURS_NSPUS=Little:2` (já existia no ps3recomp, desligado; neutro em 26/11, quando outros portões dominavam): a
  espera cai para ~0,04 ms por quadro. Cada workload segue com a sua contenção máxima; só as duas da Little passam a
  rodar ao mesmo tempo. Agora é padrão no `rodar` do gow3_build.py (vazio desliga).
- A/B 8 pares: 7 de 7 pares válidos positivos (+1,08 a +3,31; média **+1,96 q/s reais**), EDGE us/job igual. Validação:
  51 inicializações sem travar, 1.200 s (mediana 32,5), capturas de combate corretas, saves (carrega o autosave,
  escolhe o manual, grava um novo e o reabre). Uma rodada do A/B travou no boot (13 s, label 0x51): é a família rara
  conhecida (~1/300 no padrão); com Little:2, 1 em ~60 inicializações — a vigiar.
- Neutros/regressivos de 05–06/12: `SPU_IB_LEAN=2` (desvios do próprio gerenciador Wws pela entrada enxuta; +0,12),
  RenderJobs em 4 SPUs (`7:4`: o rastro de 4 s mostrava quadro 34,7 -> 28,7 ms, mas nos pares limpos −0,8 q/s),
  sem o `5:2` (+0,06). Perfil da RenderJobs: plano.
- Próximo: refazer o mapa do quadro com a Little em 2 SPUs (rastro + sonda das esperas do PPU) para achar o novo portão.

### 06/12/2026 (noite): VMX em SSE no PPU + RenderJobs em até 3 SPUs — +0,86 q/s reais (~33 -> ~34).

**06/12/2026 (noite): VMX em SSE no PPU + RenderJobs em até 3 SPUs — +0,86 q/s reais (~33 -> ~34).**
- Com a Little em 2 SPUs, a mesma sonda mostrou que antes de publicar a ModelServerPrep o PPU ainda espera o fim da
  RenderJobs (lote 7150D730, ~1 ms) e, às vezes, um lote da wid 2. Com a RenderJobs em 3 ou 4 SPUs ela acaba em
  6,5/5,2 ms (era 9,6), mas a ModelServerPrep não começa antes: o PPU só chega às esperas em ~8–9,5 ms, ocupado com a
  lógica do jogo. Os três elos convergem; acelerar um só troca de portão.
- ps3recomp `ppu_vmx.h` (integra-17nov 9df076ee, ramo vmx-sse de 05/12): vmaxfp/vminfp (maxps/minps com a regra de ±0
  das lanes iguais), vcmpeqfp/gefp/gtfp (com CR6 por movemask), vrefp/vrsqrtefp (divps/sqrtps, os mesmos bits de
  1.0f/f e sqrtf) e vcfsx (cvtdq2ps × 2^-uimm) em quatro lanes de uma vez; NaN cai na forma por lane. Teste novo
  `tests/test_vmx_fast.c`: 110 milhões de verificações, 0 falhas; um mutante é acusado. A função mais quente da lógica
  do PPU (00247E5C, varredura de sobreposição de caixas) ficou ~2x mais rápida.
- A/B (todos com a Little em 2 SPUs, máquina limpa): VMX sozinho +0,40 (8 pares, t ~1); 7:3 sozinho 0,00 (8 pares);
  **os dois juntos +0,82 e +0,91 em duas baterias de 8 pares: +0,86 q/s, 13 de 16, t ~3,4**, 0 divergências. 7:4
  regride (−0,8 nos pares limpos). Validação: combate 35,3 q/s com capturas corretas, 30 inicializações sem travar,
  1.200 s (mediana 34,5), saves (carrega o autosave, escolhe o manual, grava um novo e o reabre).
- Padrão: `SPURS_MAXCONT_WID=8:3,9:3,10:3,7:3,5:2` no `rodar`; o VMX em SSE entra pelo patch (sem chave).
- Mapa com o padrão novo (~34,7 q/s): a espera da RenderJobs some; a do lote da wid 2 volta (média 1,7 ms, em 44%
  dos quadros). Nos quadros pesados (~35 ms) a EDGE ocupa as três SPUs dela o quadro inteiro e o PPU dorme esperando o
  slot do quadro anterior. A wid 2 não pode ir para 2 SPUs: jobs vizinhos do mesmo módulo leem e regravam a mesma
  região de 224–320 B (sonda de DMAs: 5.834 de 7.743 pares). Registradores do PPU em locais em 337 funções, sobre o
  padrão novo: +0,31 (8 pares, t ~1), segue desligado.
- Próximo: velocidade por job da wid 2 (dois módulos, ~50% em 5 funções de laço SIMD) e da EDGE (saturada nos quadros
  pesados); o fim da EDGE e a ModelServerPrep (~15 ms, serial) fecham o quadro.

### 07/12/2026: comparações/conversões float do SPU pelo host + 337 funções PPU em locais — +0,61 q/s reais (media…

**07/12/2026: comparações/conversões float do SPU pelo host + 337 funções PPU em locais — +0,61 q/s reais (medianas).**
- ps3recomp (integra-17nov d25e6b7b): `SPU_FCMP_HOST=1` (fceq/fcgt/fcmeq/fcmgt por cmpps; depende do DAZ que o
  `SPU_FTZ=1` do `rodar` liga; faixa com NaN do host cai na forma inteira) e `SPU_CFL_CVT=1` (cflts/cfltu por cvttps2dq
  para escala 2^0..2^100). `tests/test_spu_fcmp_cvt.c`: 84 milhões de verificações, 0 falhas; 3 mutantes acusados.
  Ligadas no gow3_build.py; `--spu-opt` sem elas desliga.
- Sozinhas: 16 pares, medianas +0,41 (t 1,6), abaixo do critério (t >= 2,5), embora a wid 2 fique 12,3% mais rápida por
  execução. Os registradores PPU em locais em 337 funções, sozinhos: +0,31 (8 pares, t ~1).
- **Juntas, com o critério fixado antes: 16 pares novos, medianas +0,61 (13 de 16, t 2,74), médias +0,83 (t 5,5)**, 0
  divergências. O ganho medido é do pacote: quem não tem a lista local de funções leva só a primeira parte.
- Validação: combate 34,7 q/s com capturas corretas, 30 inicializações sem travar, 1.200 s sem travar (mediana 34,5;
  ~2/3 das janelas são a tela de morte, como no teste anterior), saves (escolhe o manual, grava um novo e o reabre).

### 07/12/2026 (tarde): PGO do runtime — +1,11 q/s reais (medianas).

**07/12/2026 (tarde): PGO do runtime — +1,11 q/s reais (medianas).**
- O PGO só tinha sido feito no código traduzido. A biblioteca do runtime (DMA, lock de linha, despacho SPU; ~25% da
  wid 4) tem centenas de testes de sondas desligadas no caminho quente. `--runtime-pgo gerar` instrumenta,
  `--runtime-pgo <.profdata>` compila com o perfil (combate, 170–290 s; local). Sem mudança no código do runtime.
- **16 pares, critério fixado antes: medianas +1,11 (14 de 16, t 4,0), médias +1,19 (t 6,9)**, 0 divergências. Por
  execução: wid 3 −9,9%, wid 4 −6,1%, wid 7 −5,9%, EDGE −4%, wid 2 +1,0%.
- Validação: combate 35,7 q/s, 30 inicializações sem travar, 1.200 s (mediana 36,6; a maior parte na tela de morte),
  saves (escolhe o manual, grava um novo e o reabre).
- Imagem: duas capturas pareciam erradas (sombra de borda reta no chão; tela quase preta). Capturas a cada 5 s da
  versão anterior mostram a mesma sombra, e capturas de novembro o mesmo escurecimento (transição de morte): nenhuma
  vem destas mudanças. Se a sombra reta é do jogo ou um defeito antigo do port, falta comparar com o RPCS3.

### 08/12/2026: skinning da EDGE mais rápido — +1,49 q/s reais (medianas). Núcleo só local, não publicado.

**08/12/2026: skinning da EDGE mais rápido — +1,49 q/s reais (medianas).** Núcleo só local, não publicado.
- O skinning nativo limitava cada operando como o SPU. Agora faz as contas sem esses limites e, se algum resultado do
  par não for finito, refaz o par pelo caminho exato antes de gravar. `GOW3_EDGE_SKIN2=0` desliga.
- Exatidão: 60.000 casos sintéticos, 0 diferentes (sem a volta ao caminho exato, 13.635); no jogo, 0 diferentes contra
  o código traduzido.
- **16 pares, critério fixado antes (t >= 2,5): medianas 34,17 -> 35,67, +1,49 (16 de 16, t 6,5), médias +1,63
  (t 7,7)**, 0 divergências. EDGE -8,6% por execução.
- Validação: capturas de combate (36,7 q/s), 30 inicializações sem travar, 1.200 s sem queda (a maior parte acima de
  70 q/s, na faixa da tela de morte: vale como estabilidade, não como combate), saves (grava e reabre).
- Medidor: as janelas acima de 40 q/s eram descartadas como menu e já cortavam combate; o limite passou a 55. O ganho
  acima não depende disso (+1,5 a +1,6, t > 6, com limite de 40 a 70).
- Descartado: 6 SPUs na instância principal (o RSX cai logo depois da abertura, 4 de 4).

### 09/12/2026: série ak3 iniciada fora da ordem pela retomada automática, e a correção (reserva da tarefa).

**09/12/2026: série ak3 iniciada fora da ordem pela retomada automática, e a correção (reserva da tarefa).**

O defeito:
- A retomada agendada decidia se havia outra sessão trabalhando só pelos processos abertos (jogo, ninja, clang-cl)
  e por logs recentes.
- Às 17:21 ela checou no intervalo entre dois builds da sessão principal, não viu nada e assumiu.
- Às 17:39 ela iniciou `ab_bench.sh 16 ak3 est10 esk3`, o A/B do sk3. Pela ordem do Celso, o sk3 vem por último e
  nos dois cenários.
- Ela também trocou os núcleos EDGE na pasta de build compartilhada para compilar o esk3 e depois os devolveu.
- A sombra da sessão principal não pôde rodar porque o jogo estava ocupado.
- O ak3 termina sem interrupção, com os resultados preservados e as condições registradas, mas não aprova o sk3
  sozinho.

A correção (só local, em `GOW3_trabalho/ferramentas/`):
- `reserva.py` é o único ponto de controle: adquirir, renovar, liberar, consultar, tomar, executar e passar.
- **Exclusividade:** bloqueio do sistema (`msvcrt.locking`) a cada operação curta, mais um token por aquisição; só
  quem tem o token atual renova ou libera.
- **Dono:** é um supervisor destacado. Ele renova só com sinal explícito da sessão (o processo do Claude segue vivo
  depois do turno e não conta como atividade) ou com trabalho supervisionado vivo (PID e hora de início).
- **Validade:** 30 min; o bloco dura no máximo 8 h, com passagem sem janela.
- **Tomada:** só de reserva vencida, com supervisor, trabalhos e processos do GOW3 mortos; em dúvida, recusa.
- **Controle do Celso:** reserva manual e arquivo `PAUSA`, que só o Celso remove; a fila oficial fica em `fila.md`.
- **Scripts:** gow3_build.py, bench.sh, ab_bench.sh e cenas.sh recusam rodar sem o token. O gow3_build.py só exige
  isso neste PC.
- **Retomada agendada:** reescrita para passar pela reserva.
- **Documentação:** `ferramentas/RESERVA.md`.
- **Testes:** `ferramentas/teste_reserva.py`, em pasta isolada com prazos encurtados. Os nove pedidos (a)–(i) e
  mais (j) passagem de bloco e (k) sessão encerrada. Resultado real (`logs/teste_reserva_v2.txt`): **12/12
  passaram**:
  - (a) build sem sinal da sessão: tomada recusada, a reserva segue válida;
  - (b) série viva: recusada; vencida com a série viva: recusada por trabalho supervisionado vivo; com `ab_bench.sh`
    na lista de processos: recusada;
  - (c) vencida e sem processos: tomada, com de quem e o último passo registrados;
  - (d) PAUSA: adquirir, tomar e executar recusam;
  - (e) 8 aquisições simultâneas: exatamente 1 consegue;
  - (f) token antigo: renovar e liberar recusados;
  - (g) 18 s sem logs com validade de 6 s: a reserva continua válida;
  - (h) dono cai no meio do build: vence pelo prazo, mas só é tomada depois que o build termina;
  - (i) PAUSA durante a série: a rodada 2 termina e a 3 é recusada;
  - (j) bloco vencido: etapa nova recusada; a passagem é recusada com trabalho vivo e aceita depois, sem a reserva
    ficar ausente;
  - (k) sessão sem sinal: o supervisor para e a reserva vence.
- A primeira bateria (11/12) teve uma falha do próprio teste (d): ele esperava o código errado com PAUSA. A
  expectativa foi corrigida, e o comportamento não mudou.
- 10/12: o `renovar` aceitava uma reserva vencida (achado na volta de uma ausência de ~5 h); agora recusa e reinicia
  o supervisor se ele caiu (teste (l)).
- 10/12 ~12h30 (execução agendada real): a retomada achou a reserva vencida desde 03:48, tomou-a pelo `tomar` e
  instalou a checagem: `gow3_build.py`, `bench.sh`, `ab_bench.sh` e `cenas.sh` sem token saem com código 7 antes de
  qualquer trabalho; pelo `reserva.py executar` o token chega ao filho (`GOW3_RESERVA_TOKEN`). Falta observar uma
  execução agendada que encontre a reserva válida e saia sem fazer nada.

### 10/12/2026: resultado da série ak3 e sombra no combate.

**10/12/2026: resultado da série ak3 e sombra no combate.**
- **ak3** (sk3 contra sk2, horda, ABBA, 15 pares válidos; o par 1 foi recusado porque o commit do GOWPS3 mudou no
  meio do par): +0,53 q/s (t 1,09, 9 de 15 a favor; a menor diferença detectável é 1,2 q/s). **Inconclusivo.** As
  caudas tendem a favor do sk3 (1% low +0,85, t 2,10; p99 −0,89 ms), mas nada passa do limiar. Não aprova o sk3, que
  é refeito no fim, nos dois cenários.
- **Sombra no combate (s4, est10, horda):** contagens finais 10E20 3.792.896, DD50 3.907.584, C168 1.335.296 e 9040
  643.072 chamadas conferidas, todas com 0 diferentes. 9C48 e FA78 não aparecem nesta cena.
- **As diferenças do DD50/C168 na s1 vinham da própria conferência, não do núcleo.** O est9 (usado na s1) guardava as
  cópias da conferência em buffers `static` comuns, compartilhados por todas as threads SPU. Duas threads conferindo
  ao mesmo tempo sobrescreviam a cópia uma da outra, o que explica as diferenças fora da faixa escrita. Desde 09/12
  17:24 os buffers são `_Thread_local` (est10). Eles só existem no caminho da conferência, não no cálculo de produção.

### 10/12/2026: segundo cenário de medida (início de Gaia) e A/A nos dois cenários.

**10/12/2026: segundo cenário de medida (início de Gaia) e A/A nos dois cenários.**
- **Cenário gaia_inicio:** Novo Jogo, com o X aos 15 s pulando só a cinemática dos deuses. A cena do Kratos
  erguendo a espada (a fala) fica inteira, e depois vem o combate. O caminho é reproduzível: em três rodadas, o
  nível carrega e o primeiro dano acontece nos mesmos tempos com variação de ±0,4 s. Não precisa de save congelado.
- **Janela:** pelo Celso, os primeiros 10 s do combate são os mais pesados (cai abaixo de 30 q/s). No gaia, a
  medida vai do início dos ataques até +120 s, sem descarte. Fala e início do combate (0–30 s) são relatados à parte.
- **A/A (16 pares por cenário, ABBA, alternados):** horda −0,27 q/s, gaia +0,18 q/s. O A/A não detectou diferença sistemática nas
  condições testadas; isso não prova ausência de viés. A menor
  diferença que cada série detecta é 1,13 q/s na horda e 0,85 q/s no gaia.
- **Gaia:** nível 38,7 q/s, 1% low 23,6, ~6 quadros ≥ 50 ms por rodada (~3 de compilação de shader). Fala 41,7 q/s;
  início do combate 36,0 q/s. A curva a cada 2 s mostra que o peso do início é do próprio jogo: depois dos
  primeiros 4 s quase não há compilação de shader.

### 10/12/2026: protocolo v1.4 e cache de shaders frio contra quente (série cc1).

**10/12/2026: protocolo v1.4 e cache de shaders frio contra quente (série cc1).**
- **Protocolo v1.4 (Celso):** nos dois cenários, a janela vai do início dos ataques até +120 s, sem descarte. As
  séries antigas da horda continuam como v1.3, e uma diferença entre protocolos não é ganho. O A/A da horda,
  reanalisado na v1.4 com os mesmos registros brutos: −0,20 q/s (t −0,50); a menor diferença detectável é 0,98 q/s.
- **Cache de shaders:** `PS3_SHADER_CACHE` liga o cache em disco do RPCS3. A cópia de referência foi enchida com
  uma rodada de cada cenário e congelada com hash. Cada rodada restaura o cache: vazio (frio) ou a cópia (quente).
  Os caches do driver de vídeo e do Windows não são zerados; a alternância ABBA equilibra os dois lados.
- **cc1** (est10 nos dois lados, 15 pares por cenário; o par 16 foi recusado pela reserva porque o bloco de 8 h
  venceu; nenhuma rodada inválida; a cópia de referência foi conferida intacta no fim):
  - **horda, v1.4:** frio 38,32 q/s, 1% low 16,1, p99 41,7 ms, 20,5 quadros ≥ 50 ms por rodada; quente 38,06,
    16,0, 41,7, 20,5. Diferença −0,25 (t −0,64);
  - **gaia (God):** frio 37,67, 21,7, 38,3, 9,3; quente 38,27, 23,7, 37,4, 5,4. Diferença +0,60 (t 1,52), 1% low
    +2,0 (t 2,15), abaixo do critério (t ≥ 2,5);
  - na v1.3 a horda deu −0,82 (t −2,04), mas lá a amostra começa depois das compilações: no frio, em +18..+28 s; no
    quente, em +10 s, incluindo a faixa pesada de +3 a +10 s. É diferença de janela, não de cache.
- **Leitura:**
  - O cache quente compila muito menos: os quadros lentos por shader caem de 7,6 para 0,3 por rodada na horda e de
    3,1 para 0,1 no gaia.
  - Melhora de q/s ou de regularidade não foi demonstrada: na horda ficou igual; no gaia há uma tendência a favor,
    abaixo do critério.
  - Os quadros ≥ 50 ms que sobram com o cache quente são eventos do jogo: a carga e a entrada da horda (~320 e ~260
    ms logo depois do início dos ataques, em toda rodada) e trechos pesados de combate.
  - A redução das compilações indica que shaders não explicam sozinhos o trecho pesado, mas ainda não identifica
    qual parte do jogo limita esses segundos.
- **Decisão:** a referência v1.4 e todas as comparações usam o cache quente nos dois lados; o frio fica como medida
  à parte da primeira partida.
- **Pior caso (Celso, 10/12):** o Gaia passa a ser medido em Novo Jogo na dificuldade mais alta disponível, Titan
  (Chaos fica bloqueado num Novo Jogo). Antes de entrar nas comparações: três rodadas de conferência e um A/A
  próprio de 16 pares.

### 10/12/2026 (noite): janela de 60 s avaliada e reprovada; passagem automática de bloco na reserva.

**10/12/2026 (noite): janela de 60 s avaliada e reprovada; passagem automática de bloco na reserva.**
- **Janela de 60 s (pedido do Celso):** com os mesmos pares e os mesmos registros brutos dos A/A, a janela de 60 s
  (início dos ataques até +60 s, sem descarte) foi comparada com a de 120 s pelo critério fixado antes: menor
  diferença detectável de no máximo 1,1 q/s em cada cenário, com o mesmo número de pares.
  - horda: 0,98 q/s em 120 s, 1,22 q/s em 60 s;
  - gaia (God): 0,85 q/s em 120 s, 1,19 q/s em 60 s.
  Reprovada nos dois: o protocolo continua v1.4 (120 s). Para chegar a 1,1 q/s em 60 s seriam ~20 pares na horda e
  ~19 no gaia. Encerrar a rodada logo depois dos 60 s é possível pelo tempo de execução; hoje cada rodada leva
  ~209 s, e com 60 s levaria ~114 s na horda e ~149 s no gaia.
- **Gaia em Titan:** três rodadas de conferência (cursor em Titan pela imagem, vida 200 aos 15,3 s, ataques aos
  36,6 s, Kratos vivo nos 120 s) e A/A próprio de 16 pares com cache quente: −0,18 q/s (t −0,40); a menor diferença
  detectável é 1,10 q/s. O A/A não detectou diferença sistemática nas condições testadas; isso não prova ausência de
  viés. Nível 38,8 q/s, 1% low 23,6, p99 36,9 ms, 5,8 quadros ≥ 50 ms por rodada.
  - Peso contra o Gaia em God (mesmo exe, cache quente; caracterização, não ganho): Titan +0,57 q/s (t 1,68), 1% low e
    p99 iguais. Dentro da resolução do projeto, os dois são iguais; pela regra do Celso ("mais pesado ou igual"), o
    Titan passa a ser o cenário principal do Gaia.
  - A janela de 60 s também não passa em Titan (1,11 q/s).
- **Reserva:** a série cc1 perdeu o par 16 porque o bloco de 8 h venceu no meio dela e a rodada seguinte foi
  recusada. Correção: com uma série supervisionada viva, a passagem para o bloco novo acontece sozinha entre duas
  rodadas, sem janela e sem trocar o token que a série recebeu; sem série viva continua exigindo a passagem manual.
  Teste novo com uma série de 11 etapas atravessando o fim do bloco: 11 de 11 aceitas (a versão antiga parava na 4ª).
  Bateria completa: 14 de 14.

### 11/12/2026 (madrugada): sk3 e o pacote sk3 + runtime AVX2 sem ganho; sensibilidade no Gaia em Titan.

**11/12/2026 (madrugada): sk3 e o pacote sk3 + runtime AVX2 sem ganho; sensibilidade no Gaia em Titan.**
- **sk3 sozinho contra o padrão** (16 pares, cache quente, horda e Gaia em Titan): +0,10 q/s na horda (t 0,30) e
  +0,32 no Gaia (t 0,82). Sem ganho pelo critério (t ≥ 2,5 nos dois cenários).
- **Pacote sk3 + runtime com AVX2:** −0,44 q/s na horda (t −1,48) e −0,12 no Gaia (t −0,33). Sem ganho. O 1% low
  da horda subiu 0,9 (t 2,55), mas só nesse cenário: registrado, não adotado. Uma rodada não carregou o save (o
  roteiro de teclas falhou); o par foi refeito no fim na mesma ordem.
- **Sensibilidade por workload no Gaia em Titan** (+2 µs por transferência de memória da workload, 4 pares): a
  workload que mais cresce no início do combate (wid 6) não mexe no quadro; a RenderJobs (wid 7) tira ~18% em
  qualquer trecho, no início e depois. Nenhuma workload das SPUs explica sozinha o trecho pesado; o candidato que
  sobra é o lado PPU/RSX (indicação, não prova). O padrão continua o mesmo.

### 11/12/2026 (manhã): o trecho pesado do início do combate é trabalho do PPU; vperm por PSHUFB sem ganho.

**11/12/2026 (manhã): o trecho pesado do início do combate é trabalho do PPU; vperm por PSHUFB sem ganho.**
- **PPU no caminho crítico no início do combate (Gaia em Titan):** com 3 ms a mais por quadro na thread principal,
  os 30 s iniciais caem de 35,8 para 32,6 q/s (t −6,95), exatamente a queda de um caminho crítico inteiro; na
  janela toda a queda é menor (−1,65). Um A/A do mesmo exe à parte deu +0,23 nesse trecho. O mesmo atraso no lado
  do RSX ficou inconclusivo, porque a sonda atrasa o evento em que os quadros são contados.
- **O que cresce:** no perfil da thread principal, o giro de espera pelas SPUs pesa igual antes e depois (~36%);
  crescem três funções do jogo (func_00293A88, 00293BF0, 00247E5C), de ~0,45 para ~2,1 ms por quadro, quase toda a
  diferença de quadro do trecho. As duas primeiras são um laço de teste por triângulo (provável colisão).
- **vperm por PSHUFB** (o tradutor gerava cada vperm como laço de 16 bytes; a forma nova dá os mesmos bytes em 4
  milhões de casos de teste): +0,88 q/s na horda (t 2,30) e +0,07 no Gaia (t 0,18), sem mudança no início do
  combate. Sem ganho pelo critério; ramo local, não integrado.

### 11/12/2026 (tarde): decisões do Celso sobre a medida e envio extra.

**11/12/2026 (tarde): decisões do Celso sobre a medida e envio extra.**
- O **Gaia principal volta a ser a dificuldade God** (o Titan pesou igual dentro da resolução); as séries de 10 e 11/12
  em Titan continuam válidas para o que mediram.
- A janela de 60 s não será adotada (fica a de 120 s).
- A **rodada da horda passa a 170 s** (a janela de 120 s termina por volta dos 159 s); o `ab_bench.py` recusa o par
  se alguma janela ficar abaixo de 118 s.
- O analógico no `PAD_FILE` entrou no `ps3recomp-gow3.patch`; o `vperm` por PSHUFB fica como patch experimental
  separado (`native/ps3recomp-experimental-vperm-sse.patch`), fora do build.

### 11/12/2026 (noite): pacote por acúmulo pa1 inconclusivo; documentação reorganizada

**11/12/2026 (noite): pacote por acúmulo pa1 — inconclusivo, desligado.**
- **Composição:** P1 = `vperm` por PSHUFB; P2 = núcleo nativo das folhas de colisão 0x293A88 / 0x293BF0 (laço em
  registradores SSE na ordem do PC), por gancho com chave de ambiente. Critério fixado antes do build.
- **Exatidão:** P1 sem diferença em 4 milhões de casos sintéticos e na sombra do jogo (272,6 milhões de chamadas na
  horda, 352,3 milhões no Gaia/God). P2 sem diferença em 160.000 casos sintéticos, no teste do gancho (40.000 casos,
  com controle negativo) e na sombra do jogo (774 mil chamadas nos dois cenários).
- **Série única** (16 pares ABBA, cache quente, v1.4, 0 inválidos): horda +0,57 q/s (t 1,59); Gaia/God −0,16 (t −0,47);
  início do combate +0,01 (t 0,03); 1% low, p99 e quadros ≥ 50 ms sem diferença detectável (todos os |t| < 2,5).
- **Decisão:** sem benefício e sem regressão relevante detectada → inconclusivo. O pacote fica desligado e preservado;
  o trabalho segue para alvos maiores. O início do combate não mudou: o custo dessas folhas não é o que limita o
  trecho, ou o ganho fica abaixo da resolução.

### Trechos movidos do LEIA-ME (11/12/2026)

### Estado atual do LEIA-ME em 11/12/2026 (movido para cá em 11/12/2026; o estado vigente está em ../docs/ESTADO_ATUAL.md)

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

### Seção "Medida" do LEIA-ME em 11/12/2026 (movida para cá; o protocolo vigente está em ../docs/MEDICOES.md)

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


---

### 12/12/2026: a colisão do início do combate pesa pelo número de chamadas; 0x247E5C sem série própria.

**12/12/2026: colisão no início do combate — só leitura e contagem, nada mudou no executável.**
- **Perfil limpo:** o aumento do trio de colisão no PPU (0x293A88, 0x293BF0, 0x247E5C; ~0,2 → ~1,8 ms por quadro no
  início do combate) se confirma no Gaia/God com a janela "depois" sem vídeo (205–235 s). Um perfil anterior em Titan
  tinha o fim de um vídeo dentro da janela e foi descartado.
- **Chamadas x custo** (sonda de contagem, início x depois, por segundo): 0x293A88 979 x 194 (com ~240 itens por
  chamada nos dois), 0x293BF0 3518 x 1116 (~45 itens), 0x247E5C 446 x 72. O custo por item não muda: o que pesa é o
  número de chamadas (o combate e os inimigos). 0x293A88 e 0x293BF0 vêm de dois métodos virtuais da mesma classe.
- **0x247E5C** é um teste de colisão no estilo de job SPU rodando no PPU (fase larga por nó, cópia de triângulos e
  vértices, fase fina por triângulo). Núcleo exato viável, mas o teto é ~0,3 ms por quadro: fica como candidato de um
  pacote futuro, sem série própria.

### 15/12/2026: onde vai o tempo da EDGE e do ModelServerPrep; um único chat responsável.

**15/12/2026 (noite): C1′ do WrEventAck — validado e neutro.** Teste concorrente do modelo: 0 violações (a versão
sem trava nenhuma, C1, foi reprovada com 95.894 violações em 300.000). Inicializações: 30/30 com 70 s (a janela de
55 s só alcança o menu: o roteiro de X conta a partir de ~13 s; sinais exigidos: menu, créditos, jogo novo,
carregamento). Combate: 20+20 por cenário, alternadas, e mais 64 rodadas do A/B, 0 ocorrências. Liga/desliga provado
lendo o ambiente de cada processo e, à parte, pela sonda (=1: 6,07 M tomadas de 64,6 M acks; =0: todos). A/B v1.4,
16 pares: horda +0,45 q/s (t 1,53), Gaia/God −0,24 q/s (t −0,75) — neutro, não integrado. A trava global sai da
lista de gargalos (espera 0,65% do total; ~20 ns por tomada sem disputa).

**15/12/2026: frente B — perfis, nada mudou no executável.**
- **Por quadro** (rastros já salvos de 10/12): depois do início do combate, a cadeia EDGE cobre ~85% da parede do
  quadro e atravessa o flip — ali ela é o limite. No início do combate cobre ~65% e começa ~3,9 ms depois do flip:
  espera o PPU. O ModelServerPrep (wid 4) é serial, ~10–11 ms por quadro, quase todo por baixo da EDGE (só ~1,7 ms
  aparecem além dela).
- **Por workload** (Gaia/God, executável de referência, cache quente, 205–235 s): na EDGE, 40% das amostras são código
  do job, 15% núcleos EDGE nativos, 28% o runtime executando o job (trava global de linha 6,3%, FIFO 2,4%, busca de
  função 1,9%, canais, MFC, coerência) e 10% memcpy. No ModelServerPrep, 54% job e 34% runtime. O código do job é
  plano; o maior bloco atacável é o custo de execução do runtime, começando pela trava global de linha
  (`spu_lockline_lock`), medindo antes quanto dela é espera.
- **Organização:** o pacote pa1 está fechado (inconclusivo, desligado). A retomada automática de hora em hora foi
  desligada por decisão do Celso: um único chat conduz o trabalho, e a documentação reescrita (versão 2) foi juntada
  à publicada em 11/12.

### 16–17/12/2026: executor nativo do ModelServerPrep (wid 4) validado e integrado.

**O que é.** A wid 4 roda quase sempre numa mesma forma: um job de entrada, um módulo de 3 GETs e um contador de fim
com despertar pela linha SPURS. O `gow3_wws_exec_b260.inc` faz em C a parte do gerenciador Wws dessa forma (a
mesma sequência de canais, DMAs e atômicas, inclusive os laços de nova tentativa das PUTLLC do fim) e chama o job
traduzido; tudo o que sai do molde (LS, cabeçalho, entrada, leitura de canal inesperada) é recusado ANTES da reserva
e a execução fica com o gerenciador traduzido. As constantes do molde são dados do jogo: geradas na máquina do
usuário (`native/tools/wws_gera_const_b260.py`), nunca no repositório.

**Validação (critérios registrados antes de cada etapa).**
- 0 divergências no jogo nas comparações de 16/12; 50 inicializações de 70 s com os 4 sinais (menu, créditos, jogo
  novo, carregamento), 0 falhas.
- A/B v1.4, 16 pares ABBA por cenário, o mesmo executável com e sem a chave: horda +0,53 q/s (t 2,99; 38,65 → 39,18),
  Gaia/God +0,65 q/s (t 1,67; 38,57 → 39,22); 1% low, p99 e quadros ≥ 50 ms sem piora (em Gaia, p99 −0,43 ms, t −2,53,
  melhor). Critério de benefício (t ≥ 2,5 em um cenário) cumprido; regressão não acionada.
- Reprodução isolada (`SPU_PMREPLAY`, ferramenta de diagnóstico do ps3recomp, mantida como patch local): um processo
  separado restaura o contexto gravado de cada execução e serve as entradas externas do despejo (GETs, leituras
  atômicas, eventos, decrementador), sem tocar em memória de jogo nenhuma. 3300 execuções em 7 momentos dos dois
  cenários. Traduzido x nativo com as mesmas entradas: todo DMA (com os bytes), atômica e canal idênticos em 1965/1965
  execuções nativas, exceto 3 escritas no canal 21 do atalho dos GETs do módulo (os GETs saem iguais; sem o atalho,
  idênticas em 432/432). O estado que o nativo deixa diferente (pilha do gerenciador acima do job, registradores de
  rascunho) não muda nada depois: execução seguinte a partir desse estado, 1962/1962 iguais; com esse estado
  envenenado, 2300/2300 iguais. Com o executor ligado no jogo, o gravado = o nativo isolado em 848/848. Uma diferença
  achada e corrigida: o registro de rastreio da entrada do job saía antes de ligar a interrupção (a ordem de duas
  linhas; o job sempre rodou com ela ligada). Limites: eventos externos servidos na ordem gravada (a disputa entre SPUs
  não é reproduzida, só a sequência observada); em 6 de 2800 execuções do gerenciador traduzido a gravação do GETLLAR
  perdeu uma escrita de outra SPU entre o registro e a leitura (corrida da captura, explicada pelos números).
- Combate: 20+20 execuções por cenário com e sem a chave, sem ocorrência. Saves: 6 saves de pontos diferentes da
  campanha, com e sem a chave, carregados e jogados 150 s, sem ocorrência.

**Integrado em 17/12/2026:** com as constantes locais presentes, o padrão de `GOW3_WWS_EXEC_WIDS` passa a `710`;
sem elas nada muda (`700`). `GOW3_WWS_EXEC_WIDS=700` desliga. Ganho medido: ~+0,5–0,65 q/s (cerca de 1,5%).

### 17/12/2026: proteção do módulo reenviado (O1 arquivada, O2 desligada) e o GOW3_PROF diante de travas.

**Perfil da nova referência (exe_e4i).** A wid 4 caiu ~9% em amostras. Na EDGE, o maior custo do runtime que ainda
dava para atacar era o memcmp do módulo reenviado: sondas locais mostraram ~25 GB por 10 s de comparação inteira
com a proteção de página "caída" (valid, sem prot). Todas as faltas vinham da primeira página do slot de código,
escrita pelo memcpy de uma DMA de dados; cada proteção rendia ~2.000 comparações puladas antes da falta, mas acima de
64 faltas em 10 s o slot descansa 10 s, e depois de 32 tentativas só tenta 1 vez em 256.
- **O1** (tirar da proteção a página de borda que falha): as faltas sumiram, mas a comparação inteira subiu para
  42–45 GB por 10 s — slots pequenos ficavam sem página inteira para proteger e nunca voltavam. Arquivada.
- **O2** (o descanso e o limitador só para proteção que não rendeu: < 64 pulos antes da falta): comparação inteira
  −72%, auditorias sem diferença, 30/30 inicializações. Pretende preservar o comportamento (pula só o que a proteção
  cobre); isso é sustentado pelas evidências, não demonstrado. Triagem conflitante (horda +0,85 q/s, mas quadros
  ≥ 50 ms ~+7%; Gaia/God −0,46 q/s, −1,17%, com 1% low, p99 e lentos melhores); o perfil com e sem a chave em Gaia
  mostra o memcmp da thread crítica −2,4 pontos e o código dos jobs +12%, sem custo novo. Pela regra, não vai ao
  A/B: desligada, com pergunta ao Celso.

**GOW3_PROF e travas.** O amostrador suspende as threads uma a uma; se suspende quem segura uma trava, as outras
giram e aparecem girando. No `spu_lockline_lock`, 75–81% das amostras estavam no giro, contra 1,8–2,3% de espera
pela sonda de TSC. O GOW3_PROF não mede espera em travas; para isso vale a sonda de TSC. A C2 (trava global)
continua encerrada.

**Próximo alvo.** O código traduzido dos jobs da EDGE (41% das threads da EDGE): nas instruções amostradas, 21% são
derramamento para a pilha e 10% pshufb. A função mais quente é um laço com pipeline de software (16 leituras da LS
por volta, ~100 registradores SPU vivos para 16 registradores x86).

### 17–22/12/2026: A/B oficial da O2 (neutro), cancelamento seguro, passo jobs e registro de espera.

**O2 no A/B oficial (v1.4, 16 pares ABBA por cenário, contra a exe_e4i, sem sondas).** Autorizado pelo Celso por
exceção, com o critério registrado antes da primeira rodada (benefício: t ≥ 2,5 em pelo menos um cenário; regressão:
q/s −1%; 1% low, p99 e quadros ≥ 50 ms +2%; t ≤ −2,5). A série parou em 17/12 na 55ª de 64 rodadas e foi completada em
21/12 com as rodadas que faltavam, na mesma ordem (decisão do Celso). Horda: +0,60 q/s (38,57 → 39,17), t +1,90.
Gaia/God: +0,69 q/s (38,61 → 39,30), t +1,49; p99 −0,6 ms; quadros ≥ 50 ms 5,2 → 5,5 por rodada (t +0,58). Nenhum
cenário chegou a t ≥ 2,5: **não integrada**; continua desligada, candidata do pacote por acúmulo.

**Builder.** Cancelamento seguro (Job Object no Windows, publicação só depois do sucesso, `--retomar`) e o passo
`jobs` (módulos de job gerados da cópia do usuário, com cobertura). O roteiro `GOW3_JOBS_ROTEIRO=horda` carrega o
AUTOSAVE para a captura incluir o combate; ainda não testado no jogo. A região que o `baf5d88ebb3b` executa no
interpretador são cópias de três rotinas curtas do EBOOT; ela é fria (1,0–1,8 ms de SPU por quadro, longe do flip) e
fica só como pendência de cobertura.

**Próximo: diagnóstico por quadro lento.** Um registro de espera e despertar (`PS3_WTRACE`, desligado por padrão,
nunca em A/B) com relógio TSC. Ele anota o objeto e a thread de cada espera e de cada sinal do PPU, das SPUs (DMA,
trava de linha, PUTLLC repetido) e do GCM (flip, FIFO). Serve para reconstruir o caminho crítico por quadro e
comparar quadros normais com lentos. O próximo candidato sai do atraso no quadro, não do tempo de CPU.

### 23/12/2026: sincronização PPU–RSX; envio da GPU a cada 250 desenhos integrado.

**Onde vai o tempo das leituras da superfície.** Com sondas locais (registro binário de baixo custo, nunca em A/B; a
interferência medida ficou dentro do ruído) foram separadas as fases de cada falta de página do PPU e das SPUs na
memória do RSX. A preparação e a cópia GPU → RAM custam quase nada: a leitura é antecipada pelo próprio RSX do
RPCS3 e, com o passthrough de DMA, a GPU escreve direto na RAM do jogo. O custo é a espera pela GPU (~1,4 ms por
quadro, somando as threads): o passe inteiro (mediana ~400 desenhos, p90 ~2000) só chegava à GPU na troca de alvo
de desenho, e a leitura chegava ~0,4 ms depois. Essa espera acontece com a trava exclusiva do cache de texturas
presa, e a thread principal e o rsx::thread ficam atrás dela. Quem lê é a pós-produção (MLAA) das SPUs, que percorre
o quadro inteiro várias vezes por quadro; o sinal de fim do passe sai quando o RSX interpreta a FIFO, antes de a GPU
executar, por isso leitura parcial ou adiada não é segura. Os picos de 10–27 ms da thread principal no início do
combate vêm de esperas pela mesma trava durante subidas longas de textura (próximo alvo), não da cópia da superfície.

**`PS3_RSX_SUBMIT_DRAWS=250` (ps3recomp 43f6b467; `=0` desliga).** Envia o buffer de comandos à GPU a cada 250
desenhos, para ela executar enquanto o RSX ainda grava o passe. Mesmos comandos, na mesma ordem, na mesma fila; o
envio no meio do passe é o mesmo que cada pedido de leitura já fazia. Mecanismo: espera da GPU −64%, espera do
rsx::thread pela trava −76%. 30 inicializações e 80 execuções de estabilidade em combate sem ocorrência. A/B v1.4
(16 pares ABBA por cenário, mesmo exe, chave 0 × 250): horda +0,90 q/s (38,64 → 39,53, t +2,01), p99 −1,09 ms
(t −2,34); Gaia/God +1,30 q/s (38,58 → 39,89, t +3,42), 1% low +0,93 (t +4,83), p99 −0,91 ms (t −3,51), quadros
≥ 50 ms 5,8 → 4,1 por rodada (t −3,72). Nenhuma margem de regressão passada. Integrado com padrão 250.

## Instruções antigas (outubro de 2026), mantidas como registro

> Não valem mais. As instruções atuais estão no [LEIA-ME](LEIA-ME.md).

### GOW3 Native: o God of War III inteiro, traduzido e compilado

`gow3_build.py` faz, no computador do usuário e sobre a cópia dele do jogo:

| Passo | O que faz |
|---|---|
| `elf` | Acha o EBOOT.ELF: `--elf`, o que o GOW3_Native_Analyzer já gerou (pasta `cache` dele) ou pede ao RPCS3 do usuário |
| `carregar` | `ppu_loader.py` do ps3recomp: funções (.opd), importações do firmware, segmentos, TOC |
| `traduzir` | `ppu_lifter.py --hle-stubs --chunks N`: todo o código PPU em C++ (as importações viram chamadas ao HLE do runtime) |
| `projeto` | Copia `templates/project` do ps3recomp e configura com CMake (Windows: clang-cl do Visual Studio + Ninja). Os programas SPU embutidos no EBOOT são achados e traduzidos pelo próprio modelo |
| `compilar` | Compila `GOW3Native.exe` |
| `rodar` | Roda o executável por `--segundos`, com a pasta do jogo como `/dev_bdvd`, e conta no log NIDs não implementados, chamadas indiretas sem destino, falhas de memória e flips de quadro |

Cada passo grava `logs/<passo>.log`; o andamento vai para `resumo.txt` e o estado para `estado.json`.
Um passo pode ser repetido sozinho: `--passos compilar,rodar`.

#### Pré-requisitos (Windows)

- Python 3.12 e Git
- Visual Studio 2022 Build Tools com "Desenvolvimento para desktop com C++" e "Ferramentas C++ do Clang":
  `winget install Microsoft.VisualStudio.2022.BuildTools --override "--quiet --wait --add Microsoft.VisualStudio.Workload.VCTools --add Microsoft.VisualStudio.Component.VC.Llvm.Clang --includeRecommended"`
- CMake e Ninja: `winget install Kitware.CMake Ninja-build.Ninja`
- O ps3recomp no commit de `native/PS3RECOMP_COMMIT.txt`, com `native/ps3recomp-elfv1.patch`
- 16 GB de memória ou mais (menos memória: aumente `--arquivos`)

#### Uso

```powershell
python native\game\gow3_build.py --jogo "I:\Games\PS3\...\God.Of.War.3.PS3" --ps3recomp I:\GOW3_Native\ps3recomp --trabalho I:\GOW3_Native\trabalho
```

#### SPUs (programas embutidos e policy module)

O modelo do ps3recomp exige cobertura completa dos SPUs, e dois casos do God of War III pedem passos à
parte. Por isso a SPU_DIR é montada fora do CMake e passada com `--spu-dir`. Requer
`native/ps3recomp-gow3.patch` aplicado ao ps3recomp, além do `ps3recomp-elfv1.patch`.

**Patches do ps3recomp (base 4e8f3ca8, v0.18.0):** `ps3recomp-gow3.patch` (runtime, executor Wws, SPURS, GCM) e, para a
ponte do RSX do RPCS3, `ps3recomp-gpu-1.patch` (`gpu/rsx/Emu`) e `ps3recomp-gpu-2.patch` (o resto de `gpu/`; código do
ps3kit de Arnaldo Lima, **GPL-2.0**: um exe com a ponte fica sob GPL-2.0). Aplicar os três, nessa ordem, numa cópia
limpa (`git checkout 4e8f3ca8`, `git apply ...`), clonar as duas dependências da ponte (o patch só registra os
commits): `github.com/KhronosGroup/glslang` em `gpu/third_party/glslang`, commit f0bd0257c308, e
`github.com/asmjit/asmjit` em `gpu/third_party/asmjit`, commit 416f7356967c; compilar `gpu/` com MSVC
(veja `gpu/README.md`) e passar a pasta ao `gow3_build.py --rsx-rpcs3 <pasta>`.

**Renderizador:** com a ponte no build, **o RSX do RPCS3 é o padrão desde 13/11** (imagem completa, ~12-16 quadros
reais/s na luta). Para voltar ao renderizador anterior (live draw D3D12), rode com **`PS3_RSX=live`** (no
`GOW3Native.env` ou no ambiente; qualquer valor diferente de `rpcs3` serve). Um build sem `--rsx-rpcs3` usa sempre o
live draw. O executor Wws fica ligado nos dois (`GOW3_WWS_EXEC=0` o desliga). Validação da troca (13/11): sem variáveis, ponte
ativa, título da janela com o FPS dos flips reais (igual ao `[fps]` do log), janela sem foco com `PS3_JANELA_FUNDO`,
0 travadas em 12 inicializações de 55 s, executor com 0 divergências; `PS3_RSX=live` liga o live draw (testado).

1. Programas SPU embutidos (8). O Edge Zlib (`spu_83b0bc05…`) tem texto de assert depois do código, a
   partir de LS 0xAA80, e por isso recebe `--code-end`:
   ```powershell
   python ps3recomp\tools\build_spu_workloads.py --input <trabalho>\EBOOT.ELF --lifted <trabalho>\spu --out <trabalho>\spu\spu_workloads.c --constructor --code-end spu_83b0bc054de1b6ecba6f7dfa763ea2f2bcf2535183c567607bedbeeeb037ed9a=0xAA80
   ```
2. O policy module "Wws_Job" é um binário SPU cru, de 12.032 bytes em 0x49FF80, carregado em LS 0xA00.
   O runtime o procura pela impressão FNV-1a-64, que é conferida aqui:
   ```powershell
   python native\game\lift_pm.py <trabalho>\EBOOT.ELF --ps3recomp ps3recomp --ea 0x49FF80 --size 12032 --fp 0x7AE3FE49074DF128 --name pm_wwsjob --out <trabalho>\spu_pm
   python native\game\monta_spu_dir.py --programas <trabalho>\spu --pms <trabalho>\spu_pm --out <trabalho>\spu_dir
   python native\game\gow3_build.py ... --spu-dir <trabalho>\spu_dir
   ```

O `ps3recomp-gow3.patch` também traz `cellSpursCreateTaskset2` e `_cellSpursTasksetAttribute2Initialize`
(NIDs 0x4A6465E3 e 0xC2ACDF43), que o jogo chama três vezes cada durante a inicialização.

O runtime guarda `/dev_hdd1` em `<pasta do jogo>\cache`. Um cache FIOS incompleto, deixado por uma
execução interrompida, faz o jogo reabrir `cache.idx` sem parar. Para começar limpo, tire essa pasta
dali (ela não faz parte do jogo).


#### LLE seletivo da libsre (LFQueue)

O ps3recomp não tem `_cellSpursLFQueuePushBody`, e o caminho ANY2ANY do CellSyncLFQueue
(`GetPushPointer2`/`CompletePushPointer2`) também não existe no RPCS3, que roda a libsre original. O
consumidor é o código SPU do jogo, então a fila tem de ser exatamente a da Sony. A libsre do firmware do
usuário é recompilada e só a LFQueue é ligada a ela; o resto do SPURS continua no HLE.

```powershell
# 1. o RPCS3 do usuário converte uma cópia de dev_flash\sys\external\libsre.sprx (gera libsre.prx)
# 2. relocar em 0x30000000 e recompilar
python ps3recomp\tools\lift_prx.py libsre.prx --base 0x30000000 --output <trabalho>\firmware\libsre_lle
#    (converter libsre_imports.json para a lista [{library,nid,stub}] de --hle-stubs)
python ps3recomp\tools\ppu_lifter.py <lle>\libsre_image.bin --raw --base 0x30000000 --toc 0x30039AB0 --functions <lle>\libsre_functions.json --hle-stubs <lle>\libsre_hle_stubs.json --symbol-prefix libsre_ --single-file --header-name libsre_recomp.h --source-name libsre_recomp.cpp --output <lle>\lifted
# 3. compilar com a libsre
python native\game\gow3_build.py ... --spu-dir <trabalho>\spu_dir --lle-libsre <lle>
```

`gow3_libsre_lle.cpp` carrega a imagem relocada de `libsre_image.bin`, ao lado do `.exe`, sem embuti-la
no executável. Ele liga `_cellSpursLFQueueInitialize`, `_cellSpursLFQueuePushBody` e
`_cellSpursLFQueuePopBody` à libsre real e troca só a função de sinal da fila (libsre 0x300127CC). Essa
função procura o taskset nas estruturas internas do SPURS da libsre, que aqui não existem; a versão
nossa entrega o sinal pelo runtime (`spurs_taskset_find` + `spu_taskset_signal_task`). Nada derivado do
firmware vai para o repositório.

#### Save

O jogo lê ``BCES00510-USERDATA`` em ``<trabalho>/gamedata/dev_hdd0/home/00000001/savedata/`` (o passo rodar usa
``<trabalho>`` como pasta atual). Sem ele o boot segue o caminho de "primeira vez". O save é do usuário e fica
só no PC dele: copiar do RPCS3 (``dev_hdd0/home/00000001/savedata/BCES00510-USERDATA``).

#### O que esperar

O ps3recomp traduz e compila o jogo; fazê-lo rodar é o trabalho que vem depois (como no God of War:
Ascension, que levou cerca de 8 dias do EBOOT ao primeiro nível). A primeira execução deve parar em
alguma biblioteca do firmware ainda não implementada ou num comportamento do runtime; o resumo do
passo `rodar` mostra onde. Isso é o começo, não o fim.

Nada do que é gerado (código traduzido, executável, logs com endereços do jogo) deve ir para o GitHub:
a guarda do repositório (`native/tools/check_no_game_data.py`) bloqueia.
