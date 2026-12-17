#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""GOW3 Native: traduz o EBOOT.ELF inteiro do God of War III, compila o executável nativo e o roda.

Roda no computador do usuário, sobre a cópia dele do jogo. Nada do jogo é enviado para lugar algum;
tudo o que é gerado fica em --trabalho (código traduzido, executável, logs). Passos (cada um grava
log em <trabalho>/logs e pode ser repetido sozinho com --passos):

  elf       acha o EBOOT.ELF: --elf, ou o que o GOW3_Native_Analyzer já gerou (cache), ou pede ao
            RPCS3 do usuário (rpcs3 --decrypt), como o analisador faz
  carregar  ps3recomp tools/ppu_loader.py: funções (.opd), importações do firmware, segmentos, TOC
  traduzir  ps3recomp tools/ppu_lifter.py --hle-stubs --chunks N: o código PPU inteiro em C++
  projeto   copia o projeto-modelo do ps3recomp (templates/project) e configura com CMake
            (Windows: clang-cl do Visual Studio + Ninja; SPUs embutidos traduzidos pelo modelo)
  compilar  compila o executável GOW3Native
  rodar     roda o executável por --segundos com a pasta do jogo como /dev_bdvd e resume o log

    python gow3_build.py --jogo "I:\\Games\\PS3\\...\\God.Of.War.3.PS3" --ps3recomp C:\\ps3recomp --trabalho I:\\GOW3_Native
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gow3_build_seguro as SEG  # noqa: E402  (cancelamento seguro, trava, publicação, registro, retomada)
ANALYZER = HERE.parent / "analyzer"
STEPS = ["elf", "carregar", "traduzir", "projeto", "compilar", "rodar"]


class StepError(RuntimeError):
    pass


# Folhas fundidas por padrão (--spu-fundir-folha): 912f:4C48 validada em 15-17/11 (LEIA-ME, ramo fusao-folha)
FOLHAS_PADRAO = ["912f:4C48"]

def log_path(work: Path, step: str) -> Path:
    (work / "logs").mkdir(parents=True, exist_ok=True)
    return work / "logs" / f"{step}.log"


def run(cmd, work: Path, step: str, env=None, cwd=None, timeout=None) -> subprocess.CompletedProcess:
    """Roda um comando gravando a saída em logs/<passo>.log (acrescenta). Passando de 200 MB, o log vira
    <passo>.anterior.log (substitui o anterior) e recomeça: o compilar.log chegou a 20 GB em semanas de builds."""
    lp = log_path(work, step)
    try:
        if lp.stat().st_size > 200 * 1024 * 1024:
            os.replace(lp, lp.with_name(f"{step}.anterior.log"))
    except OSError:
        pass
    with open(lp, "a", encoding="utf-8", errors="replace") as f:
        f.write(f"\n$ {' '.join(str(c) for c in cmd)}\n")
        f.flush()
        try:
            proc = SEG.roda_arvore(cmd, f, env=env, cwd=cwd, timeout=timeout, trabalho=work)
        except SEG.Cancelado as c:
            f.write(f"(interrompido: {c})\n")
            raise
        f.write(f"(código {proc.returncode})\n")
    return proc


def tail(path: Path, n: int = 30) -> str:
    try:
        return "\n".join(path.read_text(encoding="utf-8", errors="replace").splitlines()[-n:])
    except OSError:
        return ""


# ---------------------------------------------------------------------------------------------
# ambiente de compilação no Windows: vcvars64 do Visual Studio (clang-cl vem junto)
# ---------------------------------------------------------------------------------------------
def vs_environment() -> dict | None:
    if os.name != "nt":
        return None
    vswhere = Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Microsoft Visual Studio" / "Installer" / "vswhere.exe"
    if not vswhere.is_file():
        return None
    out = subprocess.run([str(vswhere), "-latest", "-products", "*", "-requires",
                          "Microsoft.VisualStudio.Component.VC.Tools.x86.x64", "-property", "installationPath"],
                         capture_output=True, text=True).stdout.strip()
    if not out:
        return None
    vcvars = Path(out) / "VC" / "Auxiliary" / "Build" / "vcvars64.bat"
    if not vcvars.is_file():
        return None
    dump = subprocess.run(f'cmd /c ""{vcvars}" >nul && set"', capture_output=True, text=True, shell=True).stdout
    env = {}
    for line in dump.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            env[k.upper()] = v  # os.environ no Windows usa chaves em maiúsculas (PATH, não Path)
    # o clang-cl do MESMO Visual Studio primeiro: a STL dele exige uma versão mínima do Clang (STL1000), e um LLVM
    # avulso mais antigo no PATH (o dos runners do GitHub, por exemplo) quebra a compilação do C++
    if "PATH" in env:
        partes = env["PATH"].split(";")
        vs_llvm = [p for p in partes if r"\vc\tools\llvm" + "\\" in p.lower() + "\\"]
        env["PATH"] = ";".join(vs_llvm + [p for p in partes if p not in vs_llvm])
    return env or None


def check_tools(env: dict) -> list[str]:
    missing = []
    for tool in (["clang-cl"] if os.name == "nt" else ["clang", "clang++"]) + ["cmake", "ninja"]:
        if shutil.which(tool, path=env.get("PATH")) is None:
            missing.append(tool)
    return missing


def check_cxx(env: dict, work: Path) -> str | None:
    """Compila um .cpp mínimo com <vector> antes do CMake: uma combinação de compilador e STL incompatível (o
    STL1000 da STL do VS com um Clang mais antigo, por exemplo) aparece aqui em segundos, com a mensagem do
    compilador, em vez de depois de minutos de compilação. Devolve None se compilou, senão o erro."""
    d = work / "logs"
    d.mkdir(parents=True, exist_ok=True)
    src = d / "teste_cxx.cpp"
    src.write_text("#include <vector>\n#include <string>\nint main() { std::vector<std::string> v{\"ok\"}; "
                   "return (int)v.size() - 1; }\n", encoding="utf-8")
    if os.name == "nt":
        cmd = ["clang-cl", "/nologo", "/std:c++20", "/EHsc", "/c", str(src), f"/Fo{d / 'teste_cxx.obj'}"]
    else:
        cmd = ["clang++", "-std=c++20", "-c", str(src), "-o", str(d / "teste_cxx.o")]
    exe = shutil.which(cmd[0], path=env.get("PATH"))
    if exe is None:
        return None  # check_tools já acusa a falta
    proc = subprocess.run([exe] + cmd[1:], env=env, capture_output=True, text=True, errors="replace")
    if proc.returncode == 0:
        return None
    ver = subprocess.run([exe, "--version"], env=env, capture_output=True, text=True, errors="replace").stdout
    return (f"{exe}\n{ver.strip()}\n" + (proc.stdout + proc.stderr).strip()[-2000:])


# ---------------------------------------------------------------------------------------------
# passos
# ---------------------------------------------------------------------------------------------
# "Skip any videos with X button" (autor: illusion, patches da comunidade do RPCS3), para o EBOOT 1.00:
# no player de vídeo, `stw r6,0xF5C(r31)` vira `stw r0,0xF5C(r31)`, e o X passa a pular qualquer vídeo.
# A troca é feita numa cópia local do EBOOT.ELF (nunca vai ao repositório), antes da tradução.
PULAR_VIDEOS = (0x0026FD18, bytes.fromhex("90DF"), bytes.fromhex("901F"))


def aplica_pular_videos(elf: Path, work: Path) -> Path:
    import struct
    ea, antes, depois = PULAR_VIDEOS
    data = bytearray(elf.read_bytes())
    phoff, = struct.unpack_from(">Q", data, 0x20)
    es, n = struct.unpack_from(">HH", data, 0x36)
    for i in range(n):
        p_type, _, off, vaddr, _, filesz = struct.unpack_from(">IIQQQQ", data, phoff + i * es)
        if p_type == 1 and vaddr <= ea < vaddr + filesz:
            o = off + ea - vaddr
            if data[o:o + 2] == depois:
                return elf                      # já aplicado
            if data[o:o + 2] != antes:
                raise StepError(f"--pular-videos: 0x{ea:X} tem {data[o:o + 2].hex()}, esperado {antes.hex()} "
                                "(o patch é do EBOOT 1.00)")
            data[o:o + 2] = depois
            out = work / "EBOOT.pular_videos.ELF"
            out.write_bytes(data)
            return out
    raise StepError(f"--pular-videos: 0x{ea:X} fora dos segmentos do ELF")


def aplica_patches_rpcs3(args, elf: Path, work: Path, state: dict, progress) -> Path:
    """Patches de terceiros do patch.yml do RPCS3 do usuário (native/tools/rpcs3_patches.py), numa cópia local."""
    sys.path.insert(0, str(HERE.parent / "tools"))
    import rpcs3_patches
    yml = Path(args.patch_yml) if args.patch_yml else (Path(args.rpcs3).parent if args.rpcs3 else
                                                       Path("F:/Quadrado do Claude/rpcs3")) / "patches" / "patch.yml"
    if not yml.is_file():
        raise StepError(f"--patch-rpcs3: não achei o patch.yml do RPCS3 em {yml} (use --patch-yml)")
    ps = rpcs3_patches.patches_do_jogo(yml, "BCES00510", "01.00")
    data = elf.read_bytes()
    for nome in args.patch_rpcs3:
        if nome not in ps:
            raise StepError(f"--patch-rpcs3: {nome!r} não existe para BCES00510 01.00; há: " + ", ".join(ps))
        data, feitos = rpcs3_patches.aplica(data, ps[nome]["ops"])
        progress(f"Patch do RPCS3 '{nome}' ({ps[nome]['autor']}): " + "; ".join(feitos))
    out = work / "EBOOT.patches.ELF"
    out.write_bytes(data)
    state["patches_rpcs3"] = list(args.patch_rpcs3)
    return out


def localiza_executavel(path: Path) -> Path:
    """Como o pipeline.locate do analisador: EBOOT.BIN, um ELF, USRDIR, PS3_GAME ou a pasta do jogo; um EBOOT.ELF
    preparado pelo usuário ao lado do EBOOT.BIN tem preferência."""
    nomes = ("EBOOT.ELF", "EBOOT.elf", "eboot.elf", "EBOOT.BIN.elf", "EBOOT.BIN.ELF")
    if path.is_dir():
        for base in (path, path / "USRDIR", path / "PS3_GAME" / "USRDIR"):
            for nome in nomes + ("EBOOT.BIN",):
                if (base / nome).is_file():
                    return base / nome
        raise StepError(f"nenhum EBOOT.BIN ou EBOOT.ELF encontrado em {path}")
    if path.name.upper() == "EBOOT.BIN":
        for nome in nomes:
            if (path.parent / nome).is_file():
                return path.parent / nome
    return path


def step_elf(args, work: Path, state: dict, progress):
    if args.elf:
        elf = Path(args.elf).resolve()
    else:
        sys.path.insert(0, str(ANALYZER))
        # Só decrypt e formats: o pipeline do analisador puxa a captura e a referência, que exigem o unicorn.
        from gow3_analyzer import decrypt, formats  # noqa: E402
        exe = localiza_executavel(Path(args.jogo))
        ident = formats.identify(exe)
        if ident.get("format") == "ELF":
            elf = exe
        else:
            elf = decrypt.cached_elf(ident["sha256"])
            if elf is None:
                tool = decrypt.find_rpcs3(args.rpcs3)
                if tool is None:
                    raise StepError("EBOOT.ELF não encontrado: rode o GOW3_Native_Analyzer uma vez (ele gera e guarda o "
                                    "EBOOT.ELF) ou indique --rpcs3 / --elf")
                elf = decrypt.decrypt_with_rpcs3(exe, tool, work, progress)
                decrypt.store_elf(ident["sha256"], elf)
    if not elf.is_file():
        raise StepError(f"{elf} não existe")
    # Uma cópia sem patches em <trabalho>\EBOOT.ELF: os passos dos SPUs (build_spu_workloads, lift_pm,
    # lift_jobmods) leem o EBOOT.ELF da pasta de trabalho.
    plano = work / "EBOOT.ELF"
    if elf.resolve() != plano.resolve() and (not plano.is_file() or plano.stat().st_size != elf.stat().st_size
                                            or plano.read_bytes() != elf.read_bytes()):
        shutil.copy2(elf, plano)
        progress(f"Cópia do EBOOT.ELF em {plano}")
    if args.pular_videos:
        elf = aplica_pular_videos(elf, work)
    if args.patch_rpcs3:
        elf = aplica_patches_rpcs3(args, elf, work, state, progress)
    else:
        state.pop("patches_rpcs3", None)    # um build anterior com patches não deixa a marca
    state["elf"] = str(elf)
    progress(f"EBOOT.ELF: {elf} ({elf.stat().st_size:,} bytes)".replace(",", "."))


