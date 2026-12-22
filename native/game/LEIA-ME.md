# GOW3 nativo: instalação e uso

Como compilar e rodar o God of War III recompilado, a partir deste repositório e da sua própria cópia do jogo
(BCES00510, versão 01.00).

- O estado atual: [ESTADO_ATUAL](../docs/ESTADO_ATUAL.md).
- O que esta instalação alcança e o que ainda depende de dados locais: [REPRODUTIBILIDADE](../docs/REPRODUTIBILIDADE.md).
- Como o sistema funciona: [ARQUITETURA](../docs/ARQUITETURA.md).
- O diário do projeto: [HISTORICO](HISTORICO.md). Origem e licença dos componentes de terceiros:
  [ORIGEM_COMPONENTES](../docs/ORIGEM_COMPONENTES.md).

## O que esperar

O projeto ainda é de desenvolvimento. No último teste de instalação limpa (02/12/2026, na máquina de
desenvolvimento, com o protocolo de medida daquela data), a receita mínima compilou, abriu, mostrou a abertura e o
menu e rodou a fase inicial a ~1,9 quadros reais por segundo; com os passos de geração da seção 2.7, a ~19. Isso não
é medição atual, não é garantia para outro PC e não se compara com os números atuais do desenvolvimento. Parte do que
o desenvolvimento usa ainda não tem gerador.

## 1. Pré-requisitos (Windows)

- Python 3.12 e Git.
- Visual Studio 2022 Build Tools, com "Desenvolvimento para desktop com C++" e "Ferramentas C++ do Clang":
  `winget install Microsoft.VisualStudio.2022.BuildTools --override "--quiet --wait --add Microsoft.VisualStudio.Workload.VCTools --add Microsoft.VisualStudio.Component.VC.Llvm.Clang --includeRecommended"`
- CMake e Ninja: `winget install Kitware.CMake Ninja-build.Ninja`.
- Vulkan SDK, para a ponte do RSX. Testado com o 1.4.363.0.
- FFmpeg LGPL compartilhado (DLLs), para os vídeos: `--ffmpeg <pasta com include/ e bin/>`.
- 16 GB de memória ou mais. Com menos, aumente `--arquivos`.
- O RPCS3 do usuário, para gerar o EBOOT.ELF e converter a libsre do firmware dele.

Nos comandos abaixo: `<GOWPS3>` é a pasta deste repositório; `<trabalho>` é uma pasta de trabalho sua; `<jogo>` é a
pasta do jogo; `<RPCS3>` é a pasta do seu RPCS3; `<ffmpeg>` é a pasta do FFmpeg.

## 2. Receita mínima reproduzível

### 2.1 ps3recomp com os patches

Use um **checkout novo, numa pasta nova**. Base: ps3recomp 4e8f3ca8 (v0.18.0), o commit de
`native/PS3RECOMP_COMMIT.txt`. Os três patches já contêm o `ps3recomp-elfv1.patch`; não o aplique à parte.

```powershell
git clone https://github.com/sp00nznet/ps3recomp <trabalho>\ps3recomp
cd <trabalho>\ps3recomp
git checkout 4e8f3ca8
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gow3.patch    # runtime, SPURS, executor Wws, GCM, ferramentas
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gpu-1.patch   # gpu/rsx/Emu (RSX do RPCS3, GPL-2.0)
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gpu-2.patch   # o resto de gpu/ (ponte do ps3kit, GPL-2.0)
# dependências da ponte (os patches só registram os commits):
git clone https://github.com/KhronosGroup/glslang gpu\third_party\glslang
git -C gpu\third_party\glslang checkout f0bd0257c308
git clone https://github.com/asmjit/asmjit gpu\third_party\asmjit
git -C gpu\third_party\asmjit checkout 416f7356967c
```

- Se um patch falhar, não reaproveite a pasta: confira que não guardou nada seu nela, apague-a você mesmo e repita o
  clone numa pasta nova. Um `gpu/ps3rsx.cmake` deixado por uma tentativa anterior faz o `gpu-2` falhar.
  [corrigido em 11/12/2026: a versão anterior sugeria `git clean -fdx`, que apaga também arquivos locais ignorados.]
