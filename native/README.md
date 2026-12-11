# native: a recompilação nativa do God of War III

Tudo da recompilação estática do God of War III (PS3, BCES00510) para Windows x64, sobre o
[ps3recomp](https://github.com/sp00nznet/ps3recomp). A visão geral está no [README principal](../README.md).

## Ordem de leitura

1. [README principal](../README.md): o que é o projeto.
2. [docs/ESTADO_ATUAL.md](docs/ESTADO_ATUAL.md): onde estamos, com números.
3. [game/LEIA-ME.md](game/LEIA-ME.md): instalar e rodar.
4. [docs/REPRODUTIBILIDADE.md](docs/REPRODUTIBILIDADE.md): o que uma instalação nova alcança e o que falta.
5. [docs/ARQUITETURA.md](docs/ARQUITETURA.md): como funciona.
6. [docs/MEDICOES.md](docs/MEDICOES.md) e [docs/VALIDACAO.md](docs/VALIDACAO.md): como medimos e o que foi testado.
7. [game/HISTORICO.md](game/HISTORICO.md): o diário.
8. [docs/ORIGEM_COMPONENTES.md](docs/ORIGEM_COMPONENTES.md): código de terceiros e licenças.

## Conteúdo

| Pasta ou arquivo | O que é |
|---|---|
| [`game/`](game/) | `gow3_build.py` (traduz, monta, compila, gera dados locais e roda), integração com o runtime, executor Wws (`gow3_wws_exec.c`), ponte do RSX (`gow3_rsx_rpcs3.cpp`), LLE da libsre e diagnósticos |
| [`analyzer/`](analyzer/) | GOW3_Native_Analyzer: identifica o EBOOT, gera o EBOOT.ELF pelo RPCS3 do usuário e compara funções traduzidas com o PowerPC original, com estados sintéticos e reais ([README](analyzer/README.md)) |
| [`ppu_diff/`](ppu_diff/) | corpus sintético em C compilado para PowerPC, rodado no QEMU e comparado com a tradução do ps3recomp (97/97 casos idênticos) |
| [`tools/`](tools/) | ferramentas de análise e preparação (imports, PRX, mapas, patches do RPCS3, sementes dos jobs, executor, sondas pelo GDB do RPCS3) e a guarda contra dados do jogo |
| [`docs/`](docs/) | estado atual, arquitetura, medições, validação, reprodutibilidade e origem dos componentes; e estudos datados, que conservam as medidas da época: [auditoria do ps3recomp](docs/AUDITORIA_PS3RECOMP.md) (15/10), [pesquisa do ecossistema](docs/PESQUISA_ECOSSISTEMA.md) (10/2026), [comparação com o ps3kit](docs/PS3KIT_COMPARACAO.md) (29/10) e [ideias do Longshot](docs/IDEIAS_LONGSHOT.md) (09/12) |
| `PS3RECOMP_COMMIT.txt` | commit fixado do ps3recomp (v0.18.0, `4e8f3ca8`) |
| `ps3recomp-*.patch` | as mudanças sobre o ps3recomp ([ARQUITETURA §7](docs/ARQUITETURA.md#7-organização-dos-patches)) |

## Regras

- Nenhum arquivo do jogo, firmware, chave ou código gerado a partir do jogo entra no repositório. A guarda
  `tools/check_no_game_data.py` (workflow `guard.yml`) roda em todo envio.
- O EBOOT cifrado é convertido pelo RPCS3 do próprio usuário. O projeto não decifra SELF de varejo e não contém chaves.
- O RPCS3 é referência de comportamento e, pela ponte, o renderizador. O código do jogo roda recompilado.
- Compilar não é funcionar: cada mudança é conferida (reprodução de jobs, modo sombra, A/B no jogo) antes de entrar
  no padrão.
