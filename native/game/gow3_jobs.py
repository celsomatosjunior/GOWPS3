# SPDX-License-Identifier: GPL-2.0-only
"""Passo `jobs` do gow3_build.py: a pasta dos módulos de job Wws (--spu-jobs) gerada no PC do usuário, a partir da
cópia dele do jogo, com cobertura registrada.

1. base: se a pasta não tem jobmods_manifest.json, traduz os módulos de job embutidos no EBOOT.ELF da pasta de trabalho
   (ps3recomp tools/lift_jobmods.py --engine-elf --base-zero), sem sementes;
2. captura: roda o exe já compilado com essa pasta por um ROTEIRO FIXO de botões (PAD_SCRIPT, sem ler a tela: X a cada
   15 s = Novo Jogo, dificuldade, pular a cinemática; depois ataques) com SPU_INTERP_PCLOG (cada entrada de código SPU
   que caiu no interpretador) e SPU_MISS_PCLOG (alvos de desvio indireto sem função traduzida);
3. cobertura: por módulo do manifesto, quantas entradas distintas caíram no interpretador e quantos desvios ficaram sem
   destino; código fora dos módulos conhecidos (cabeçalho da LS 0x4000 que não é um módulo do EBOOT) conta à parte;
   sinais do roteiro (menu, jogo novo, carregamento, flips) mostram até onde a rodada chegou;
4. sementes (native/tools/jobmod_seeds.py, somadas às de rodadas anteriores) e nova tradução em <pasta>.novo, publicada
   só no fim (troca atômica; a anterior fica até a nova estar completa).

Depois: --passos projeto,compilar e de novo jobs. A cobertura converge quando uma rodada não traz semente nova dentro dos
módulos (cobertura.json: "sementes_novas": 0). Tudo fica em <trabalho> e na pasta --spu-jobs: código traduzido e
sementes são derivados do jogo e nunca vão ao repositório; cobertura.json guarda só contagens e nomes de módulo
(hash do conteúdo), sem bytes do jogo.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import struct
import subprocess
import sys
import time
from pathlib import Path

import gow3_build_seguro as SEG

# Roteiro fixo (segundos desde o início do exe; máscaras do cellPad: CROSS 0x4000, SQUARE 0x8000, TRIANGLE 0x1000).
# X a cada 15 s até 220 s: o roteiro dos testes de inicialização (sinais menu -> créditos -> jogo novo -> carregamento
# em 30 de 30 execuções, 15/12); no jogo X só pula. Depois, ataques (quadrado, quadrado, triângulo) a cada 1 s.
def roteiro_padrao(segundos: int) -> str:
    ev = [f"{t}:0x4000" for t in [15, 30, 45, 60, 75] + list(range(100, 221, 15))]
    golpes = ["0x8000", "0x8000", "0x1000"]
    t, i = 225, 0
    while t < segundos - 2 and len(ev) < 256:
        ev.append(f"{t}:{golpes[i % 3]}")
        t += 1; i += 1
    return ",".join(ev)


# Roteiro "horda" (GOW3_JOBS_ROTEIRO=horda): carrega o save mais recente, que precisa ser o AUTOSAVE de um ponto de combate
# (no desenvolvimento, o da horda da referência do benchmark). A sequência é a do guia do benchmark (BAIXO 2 s depois do
# menu, X aos 5, 10, 15 e 20 s; ataques a partir de 16 s), em tempo fixo: o menu aparece aos 13,0-13,5 s (30 de 30
# inicializações, 17/12), então os tempos são menu + 13,5 s, com folga de 3 s ou mais entre teclas.
def roteiro_horda(segundos: int, menu_s: float = 13.5) -> str:
    ev = [f"{menu_s + 2:.1f}:0x0040"] + [f"{menu_s + d:.1f}:0x4000" for d in (5, 10, 15, 20)]
    golpes = ["0x8000", "0x8000", "0x1000"]
    t, i = menu_s + 16, 0
    passo = max(1.0, (segundos - 2 - t) / (256 - len(ev) - 4))   # o PAD_SCRIPT guarda 256 eventos: espaça até o fim
    while t < segundos - 2 and len(ev) < 256:
        if all(abs(t - (menu_s + d)) > 0.6 for d in (5, 10, 15, 20)):
            ev.append(f"{t:.1f}:{golpes[i % 3]}"); i += 1
        t += passo
    return ",".join(ev)


def save_mais_recente(work: Path) -> str | None:
    sd = work / "gamedata" / "dev_hdd0" / "home" / "00000001" / "savedata"
    sfos = sorted(sd.glob("*/PARAM.SFO"), key=lambda p: p.stat().st_mtime, reverse=True) if sd.is_dir() else []
    return sfos[0].parent.name if sfos else None


def roteiro_falhou(escolha: str, sinais: dict) -> str | None:
    """O roteiro horda só vale se o log mostra o carregamento do AUTOSAVE (e o menu antes dele)."""
    if escolha != "horda":
        return None
    if not sinais.get("menu"):
        return "roteiro horda: a rodada não chegou ao menu (veja logs/rodar.log); captura marcada como falha"
    if not sinais.get("carrega_autosave"):
        return ("roteiro horda: o log não mostra o carregamento do AUTOSAVE (LOAD complete for 'BCES00510-AUTOSAVE'); "
                "captura marcada como falha, sem sementes")
    return None


SINAIS = {"menu": r"cellSaveData\] ListAutoLoad", "jogo_novo": r"SAVE dir=.BCES00510-AUTOSAVE",
          "carrega_autosave": r"LOAD complete for 'BCES00510-AUTOSAVE'",
          "carregamento": r"CINEMATICS/PSDNINT", "roteiro": r"\[cellPad\] PAD_SCRIPT:"}


def _segmentos(elf: bytes):
    phoff, = struct.unpack_from(">Q", elf, 0x20)
    phnum, = struct.unpack_from(">H", elf, 0x38)
    out = []
    for i in range(phnum):
        t, _fl, off, va, _pa, fsz = struct.unpack_from(">IIQQQQ", elf, phoff + i * 56)
        if t == 1:
            out.append((off, va, fsz))
    return out


def cobertura(elf_path: Path, manifesto: list, pcs: Path, falhas: Path) -> dict:
    """Contagens por módulo das entradas no interpretador e dos desvios sem destino (arquivos do runtime)."""
    elf = elf_path.read_bytes()
    segs = _segmentos(elf)
    por_ea = {x["ea"]: x for x in manifesto}

    def modulo(hdr_hex: str, cache={}):
        if hdr_hex not in cache:
            at = elf.find(bytes.fromhex(hdr_hex)) if hdr_hex.strip("0") else -1
            va = next((v + at - o for o, v, f in segs if at != -1 and o <= at < o + f), None)
            cache[hdr_hex] = por_ea.get(va)
        return cache[hdr_hex]

    mods = {x["name"]: {"interp": 0, "sem_destino": 0, "funcoes_traduzidas": x.get("funcs")} for x in manifesto}
    fora = {"interp_fora_de_modulo": 0, "sem_destino_fora_de_modulo": 0, "interp_fora_da_imagem": 0,
            "sem_destino_fora_da_imagem": 0, "abaixo_de_0x4000": 0, "cabecalhos_desconhecidos": 0, "linhas_invalidas": 0}
    regioes = {}
    desconhecidos = set()
    for arq, chave in ((pcs, "interp"), (falhas, "sem_destino")):
        if not arq.is_file():
            continue
        for linha in open(arq, encoding="ascii", errors="replace"):
            f = linha.split()
            # o runtime escreve de várias threads: uma linha pode sair cortada ou misturada; conta e ignora
            if (len(f) < 4 or not f[3].startswith("hdr=") or not re.fullmatch(r"[0-9A-Fa-f]{32}", f[3][4:])
                    or not re.fullmatch(r"0x[0-9A-Fa-f]+", f[1])):
                fora["linhas_invalidas"] += 1
                continue
            pc = int(f[1], 16)
            if pc < 0x4000:
                fora["abaixo_de_0x4000"] += 1
                continue
            m = modulo(f[3][4:])
            if m is None:
                fora[f"{chave}_fora_de_modulo"] += 1
                desconhecidos.add(f[3][4:])
                continue
            if not (m["base"] <= pc < m["base"] + m["size"]):
                # código que o job carregou/copiou para outro lugar da LS: não é do módulo nem se resolve com sementes
                fora[f"{chave}_fora_da_imagem"] += 1
                regioes.setdefault(m["name"], set()).add(pc >> 12)
                continue
            mods[m["name"]][chave] += 1
    fora["cabecalhos_desconhecidos"] = len(desconhecidos)
    # páginas de 4 KB da LS fora da imagem, por módulo residente em 0x4000 (onde procurar o código que falta)
    fora["paginas_fora_da_imagem"] = {n: [hex(p << 12) for p in sorted(s)] for n, s in regioes.items()}
    vistos = sum(1 for v in mods.values() if v["interp"] or v["sem_destino"])
    return {"modulos_no_manifesto": len(manifesto), "modulos_com_entradas_no_interpretador": vistos,
            "por_modulo": mods, **fora}


def step_jobs(args, work: Path, state: dict, progress, rodar, run, StepError):
    if not args.spu_jobs:
        raise StepError("--spu-jobs é necessário (a pasta dos módulos de job a gerar/completar)")
    jobs = Path(args.spu_jobs).resolve()
    elf = work / "EBOOT.ELF"
    if not elf.is_file():
        raise StepError(f"{elf} não existe: rode o passo elf antes")
    tools = Path(args.ps3recomp).resolve() / "tools"
    SEG.recupera_pasta(jobs)
    manifesto = jobs / "jobmods_manifest.json"
    rel_dir = work / "jobs"
    rel_dir.mkdir(exist_ok=True)

    def traduz(extra: list, rotulo: str):
        novo = SEG.pasta_nova(jobs)
        cmd = [sys.executable, tools / "lift_jobmods.py", "--engine-elf", elf, "--base-zero", "--out", novo,
               "--register", novo / "jobmods_register.c"] + extra
        progress(f"traduzindo os módulos de job ({rotulo})...")
        r = run(cmd, work, "jobs")
        if r.returncode or not (novo / "jobmods_manifest.json").is_file():
            raise StepError("lift_jobmods.py falhou:\n" + "\n".join(
                (work / "logs" / "jobs.log").read_text(encoding="utf-8", errors="replace").splitlines()[-30:]))
        # o registro gerado cita a pasta de saída? então a troca de nome o invalidaria: confere antes de publicar
        if str(novo) in (novo / "jobmods_register.c").read_text(encoding="utf-8", errors="replace"):
            raise StepError("jobmods_register.c cita a pasta temporária; publicação abortada")
        SEG.publicar_pasta(novo, jobs)

    if not manifesto.is_file():
        traduz([], "base, sem sementes")
        state["jobs_base"] = time.strftime("%Y-%m-%d %H:%M:%S")
        progress("módulos de job base prontos: compile com eles (--passos projeto,compilar) e rode jobs de novo "
                 "para a captura")
        return
    mani = json.loads(manifesto.read_text())
    if not state.get("exe"):
        raise StepError("sem executável compilado com esta pasta de módulos (--passos projeto,compilar antes)")

    # captura pelo roteiro
    pcs, falhas = rel_dir / "interp_pcs.txt", rel_dir / "sem_destino.txt"
    escolha = os.environ.get("GOW3_JOBS_ROTEIRO", "")
    if escolha == "horda":
        recente = save_mais_recente(work)
        if not recente or not recente.endswith("-AUTOSAVE"):
            raise StepError(f"roteiro horda: o save mais recente em {work}\\gamedata precisa ser o AUTOSAVE de um ponto "
                            f"de combate (é {recente or 'nenhum'})")
        roteiro = roteiro_horda(args.segundos_jobs)
    else:
        roteiro = escolha or roteiro_padrao(args.segundos_jobs)
    if getattr(args, "jobs_reusar_captura", False):
        if not pcs.is_file() or not (work / "logs" / "rodar.log").is_file():
            raise StepError(f"--jobs-reusar-captura: não há captura anterior em {rel_dir}")
        progress(f"reusando a captura anterior ({pcs}, logs/rodar.log)")
    else:
        for f in (pcs, falhas):
            f.unlink(missing_ok=True)
        salvo = {k: os.environ.get(k) for k in ("SPU_INTERP_PCLOG", "SPU_MISS_PCLOG", "PAD_SCRIPT")}
        os.environ.update(SPU_INTERP_PCLOG=str(pcs), SPU_MISS_PCLOG=str(falhas), PAD_SCRIPT=roteiro)
        segundos = args.segundos
        args.segundos = args.segundos_jobs
        try:
            rodar(args, work, state, progress)
        finally:
            args.segundos = segundos
            for k, v in salvo.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v
    log = (work / "logs" / "rodar.log").read_text(encoding="utf-8", errors="replace")
    sinais = {k: bool(re.search(rx, log)) for k, rx in SINAIS.items()}
    falha_horda = roteiro_falhou(escolha, sinais)
    if falha_horda:
        # antes das sementes: uma captura que não chegou ao combate não soma nada nem é reaproveitada
        (rel_dir / "cobertura.json").write_text(json.dumps(
            {"hora": time.strftime("%Y-%m-%d %H:%M:%S"), "roteiro": escolha, "falha": falha_horda,
             "sinais_do_roteiro": sinais}, indent=1, ensure_ascii=False), encoding="utf-8")
        for f in (pcs, falhas):
            if f.is_file():
                f.replace(f.with_name(f.stem + ".falha" + f.suffix))
        raise StepError(falha_horda)
    cob = cobertura(elf, mani, pcs, falhas)

    # sementes: as desta rodada (jobmod_seeds.py reescreve o arquivo dos módulos que tocou) somadas às anteriores
    seeds_dir = work / "seeds"
    antes = {a.name: set(a.read_text().split()) for a in seeds_dir.glob("seeds_*.txt")} if seeds_dir.is_dir() else {}
    novas_total = 0
    if pcs.is_file() and pcs.stat().st_size:
        seeds_py = Path(__file__).resolve().parent.parent / "tools" / "jobmod_seeds.py"
        entradas = [str(pcs)] + (["--falhas", str(falhas)] if falhas.is_file() and falhas.stat().st_size else [])
        r = subprocess.run([sys.executable, str(seeds_py), "--trabalho", str(work), "--manifesto", str(manifesto)] + entradas,
                           capture_output=True, text=True)
        if r.returncode:
            raise StepError("jobmod_seeds.py: " + (r.stderr or r.stdout)[-2000:])
    nomes = set(antes) | ({a.name for a in seeds_dir.glob("seeds_*.txt")} if seeds_dir.is_dir() else set())
    for nome in sorted(nomes):
        a = seeds_dir / nome
        agora = set(a.read_text().split()) if a.is_file() else set()
        velhas = antes.get(nome, set())
        novas_total += len(agora - velhas)
        a.write_text("".join(f"{x}\n" for x in sorted(agora | velhas, key=lambda v: int(v, 16))))
    mf = [f"--module-funcs={n[len('seeds_'):-len('.txt')]}=@{(seeds_dir / n).as_posix()}" for n in sorted(nomes)]
    rel = {"hora": time.strftime("%Y-%m-%d %H:%M:%S"), "segundos": args.segundos_jobs, "roteiro_eventos": roteiro.count(":"),
           "sinais_do_roteiro": sinais, "execucao": state.get("run_end"), "flips": (state.get("run_counts") or {}).get("flips"),
           "sementes_novas": novas_total, "listas_de_sementes": len(mf), **cob}
    (rel_dir / "cobertura.json").write_text(json.dumps(rel, indent=1, ensure_ascii=False), encoding="utf-8")
    progress(f"cobertura: {cob['modulos_com_entradas_no_interpretador']} de {cob['modulos_no_manifesto']} módulos com "
             f"entradas no interpretador; {novas_total} sementes novas; fora dos módulos: "
             f"{cob['interp_fora_de_modulo']} entradas, {cob['cabecalhos_desconhecidos']} cabeçalhos desconhecidos; fora da "
             f"imagem do módulo: {cob['interp_fora_da_imagem']} entradas; "
             f"sinais {', '.join(k for k, v in sinais.items() if v) or 'nenhum'} ({rel_dir / 'cobertura.json'})")
    if not sinais["menu"]:
        raise StepError("a rodada de captura não chegou ao menu: a cobertura não vale (veja logs/rodar.log)")
    if novas_total:
        traduz(mf, f"{len(mf)} listas de sementes, {novas_total} novas")
        progress("módulos retraduzidos: rode --passos projeto,compilar e jobs de novo até 0 sementes novas")
    else:
        progress("nenhuma semente nova nesta rodada: a pasta dos módulos de job cobre o roteiro")
    state["jobs"] = {"cobertura": str(rel_dir / "cobertura.json"), "sementes_novas": novas_total}