- Sem LF/CRLF uniformes, o `rsx_live_draw.c` pode diferir só no fim de linha. Isso não afeta a compilação.

### 2.2 A ponte do RSX (MSVC)

O código do RPCS3 não compila com clang-cl. Num prompt "x64 Native Tools", com o `VULKAN_SDK` definido:

```bat
cmake -S <trabalho>\ps3recomp\gpu -B <trabalho>\gpu-build -G Ninja -DCMAKE_C_COMPILER=cl -DCMAKE_CXX_COMPILER=cl -DCMAKE_BUILD_TYPE=Release
ninja -C <trabalho>\gpu-build ps3rsx_flip_smoke
```

**Toda mudança em `ps3recomp\gpu` exige compilar a ponte de novo:** o `gow3_build.py` liga a `ps3rsx.lib` pronta e
não percebe uma ponte velha.

### 2.3 EBOOT.ELF

O `gow3_build.py` acha o EBOOT.ELF sozinho: pelo `--elf`, pelo que o GOW3_Native_Analyzer já gerou (pasta `cache`
dele) ou pedindo ao seu RPCS3. O projeto não contém chaves; a conversão é feita pelo seu RPCS3.

### 2.4 SPUs

1. **Programas SPU embutidos (8).** O Edge Zlib tem texto de assert depois do código, por isso recebe `--code-end`:
   ```powershell
   python <trabalho>\ps3recomp\tools\build_spu_workloads.py --input <trabalho>\EBOOT.ELF --lifted <trabalho>\spu --out <trabalho>\spu\spu_workloads.c --constructor --code-end spu_83b0bc054de1b6ecba6f7dfa763ea2f2bcf2535183c567607bedbeeeb037ed9a=0xAA80
   ```
2. **Policy module "Wws_Job":** um binário SPU cru, de 12.032 bytes em 0x49FF80, carregado em LS 0xA00:
   ```powershell
   python <GOWPS3>\native\game\lift_pm.py <trabalho>\EBOOT.ELF --ps3recomp <trabalho>\ps3recomp --ea 0x49FF80 --size 12032 --fp 0x7AE3FE49074DF128 --name pm_wwsjob --out <trabalho>\spu_pm
   python <GOWPS3>\native\game\monta_spu_dir.py --programas <trabalho>\spu --pms <trabalho>\spu_pm --out <trabalho>\spu_dir
   ```
3. **Módulos de job Wws (24):**
   ```powershell
   python <trabalho>\ps3recomp\tools\lift_jobmods.py --engine-elf <trabalho>\EBOOT.ELF --base-zero --out <trabalho>\spu_jobs --register <trabalho>\spu_jobs\jobmods_register.c
   ```
   Ou pelo builder (17/12): `--passos jobs --spu-jobs <trabalho>\spu_jobs` com a pasta vazia faz a mesma tradução;
   depois de compilar, `--passos jobs` de novo roda o jogo por um roteiro fixo, grava `<trabalho>\jobs\cobertura.json`
   e retraduz com as sementes. Repita compilar + jobs; a cobertura ainda não converge (ver REPRODUTIBILIDADE.md).
   Com `GOW3_JOBS_ROTEIRO=horda` (22/12) a captura carrega o AUTOSAVE mais recente, que precisa ser de um ponto de
   combate, e só vale se o log mostrar o carregamento dele; ainda não foi testada no jogo.

### 2.5 libsre (LLE seletivo da LFQueue)

O ps3recomp não tem `_cellSpursLFQueuePushBody`, e o consumidor da fila é o código SPU do jogo. Por isso a libsre do
firmware do usuário é recompilada no PC dele, e só a LFQueue é ligada a ela. Sem a libsre, o título vira BLES00000 e o
jogo não passa da inicialização. Nada derivado do firmware vai para o repositório.