def fim_do_codigo_por_secoes(elf: Path) -> int | None:
    """Fim da última seção executável (SHF_ALLOC|SHF_EXECINSTR) de um ELF64 big-endian, ou None
    quando o ELF não tem tabela de seções ou nenhuma seção executável."""
    import struct
    data = elf.read_bytes()
    if len(data) < 0x40 or data[:4] != b"\x7fELF" or data[4] != 2 or data[5] != 2:
        return None
    shoff = struct.unpack_from(">Q", data, 0x28)[0]
    shentsize, shnum = struct.unpack_from(">HH", data, 0x3A)
    if not shoff or not shnum or shentsize < 0x40 or shoff + shnum * shentsize > len(data):
        return None
    fim = None
    for i in range(shnum):
        sh_type, sh_flags, sh_addr, _, sh_size = struct.unpack_from(">IQQQQ", data, shoff + i * shentsize + 4)
        if sh_type != 8 and sh_flags & 0x6 == 0x6 and sh_size:   # 8 = SHT_NOBITS; 0x6 = ALLOC|EXECINSTR
            fim = max(fim or 0, sh_addr + sh_size)
    return fim


def step_carregar(args, work: Path, state: dict, progress):
    elf = Path(state["elf"])
    final = work / "analise"
    SEG.recupera_pasta(final)
    out = SEG.pasta_nova(final)     # gera em analise.novo; a analise/ anterior só sai depois do sucesso
    proc = run([sys.executable, Path(args.ps3recomp) / "tools" / "ppu_loader.py", elf, "-o", out], work, "carregar")
    if proc.returncode:
        raise StepError("ppu_loader falhou:\n" + tail(log_path(work, "carregar")))
    stem = elf.stem
    for k in ("functions", "imports", "image", "loader"):
        if not (out / f"{stem}.{k}.json").is_file():
            raise StepError(f"ppu_loader não gerou {stem}.{k}.json")
    SEG.publicar_pasta(out, final)
    out = final
    files = {k: out / f"{stem}.{k}.json" for k in ("functions", "imports", "image", "loader")}
    funcs = json.loads(files["functions"].read_text())
    imports = json.loads(files["imports"].read_text())
    image = json.loads(files["image"].read_text())
    loader = json.loads(files["loader"].read_text())
    segs = image if isinstance(image, list) else image.get("segments", [])
    # As seções executáveis dizem onde o código acaba. O segmento executável vai além: no GOW3 ele
    # também carrega os dados só de leitura (0x3CA804..0x4F76E0), e o tradutor os lia como ~7.800
    # funções. Sem tabela de seções, fica o fim do segmento.
    code_end = fim_do_codigo_por_secoes(elf)
    for s in segs if code_end is None else []:
        flags = int(str(s.get("flags", 0)), 0) if not isinstance(s.get("flags"), int) else s["flags"]
        if flags & 1:
            v = int(str(s["vaddr"]), 0) if not isinstance(s["vaddr"], int) else s["vaddr"]
            fz = int(str(s["filesz"]), 0) if not isinstance(s["filesz"], int) else s["filesz"]
            code_end = max(code_end or 0, v + fz)
    state.update(functions_json=str(files["functions"]), imports_json=str(files["imports"]),
                 n_functions=len(funcs), n_imports=len(imports), code_end=code_end,
                 toc=loader.get("module_toc") or loader.get("entry_toc"))
    progress(f"{len(funcs)} funções, {len(imports)} importações do firmware, fim do código 0x{code_end or 0:X}")


def step_traduzir(args, work: Path, state: dict, progress):
    final = work / "recompiled"
    SEG.recupera_pasta(final)
    out = SEG.pasta_nova(final)     # gera em recompiled.novo; a tradução anterior fica até esta terminar
    cmd = [sys.executable, Path(args.ps3recomp) / "tools" / "ppu_lifter.py", state["elf"],
           "--functions", state["functions_json"], "--hle-stubs", state["imports_json"],
           "--chunks", str(args.arquivos), "-o", out]
    if state.get("code_end"):
        cmd += ["--code-end", hex(state["code_end"])]
    if args.toc:
        cmd += ["--toc", args.toc]
    progress(f"Traduzindo {state['n_functions']} funções em {args.arquivos} arquivos (pode levar muitos minutos)...")
    t0 = time.time()
    proc = run(cmd, work, "traduzir")
    if proc.returncode:
        raise StepError("ppu_lifter falhou:\n" + tail(log_path(work, "traduzir")))
    if not any(out.glob("*.cpp")) and not any(out.glob("*.c")):
        raise StepError("ppu_lifter terminou sem gerar fontes")
    SEG.publicar_pasta(out, final)
    out = final
    srcs = sorted(out.glob("*.cpp")) + sorted(out.glob("*.c"))
    size = sum(p.stat().st_size for p in srcs)
    lines = 0
    todos = 0
    for p in srcs:
        with open(p, "rb") as f:
            for ln in f:
                lines += 1
                if b"/* TODO" in ln and b".word" not in ln:  # .word = dados no meio do código, não instrução
                    todos += 1
    m = re.search(r"(\d+) functions lifted", log_path(work, "traduzir").read_text(errors="replace"))
    state.update(recomp_dir=str(out), lifted_functions=int(m.group(1)) if m else None, lifted_files=len(srcs),
                 lifted_bytes=size, lifted_lines=lines, lifter_todos=todos, lift_seconds=round(time.time() - t0))
    progress(f"Tradução: {state['lifted_functions']} funções, {len(srcs)} arquivos, {lines:,} linhas, "
             f"{size / 1e6:.0f} MB, {todos} instruções não traduzidas (TODO)".replace(",", "."))


def add_libsre_lle(args, proj: Path, cm: Path):
    """LLE seletivo da libsre (gow3_libsre_lle.cpp): a libsre recompilada, o prx_loader do ps3recomp e
    a ligação dos NIDs da LFQueue. A pasta --lle-libsre tem lifted/libsre_recomp.cpp e libsre_image.bin."""
    lle = Path(args.lle_libsre).resolve()
    lifted = lle / "lifted" / "libsre_recomp.cpp"
    for p in (lifted, lle / "libsre_image.bin"):
        if not p.is_file():
            raise StepError(f"--lle-libsre: falta {p}")
    stubs = proj / "stubs.cpp"
    text, n = re.subn(r'extern "C" void ps3_load_prx_modules\(void\)\s*\{\s*\}', "", stubs.read_text(encoding="utf-8"))
    if n != 1:
        raise StepError("stubs.cpp do modelo mudou: não achei o ps3_load_prx_modules vazio")
    stubs.write_text(text, encoding="utf-8")
    ps3r = Path(args.ps3recomp).resolve()
    srcs = [HERE / "gow3_libsre_lle.cpp", ps3r / "runtime" / "prx" / "prx_loader.c", lifted]
    cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: LLE seletivo da libsre (LFQueue)\n"
                  "target_sources(${PROJECT_NAME} PRIVATE\n" +
                  "".join(f'    "{p.as_posix()}"\n' for p in srcs) + ")\n"
                  f'target_include_directories(${{PROJECT_NAME}} PRIVATE "{(ps3r / "runtime" / "prx").as_posix()}")\n',
                  encoding="utf-8")


def ffmpeg_cmake_args(args) -> list:
    """-D do CMake para o cellVdec decodificar com o FFmpeg (carregado em tempo de execução, nunca ligado)."""
    if not args.ffmpeg:
        return []
    inc = Path(args.ffmpeg).resolve() / "include"
    if not (inc / "libavcodec" / "avcodec.h").is_file():
        raise StepError(f"--ffmpeg: não achei {inc / 'libavcodec' / 'avcodec.h'}")
    return ["-DPS3RECOMP_FFMPEG_RUNTIME=ON", f"-DPS3RECOMP_FFMPEG_INCLUDE_DIR={inc}"]


def aplica_ganchos(args, modulo: str, texto: str) -> str:
    """--spu-ganchos <pasta>: ganchos nativos no código SPU traduzido, descritos em <pasta>/ganchos.json como
    [{"modulo": <pasta do módulo>, "funcao": <função traduzida>, "cabecalho": <arquivo da pasta>, "chamada": <C>}].
    O #include entra depois dos includes da fonte e a chamada como primeira linha do corpo da função (antes dos
    rótulos: roda uma vez a cada entrada, e um laço que volta ao rótulo não a repete). Os cabeçalhos ficam só na
    pasta local (são reescritas de código do jogo); o repositório só tem este mecanismo."""
    if args.sem_ganchos:
        return texto
    pasta = Path(args.spu_ganchos).resolve() if args.spu_ganchos else Path(args.trabalho).resolve() / "edge_nativo"
    if not (pasta / "ganchos.json").is_file():
        if args.spu_ganchos:
            raise StepError(f"--spu-ganchos: {pasta} não tem ganchos.json")
        return texto
    import json
    for g in json.loads((pasta / "ganchos.json").read_text(encoding="utf-8")):
        if g["modulo"] != modulo:
            continue
        assin = f"void {g['funcao']}(spu_context* ctx) {{\n"
        if assin not in texto:
            raise StepError(f"--spu-ganchos: {g['funcao']} não está em {modulo}")
        texto = texto.replace(assin, assin + f"        {g['chamada']}\n", 1)
        inc = f'#include "{(pasta / g["cabecalho"]).as_posix()}"\n'
        if inc not in texto:
            ultimo = texto.rfind("#include ", 0, texto.find("\nvoid "))
            fim = texto.index("\n", ultimo) + 1
            texto = texto[:fim] + inc + texto[fim:]
    return texto


