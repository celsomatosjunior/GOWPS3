# GOW3 nativo: instalação e uso

Como compilar e rodar o God of War III recompilado, a partir deste repositório e da sua própria cópia do jogo
(BCES00510, versão 01.00).

- O estado atual: [ESTADO_ATUAL](../docs/ESTADO_ATUAL.md).
- O que esta instalação alcança e o que ainda depende de dados locais: [REPRODUTIBILIDADE](../docs/REPRODUTIBILIDADE.md).
- Como o sistema funciona: [ARQUITETURA](../docs/ARQUITETURA.md).
- O diário, com as instruções antigas preservadas: [HISTORICO](HISTORICO.md).

## O que esperar

O projeto ainda é de desenvolvimento. Nos testes de instalação limpa feitos na máquina de desenvolvimento (18/11 e
02/12/2026), a **receita mínima** compilou e o jogo rodou boot, menu, Novo Jogo, a fase inicial e o autosave; com os
passos de geração da seção 2.7, chegou a ~19 quadros reais por segundo (02/12). Isso não é garantia para outro PC e
não se compara com os números atuais do desenvolvimento. Parte do que o desenvolvimento usa ainda não tem gerador.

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
pasta do jogo (a que contém `PS3_GAME`); `<RPCS3>` é a pasta do seu RPCS3; `<ffmpeg>` é a pasta do FFmpeg.

## 2. Receita mínima reproduzível

### 2.1 ps3recomp com os patches

Use um **checkout novo, numa pasta nova**. Base: ps3recomp 4e8f3ca8 (v0.18.0), o commit de
`native/PS3RECOMP_COMMIT.txt`. Os três patches já contêm o `ps3recomp-elfv1.patch`; não o aplique à parte.

```powershell
git clone https://github.com/sp00nznet/ps3recomp <trabalho>\ps3recomp
cd <trabalho>\ps3recomp
git checkout 4e8f3ca8
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gow3.patch    # runtime, SPURS, executor Wws, GCM, ferramentas
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gpu-1.patch   # gpu/rsx e gpu/Emu (RSX do RPCS3, GPL-2.0)
git apply --whitespace=nowarn <GOWPS3>\native\ps3recomp-gpu-2.patch   # o resto de gpu/ (ponte do ps3kit, GPL-2.0)
git clone https://github.com/KhronosGroup/glslang gpu\third_party\glslang
git -C gpu\third_party\glslang checkout f0bd0257c308
git clone https://github.com/asmjit/asmjit gpu\third_party\asmjit
git -C gpu\third_party\asmjit checkout 416f7356967c
```

- Se um patch não aplicar, não reaproveite a pasta: confira que não guardou nada seu nela, apague-a e repita o
  clone. Um `gpu/ps3rsx.cmake` deixado por uma tentativa anterior faz o `gpu-2` falhar.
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

O primeiro passo do `gow3_build.py` acha o EBOOT.ELF: pelo `--elf`, pelo que o GOW3_Native_Analyzer já gerou (pasta
`cache` dele) ou pedindo ao seu RPCS3. Ele deixa uma cópia em `<trabalho>\EBOOT.ELF`, usada pelos passos dos SPUs. O
projeto não contém chaves; a conversão é feita pelo seu RPCS3.

```powershell
python <GOWPS3>\native\game\gow3_build.py --jogo "<jogo>" --ps3recomp <trabalho>\ps3recomp --trabalho <trabalho> --passos elf
```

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

### 2.5 libsre (LLE seletivo da LFQueue)

O ps3recomp não tem `_cellSpursLFQueuePushBody`, e o consumidor da fila é o código SPU do jogo. Por isso a libsre do
firmware do usuário é recompilada no PC dele, e só a LFQueue é ligada a ela. Sem a libsre, o título vira BLES00000 e
o jogo não passa da inicialização. Nada derivado do firmware vai para o repositório.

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

- O build acha `<trabalho>\firmware\libsre_lle` sozinho.
- `--pular-videos` aplica a uma cópia local do EBOOT o patch que deixa o X pular os vídeos, como no RPCS3.
- Cada passo grava `logs\<passo>.log`; o andamento vai para `resumo.txt` e o estado para `estado.json`. Um passo pode
  ser repetido sozinho: `--passos compilar,rodar`.
- O build é incremental: o passo `projeto` troca só os `.cpp` cujo conteúdo mudou, e o ninja recompila só esses.

### 2.7 Gerar os dados locais recomendados

Estes passos rodam o jogo e geram, no seu PC, dados que não vão ao repositório. Nos comandos, `<mesmas opções>` são
as opções da seção 2.6.

1. **Sementes dos módulos de job** (sem elas, os jobs rodam quase todos no interpretador):

   ```powershell
   python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos sementes --segundos-sementes 300
   ```

   Quanto mais do jogo a execução passar (abertura, fase, combate), mais entradas; rodar de novo junta as novas às
   anteriores. As sementes ficam em `<trabalho>\seeds`.

2. **Executor nativo das listas EDGE:**

   ```powershell
   python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos executor
   ```

   Grava `<trabalho>\wws_exec\gow3_wws_const.h`. O despejo usado (~400 MB) é apagado no fim.

3. **Recompilar:**

   ```powershell
   python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos projeto,compilar
   ```

Resultado observado em 02/12/2026, na máquina de desenvolvimento: ~1,9 q/s sem esses passos; ~18,6 com as sementes;
~19,0 com sementes e executor (0 divergências do executor). Não é garantia para outro PC.

### 2.8 Saves