```powershell
# <lle> = <trabalho>\firmware\libsre_lle
# 1. o seu RPCS3 converte uma cópia da libsre (gera <trabalho>\firmware\rpcs3_conversao\libsre.prx)
copy <RPCS3>\dev_flash\sys\external\libsre.sprx <trabalho>\firmware\
python <GOWPS3>\native\tools\converte_sprx.py <trabalho>\firmware\libsre.sprx <RPCS3>\rpcs3.exe
# 2. imagem, funções e importações
python <trabalho>\ps3recomp\tools\lift_prx.py <trabalho>\firmware\rpcs3_conversao\libsre.prx --base 0x30000000 --output <lle>
# 3. as importações viram a lista [{library,nid,stub}] de --hle-stubs
python -c "import json,sys; d=json.load(open(sys.argv[1])); json.dump([{'library':l,'nid':n,'stub':s} for l,m in d.items() for n,s in m.items()], open(sys.argv[2],'w'))" <lle>\libsre_imports.json <lle>\libsre_hle_stubs.json
# 4. tradução
python <trabalho>\ps3recomp\tools\ppu_lifter.py <lle>\libsre_image.bin --raw --base 0x30000000 --toc 0x30039AB0 --functions <lle>\libsre_functions.json --hle-stubs <lle>\libsre_hle_stubs.json --symbol-prefix libsre_ --single-file --header-name libsre_recomp.h --source-name libsre_recomp.cpp --output <lle>\lifted
```

O `gow3_libsre_lle.cpp` carrega o `libsre_image.bin` de junto do `.exe`, sem embutir a imagem.

### 2.6 Compilar

```powershell
python <GOWPS3>\native\game\gow3_build.py --jogo "<jogo>" --ps3recomp <trabalho>\ps3recomp --trabalho <trabalho> --pular-videos --spu-jobs <trabalho>\spu_jobs --spu-dir <trabalho>\spu_dir --ffmpeg <ffmpeg> --rsx-rpcs3 <trabalho>\gpu-build
```

Para parar um build no meio: Ctrl+C, ou crie o arquivo `<trabalho>\CANCELAR`. Só a árvore de processos daquele build é
encerrada; a tradução e o executável anteriores continuam valendo. O executável de um build bem-sucedido é publicado em
`<trabalho>\saida` (com `manifesto.json` e o SHA-256); um build que falhou ou foi cancelado não publica nada.
`logs\execucoes.jsonl` registra cada etapa (entradas, saídas, resultado, motivo). Com `--retomar`, `carregar` e
`traduzir` são pulados quando as entradas e as saídas publicadas não mudaram; a compilação retoma pelo ninja.

O que o `gow3_build.py` faz, no seu computador e sobre a sua cópia do jogo:

| Passo | O que faz |
|---|---|
| `elf` | acha o EBOOT.ELF (2.3) |
| `carregar` | `ppu_loader.py` do ps3recomp: funções (.opd), importações do firmware, segmentos, TOC |
| `traduzir` | `ppu_lifter.py --hle-stubs --chunks N`: todo o código PPU em C++ (as importações viram chamadas ao HLE do runtime) |
| `projeto` | copia `templates/project` do ps3recomp e configura com CMake (clang-cl do Visual Studio + Ninja); só troca os `.cpp` que mudaram |
| `compilar` | compila `GOW3Native.exe` |
| `rodar` | roda o executável por `--segundos`, com a pasta do jogo como `/dev_bdvd`, e resume o log |

- O build acha `<trabalho>\firmware\libsre_lle` sozinho.
- `--pular-videos` aplica a uma cópia local do EBOOT o patch que deixa o X pular os vídeos, como no RPCS3.
- Cada passo grava `logs\<passo>.log` (o da execução anterior vira `<passo>.anterior.log`); o andamento vai para
  `resumo.txt` e o estado para `estado.json`. Um passo pode ser repetido sozinho: `--passos compilar,rodar`.

### 2.7 Gerar os dados locais recomendados

Estes passos rodam o jogo e geram, no seu PC, dados que não vão ao repositório.

1. **Sementes dos módulos de job** (sem elas, os jobs rodam quase todos no interpretador SPU):
   ```powershell
   python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos sementes --segundos-sementes 300
   ```
   O passo roda o jogo com `SPU_INTERP_PCLOG`, divide os pcs por módulo (`native/tools/jobmod_seeds.py`) e retraduz
   os módulos com `--module-funcs`. Quanto mais do jogo a execução passar (abertura, fase, combate), mais entradas;
   rodar de novo junta as novas às anteriores. As sementes ficam em `<trabalho>\seeds`.