def add_spu_jobs(args, proj: Path, cm: Path):
    """Os módulos de job Wws traduzidos por tools/lift_jobmods.py --engine-elf (um spu_recomp.c por módulo e o
    jobmods_register.c, que os registra num construtor como regiões verificadas pelo EA de origem)."""
    jobs = Path(args.spu_jobs).resolve()
    rt = (Path(args.ps3recomp).resolve() / "runtime" / "spu").as_posix()
    fontes = sorted(jobs.glob("jobmod_*/spu_recomp.c")) + [jobs / "jobmods_register.c"]
    if len(fontes) < 2 or not fontes[-1].is_file():
        raise StepError(f"--spu-jobs: {jobs} não tem jobmod_*/spu_recomp.c e jobmods_register.c")
    for c in fontes[:-1]:   # o include relativo ao ps3recomp vira um include pelo caminho de busca
        t = c.read_text(encoding="utf-8")
        if '"../../runtime/spu/' in t:
            c.write_text(t.replace('"../../runtime/spu/', '"'), encoding="utf-8")
    if args.spu_reg_locais:
        # Registradores SPU em variáveis locais (ps3recomp tools/spu_reg_locals.py): cópias reescritas no projeto,
        # as fontes de --spu-jobs ficam como estão.
        sys.path.insert(0, str(Path(args.ps3recomp).resolve() / "tools"))
        from spu_reg_locals import localize_source
        from spu_float_inputs import mark_float_inputs
        from spu_inline_fallthrough import inline_fallthrough
        destino = proj / "spu_jobs_rl"
        novas = []
        for c in fontes[:-1]:
            d = destino / c.parent.name
            d.mkdir(parents=True, exist_ok=True)
            shutil.copy2(c.parent / "spu_recomp.h", d / "spu_recomp.h")
            texto = aplica_ganchos(args, c.parent.name, c.read_text(encoding="utf-8"))
            if not args.sem_fundir:   # o trecho seguinte (preâmbulo -> laço) na mesma função C
                texto = inline_fallthrough(texto, max_lines=args.fundir_linhas, max_depth=args.fundir_trechos)[0]
            folhas = [] if args.sem_fundir_folha else (args.spu_fundir_folha if args.spu_fundir_folha is not None
                                                       else FOLHAS_PADRAO)
            if folhas:   # folha reta colada no lugar da chamada (ps3recomp tools/spu_fuse_leaf.py)
                from spu_fuse_leaf import fuse
                texto, st = fuse(texto, folhas)
                if st["fused"] or st["skipped"]:
                    print(f"  {c.parent.name}: folhas fundidas em {st['fused']} chamadas; recusadas {st['skipped']}")
            spec = args.spu_fundir_ciclo
            if spec is None and (proj.parent / "ciclos" / "ciclos.txt").is_file():   # gerado pelo passo ciclos
                spec = "@" + str(proj.parent / "ciclos" / "ciclos.txt")
            spec = spec or ""
            if spec.startswith("@"):   # @arquivo: uma especificação por linha (ou separadas por ;)
                spec = ";".join(Path(spec[1:]).read_text(encoding="utf-8").split())
            ciclos = [x.split(":", 1)[1] for x in spec.split(";") if x and x.split(":", 1)[0] in c.parent.name]
            if ciclos:   # trechos de um laço quente anexados a uma função (ps3recomp tools/spu_fuse_cycle.py)
                from spu_fuse_cycle import fuse_cycle
                texto, st = fuse_cycle(texto, ciclos, max_lines=args.fundir_linhas + 50)
                print(f"  {c.parent.name}: ciclos {st}")
            texto = localize_source(texto, max_lines=args.fundir_linhas + 100)
            if args.spu_float == "aprox":   # operandos de float a limitar (SPU_AX_CLAMP, ver spu_simd)
                texto = mark_float_inputs(texto, chains=not args.sem_cadeias, flow=args.fluxo_float, ls_assumed=args.float_ls)[0]
            texto = spu_vivos(args, texto, jobs=True, nome=c.parent.name)
            if args.spu_recarga:   # depois de uma chamada, só relê o que quem chama lê (tools/spu_call_reload.py)
                from spu_call_reload import process as recarga
                texto = recarga(texto)[0]
            if args.spu_shufb_inv:   # shufb com b e c fixos no laço (ps3recomp tools/spu_shufb_inv.py)
                from spu_shufb_inv import mark_shufb_invariant
                texto = mark_shufb_invariant(texto)[0]
            if args.spu_ls_espelho:   # lqd/stqd como [base mascarada + desloc] na LS espelhada (tools/spu_ls_disp.py)
                from spu_ls_disp import rewrite_ls_disp
                texto = rewrite_ls_disp(texto)[0]
            if args.spu_pn:   # corpos preserve_none + invólucros (ps3recomp tools/spu_cc_pn.py)
                from spu_cc_pn import apply_pn
                texto = apply_pn(texto)[0]
            alvo = d / "spu_recomp.c"
            if not alvo.is_file() or alvo.read_text(encoding="utf-8") != texto:
                alvo.write_text(texto, encoding="utf-8")
            novas.append(alvo)
        fontes = novas + fontes[-1:]
    if args.spu_pic:
        # Módulos SPU independentes de posição (ps3recomp tools/spu_pic_lift.py): código que um job copia para um
        # endereço diferente da LS a cada vez e por isso rodava todo no interpretador. A especificação (endereços do
        # módulo no EBOOT e faixas das funções) é local; o código sai do EBOOT.ELF da pasta de trabalho.
        sys.path.insert(0, str(Path(args.ps3recomp).resolve() / "tools"))
        from spu_pic_lift import generate, parse_spec
        spec = args.spu_pic
        if spec.startswith("@"):
            spec = Path(spec[1:]).read_text(encoding="utf-8")
        elf = Path(args.trabalho).resolve() / "EBOOT.ELF"
        if not elf.is_file():
            raise StepError(f"--spu-pic: {elf} não existe (rode o passo elf)")
        d = proj / "spu_pic"
        d.mkdir(parents=True, exist_ok=True)
        alvo = d / "spu_pic.c"
        texto = generate(elf.read_bytes(), parse_spec(spec), mark_floats=args.spu_float == "aprox")
        if not alvo.is_file() or alvo.read_text(encoding="utf-8") != texto:
            alvo.write_text(texto, encoding="utf-8")
        print(f"  --spu-pic: {len(parse_spec(spec))} módulo(s) em {alvo.name}")
        fontes = fontes[:-1] + [alvo] + fontes[-1:]
    lista = "\n".join(f'    "{c.as_posix()}"' for c in fontes)
    cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: módulos de job Wws traduzidos (nativos)\n"
                  f"set(GOW3_SPU_JOBS\n{lista}\n)\n"
                  "target_sources(${PROJECT_NAME} PRIVATE ${GOW3_SPU_JOBS})\n"
                  "list(APPEND SPU_SOURCES ${GOW3_SPU_JOBS})\n"
                  f'target_include_directories(${{PROJECT_NAME}} PRIVATE "{rt}")\n', encoding="utf-8")


def spu_dir_projeto(args, proj: Path) -> Path:
    """A SPU_DIR que o CMake compila. Com --spu-reg-locais, um espelho dela no projeto com cada spu_recomp.c reescrito
    para registradores locais (spu_reg_locals.py; o policy module Wws roda a cada job EDGE); a pasta de --spu-dir
    fica como está."""
    origem = Path(args.spu_dir).resolve()
    if not args.spu_reg_locais:
        return origem
    sys.path.insert(0, str(Path(args.ps3recomp).resolve() / "tools"))
    from spu_reg_locals import localize_source
    from spu_float_inputs import mark_float_inputs
    from spu_inline_fallthrough import inline_fallthrough
    destino = proj / "spu_dir_rl"
    if destino.exists():
        shutil.rmtree(destino)
    shutil.copytree(origem, destino)
    for c in destino.glob("*/spu_recomp.c"):
        texto = aplica_ganchos(args, c.parent.name, c.read_text(encoding="utf-8"))
        if not args.sem_fundir:
            texto = inline_fallthrough(texto, max_lines=args.fundir_linhas, max_depth=args.fundir_trechos)[0]
        texto = localize_source(texto, max_lines=args.fundir_linhas + 100)
        if args.spu_float == "aprox":
            texto = mark_float_inputs(texto, chains=not args.sem_cadeias, flow=args.fluxo_float, ls_assumed=args.float_ls)[0]
        texto = spu_vivos(args, texto, nome=c.parent.name)
        if args.spu_shufb_inv:
            from spu_shufb_inv import mark_shufb_invariant
            texto = mark_shufb_invariant(texto)[0]
        if args.spu_ibl and c.parent.name == "pm_wwsjob":
            # desvios indiretos do gerenciador Wws para as próprias funções direto (ps3recomp tools/spu_ibl.py, do
            # SPU_IBL do Arnaldo); a imagem dele fica em LS 0xA00..0xA00+12032; liga em tempo de execução com SPU_IBL=1
            from spu_ibl import apply_ibl
            texto, n = apply_ibl(texto, 0xA00, 0xA00 + 12032)
            print(f"  --spu-ibl: {c.parent.name}: {n} desvios indiretos com atalho")
        c.write_text(texto, encoding="utf-8")
    return destino


def spu_vivos(args, texto: str, jobs: bool = False, nome: str = "") -> str:
    """--spu-vivos: nas saídas das funções SPU com registradores locais, grava de volta só os registradores vivos
    (ps3recomp tools/spu_live_flush.py, vivacidade sobre o módulo inteiro). "seguro": num retorno tudo está vivo;
    "abi": num retorno só r0-r3 e r80-r127 (os preservados da ABI da SPU), o que vale se quem chama é código
    compilado. "abi-jobs": "abi" só nos módulos de job (--spu-jobs), "seguro" no resto (o PM Wws trava com "abi")."""
    if args.spu_vivos == "nao":
        return texto
    sys.path.insert(0, str(Path(args.ps3recomp).resolve() / "tools"))
    import spu_live_flush
    abi = args.spu_vivos == "abi" or (args.spu_vivos == "abi-jobs" and jobs)
    filtro = os.environ.get("GOW3_VIVOS_ABI_MODS", "")   # depuração: "abi" só nos módulos com um destes trechos
    if abi and filtro:
        abi = any(f and f in nome for f in filtro.split(","))
    ret = spu_live_flush.ABI_RET_LIVE if abi else spu_live_flush.ALL
    if args.spu_vivos == "abi-auto":   # só nos jobs; por função, "tudo" onde quem chama lê um volátil depois
        return spu_live_flush.process(texto, auto_abi=jobs)[0]
    return spu_live_flush.process(texto, ret)[0]


def ppu_restrict_dir(args, state) -> str:
    """--ppu-restrict: uma cópia do código PPU traduzido com o contexto de cada função como `ppu_context* __restrict
    ctx`. Sem isso o compilador relê ctx->gpr[n] depois de toda escrita na memória do jogo (um ponteiro de byte que
    ele não sabe separar do contexto); com o restrict os registradores do PPU ficam em registradores do host entre
    as chamadas, perto do que a tradução com variáveis locais do Ascension dá. Vale porque nada no runtime altera um
    contexto por outro ponteiro enquanto a função roda (nenhum ponteiro de contexto em variável de thread)."""
    src = Path(state["recomp_dir"])
    if not getattr(args, "ppu_restrict", False):
        return str(src)
    dst = src.parent / (src.name + "_restrict")
    dst.mkdir(exist_ok=True)
    n = 0
    for f in src.iterdir():
        if not f.is_file():
            continue
        g = dst / f.name
        if g.is_file() and g.stat().st_mtime >= f.stat().st_mtime:
            continue
        if f.suffix in (".cpp", ".c"):
            t = f.read_text(encoding="utf-8", errors="surrogateescape")
            g.write_text(t.replace("(ppu_context* ctx) {", "(ppu_context* __restrict ctx) {"),
                         encoding="utf-8", errors="surrogateescape")
        else:
            shutil.copy2(f, g)
        n += 1
    print(f"  --ppu-restrict: {dst} ({n} arquivos reescritos)")
    return str(dst)


def ppu_reg_locais_dir(args, state) -> str:
    """--ppu-reg-locais <arquivo>: uma cópia do código PPU traduzido em que as funções listadas (func_XXXXXXXX, uma
    por linha) guardam gpr/cr/xer/ctr/lr em variáveis locais (ps3recomp tools/ppu_reg_locals.py): os registradores
    vão para o contexto só antes das chamadas, das saídas para o runtime e dos retornos, e voltam depois das
    chamadas. Os campos de reserva (que outras threads limpam), fpr e vr ficam no contexto. Conferir as funções
    antes com tools/ppu_rl_diff.py (as duas versões dos mesmos estados aleatórios)."""
    src = Path(ppu_restrict_dir(args, state))
    lista = getattr(args, "ppu_reg_locais", "")
    if not lista:
        return str(src)
    sys.path.insert(0, str(Path(args.ps3recomp).resolve() / "tools"))
    from ppu_reg_locals import localize_source
    only = {l.split("#")[0].strip() for l in Path(lista).read_text(encoding="utf-8").splitlines()} - {""}
    dst = src.parent / (src.name + "_rl")
    dst.mkdir(exist_ok=True)
    feitas = []
    for f in src.iterdir():
        if not f.is_file():
            continue
        g = dst / f.name
        if f.suffix == ".cpp" and f.name.startswith("ppu_recomp_") and not f.name.endswith("table.cpp"):
            t = f.read_text(encoding="utf-8", errors="surrogateescape")
            novo, done = localize_source(t, only)
            feitas += done
            if not g.is_file() or g.read_text(encoding="utf-8", errors="surrogateescape") != novo:
                g.write_text(novo, encoding="utf-8", errors="surrogateescape", newline="\n")
        elif not g.is_file() or g.stat().st_mtime < f.stat().st_mtime:
            shutil.copy2(f, g)
    falta = sorted(only - set(feitas))
    print(f"  --ppu-reg-locais: {dst} ({len(feitas)} funções em locais"
          + (f"; fora: {', '.join(falta[:8])}{'...' if len(falta) > 8 else ''}" if falta else "") + ")")
    return str(dst)


