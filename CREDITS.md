# Créditos

## Recompilação nativa (`native/`)

- **[ps3recomp](https://github.com/sp00nznet/ps3recomp)**, de sp00nznet e colaboradores (MIT): o
  recompilador, o runtime e as bibliotecas do sistema. Base fixada em `native/PS3RECOMP_COMMIT.txt`;
  as mudanças do projeto estão nos patches `native/ps3recomp-*.patch`.
- **Arnaldo Lima**: parceria, contribuições (PR do fim do código pelas seções executáveis do ELF) e
  compartilhamento autorizado de código dos projetos `ps3kit` (ponte do RSX do RPCS3, GPL-2.0) e
  `ascension-native` (MIT). Cada componente, com repositório, commit, caminho, licença e adaptações,
  está em `native/docs/ORIGEM_COMPONENTES.md`.
- **[God of War: Ascension para PC](https://github.com/arnaldolima1/gow-ascension-pc)**, de Arnaldo
  Lima e colaboradores (MIT): o modelo e a principal referência técnica.
- **[RPCS3](https://github.com/RPCS3/rpcs3)** (GPL-2.0): o renderizador RSX usado pela ponte, a
  conversão do EBOOT na instalação do usuário, o servidor GDB usado na captura de estados reais e a
  referência de comportamento. Os patches da comunidade do RPCS3 (por exemplo, "Skip any videos with
  X", de illusion) só são aplicados a uma cópia local do EBOOT do usuário.
- **[Unicorn Engine](https://www.unicorn-engine.org/)** (GPL-2.0) e **[QEMU](https://www.qemu.org/)**:
  as CPUs PowerPC de referência dos testes.
- **[Zig](https://ziglang.org/)** (MIT): o compilador que acompanha o analisador.
- **[FFmpeg](https://ffmpeg.org/)** (LGPL, DLLs no computador do usuário): a decodificação dos vídeos.
- **glslang** e **asmjit**: dependências da ponte do RSX, nos commits registrados pelos patches.

## Launcher anterior sobre o RPCS3 (`app/`, ramo `main`)

- **RPCS3** (https://github.com/RPCS3/rpcs3), GPL-2.0-only: o emulador que o launcher comanda.
  Nenhum código do RPCS3 está copiado no launcher; nomes de opções, formatos e mensagens foram
  conferidos no código-fonte (commit 4d5def5).
- **[SpartanPort](https://github.com/FelipePrado0/SpartanPort)** (antes `gow3_pc`), de Felipe Prado,
  GPL-2.0-or-later: inspiração para o launcher (perfil separado, diagnóstico, verificações) e
  referência de arquitetura e de experiência de uso. Nenhum código foi copiado.
- **Wiki do RPCS3** (https://wiki.rpcs3.net/index.php?title=God_of_War_III): lista de seriais e
  configurações recomendadas para o jogo.

## Desenvolvimento

Projeto idealizado e conduzido pelo Dr. Celso Matos Junior, com desenvolvimento auxiliado pelo
Claude, da Anthropic.