2. **Executor nativo das listas EDGE:**
   ```powershell
   python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos executor
   ```
   Roda o jogo com o executor desligado e `SPU_WWSDUMP`, tira das execuções gravadas o estado estável
   (`native/tools/wws_gera_const.py`, que confere as regras simulando o executor) e grava
   `<trabalho>\wws_exec\gow3_wws_const.h`. O despejo (~400 MB) é apagado no fim.
   **Opcional (desde 17/12/2026): ModelServerPrep (wid 4).** O `gow3_wws_exec_b260.inc` só entra no build se
   `<trabalho>\wws_exec\gow3_wws_const_b260.h` existir (dados do gerenciador do jogo, gerados na sua máquina). Grave
   despejos só da wid 4 com ela no gerenciador traduzido, em momentos diferentes da fase (um despejo curto vê uma
   configuração só e o executor recusaria quase tudo; recusar é seguro: a execução volta ao gerenciador traduzido):
   ```powershell
   $env:GOW3_WWS_EXEC_WIDS="700"; $env:SPU_WWSDUMP="<trabalho>\logs\w4_a.bin,100,1500,10"
   python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos rodar --segundos 200
   python <GOWPS3>\native\tools\wws_gera_const_b260.py <trabalho>\logs\w4_a.bin,<trabalho>\logs\w4_b.bin <trabalho>\wws_exec\gow3_wws_const_b260.h
   ```
   (repita o `rodar` com outro início ou noutro trecho para o `w4_b.bin`; ~1 MB por execução gravada; limpe as
   duas variáveis depois). O gerador confere a lógica sobre as gravações e imprime "CONFERÊNCIA: entrada idêntica
   X/Y; fim idêntico X/Y": use o cabeçalho só se as duas contagens forem iguais ao total. Com ele, a wid 4 nativa
   liga por padrão; `GOW3_WWS_EXEC_WIDS=700` desliga.
3. **Recompilar:**
   ```powershell
   python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos projeto,compilar
   ```

Resultado observado em 02/12/2026, na máquina de desenvolvimento, com o protocolo daquela data: 1,88 q/s sem esses
passos; 18,55 com as sementes; 18,97 com sementes e executor (0 divergências do executor). Não é garantia para outro
PC.

### 2.8 Save