def spu_simd(args, cm: Path):
    """O modelo dá -O2 e SPU_USE_DISPATCH_MT só às imagens da SPU_DIR, e nenhuma fonte SPU recebe SIMD além do
    SSE2: o spu_shufb do código traduzido fica no laço de 16 bytes e fa/fm/fma do SPU, uma faixa por vez (os
    mais vistos no perfil da fase). Com --spu-simd avx2 (padrão) todas as fontes SPU, os módulos de job também,
    ganham -O2 -mavx2 -mfma e usam o caminho de 4 faixas do spu_helpers.h (exato, com correção faixa a faixa);
    sse41 deixa só o pshufb, para CPUs sem AVX2. -ffp-contract=off fica explícito."""
    # -w: no clang-cl o -Wall do modelo vale -Weverything, e a análise dos avisos nas funções longas com gotos e
    # registradores locais levava minutos por módulo de job.
    # -pre-RA-sched=list-burr (o escalonador do SelectionDAG que reduz registradores): no código dos jobs o
    # derramamento na pilha é ~25% das amostras (16 registradores AVX para 128 da SPU); ~6% menos acessos à pilha
    # nas funções quentes e ~2% de us/job (05/11).
    # -DSPU_CFLT_INT: csflt/cuflt sem passar por double (exato; ligado em 13/11 com --spu-shufb-inv depois do A/B
    # no jogo de 12+12 rodadas: -1,3% us/job, e 10+10 inicializações sem travamento).
    # -DSPU_FCMP_HOST=1: fceq/fcgt/fcmeq/fcmgt com a comparação do host (conta com o DAZ de SPU_FTZ=1, do passo rodar; NaN
    # do host cai na forma inteira). -DSPU_CFL_CVT=1: cflts/cfltu por cvttps2dq. Ligadas em 07/12.
    opts = (args.spu_opt or "-O2;-mllvm;-pre-RA-sched=list-burr;-DSPU_CFLT_INT;-DSPU_FCMP_HOST=1;-DSPU_CFL_CVT=1") + ";-ffp-contract=off;-w;" + ("-mavx2;-mfma" if args.spu_simd == "avx2" else "-msse4.1")
    # --spu-float aprox: fa/fm/fma do SPU como as operações do host (SPU_FLOAT_APPROX do spu_helpers.h, como o
    # "approximate xfloat" padrão do RPCS3); exato = a emulação bit a bit (truncamento, faixa estendida).
    # SPU_LS_NODIAG: sem o teste das sondas de LS (SPU_LS_WATCH, SPU_SMC_WATCH...) em cada lqd/stqd; --spu-ls-diag
    # volta a compilá-las.
    # SPU_AX_NOFLUSH: no aproximado, o resultado de fa/fm/fma sai como o host o deixou, sem zerar denormais e o -0
    # a cada operação (três instruções dependentes no caminho crítico das cadeias de fma); os denormais ficam com o
    # FTZ/DAZ das threads de SPU (SPU_FTZ=1 no passo rodar). ~52,9 -> ~50,4 us por job EDGE.
    # SPU_AX_CLAMP: sem teste e desvio por operação; o resultado é limitado a +-FLT_MAX e um operando só onde
    # tools/spu_float_inputs.py o marcou (não veio de outra operação de float). Precisa das fontes marcadas, que só
    # as cópias de --spu-reg-locais recebem. Laço mais quente das EDGE: 57 -> ~36 ns por iteração.
    # SPU_INLINE_WRCH: os canais de parâmetro do MFC (LSA, EAH, EAL, Size, TagID, WrTagMask) gravados em linha no
    # código traduzido, sem chamar o despachante de canais (spu_helpers.h).
    defs = ("SPU_USE_DISPATCH_MT;SPU_INLINE_WRCH=1" + (";SPU_FLOAT_APPROX;SPU_AX_NOFLUSH=1" if args.spu_float == "aprox" else "")
            + (";SPU_AX_CLAMP=1" if args.spu_float == "aprox" and args.spu_reg_locais else "")
            + (";SPU_AX_RZ=1" if args.spu_float == "aprox" and args.spu_reg_locais and args.spu_rz else "")
            + ("" if args.spu_ls_diag else ";SPU_LS_NODIAG"))
    # --spu-pgo: otimização guiada por perfil só no código SPU. "gerar" instrumenta (rodar com GOW3_PGO=<início>,<fim>
    # e LLVM_PROFILE_FILE, depois llvm-profdata merge); um caminho .profdata compila usando esse perfil.
    pgo_link = ""
    if args.spu_pgo == "gerar":
        opts += ";-fprofile-instr-generate"
        cl = shutil.which("clang-cl", path=(vs_environment() or {}).get("PATH")) or shutil.which("clang-cl")
        rt = Path(cl or ".").resolve().parent.parent / "lib" / "clang"
        libs = sorted(rt.glob("*/lib/windows/clang_rt.profile-x86_64.lib")) if rt.is_dir() else []
        if not libs:
            raise StepError("clang_rt.profile-x86_64.lib não encontrada ao lado do clang-cl (--spu-pgo gerar)")
        pgo_link = f'target_link_libraries(${{PROJECT_NAME}} PRIVATE "{libs[-1].as_posix()}")\n'
    elif args.spu_pgo:
        opts += f";-fprofile-instr-use={Path(args.spu_pgo).as_posix()}"
    cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: SIMD do host no código SPU traduzido\n"
                  'if(SPU_SOURCES AND (NOT MSVC OR CMAKE_C_COMPILER_ID MATCHES "Clang"))\n'
                  "    set_source_files_properties(${SPU_SOURCES} PROPERTIES\n"
                  '        INCLUDE_DIRECTORIES "${PS3RECOMP_DIR}/runtime/spu"\n'
                  f'        COMPILE_DEFINITIONS "{defs}"\n'
                  f'        COMPILE_OPTIONS "{opts}")\n'
                  "endif()\n" + pgo_link, encoding="utf-8")
    # --ppu-pgo: o mesmo para o código PPU traduzido (RECOMP_SOURCES). No Ascension, PGO no PPU tirou ~10% do quadro;
    # aqui a SPU do EDGE dorme ~21% esperando o PPU entregar a próxima lista. "gerar" instrumenta, um .profdata
    # compila com o perfil (rodar com GOW3_PGO=<início>,<fim> e LLVM_PROFILE_FILE, como no --spu-pgo).
    if not args.sem_ppu_avx2:   # padrão desde 03/12 (A/B 8 pares: +2,9 q/s reais, t 22,8)
        # AVX2 + FMA3 no código PPU traduzido: o ppu_vmx.h liga o VMX_FAST_FP (vaddfp/vsubfp/vmaddfp/vnmsubfp em
        # quatro faixas, os mesmos bits do por faixa: 4 milhões de casos conferidos). O exe já pede AVX2 pelas SPUs.
        cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: AVX2/FMA no código PPU traduzido\n"
                      'set_property(SOURCE ${RECOMP_SOURCES} APPEND PROPERTY COMPILE_OPTIONS "-mavx2" "-mfma")\n',
                      encoding="utf-8")
    if args.ppu_pgo:
        ppu = ("-fprofile-instr-generate" if args.ppu_pgo == "gerar"
               else f"-fprofile-instr-use={Path(args.ppu_pgo).as_posix()}")
        extra = ""
        if args.ppu_pgo == "gerar" and not pgo_link:
            cl = shutil.which("clang-cl", path=(vs_environment() or {}).get("PATH")) or shutil.which("clang-cl")
            rt = Path(cl or ".").resolve().parent.parent / "lib" / "clang"
            libs = sorted(rt.glob("*/lib/windows/clang_rt.profile-x86_64.lib")) if rt.is_dir() else []
            if not libs:
                raise StepError("clang_rt.profile-x86_64.lib não encontrada ao lado do clang-cl (--ppu-pgo gerar)")
            extra = f'target_link_libraries(${{PROJECT_NAME}} PRIVATE "{libs[-1].as_posix()}")\n'
        # sem aviso para funções que o perfil não cobre (a fase não roda tudo)
        cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: PGO do código PPU traduzido\n"
                      "set_property(SOURCE ${RECOMP_SOURCES} APPEND PROPERTY COMPILE_OPTIONS "
                      f'"{ppu}" "-Wno-profile-instr-unprofiled" "-Wno-profile-instr-out-of-date")\n'
                      + extra, encoding="utf-8")
    # --runtime-pgo: o mesmo para a biblioteca do runtime (DMA, lock de linha, despacho SPU): os testes das sondas
    # desligadas saem do caminho quente.
    if args.runtime_pgo:
        ger = args.runtime_pgo == "gerar"
        rtf = "-fprofile-instr-generate" if ger else f"-fprofile-instr-use={Path(args.runtime_pgo).as_posix()}"
        extra = ""
        if ger:
            cl = shutil.which("clang-cl", path=(vs_environment() or {}).get("PATH")) or shutil.which("clang-cl")
            rt = Path(cl or ".").resolve().parent.parent / "lib" / "clang"
            libs = sorted(rt.glob("*/lib/windows/clang_rt.profile-x86_64.lib")) if rt.is_dir() else []
            if not libs:
                raise StepError("clang_rt.profile-x86_64.lib não encontrada ao lado do clang-cl (--runtime-pgo gerar)")
            extra = f'target_link_libraries(${{PROJECT_NAME}} PRIVATE "{libs[-1].as_posix()}")\n'
        cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: PGO do runtime\n"
                      f'target_compile_options(ps3recomp_runtime PRIVATE "{rtf}" "-Wno-profile-instr-unprofiled" '
                      '"-Wno-profile-instr-out-of-date")\n' + extra, encoding="utf-8")
    # --runtime-opt: opções extras do compilador só para a biblioteca do runtime (ex.: -mavx2)
    if args.runtime_opt:
        lista = " ".join(f'"{o}"' for o in args.runtime_opt.split(";") if o)
        cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: opções extras do runtime\n"
                      f"target_compile_options(ps3recomp_runtime PRIVATE {lista})\n", encoding="utf-8")


def use_gow3_rsx(proj: Path, cm: Path):
    """No Windows, o main.cpp do modelo chama o motor de desenho por gow3_rsx.cpp, que escolhe em tempo de
    execução entre o backend D3D12 (padrão) e o live draw (RSX_LIVE_DRAW=1)."""
    main = proj / "main.cpp"
    text = main.read_text(encoding="utf-8")
    if "template_rsx_init" in text:
        return   # ps3kit (ramo gow3): o próprio modelo já escolhe o live draw com RSX_LIVE_DRAW
    old = ("#  define rsx_backend_init    rsx_d3d12_backend_init\n"
           "#  define rsx_backend_present rsx_d3d12_backend_present\n"
           "#  define rsx_backend_pump    rsx_d3d12_backend_pump_messages\n")
    if old not in text:
        raise StepError("main.cpp do modelo mudou: não achei os rsx_backend_* do D3D12")
    new = ('extern "C" int  gow3_rsx_init(uint32_t w, uint32_t h, const char* title);\n'
           'extern "C" void gow3_rsx_present(void);\n'
           'extern "C" int  gow3_rsx_pump(void);\n'
           "#  define rsx_backend_init    gow3_rsx_init\n"
           "#  define rsx_backend_present gow3_rsx_present\n"
           "#  define rsx_backend_pump    gow3_rsx_pump\n")
    main.write_text(text.replace(old, new), encoding="utf-8")
    cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: motor de desenho escolhido em tempo de execução\n"
                  f'target_sources(${{PROJECT_NAME}} PRIVATE "{(HERE / "gow3_rsx.cpp").as_posix()}")\n',
                  encoding="utf-8")


def guarda_projeto_antigo(proj: Path) -> Path:
    """Compilação incremental: o projeto anterior vai para <projeto>.antes e o novo é gerado no mesmo caminho (os
    caminhos absolutos escritos no CMakeLists continuam valendo). Uma sobra de execução interrompida é desfeita antes:
    o .antes é a última geração completa."""
    antes = proj.with_name(proj.name + ".antes")
    if antes.exists():
        if proj.exists():
            shutil.rmtree(proj)
        antes.rename(proj)
    if proj.exists():
        proj.rename(antes)
    return antes


def reaproveita_iguais(proj: Path, antes: Path) -> tuple:
    """Arquivo gerado com o mesmo conteúdo da geração anterior volta à data antiga: o ninja só recompila o que mudou
    de fato. Devolve (iguais, mudados)."""
    iguais = mudados = 0
    if not antes.exists():
        return iguais, mudados
    for i, f in enumerate(proj.rglob("*")):
        if i % 256 == 0:
            SEG.verifica_cancelamento(proj.parent)
        if not f.is_file():
            continue
        g = antes / f.relative_to(proj)
        try:
            if g.is_file() and g.stat().st_size == f.stat().st_size and g.read_bytes() == f.read_bytes():
                st = g.stat(); os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns)); iguais += 1
            else:
                mudados += 1
        except OSError:
            mudados += 1
    shutil.rmtree(antes, ignore_errors=True)
    return iguais, mudados


