# native: a recompilação nativa do God of War III

Esta pasta contém todo o trabalho de recompilação estática do God of War III (PS3, BCES00510) para
Windows x64, sobre o [ps3recomp](https://github.com/sp00nznet/ps3recomp). A visão geral, o estado atual
e os créditos estão no [README principal](../README.md).

## Conteúdo

| Pasta ou arquivo | O que é | Documentação |
|---|---|---|
| [`game/`](game/) | O jogo inteiro: `gow3_build.py` (traduz, monta, compila e roda), integração do GOW3 com o runtime, executor Wws (`gow3_wws_exec.c`), ponte do RSX (`gow3_rsx_rpcs3.cpp`), LLE seletivo da libsre e diagnósticos | [LEIA-ME](game/LEIA-ME.md) (instalação e uso) e [HISTORICO](game/HISTORICO.md) |
| [`analyzer/`](analyzer/) | GOW3_Native_Analyzer: identifica o EBOOT, gera o EBOOT.ELF pelo RPCS3 do usuário, analisa o código e compara funções traduzidas com o PowerPC original, com estados sintéticos e reais | [README](analyzer/README.md) |
| [`ppu_diff/`](ppu_diff/) | Corpus sintético em C compilado para PowerPC, rodado no QEMU e comparado com a tradução do ps3recomp (97/97 casos idênticos) | — |
| [`tools/`](tools/) | Ferramentas de análise e preparação (imports, PRX, mapas, patches do RPCS3, sementes dos jobs, sondas pelo GDB do RPCS3) e a guarda contra dados do jogo | — |
| [`docs/`](docs/) | [Estado atual](docs/ESTADO_ATUAL.md), [arquitetura](docs/ARQUITETURA.md), [medições](docs/MEDICOES.md), [validação](docs/VALIDACAO.md), [reprodutibilidade](docs/REPRODUTIBILIDADE.md), [origem dos componentes](docs/ORIGEM_COMPONENTES.md) e estudos datados, que conservam as medidas da época: [auditoria do ps3recomp](docs/AUDITORIA_PS3RECOMP.md), [pesquisa do ecossistema](docs/PESQUISA_ECOSSISTEMA.md), [comparação com o ps3kit](docs/PS3KIT_COMPARACAO.md), [ideias do Longshot](docs/IDEIAS_LONGSHOT.md) | — |
| `PS3RECOMP_COMMIT.txt` | Commit fixado do ps3recomp (v0.18.0, `4e8f3ca8`) | — |
| `ps3recomp-gow3.patch` | Runtime, SPURS, executor Wws, GCM, tradutores e ferramentas | [LEIA-ME](game/LEIA-ME.md) |
| `ps3recomp-gpu-1.patch`, `ps3recomp-gpu-2.patch` | A ponte do RSX do RPCS3 (GPL-2.0): `gpu/rsx`, `gpu/Emu` e o resto de `gpu/` | [ORIGEM_COMPONENTES](docs/ORIGEM_COMPONENTES.md) |
| `ps3recomp-experimental-vperm-sse.patch` | Experimental, **não** aplicado no build: `vperm` do VMX por PSHUFB (aplicar por cima dos três patches acima). Mesmos bytes em 4 milhões de casos de teste, mas sem ganho medido no jogo em 11/12; guardado para referência | [HISTORICO](game/HISTORICO.md) |
| `ps3recomp-elfv1.patch` | `--toc` explícito para ELF. Já está contido nos três patches acima; só serve ao `ppu_diff` | — |

## Ordem de leitura

1. [README principal](../README.md): o que é o projeto.
2. [docs/ESTADO_ATUAL.md](docs/ESTADO_ATUAL.md): onde estamos.
3. [game/LEIA-ME.md](game/LEIA-ME.md): instalar e rodar.
4. [docs/ARQUITETURA.md](docs/ARQUITETURA.md): como funciona.
5. [docs/MEDICOES.md](docs/MEDICOES.md): como medimos e decidimos.
6. [docs/VALIDACAO.md](docs/VALIDACAO.md): o que foi testado e o que falta.
7. [docs/REPRODUTIBILIDADE.md](docs/REPRODUTIBILIDADE.md): o que uma instalação nova alcança.
8. [game/HISTORICO.md](game/HISTORICO.md): o diário.
9. [docs/ORIGEM_COMPONENTES.md](docs/ORIGEM_COMPONENTES.md): código de terceiros e licenças.

## Regras

- Nenhum arquivo do jogo, firmware, chave ou código gerado a partir do jogo entra no repositório.
  A guarda `tools/check_no_game_data.py` (workflow `guard.yml`) roda em todo envio.
- O EBOOT cifrado é convertido pelo RPCS3 do próprio usuário. O projeto não decifra SELF de varejo e
  não contém chaves.
- O RPCS3 é referência de comportamento e, pela ponte, o renderizador. O código do jogo roda
  recompilado.
- Compilar não é funcionar: cada mudança é conferida (reprodução de jobs, modo de conferência, A/B no
  jogo) antes de entrar no padrão.