O jogo lê os saves em `<trabalho>\gamedata\dev_hdd0\home\00000001\savedata\`. Copie para lá os seus saves do RPCS3
(`BCES00510-USERDATA` e os `BCES00510-<data>`), mantendo as datas dos arquivos (`robocopy /COPY:DAT` ou `cp -p`). Sem
o `BCES00510-USERDATA`, o boot segue o caminho de "primeira vez". Os saves são seus e ficam só no seu PC.

### 2.9 Rodar

```powershell
python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos rodar --segundos <s>
```

**Use o `rodar`:** ele define padrões (`SPURS_MAXCONT_WID` e `SPURS_NSPUS`) que o executável sozinho não aplica.
Rodar o `GOW3Native.exe` direto, sem essas variáveis no ambiente ou no `GOW3Native.env`, dá menos desempenho: as
listas EDGE e RenderJobs voltam a uma SPU e a instância "Little" a uma. A lista está em "Ligado por padrão" no
[ESTADO_ATUAL](../docs/ESTADO_ATUAL.md).

## 3. Configuração completa de desenvolvimento

Passos opcionais, além da receita mínima. Cada ganho foi medido numa data, sobre a base de então; **os valores não se
somam** nem valem igual sobre a base de hoje.

| Passo | Ganho medido (data, sobre a base de então) | Gerador para o usuário |
|---|---|---|
| Fusão de laços SPU (`ciclos`) | ~+0,6 q/s (02/12/2026) | sim: `--passos ciclos --segundos-ciclos 300`, depois `projeto,compilar`. Precisa de `--ppu-reg-locais`/`--spu-jobs` como o build normal; jogue durante a execução (combate), pois as contagens vêm do que rodar |
| PGO do runtime | ~+1,1 q/s (07/12/2026, 16 pares) | sim: ver abaixo |
| `--spu-pic` (módulo da BatchJobList) | +2,2 a +3,1 q/s (04/12/2026) | **não**: a especificação ainda é feita à mão |
| `--ppu-reg-locais` | ~+0,5 q/s (26/11/2026, 58 funções); 337 funções desde 07/12, medido junto com outra mudança | **não**: a lista vem de perfis feitos aqui |
| Ganchos EDGE nativos (`edge_nativo`) | +1,49 q/s só o skinning (08/12/2026) | **não**: locais, não publicados |

**PGO do runtime:**
1. compile com `--runtime-pgo gerar`;
2. rode ~310 s jogando a fase, com `GOW3_PGO=170,290` e `LLVM_PROFILE_FILE=<trabalho>\pgo_rt\rt-%p.profraw`;
3. junte: `llvm-profdata merge -o <trabalho>\pgo_rt\rt.profdata <trabalho>\pgo_rt\*.profraw`;
4. recompile com `--runtime-pgo <trabalho>\pgo_rt\rt.profdata`.

## 4. Saves no jogo

Validado em 18/11/2026 com cópias dos saves do RPCS3:

- O GOW3 pede a lista por data de modificação, decrescente, com o foco no topo. O primeiro item é o
  `BCES00510-AUTOSAVE`, que o jogo atualiza a cada checkpoint ("(Guardar Automaticamente) <área>").
- **Carregar** mostra essa lista para o jogador escolher. O runtime não desenha o diálogo do sistema; vale o foco
  inicial pedido pelo jogo (o autosave). `PS3_SAVEDATA_ESCOLHA=<diretório, sufixo da data ou índice>` simula outra
  escolha nos testes; não substitui a escolha pela interface.
- **Morrer e "Reiniciar a partir do último ponto de verificação"** volta ao checkpoint sem ler arquivo (o jogo o
  guarda na memória).
- **Salvar manualmente** é no ponto de save (R1), como no console: cria `BCES00510-AAMMDDhhmmss`.
- O log mostra a lista ordenada, o foco, o diretório carregado (`LOAD dir=`) e o atualizado (`SAVE dir=`).

**Cache:** o runtime guarda `/dev_hdd1` em `<jogo>\cache`. Um cache FIOS incompleto, deixado por uma execução
interrompida, faz o jogo reabrir `cache.idx` sem parar. Para começar limpo, tire essa pasta dali.

## 5. Atualizar

1. `git pull` no GOWPS3.
2. Se os patches mudaram, faça um checkout novo do ps3recomp numa pasta nova e aplique-os (2.1).
3. Se `gpu\` mudou, compile a ponte de novo (2.2).
4. `--passos projeto,compilar`. O build é incremental: só os `.cpp` que mudaram são recompilados (`--do-zero`
   recompila tudo).
5. Se mudou o tradutor SPU ou os módulos de job, repita a seção 2.7.

## 6. Variáveis úteis

### Execução

| Variável | Efeito |
|---|---|
| `PS3_RSX=live` | live draw D3D12 no lugar da ponte |
| `PS3_JANELA_FUNDO=1` | a janela não toma o foco; use em medidas |
| `PS3_SHADER_CACHE=<pasta>` | cache de shaders em disco, com pré-carga |
| `GOW3_PPU_PRIO` | prioridade da thread principal do PPU (padrão: acima do normal) |
| `GOW3_WWS_EXEC=0` | desliga o executor Wws próprio |
| `GOW3_WWS_EXEC_WIDS=<hex>` | máscara das wids com executor nativo (padrão `710` com as constantes da wid 4, senão `700`) |
| `GOW3_WWS_EXEC_STATS=<s>` | estatísticas do executor a cada s segundos |

### Medida

Os cenários, o protocolo e os critérios estão em [MEDICOES](../docs/MEDICOES.md). Para rodar uma medida:

- Inicie pelo `rodar` (2.9), com `PS3_JANELA_FUNDO=1`.
- **Quadros reais:** use os flips do GCM (`[flip]`; `GCM_FLIPCOUNT=2` dá `[flipus]`, com o horário de cada flip) ou o
  título da janela com a ponte. O `[fps]` antigo do live draw contava cada quadro duas vezes.
- **Velocidade do EDGE:** `SPURS_PM_STATS=10` mais o resumo `us/job(60s)`.
- **Exatidão de uma mudança no tradutor:** grave os jobs com `SPU_JOBCAP`; reproduza com
  `SPU_JOBREPLAY=<captura>,3,0,512` e `SPU_JOBREPLAY_CODE=<ea:tam:...>`; compare os DMAs gravados (devem ser iguais)
  antes de qualquer A/B no jogo.
- **Mudanças de uma lista que não é EDGE** (por exemplo a fusão da folha, na lista 4): meça em ms de SPU por quadro
  por lista. O `us/job` das EDGE não as vê.
- Os roteiros de benchmark (saves congelados, guia de botões, A/B alternado) ficam fora do repositório.

### Diagnóstico

Quatro diagnósticos baratos vêm ligados por padrão desde 17/11/2026: `PS3_RSX_FIFO_DIAG=1`,
`GOW3_FLAGWATCH=70038CEC`, `SPU_FLAGGUARD=70038CEC` e `GOW3_STALL=20`. `GOW3_DIAG=0` desliga os quatro. Uma variável
definida no ambiente ou no `.env` prevalece sobre o padrão. O custo foi medido num A/B de 6+6 cenas: us/job(60s)
−0,22% (EP 0,34), sem diferença detectável nas condições testadas. Os demais diagnósticos começam desligados.

| Variável | O que mostra |
|---|---|
| `PS3_RSX_FIFO_DIAG=1` | no erro de FIFO: os últimos 64 cabeçalhos, os últimos 32 saltos do get e a memória na origem e no destino |
| `GOW3_STALL=<s>` | quando o jogo para: dump do SPURS, do flag e das listas |
| `SPU_FLAGGUARD=<ea>`, `GOW3_FLAGWATCH=<ea>` | escritas de SPU e do RSX numa palavra (ex.: o flag do RsxSync, 0x70038CEC) |
| `SPURS_FLAG_DBG=1` | cada mudança do workload flag |
| `SPURS_PM_TRACE=1` | cada execução de policy module |
| `SPU_SIG_TRACE_TS=<taskset>` | cada despertar de tarefa |
| `SPU_ATOM_EA=<ea>` | atômicos SPU numa linha |
| `GOW3_FIND=<valores>` | onde um u32 aparece na memória |
| `GOW3_DUMP=<ea:len>` | despejo de uma faixa de memória |
| `GOW3_PROF=<...>` | perfil por amostragem (use o exe e o `.map` do mesmo build) |

## 7. Solução de problemas

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| `--passos compilar` termina em "PAROU" | o exe ainda está aberto | feche o exe e repita |
| Um patch não aplica | pasta do ps3recomp reaproveitada | checkout novo numa pasta nova (2.1) |
| O título vira BLES00000 e o jogo não passa da inicialização | libsre ausente | refaça 2.5 |
| O jogo reabre `cache.idx` sem parar | cache FIOS incompleto | tire a pasta `<jogo>\cache` |
| ~1–2 quadros por segundo | faltam os dados locais | rode 2.7 |
| Pouco desempenho rodando o exe direto | faltam as variáveis do `rodar` | use `--passos rodar` (2.9) |
| A imagem não muda depois de alterar `gpu\` | ponte velha | compile a ponte de novo (2.2) |
| O boot segue o caminho de "primeira vez" | sem save | copie o `BCES00510-USERDATA` (2.8) |
| O Kratos morre em testes longos sem comando ("Estás morto") | é o jogo | — |

Problemas abertos do projeto, com taxa e estado: [ESTADO_ATUAL](../docs/ESTADO_ATUAL.md).

Nada do que é gerado (código traduzido, executável, logs com endereços do jogo) deve ir para o GitHub. A guarda
`native/tools/check_no_game_data.py` bloqueia.