def step_projeto(args, work: Path, state: dict, progress):
    proj = work / "projeto"
    antes = None
    if args.do_zero:
        if proj.exists():
            shutil.rmtree(proj)
        shutil.rmtree(proj.with_name(proj.name + ".antes"), ignore_errors=True)
    else:
        antes = guarda_projeto_antigo(proj)
    SEG.verifica_cancelamento(work)
    shutil.copytree(Path(args.ps3recomp) / "templates" / "project", proj)
    cm = proj / "CMakeLists.txt"
    cm.write_text(cm.read_text(encoding="utf-8").replace("project(MyGameRecomp", "project(GOW3Native"), encoding="utf-8")
    if args.lle_libsre:
        add_libsre_lle(args, proj, cm)
    # Diagnóstico do GOW3 (GOW3_WATCHDOG) e o .map do link para resolver os RVAs que ele imprime.
    cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: watchdog e mapa do link\n"
                  f'target_sources(${{PROJECT_NAME}} PRIVATE "{(HERE / "gow3_diag.cpp").as_posix()}")\n'
                  "if(MSVC)\n    target_link_options(${PROJECT_NAME} PRIVATE /MAP)\nendif()\n", encoding="utf-8")
    # Executor nativo das listas EDGE (ligado por padrão; GOW3_WWS_EXEC=0 desliga): as constantes do gerenciador ficam em
    # <trabalho>\wws_exec\gow3_wws_const.h (local, dados do jogo); sem ele o arquivo compila vazio.
    ps3r = Path(args.ps3recomp).resolve()
    cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: executor das listas EDGE\n"
                  f'target_sources(${{PROJECT_NAME}} PRIVATE "{(HERE / "gow3_wws_exec.c").as_posix()}")\n'
                  f'set_source_files_properties("{(HERE / "gow3_wws_exec.c").as_posix()}" PROPERTIES INCLUDE_DIRECTORIES '
                  f'"{(ps3r / "runtime" / "spu").as_posix()};{(ps3r / "include").as_posix()};'
                  f'{(Path(args.trabalho).resolve() / "wws_exec").as_posix()}")\n', encoding="utf-8")
    use_gow3_rsx(proj, cm)
    if args.rsx_rpcs3:
        # O RSX do RPCS3 (ponte gpu/ do ps3recomp, do ps3kit do Arnaldo; GPL-2.0) selecionável com PS3_RSX=rpcs3:
        # gow3_rsx_rpcs3.cpp no exe, ligado à biblioteca da ponte já compilada em --rsx-rpcs3, e o main.cpp
        # gerado dando a memória do jogo à ponte quando ela foi pedida.
        main = proj / "main.cpp"
        mt = main.read_text(encoding="utf-8")
        if "if (!alloc_guest_vm()) {" not in mt:
            raise StepError("main.cpp do modelo mudou: não achei o alloc_guest_vm()")
        mt = mt.replace("if (!alloc_guest_vm()) {", "if (!gow3_rsx_select() && !alloc_guest_vm()) {", 1)
        mt = mt.replace("int main(int argc, char** argv)", 'extern "C" int gow3_rsx_select(void);   /* gow3_rsx_rpcs3.cpp */\n\n'
                        "int main(int argc, char** argv)", 1)
        main.write_text(mt, encoding="utf-8")
        gpu = (Path(args.ps3recomp).resolve() / "gpu").as_posix()
        build = Path(args.rsx_rpcs3).resolve().as_posix()
        cm.write_text(cm.read_text(encoding="utf-8") + "\n# GOW3: RSX do RPCS3 (PS3_RSX=rpcs3), GPL-2.0\n"
                      f'include("{gpu}/ps3rsx.cmake")\n'
                      f'target_sources(${{PROJECT_NAME}} PRIVATE "{(HERE / "gow3_rsx_rpcs3.cpp").as_posix()}")\n'
                      f'ps3rsx_link(${{PROJECT_NAME}} "{build}" SOURCES "{(HERE / "gow3_rsx_rpcs3.cpp").as_posix()}")\n',
                      encoding="utf-8")
    # Arquivos locais opcionais do runtime que só se registram por construtor (código do ps3kit usado com permissão
    # do Arnaldo, fora do patch público): entram direto no exe, porque um objeto não referenciado da biblioteca
    # estática do runtime seria descartado na ligação. Quem não os tem compila igual.
    for extra in sorted((Path(args.ps3recomp) / "runtime" / "spu").glob("*_ps3kit.c")):
        cm.write_text(cm.read_text(encoding="utf-8") + f'target_sources(${{PROJECT_NAME}} PRIVATE "{extra.resolve().as_posix()}")\n',
                      encoding="utf-8")
    if args.spu_jobs:
        add_spu_jobs(args, proj, cm)
    SEG.verifica_cancelamento(work)
    spu_simd(args, cm)
    build = work / "build"
    env = dict(os.environ)
    vs = vs_environment()
    if os.name == "nt":
        if vs is None:
            raise StepError("Visual Studio 2022 (Build Tools) com C++ e clang-cl não encontrado. Instale: "
                            "winget install Microsoft.VisualStudio.2022.BuildTools --override \"--quiet --wait "
                            "--add Microsoft.VisualStudio.Workload.VCTools --add "
                            "Microsoft.VisualStudio.Component.VC.Llvm.Clang --includeRecommended\"")
        env.update(vs)
        cc = ["-DCMAKE_C_COMPILER=clang-cl", "-DCMAKE_CXX_COMPILER=clang-cl"]
    else:
        cc = ["-DCMAKE_C_COMPILER=clang", "-DCMAKE_CXX_COMPILER=clang++"]
    missing = check_tools(env)
    if missing:
        raise StepError("faltam ferramentas: " + ", ".join(missing) + " (winget install Kitware.CMake Ninja-build.Ninja)")
    erro_cxx = check_cxx(env, work)
    if erro_cxx:
        raise StepError("o compilador C++ não compila um <vector> de teste (combinação compilador/STL incompatível? "
                        "use o clang-cl do próprio Visual Studio):\n" + erro_cxx)
    cmd = ["cmake", "-S", proj, "-B", build, "-G", "Ninja", "-DCMAKE_BUILD_TYPE=Release",
           f"-DPS3RECOMP_DIR={Path(args.ps3recomp).resolve()}", f"-DRECOMP_DIR={ppu_reg_locais_dir(args, state)}"] + cc
    if args.spu_dir:
        cmd.append(f"-DSPU_DIR={spu_dir_projeto(args, proj)}")
    elif not args.sem_spu:
        cmd.append(f"-DPORT_SPU_INPUTS={state['elf']}")
    cmd += ffmpeg_cmake_args(args)
    if antes is not None:
        iguais, mudados = reaproveita_iguais(proj, antes)
        print(f"  incremental: {mudados} arquivo(s) gerado(s) mudaram, {iguais} iguais à geração anterior")
    if args.do_zero and build.exists():
        shutil.rmtree(build)
    proc = run(cmd, work, "projeto", env=env)
    if proc.returncode:
        raise StepError("CMake falhou:\n" + tail(log_path(work, "projeto"), 40))
    spu = re.findall(r"Lifted SPU:.*", log_path(work, "projeto").read_text(errors="replace"))
    state.update(build_dir=str(build), spu=spu[-1] if spu else None)
    progress("Projeto configurado" + (f" ({spu[-1]})" if spu else ""))


def step_compilar(args, work: Path, state: dict, progress):
    env = dict(os.environ)
    vs = vs_environment()
    if vs:
        env.update(vs)
    progress("Compilando (a primeira vez leva de 20 a 60 minutos e usa bastante memória)...")
    # Até esta compilação terminar, nenhum exe vale como resultado dela: o build/GOW3Native.exe pode ser o antigo (o
    # ninja só religa no fim). O resultado é a pasta <trabalho>/saida, publicada só depois do sucesso.
    state.pop("exe", None); state.pop("exe_sha256", None)
    t0 = time.time()
    cmd = ["cmake", "--build", state["build_dir"]]
    if args.jobs:
        cmd += ["-j", str(args.jobs)]
    lp = log_path(work, "compilar")
    inicio = lp.stat().st_size if lp.exists() else 0
    proc = run(cmd, work, "compilar", env=env)
    # O log acumula as compilações anteriores: só a saída desta conta.
    with open(lp, "rb") as f:
        f.seek(inicio)
        text = f.read().decode("utf-8", errors="replace")
    # Só as linhas de diagnóstico (arquivo(linha,col): error: ...), não os trechos de código que os warnings
    # citam ("  145 |   DWORD error = ..."), que escondiam o erro real.
    errors = [ln for ln in text.splitlines()
              if re.search(r"\berror( [A-Z]+\d+)?:|FAILED:|fatal error|LNK\d{4}", ln) and " | " not in ln[:12]][:40]
    state.update(build_seconds=round(time.time() - t0), build_errors=errors)
    if proc.returncode:
        raise StepError("compilação falhou:\n" + "\n".join(errors[:20]))
    exe = next((p for p in Path(state["build_dir"]).glob("GOW3Native*") if p.suffix in (".exe", "")), None)
    if exe is None:
        raise StepError("compilação terminou sem GOW3Native")
    if exe.stat().st_mtime < t0 - 1 and "ninja: no work to do" not in text:
        raise StepError(f"compilação terminou sem religar {exe.name} (o arquivo é de antes desta compilação)")
    if args.lle_libsre:
        shutil.copy2(Path(args.lle_libsre) / "libsre_image.bin", exe.parent / "libsre_image.bin")
    if args.ffmpeg:   # as DLLs LGPL do FFmpeg ao lado do .exe (ficam no PC do usuário)
        for dll in (Path(args.ffmpeg) / "bin").glob("*.dll"):
            shutil.copy2(dll, exe.parent / dll.name)
    imp = SEG.Impressoes(work)
    sha = imp.arquivo(exe); imp.salva()
    mapa = exe.with_suffix(".map")
    SEG.publicar_arquivos([exe] + ([mapa] if mapa.is_file() else []), work / "saida",
                          {"exe": exe.name, "sha256": sha, "bytes": exe.stat().st_size,
                           "hora": time.strftime("%Y-%m-%d %H:%M:%S"), "entradas": state.get("_entradas_compilar")})
    state.update(exe=str(exe), exe_bytes=exe.stat().st_size, exe_sha256=sha, saida=str(work / "saida"))
    progress(f"Executável: {exe} ({exe.stat().st_size / 1e6:.0f} MB) em {state['build_seconds'] // 60} min")


MARKERS = {
    "nids_nao_implementados": re.compile(r"[Uu]nimplemented NID|missing NID|unknown NID"),
    "chamadas_indiretas_sem_destino": re.compile(r"unresolved indirect call"),
    "falhas_de_memoria": re.compile(r"(?i)access violation|segfault|guest fault|null read|bad address"),
    "erros": re.compile(r"(?i)\berror\b|fatal"),
}
# Com GCM_FLIPCOUNT=1 o cellGcmSys registra "[flip] N at T ms" a cada flip (todos até 400, depois 1 em 10).
FLIP_RE = re.compile(r"^\[flip\] (\d+) at (\d+) ms", re.M)