O jogo lê os saves em `<trabalho>\gamedata\dev_hdd0\home\00000001\savedata\`. Copie para lá os seus saves do RPCS3
(`BCES00510-USERDATA` e os `BCES00510-<data>`), mantendo as datas dos arquivos (`robocopy /COPY:DAT`). Sem o
`BCES00510-USERDATA`, o boot segue o caminho de "primeira vez". Os saves são seus e ficam só no seu PC.

### 2.9 Rodar

```powershell
python <GOWPS3>\native\game\gow3_build.py <mesmas opções> --passos rodar --segundos <s>
```

**Use o `rodar`.** Ele define, antes de abrir o jogo, variáveis que o executável sozinho não aplica: a contenção das
listas SPURS, a instância "Little" com 2 SPUs, o arredondamento e os denormais como o SPU, o DMA do MLAA e outras (a
lista está em [ESTADO_ATUAL §5](../docs/ESTADO_ATUAL.md#5-ligado-por-padrão)). Rodar o `GOW3Native.exe` direto, sem
elas, dá outro comportamento e menos desempenho; num build com `--spu-rz`, sem `SPU_RZ=1`, estouros de ponto
flutuante viram Inf/NaN.

## 3. Configuração completa de desenvolvimento

Passos opcionais, além da receita mínima. Cada ganho foi medido numa data, sobre a base de então: **os valores não se
somam** e não valem igual sobre a base de hoje.

| Passo | Ganho medido (data, base da época) | Gerador para o usuário |
|---|---|---|
| Fusão de laços SPU (`ciclos`) | ~+0,6 q/s (02/12) | sim: `--passos ciclos --segundos-ciclos 300`, depois `projeto,compilar` |
| PGO do runtime | ~+1,1 q/s (07/12) | sim: ver abaixo |
| `--spu-pic` (módulo da BatchJobList) | +2,2 a +3,1 q/s (04/12) | **não**: a especificação ainda é feita à mão |
| `--ppu-reg-locais` | ~+0,5 q/s (26/11, 58 funções); 337 funções desde 07/12, medido junto com outra mudança | **não**: a lista vem de perfis feitos na máquina de desenvolvimento |
| Ganchos EDGE nativos (`edge_nativo`) | +1,49 q/s só o skinning (08/12) | **não**: locais, não publicados |

**Fusão de laços:** o passo `ciclos` (precisa de `--ppu-reg-locais`/`--spu-jobs`, como o build normal) instrumenta
os saltos entre as funções dos módulos de job, compila, roda o jogo e grava `<trabalho>\ciclos\ciclos.txt`. O
`projeto` seguinte usa esse arquivo sozinho e regrava as fontes sem a instrumentação. Jogue durante a execução: as
contagens vêm do que rodar.

**PGO do runtime:**
1. compile com `--runtime-pgo gerar`;
2. rode ~310 s jogando a fase, com `GOW3_PGO=170,290` e `LLVM_PROFILE_FILE=<trabalho>\pgo_rt\rt-%p.profraw`;
3. junte: `llvm-profdata merge -o <trabalho>\pgo_rt\rt.profdata <trabalho>\pgo_rt\*.profraw`;
4. recompile com `--runtime-pgo <trabalho>\pgo_rt\rt.profdata`.

## 4. Saves no jogo

Validado em 18/11/2026 com cópias dos saves do RPCS3:
- O GOW3 pede a lista por data de modificação, decrescente, com o foco no topo. O primeiro item é o
  `BCES00510-AUTOSAVE`, que o jogo atualiza a cada checkpoint ("(Guardar Automaticamente) <área>").
- **Carregar** mostra essa lista. O runtime não desenha o diálogo do sistema; vale o foco inicial pedido pelo jogo (o
  autosave). `PS3_SAVEDATA_ESCOLHA=<diretório, sufixo da data ou índice>` simula outra escolha nos testes; não
  substitui a escolha pela interface.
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
4. `--passos projeto,compilar`.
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
| `GOW3_WWS_EXEC_STATS=<s>` | estatísticas do executor a cada s segundos |

### Diagnóstico

Quatro diagnósticos baratos vêm ligados por padrão desde 17/11: `PS3_RSX_FIFO_DIAG=1`, `GOW3_FLAGWATCH=70038CEC`,
`SPU_FLAGGUARD=70038CEC` e `GOW3_STALL=20`. `GOW3_DIAG=0` desliga os quatro. Uma variável definida no ambiente ou no
`.env` prevalece sobre o padrão. O custo foi medido num A/B de 6+6 cenas e ficou dentro do ruído.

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
| `GOW3_PROF=<início>,<segundos>` | perfil por amostragem (use o exe e o `.map` do mesmo build) |

Como medir desempenho: [MEDICOES](../docs/MEDICOES.md). Os roteiros de medida usados no desenvolvimento ficam fora do
repositório, porque citam endereços de memória do jogo.

## 7. Solução de problemas

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| `--passos compilar` termina em "PAROU" | o exe ainda está aberto | feche o exe e repita |
| Um patch não aplica | pasta do ps3recomp reaproveitada | checkout novo numa pasta nova (2.1) |
| O título vira BLES00000 e o jogo não passa da inicialização | libsre ausente | refaça 2.5 |
| O jogo reabre `cache.idx` sem parar | cache FIOS incompleto | tire a pasta `<jogo>\cache` |
| ~1–2 quadros por segundo | faltam os dados locais | rode 2.7 |
| Pouco desempenho ou imagem errada rodando o exe direto | faltam as variáveis do `rodar` | use `--passos rodar` (2.9) |
| A imagem não muda depois de alterar `gpu\` | ponte velha | compile a ponte de novo (2.2) |
| O boot segue o caminho de "primeira vez" | sem save | copie o `BCES00510-USERDATA` (2.8) |

Nada do que é gerado (código traduzido, executável, logs com endereços do jogo) deve ir para o GitHub. A guarda
`native/tools/check_no_game_data.py` bloqueia.