def step_rodar(args, work: Path, state: dict, progress):
    exe = state.get("exe")
    if not exe:
        raise StepError("compile antes (passo compilar)")
    env = dict(os.environ)
    env.setdefault("GCM_FLIPCOUNT", "1")
    # O RSX do GOW3 espera os SPUs como no hardware: SEMAPHORE_ACQUIRE bloqueia (as tarefas MLAA
    # liberam o semáforo do quadro) e um salto para si mesmo ("park") espera ser reescrito, sem o
    # atalho de seguir o put. Sem isso o RSX terminava dois quadros de uma vez, o RsxSync disparava
    # duas vezes seguidas, duas tarefas MLAA pulavam um quadro e a thread principal esperava para sempre.
    env.setdefault("GCM_SEMA_ACQUIRE", "1")
    env.setdefault("GCM_PARK_GRACE_MS", "3600000")
    env.setdefault("GCM_PARK_WAIT_MS", "3600000")   # o mesmo ajuste com o nome do ps3kit
    # O player de vídeo do GOW3 pausa o envio de AUs por mais de 1,5 s; o "idle drain" do cellVdec
    # esvaziava o decodificador com flush nessa pausa e todas as AUs P/B seguintes saíam vazias.
    env.setdefault("VDEC_IDLE_DRAIN_MS", "0")
    # Motor de desenho "live draw" (gow3_rsx.cpp): com ele aparecem o logo e a abertura; o backend
    # D3D12 padrão grava os desenhos para o flip e não mostra o que o jogo compõe pela memória.
    env.setdefault("RSX_LIVE_DRAW", "1")
    # A thread de apresentação olha a FIFO sem dormir (GCM_DRAIN_MS=0 do main.cpp do modelo: só cede a CPU): na fase o
    # andador vive estacionado nos buracos que os jobs EDGE preenchem sem avisar ninguém. 4 ms -> 1 ms: ~6,1 -> ~7,1
    # quadros/s; 1 ms -> 0: ~8,3 -> ~8,8. Custa um núcleo girando.
    env.setdefault("GCM_DRAIN_MS", "0")
    # Memória por thread do último motor MFC do ps3recomp (desligada por padrão lá): sem ela o mfc_for, que
    # procura o motor da SPU a cada acesso a canal, era 4 a 5% das threads SPU mais ocupadas na fase.
    env.setdefault("SPU_MFC_LOOKUP_CACHE", "1")
    # Um policy module que fez trabalho roda de novo na mesma SPU sem devolver a vez à thread do kernel
    # do SPURS (cellSpurs.c, spurs_pm_sticky_take): cada devolução custava ~20 us por job EDGE.
    # 1024 (era 64): cada devolução ao kernel podia levar a cadeia EDGE a outra thread/núcleo, com a LS e o código frios
    # no cache (64 -> 100000: ~50 -> ~48,3 us por job). Sem teto, porém, um workload que só podia rodar naquela SPU, ou
    # que o kernel só sonda de tempos em tempos (as listas Wws sem chute), ficava sem vez: o jogo travou 2 vezes em 15
    # na inicialização. 1024 repetições são ~50 ms.
    env.setdefault("SPURS_PM_STICKY", "1024")
    # As listas EDGE (wids 8-10, EDGE0/1/2) em até 3 SPUs ao mesmo tempo. O jogo as registra com maxContention 1, mas
    # monta 3 anéis de saída (um por SPU 0-2, onde a prioridade deixa as listas rodar), e o endereço dos comandos de
    # cada job vem do produtor: a ordem de execução não importa. O rabo da fila EDGE de cada quadro (o PPU espera por
    # ele) encurta. A/B 25/11, 10 pares: +4,2 q/s reais (~14,9 -> ~19,2); 0 travamentos em 40 boots e 20 rodadas.
    # (Os travamentos de antes eram uma corrida nos núcleos EDGE nativos locais, já corrigida.) Vazio desliga.
    # RenderJobs (wid 7) e BatchJobList (wid 5) em até 2 SPUs: com o MLAA liberado (SPU_DMA_PROT_OK) a RenderJobs
    # sozinha numa SPU (~22 ms) virou o portão da EDGE (junção 0x649EEC); em 2 SPUs ela termina em ~12 ms. A/B 02/12,
    # 8 pares: +1,28 q/s reais (22,57 -> 23,85, t 10,8); 40 boots, 1200 s e saves sem falhas. (Testado como
    # 8:4,9:4,10:4,7:2,5:2: a EDGE só roda nas SPUs 0-2, então 4 e 3 dão o mesmo.)
    # 06/12: RenderJobs em até 3 SPUs (7:3). Sozinho é neutro (8 pares, 0,00): o fim dela, a lógica do PPU no começo
    # do quadro e um lote da wid 2 convergem em ~9-10 ms antes de o PPU publicar a ModelServerPrep. Junto com o VMX
    # em SSE do ps3recomp (vmaxfp/vminfp/vcmp*fp/vrefp/vrsqrtefp/vcfsx, que encurta a lógica do PPU): 16 pares +0,86
    # q/s reais (13 de 16, t ~3,4); 30 boots, 1200 s, capturas e saves sem falhas. 7:4 regride (-0,8): a R ocupa as
    # SPUs 0-2 no começo do quadro.
    env.setdefault("SPURS_MAXCONT_WID", "8:3,9:3,10:3,7:3,5:2")
    # A instância SPURS "Little" (o jogo pede 1 SPU) com 2 SPUs: nela ficam a wid 2 (SysMisc) e a wid 6
    # (BrBDblBufWrkld), que disputavam uma SPU só. Com o --spu-pic, a cada quadro o PPU passou a esperar em giro
    # (func_002EAFB0) um lote de jobs da wid 2 antes de publicar a ModelServerPrep (wid 4): em ~43% dos quadros,
    # mediana de 4,6 ms, e a espera acabava exatamente no fim do último job da wid 2. Cada workload continua com a sua
    # contenção máxima (nenhuma lista em duas SPUs); só as duas passam a rodar ao mesmo tempo. A/B 06/12, 8 pares:
    # +1,96 q/s reais (~31 -> ~33, 7 de 7 pares válidos); 51 boots, 1200 s, capturas e saves sem falhas (1 travada
    # de boot da família rara do label 0x51 numa rodada do A/B). Vazio desliga.
    env.setdefault("SPURS_NSPUS", "Little:2")
    # SPURS_PM_AFFINITY=1 (cada thread de SPU num núcleo próprio) dava ~1% (us/job(60s) ~48,0 -> ~47,5), mas travava a
    # abertura às vezes (6 em 34 execuções com ela, 0 em 22 sem): fica desligada.
    # O policy module Wws reenvia o código do job a cada job (~100 mil GETs por segundo): compara só o trecho
    # reenviado e mantém o módulo verificado e o cache de despacho (spu_overlay_note_get). Verificações completas
    # de ~58 KB: ~7 mil -> ~700 por segundo.
    env.setdefault("SPU_OVL_INCREMENTAL", "1")
    # FTZ/DAZ nas threads de SPU (denormais como zero, como o SPU): o float aproximado sem zerar a cada operação
    # (SPU_AX_NOFLUSH) conta com isso.
    env.setdefault("SPU_FTZ", "1")
    # Arredondamento para zero nas threads de SPU (MXCSR), como a precisão simples do SPU: fa/fm/fma truncam e um
    # estouro finito dá +-FLT_MAX em vez de Inf. O build --spu-rz (SPU_AX_RZ, sem os limites dos resultados)
    # precisa dele.
    env.setdefault("SPU_RZ", "1")
    # DMA de SPU em página comprometida que o RSX protege (vigia de escrita/texturas): passa e cai no mesmo
    # tratador de faltas de um store do PPU, em vez de ser descartado como "não comprometido". As tarefas MLAA
    # (quadro em 0x70A80000..) tinham todos os DMAs descartados, cada um pagando um VirtualQuery; com isto o
    # MLAA termina antes e libera a EDGE/RSX (A/B 8 pares 02/12: +3,68 q/s reais). SPU_DMA_PROT_OK=0 desliga.
    env.setdefault("SPU_DMA_PROT_OK", "1")
    # Desvio indireto dos jobs para o próprio slot residente por uma entrada sem o prólogo pesado do resolvedor
    # completo (cadeia serial da ModelServerPrep; A/B 03/12, 8 pares limpos: +0,57 q/s reais). SPU_IB_LEAN=0 desliga.
    env.setdefault("SPU_IB_LEAN", "1")
    if env.get("SPU_RZ") == "0" and getattr(args, "spu_rz", False):
        print("aviso: SPU_RZ=0 com um build --spu-rz (sem limites dos resultados): estouros viram Inf/NaN; "
              "use um build --no-spu-rz para medir sem RZ", file=sys.stderr)
    if args.jogo:
        root = Path(args.jogo)
        if (root / "PS3_GAME").is_dir():
            env["PS3_VFS_ROOT"] = str(root)
    lp = log_path(work, "rodar")
    progress(f"Rodando o GOW3Native por até {args.segundos} s (log: {lp})...")
    t0 = time.time()
    with open(lp, "w", encoding="utf-8", errors="replace") as f:
        proc = subprocess.Popen([exe, state["elf"]], stdout=f, stderr=subprocess.STDOUT, env=env, cwd=work)
        try:
            code = proc.wait(timeout=args.segundos)
            ended = f"terminou sozinho (código {code})"
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(30)
            code = None
            ended = f"ainda rodando após {args.segundos} s (encerrado pelo script)"
    text = lp.read_text(encoding="utf-8", errors="replace")
    counts = {k: len(rx.findall(text)) for k, rx in MARKERS.items()}
    flips = FLIP_RE.findall(text)
    counts["flips"] = int(flips[-1][0]) if flips else 0
    if len(flips) > 1 and int(flips[-1][1]) > 0:
        counts["flips_por_s"] = round(int(flips[-1][0]) * 1000 / int(flips[-1][1]))
    nids = sorted(set(re.findall(r"NID (0x[0-9A-Fa-f]{8})[^\n]*?in module (\w+)", text)))[:60]
    state.update(run_seconds=round(time.time() - t0), run_end=ended, run_code=code, run_counts=counts,
                 run_missing_nids=[f"{m}:{n}" for n, m in nids], run_tail=text.splitlines()[-60:])
    progress(f"Execução: {ended}; " + ", ".join(f"{k}={v}" for k, v in counts.items()))


def step_sementes(args, work: Path, state: dict, progress):
    """Passo opcional (fora da lista padrão): gera na máquina do usuário as sementes dos módulos de job, que não vão
    ao repositório. Roda o exe compilado com SPU_INTERP_PCLOG (cada pc que o interpretador SPU recebe), divide os pcs
    por módulo (native/tools/jobmod_seeds.py) e retraduz os módulos de job com --module-funcs
    (ps3recomp/tools/lift_jobmods.py). Sem sementes o job EDGE passa quase todo pelo interpretador (~950 us/job,
    ~1 q/s); com elas ~35 us/job. Depois: --passos projeto,compilar. Quanto mais do jogo a execução passar (abertura,
    fase, combate), mais entradas o registro cobre; rodar de novo junta as novas às anteriores."""
    if not args.spu_jobs:
        raise StepError("--spu-jobs é necessário (a pasta dos módulos de job a retraduzir)")
    jobs = Path(args.spu_jobs).resolve()
    manifesto = jobs / "jobmods_manifest.json"
    if not manifesto.is_file():
        raise StepError(f"{manifesto} não existe: traduza os módulos de job antes (LEIA-ME, SPUs, passo 3)")
    pcs = log_path(work, "sementes_pcs")
    antigos = sorted((work / "seeds").glob("seeds_*.txt")) if (work / "seeds").is_dir() else []
    if pcs.is_file():
        pcs.unlink()
    falhas = log_path(work, "sementes_falhas")   # alvos de desvio indireto sem função traduzida (SPU_MISS_PCLOG)
    if falhas.is_file():
        falhas.unlink()
    os.environ["SPU_INTERP_PCLOG"] = str(pcs)
    os.environ["SPU_MISS_PCLOG"] = str(falhas)
    segundos = args.segundos
    args.segundos = args.segundos_sementes
    try:
        step_rodar(args, work, state, progress)
    finally:
        args.segundos = segundos
        os.environ.pop("SPU_INTERP_PCLOG", None)
        os.environ.pop("SPU_MISS_PCLOG", None)
    if not pcs.is_file() or pcs.stat().st_size == 0:
        raise StepError(f"a execução não gravou pcs em {pcs} (o jogo chegou a rodar jobs?)")
    entradas = [str(pcs)] + (["--falhas", str(falhas)] if falhas.is_file() and falhas.stat().st_size else [])
    antigas = {a.name: set(a.read_text().split()) for a in antigos}   # as sementes de execuções anteriores
    tools = Path(args.ps3recomp).resolve() / "tools"
    seeds_py = Path(__file__).resolve().parent.parent / "tools" / "jobmod_seeds.py"
    r = subprocess.run([sys.executable, str(seeds_py), "--trabalho", str(work), "--manifesto", str(manifesto)] + entradas,
                       capture_output=True, text=True)
    if r.returncode:
        raise StepError("jobmod_seeds.py: " + (r.stderr or r.stdout)[-2000:])
    progress("sementes por módulo: " + " ".join(r.stderr.split()))
    mf = re.findall(r'"(--module-funcs=[^"]+)"', r.stdout)
    if antigas:   # junta as sementes que já existiam às novas (o jobmod_seeds.py grava só as desta execução)
        for nome, velhas in antigas.items():
            novo = work / "seeds" / nome
            atuais = set(novo.read_text().split()) if novo.is_file() else set()
            novo.write_text("".join(f"{x}\n" for x in sorted(velhas | atuais, key=lambda v: int(v, 16))))
    ja = {m.split("=", 1)[1].split("=", 1)[0] for m in mf}
    for nome in antigas:   # módulos que só têm sementes de execuções anteriores
        prefixo = nome[len("seeds_"):-len(".txt")]
        if prefixo not in ja:
            mf.append(f"--module-funcs={prefixo}=@{(work / 'seeds' / nome).as_posix()}")
    lift = [sys.executable, str(tools / "lift_jobmods.py"), "--engine-elf", str(work / "EBOOT.ELF"), "--base-zero",
            "--out", str(jobs), "--register", str(jobs / "jobmods_register.c")] + mf
    progress(f"retraduzindo os módulos de job com {len(mf)} listas de sementes...")
    r = subprocess.run(lift, capture_output=True, text=True)
    if r.returncode:
        raise StepError("lift_jobmods.py: " + (r.stderr or r.stdout)[-2000:])
    state["sementes"] = {"modulos": len(mf), "pcs": str(pcs)}
    progress("sementes prontas: rode --passos projeto,compilar")


def step_ciclos(args, work: Path, state: dict, progress):
    """Passo opcional (fora da lista padrão): gera na máquina do usuário as especificações da fusão de laços SPU
    (--spu-fundir-ciclo), que dependem de contagens no jogo e não vão ao repositório. Instrumenta os saltos entre
    funções dos módulos de job já processados (native/tools/ciclos_instr.py), compila, roda o jogo e, das contagens,
    escreve <trabalho>/ciclos/ciclos.txt (native/tools/ciclos_specs.py). Depois: --passos projeto,compilar (o passo
    projeto usa o arquivo sozinho quando --spu-fundir-ciclo não é dado; ele também regrava as fontes sem a
    instrumentação). Medido em 02/12: +0,6 q/s reais. Quanto mais do jogo a execução passar, melhores as contagens."""
    rl = work / "projeto" / "spu_jobs_rl"
    fontes = sorted(rl.glob("jobmod_*/spu_recomp.c"))
    if not args.spu_reg_locais or not fontes:
        raise StepError("o passo ciclos precisa do projeto com os módulos de job processados (--spu-reg-locais e "
                        "--spu-jobs; rode antes --passos projeto)")
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
    from ciclos_instr import instrumenta
    total = 0
    for f in fontes:
        total += instrumenta(str(f))[1]
    progress(f"saltos instrumentados: {total} em {len(fontes)} módulos; compilando...")
    step_compilar(args, work, state, progress)
    segundos = args.segundos
    args.segundos = args.segundos_ciclos
    try:
        step_rodar(args, work, state, progress)
    finally:
        args.segundos = segundos
    lp = log_path(work, "rodar")
    specs_py = Path(__file__).resolve().parent.parent / "tools" / "ciclos_specs.py"
    r = subprocess.run([sys.executable, str(specs_py), str(lp)], capture_output=True, text=True)
    linhas = [x for x in r.stdout.split() if x.count(":") == 2]
    if r.returncode or not linhas:
        raise StepError("sem contagens de saltos no log da execução (o jogo chegou a rodar jobs?) "
                        + (r.stderr or "")[-1000:])
    destino = work / "ciclos" / "ciclos.txt"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text("".join(x + "\n" for x in linhas), encoding="utf-8")
    state["ciclos"] = {"especificacoes": len(linhas), "arquivo": str(destino)}
    progress(f"{len(linhas)} especificações em {destino}: rode --passos projeto,compilar")


def step_executor(args, work: Path, state: dict, progress):
    """Passo opcional (fora da lista padrão): gera na máquina do usuário as constantes do executor nativo das listas
    EDGE (<trabalho>/wws_exec/gow3_wws_const.h, dados do gerenciador do jogo: não vão ao repositório). Roda o exe com
    o executor desligado e SPU_WWSDUMP (execuções do gerenciador Wws traduzido gravadas inteiras), tira delas o
    estado estável (native/tools/wws_gera_const.py, que confere cada regra simulando o executor sobre as gravações)
    e apaga o despejo. Sem o cabeçalho o gow3_wws_exec.c compila vazio e as listas rodam no gerenciador traduzido.
    Depois: --passos projeto,compilar."""
    dump = work / "logs" / "wwsdump.bin"
    if dump.is_file():
        dump.unlink()
    (work / "logs").mkdir(parents=True, exist_ok=True)
    os.environ["SPU_WWSDUMP"] = f"{dump},{args.executor_inicio},{args.executor_execucoes}"
    os.environ["GOW3_WWS_EXEC"] = "0"
    segundos = args.segundos
    args.segundos = args.executor_inicio + 90
    try:
        step_rodar(args, work, state, progress)
    finally:
        args.segundos = segundos
        os.environ.pop("SPU_WWSDUMP", None)
        os.environ.pop("GOW3_WWS_EXEC", None)
    if not dump.is_file() or dump.stat().st_size < (1 << 20):
        raise StepError(f"o despejo {dump} ficou vazio: a execução chegou às listas EDGE (fase com geometria)?")
    destino = work / "wws_exec"
    destino.mkdir(exist_ok=True)
    gera = Path(__file__).resolve().parent.parent / "tools" / "wws_gera_const.py"
    h = destino / "gow3_wws_const.h"
    r = subprocess.run([sys.executable, str(gera), str(dump), str(h)], capture_output=True, text=True,
                       cwd=str(gera.parent))
    progress("executor: " + " | ".join(l for l in r.stdout.splitlines() if l.strip())[-600:])
    if r.returncode or not h.is_file():
        raise StepError("wws_gera_const.py: " + (r.stderr or r.stdout)[-2000:])
    m = re.search(r"entrada idêntica (\d+)/(\d+), fim idêntico (\d+)/(\d+)", r.stdout)
    if not m or int(m.group(2)) == 0 or int(m.group(1)) < 0.9 * int(m.group(2)) or int(m.group(3)) < 0.9 * int(m.group(4)):
        h.unlink()
        raise StepError("a simulação do executor não bate com as gravações (cabeçalho apagado): " + (m.group(0) if m else "?"))
    dump.unlink()
    state["executor"] = {"cabecalho": str(h), "simulacao": m.group(0)}
    progress("executor pronto: rode --passos projeto,compilar")


def step_jobs(args, work: Path, state: dict, progress):
    """Passo opcional: módulos de job Wws gerados e completados no PC do usuário, com cobertura (gow3_jobs.py)."""
    import gow3_jobs
    gow3_jobs.step_jobs(args, work, state, progress, step_rodar, run, StepError)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jogo", help="pasta do jogo (a que contém PS3_GAME)")
    ap.add_argument("--elf", help="EBOOT.ELF já gerado (senão usa o do analisador ou o RPCS3)")
    ap.add_argument("--rpcs3", help="rpcs3.exe (para gerar o EBOOT.ELF, se preciso)")
    ap.add_argument("--ps3recomp", required=True, help="checkout do ps3recomp (versão fixada + patches do projeto)")
    ap.add_argument("--trabalho", required=True, help="pasta de trabalho (tudo o que é gerado fica aqui)")
    ap.add_argument("--passos", default=",".join(STEPS), help="passos a rodar, em ordem (padrão: todos)")
    ap.add_argument("--executor-inicio", type=int, default=120,
                    help="passo executor: segundos até começar a gravar as execuções do gerenciador")
    ap.add_argument("--executor-execucoes", type=int, default=400,
                    help="passo executor: execuções gravadas (~1 MB cada)")
    ap.add_argument("--segundos-ciclos", type=int, default=300,
                    help="duração da execução do passo ciclos (opcional; ver step_ciclos)")
    ap.add_argument("--segundos-jobs", type=int, default=420,
                    help="duração da rodada de captura do passo jobs (roteiro fixo: Novo Jogo e ataques)")
    ap.add_argument("--jobs-reusar-captura", action="store_true",
                    help="passo jobs sem rodar o jogo: reprocessa os registros da última captura (<trabalho>/jobs)")
    ap.add_argument("--segundos-sementes", type=int, default=300,
                    help="duração da execução do passo sementes (opcional; ver step_sementes)")
    ap.add_argument("--arquivos", type=int, default=96, help="arquivos .cpp da tradução (mais = menos memória por arquivo)")
    ap.add_argument("--jobs", type=int, help="compilações em paralelo (padrão: o do Ninja)")
    ap.add_argument("--segundos", type=int, default=120, help="tempo de execução no passo rodar")
    ap.add_argument("--toc", help="TOC explícito (só para ELFs de teste com descritores ELFv1)")
    ap.add_argument("--sem-spu", action="store_true", help="não traduzir os programas SPU embutidos")
    ap.add_argument("--lle-libsre", help="pasta da libsre relocada e recompilada (lifted/, libsre_image.bin): "
                                         "a LFQueue passa a rodar o código real da Sony")
    ap.add_argument("--pular-videos", action="store_true",
                    help="aplica numa cópia local do EBOOT o patch 'Skip any videos with X' (EBOOT 1.00): "
                         "o X pula os vídeos, como no RPCS3")
    ap.add_argument("--patch-rpcs3", action="append", default=[], metavar="NOME",
                    help="aplica ao EBOOT (cópia local) um patch PPU do patch.yml do RPCS3, pelo nome do RPCS3 "
                         "(repetível). native/tools/rpcs3_patches.py --listar mostra os do GOW3 1.00")
    ap.add_argument("--patch-yml", help="patch.yml do RPCS3 (padrão: <pasta do rpcs3>/patches/patch.yml)")
    ap.add_argument("--do-zero", action="store_true",
                    help="apaga projeto/ e build/ antes de gerar (sem isso, só os arquivos gerados que mudaram recompilam)")
    ap.add_argument("--spu-jobs", help="pasta dos módulos de job Wws traduzidos por "
                                       "tools/lift_jobmods.py --engine-elf (rodam nativos, não no interpretador)")
    ap.add_argument("--ffmpeg", help="FFmpeg LGPL compartilhado (pasta com include/ e bin/, mesma série das DLLs): "
                                     "o cellVdec decodifica os vídeos do jogo")
    ap.add_argument("--spu-reg-locais", action=argparse.BooleanOptionalAction, default=True,
                    help="registradores SPU dos módulos de job em variáveis locais de cada função (padrão: ligado)")
    ap.add_argument("--spu-ls-diag", action="store_true",
                    help="compila as sondas de LS do runtime SPU (SPU_LS_WATCH etc.) no código traduzido")
    ap.add_argument("--spu-opt", default="",
                    help="opções de otimização das fontes SPU no lugar de -O2;-mllvm;-pre-RA-sched=list-burr;-DSPU_CFLT_INT;-DSPU_FCMP_HOST=1;-DSPU_CFL_CVT=1, separadas por ;")
    ap.add_argument("--spu-rz", action=argparse.BooleanOptionalAction, default=True,
                    help="float aproximado sem os limites dos resultados (SPU_AX_RZ, padrão); conta com SPU_RZ=1 no rodar. "
                         "--no-spu-rz volta aos limites (para rodar com SPU_RZ=0)")
    ap.add_argument("--spu-float", choices=["aprox", "exato"], default="aprox",
                    help="ponto flutuante do SPU: aprox = operações do host (como o RPCS3); exato = bit a bit")
    ap.add_argument("--sem-fundir", action="store_true",
                    help="não juntar a função SPU traduzida com o trecho seguinte (spu_inline_fallthrough.py)")
    ap.add_argument("--fundir-linhas", type=int, default=500, help="tamanho máximo de uma função fundida")
    ap.add_argument("--spu-fundir-ciclo", default=None,
                    help="trechos de laços SPU anexados a uma função: <módulo>:<anfitriã>:<trecho>,<trecho>;... "
                         "(ex. 912f:4948:4C00; @arquivo lê de um arquivo; ps3recomp tools/spu_fuse_cycle.py; padrão: "
                         "<trabalho>/ciclos/ciclos.txt quando existe, gerado pelo passo ciclos)")
    ap.add_argument("--spu-pic", default="",
                    help="módulos SPU independentes de posição a traduzir (ps3recomp tools/spu_pic_lift.py): "
                         "<ea>:<tam>:<cmp>:<ini>-<fim>[/...][;...] ou @arquivo; no jogo SPU_PIC=0 desliga, 2 = sombra")
    ap.add_argument("--spu-ganchos", default="",
                    help="pasta com ganchos.json: chamadas nativas inseridas em funções SPU traduzidas (só local; "
                         "padrão: <trabalho>/edge_nativo, quando existe)")
    ap.add_argument("--sem-ganchos", action="store_true", help="não aplicar os ganchos nativos")
    ap.add_argument("--rsx-rpcs3", metavar="PASTA",
                    help="liga o RSX do RPCS3 (ps3recomp gpu/, compilado nessa pasta com MSVC: ninja ps3rsx_flip_smoke); "
                         "o exe usa a ponte por padrão (PS3_RSX=live volta ao live draw). O exe fica sob GPL-2.0")
    ap.add_argument("--spu-shufb-inv", action=argparse.BooleanOptionalAction, default=True,
                    help="shufb cujo b e c o laço não muda viram spu_shufb_k (tools/spu_shufb_inv.py): mesmo resultado, "
                         "o compilador tira do laço a parte de b e c (2 instruções e 2 registradores por shufb no laço)")
    ap.add_argument("--spu-recarga", action=argparse.BooleanOptionalAction, default=True,
                    help="módulos de job: depois de uma chamada a uma função do módulo, relê só os registradores que "
                         "quem chama lê antes de redefinir; os que a chamada escreve ficam valendo em ctx->gpr e as "
                         "gravações de volta do valor velho saem (tools/spu_call_reload.py); padrão desde 15/11, --no-spu-recarga desliga")
    ap.add_argument("--spu-fundir-folha", action="append", default=None, metavar="MOD:END",
                    help="cola a folha reta MOD:END no lugar de cada chamada direta dela no módulo "
                         "(tools/spu_fuse_leaf.py); a função original fica para os outros caminhos. Padrão desde "
                         "17/11: 912f:4C48 (exata nas capturas 208s/208c, lista 4 -6,4%%, SPU total -2,5%%); dar a "
                         "opção troca a lista, --sem-fundir-folha desliga")
    ap.add_argument("--sem-fundir-folha", action="store_true", help="não funde nenhuma folha (ver --spu-fundir-folha)")
    ap.add_argument("--spu-ls-espelho", action="store_true",
                    help="módulos de job com lqd/stqd em ls + desloc + (base & 0x3FFF0) (tools/spu_ls_disp.py); o "
                         "runtime passa a dar a cada contexto uma LS com 64 KB espelhados de cada lado (SPU_LS_MIRROR)")
    ap.add_argument("--spu-pn", action="store_true",
                    help="módulos de job com corpos preserve_none e invólucros na convenção padrão (tools/spu_cc_pn.py): "
                         "as chamadas e saltos diretos entre funções traduzidas não salvam rbx..r15/xmm6-15")
    ap.add_argument("--float-ls", action="store_true",
                    help="operando de float que vem direto de uma leitura da LS marcado SPU_AXL (em vez de SPU_AXI); "
                         "com -DSPU_AXL_NOCLAMP=1 nas fontes SPU ele fica sem o limite (estudo)")
    ap.add_argument("--sem-fluxo-float", dest="fluxo_float", action="store_false",
                    help="sem o mark_body_flow do spu_float_inputs (padrão: um operando de float fica sem SPU_AXI também "
                         "depois de rótulos e cópias, quando todo caminho o traz de outra operação de float; -2%% por job EDGE)")
    ap.add_argument("--sem-cadeias", action="store_true",
                    help="limitar a ±FLT_MAX também os resultados de float que só alimentam outra operação de float")
    ap.add_argument("--spu-ibl", action="store_true",
                    help="desvios indiretos do gerenciador Wws direto para as funções dele (tools/spu_ibl.py, do SPU_IBL do "
                         "ps3kit); em tempo de execução só com SPU_IBL=1")
    ap.add_argument("--spu-vivos", choices=["nao", "seguro", "abi", "abi-jobs", "abi-auto"], default="seguro",
                    help="gravar de volta só os registradores SPU vivos nas saídas das funções (spu_live_flush.py)")
    ap.add_argument("--fundir-trechos", type=int, default=4, help="quantos trechos seguintes fundir no máximo")
    ap.add_argument("--spu-pgo", default="",
                    help="PGO do código SPU: 'gerar' instrumenta; um arquivo .profdata compila com o perfil")
    ap.add_argument("--ppu-restrict", action="store_true",
                    help="código PPU traduzido com o contexto __restrict. QUEBRA o jogo (05/11: fica preso antes da fase, a 72 flips/s): algum código depende do contexto visto por outro caminho. Só para investigar.")
    ap.add_argument("--ppu-reg-locais", default="",
                    help="arquivo com funções PPU (func_XXXXXXXX por linha) a traduzir com os registradores em variáveis locais")
    ap.add_argument("--ppu-avx2", action="store_true",
                    help="(padrão desde 03/12; mantido por compatibilidade) código PPU traduzido com -mavx2 -mfma")
    ap.add_argument("--sem-ppu-avx2", action="store_true",
                    help="código PPU traduzido sem -mavx2 -mfma (sem o caminho rápido de float do VMX)")
    ap.add_argument("--runtime-pgo", default="",
                    help="PGO da biblioteca do runtime: 'gerar' instrumenta; um arquivo .profdata compila com o perfil")
    ap.add_argument("--runtime-opt", default="",
                    help="opções extras do compilador para a biblioteca do runtime, separadas por ';' (use --runtime-opt=...)")
    ap.add_argument("--ppu-pgo", default="",
                    help="PGO do código PPU traduzido: 'gerar' instrumenta; um arquivo .profdata compila com o perfil")
    ap.add_argument("--spu-simd", choices=["avx2", "sse41"], default="avx2",
                    help="SIMD do host no código SPU traduzido: avx2 (padrão, com FMA3) ou sse41 (CPUs sem AVX2)")
    ap.add_argument("--spu-dir", help="SPU_DIR já montada (programas SPU e policy modules recompilados por fora)")
    ap.add_argument("--retomar", action="store_true",
                    help="pula carregar/traduzir quando a última execução deles terminou bem, as entradas são as mesmas e "
                         "as saídas ainda são as publicadas (logs/execucoes.jsonl); o compilar retoma pelo ninja")
    args = ap.parse_args()
    # Saída num pipe com página de código (cp1252) não derruba o builder por um caractere de um log de erro.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    # Reserva da tarefa (só no PC do projeto: Projetos/GOW3_trabalho/ferramentas/reserva.py ao lado do checkout; o CI e
    # outros usuários não têm esse arquivo e não são afetados): sem o GOW3_RESERVA_TOKEN da reserva atual, recusa.
    reserva = HERE.parents[2] / "GOW3_trabalho" / "ferramentas" / "reserva.py"
    if reserva.is_file():
        rc = subprocess.run([sys.executable, str(reserva), "consultar", "--token", os.environ.get("GOW3_RESERVA_TOKEN", ""),
                             "--etapa"]).returncode
        if rc:
            print("RECUSADO: gow3_build.py sem a reserva da tarefa (GOW3_RESERVA_TOKEN), ou com PAUSA / bloco vencido. "
                  "Rode por: python GOW3_trabalho/ferramentas/reserva.py executar --token <token> -- ...")
            return 7
    if not args.elf and not args.jogo:
        ap.error("indique --jogo ou --elf")
    work = Path(args.trabalho).resolve()
    work.mkdir(parents=True, exist_ok=True)
    # Sem o gow3_libsre_lle.cpp o PARAM.SFO não é lido (título BLES00000) e o jogo para antes do logo:
    # a libsre já preparada na pasta de trabalho entra sozinha.
    padrao_lle = work / "firmware" / "libsre_lle"
    if not args.lle_libsre and (padrao_lle / "libsre_image.bin").is_file():
        args.lle_libsre = str(padrao_lle)
        print(f"--lle-libsre não indicado: usando {padrao_lle}")
    state_file = work / "estado.json"
    state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.is_file() else {}
    resumo = work / "resumo.txt"

    def progress(msg):
        line = time.strftime("%H:%M:%S ") + msg
        print(line, flush=True)
        with open(resumo, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    funcs = {"elf": step_elf, "carregar": step_carregar, "traduzir": step_traduzir, "projeto": step_projeto,
             "compilar": step_compilar, "rodar": step_rodar, "sementes": step_sementes,
             "executor": step_executor, "ciclos": step_ciclos, "jobs": step_jobs}
    steps = [s.strip() for s in args.passos.split(",") if s.strip()]
    for s in steps:
        if s not in funcs:
            ap.error(f"passo desconhecido: {s} (passos: {', '.join(STEPS)}, sementes, executor, ciclos, jobs)")
    try:
        trava = SEG.Trava(work).__enter__()
    except RuntimeError as e:
        progress(f"RECUSADO: {e}")
        return 3
    try:
        return executa_passos(args, work, state, state_file, steps, funcs, progress)
    finally:
        trava.__exit__(None, None, None)


def entradas_do_passo(s: str, args, work: Path, state: dict, imp) -> dict:
    """O que determina a saída de cada passo (impressões); vai para logs/execucoes.jsonl e decide o --retomar."""
    e = {}
    elf = Path(state["elf"]) if state.get("elf") else None
    ps3r = SEG.estado_git(Path(args.ps3recomp))
    if s == "elf":
        e = {"jogo": args.jogo, "elf": args.elf, "pular_videos": args.pular_videos, "patch_rpcs3": args.patch_rpcs3}
    elif s in ("carregar", "traduzir") and elf and elf.is_file():
        e = {"elf": imp.arquivo(elf), "ps3recomp": ps3r}
        if s == "traduzir":
            e.update(arquivos=args.arquivos, toc=args.toc, code_end=state.get("code_end"),
                     functions=imp.arquivo(Path(state["functions_json"])) if state.get("functions_json") else None,
                     imports=imp.arquivo(Path(state["imports_json"])) if state.get("imports_json") else None)
    elif s in ("projeto", "compilar"):
        so_rodar = {"passos", "segundos", "retomar", "executor_inicio", "executor_execucoes", "segundos_ciclos",
                    "segundos_sementes", "segundos_jobs", "jobs_reusar_captura"}
        e = {"opcoes": imp.valor({k: v for k, v in vars(args).items() if k not in so_rodar}), "ps3recomp": ps3r,
             "gowps3": SEG.estado_git(HERE.parents[1]),
             "traducao": (SEG.Registro(work).ultima("traduzir", "ok") or {}).get("saidas")}
    return e


def saidas_do_passo(s: str, work: Path, state: dict, imp) -> dict:
    if s == "carregar" and state.get("functions_json"):
        d = Path(state["functions_json"]).parent
        return {"analise": imp.pasta(d, "*.json")} if d.is_dir() else {}
    if s == "traduzir" and state.get("recomp_dir") and Path(state["recomp_dir"]).is_dir():
        return {"recompiled": imp.pasta(Path(state["recomp_dir"]))}
    if s == "compilar" and state.get("exe_sha256"):
        return {"exe": state["exe_sha256"]}
    return {}


def executa_passos(args, work, state, state_file, steps, funcs, progress) -> int:
    reg = SEG.Registro(work)
    imp = SEG.Impressoes(work)
    pedido = work / SEG.CANCELAR
    if pedido.exists():   # pedido de uma execução anterior: não vale para esta
        pedido.unlink()
        progress(f"{SEG.CANCELAR} antigo removido (era de uma execução anterior)")
    for d in ("analise", "recompiled", "saida"):
        m = SEG.recupera_pasta(work / d)
        if m:
            progress(m)
    ok = True
    for s in steps:
        progress(f"== {s} ==")
        t0 = time.time()
        entradas = entradas_do_passo(s, args, work, state, imp)
        if s == "compilar":
            state["_entradas_compilar"] = entradas
        if args.retomar and s in ("carregar", "traduzir"):
            # a última execução BEM-SUCEDIDA: as que falharam ou foram canceladas não publicaram nada
            ult = reg.ultima(s, "ok")
            if (ult and ult.get("entradas") == entradas and entradas
                    and ult.get("saidas") and saidas_do_passo(s, work, state, imp) == ult.get("saidas")):
                progress(f"{s}: retomado (mesmas entradas; saídas publicadas intactas)")
                reg.grava({"etapa": s, "fase": "fim", "resultado": "ok", "retomado": True, "entradas": entradas,
                           "saidas": ult["saidas"], "hora": time.strftime("%Y-%m-%d %H:%M:%S"), "segundos": 0})
                continue
        reg.grava({"etapa": s, "fase": "inicio", "entradas": entradas, "hora": time.strftime("%Y-%m-%d %H:%M:%S")})
        resultado, motivo = "ok", None
        try:
            if pedido.exists():
                raise SEG.Cancelado(f"pedido de cancelamento ({pedido}) antes do passo")
            funcs[s](args, work, state, progress)
            state.setdefault("steps", {})[s] = {"ok": True, "seconds": round(time.time() - t0)}
        except SEG.Cancelado as error:
            resultado, motivo = "cancelado", str(error)
        except KeyboardInterrupt:
            resultado, motivo = "cancelado", "Ctrl+C"
        except (StepError, subprocess.SubprocessError, OSError) as error:
            resultado, motivo = "falhou", str(error)[:4000]
        except Exception as error:   # erro inesperado de uma etapa: registrado como falha, com o tipo
            import traceback
            traceback.print_exc()
            resultado, motivo = "falhou", f"{type(error).__name__}: {error}"[:4000]
        if resultado != "ok":
            state.setdefault("steps", {})[s] = {"ok": False, "seconds": round(time.time() - t0), "error": motivo,
                                                 "resultado": resultado}
            progress(f"{'CANCELADO' if resultado == 'cancelado' else 'FALHOU'} em {s}: {motivo}")
            ok = False
        reg.grava({"etapa": s, "fase": "fim", "resultado": resultado, "motivo": motivo, "entradas": entradas,
                   "saidas": saidas_do_passo(s, work, state, imp) if resultado == "ok" else {},
                   "hora": time.strftime("%Y-%m-%d %H:%M:%S"), "segundos": round(time.time() - t0)})
        imp.salva()
        state.pop("_entradas_compilar", None)
        state_file.write_text(json.dumps(state, indent=1, ensure_ascii=False), encoding="utf-8")
        if not ok:
            break
    if ok:
        progress("TUDO CERTO")
    else:
        progress("PAROU (veja logs\\ e estado.json)" + ("" if "exe" in state else
                 "; nenhum executável novo foi publicado (o último bom continua em saida\\)"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
