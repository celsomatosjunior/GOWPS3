"""Divide os pcs que o interpretador SPU recebeu (SPU_INTERP_PCLOG, linhas "imagem 0xPC res=... hdr=...") em
sementes por módulo de job, para o --module-funcs do ps3recomp/tools/lift_jobmods.py.

Os 16 bytes em LS 0x4000 (hdr=) identificam o módulo que estava no buffer de código do job: procurados no
EBOOT.ELF, dão o EA do módulo e, pelo manifesto de uma tradução com --base-zero, o nome. Grava
<trabalho>/seeds/seeds_<prefixo>.txt e imprime os argumentos --module-funcs.

  jobmod_seeds.py --trabalho <pasta> [--manifesto <spu_jobs>/jobmods_manifest.json] pcs1.txt [pcs2.txt ...]
"""
import argparse
import json
import re
import struct
import sys
from pathlib import Path


def segmentos(elf):
    phoff, = struct.unpack_from(">Q", elf, 0x20)
    phnum, = struct.unpack_from(">H", elf, 0x38)
    out = []
    for i in range(phnum):
        t, _fl, off, va, _pa, fsz = struct.unpack_from(">IIQQQQ", elf, phoff + i * 56)
        if t == 1:
            out.append((off, va, fsz))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--trabalho", required=True, help="pasta de trabalho (tem EBOOT.ELF e spu_jobs/)")
    ap.add_argument("--manifesto", help="jobmods_manifest.json com todos os módulos (padrão: <trabalho>/spu_jobs)")
    ap.add_argument("pcs", nargs="+", help="arquivos do SPU_INTERP_PCLOG")
    ap.add_argument("--falhas", action="append", default=[],
                    help="arquivo do SPU_MISS_PCLOG (alvos de desvio indireto sem função traduzida); só entram pcs "
                         "dentro da imagem do módulo (código que o job copia para outro lugar da LS fica de fora)")
    args = ap.parse_args()
    work = Path(args.trabalho)
    elf = (work / "EBOOT.ELF").read_bytes()
    segs = segmentos(elf)

    def va_de(o):
        for off, va, fsz in segs:
            if off <= o < off + fsz:
                return va + o - off

    manifesto = Path(args.manifesto or work / "spu_jobs" / "jobmods_manifest.json")
    mani = json.loads(manifesto.read_text())
    mods = {x["ea"]: x["name"] for x in mani}
    faixa = {x["name"]: (x["base"], x["base"] + x["size"]) for x in mani}
    sementes, cache = {}, {}
    for arq in args.pcs + args.falhas:
        so_imagem = arq in args.falhas
        for linha in open(arq):
            f = linha.split()
            # o runtime escreve de várias threads: uma linha cortada ou misturada é ignorada
            if (len(f) < 4 or not f[3].startswith("hdr=") or not re.fullmatch(r"[0-9A-Fa-f]{32}", f[3][4:])
                    or not re.fullmatch(r"0x[0-9A-Fa-f]+", f[1])):
                continue
            pc = int(f[1], 16)
            if pc < 0x4000:
                continue
            h = f[3][4:]
            if h not in cache:
                at = elf.find(bytes.fromhex(h))
                cache[h] = mods.get(va_de(at)) if at != -1 else None
            # só pcs dentro da imagem do módulo viram sementes dele: código que o job carregou em outro lugar da LS
            # (17/12: ~1.900 entradas em LS 0x16410-0x22310 durante o baf5d88ebb3b, imagem 0x4000-0xE190) não está
            # no módulo e não se resolve com sementes
            if cache[h] and not (faixa[cache[h]][0] <= pc < faixa[cache[h]][1]):
                continue
            if cache[h]:
                sementes.setdefault("_".join(cache[h].split("_")[:2]), set()).add(pc)
    pasta = work / "seeds"
    pasta.mkdir(exist_ok=True)
    saida = []
    for prefixo, pcs in sorted(sementes.items()):
        arq = pasta / f"seeds_{prefixo}.txt"
        arq.write_text("".join(f"0x{p:05X}\n" for p in sorted(pcs)))
        print(f"{prefixo}: {len(pcs)}", file=sys.stderr)
        saida.append(f'"--module-funcs={prefixo}=@{arq.as_posix()}"')
    print(" ".join(saida))


if __name__ == "__main__":
    main()
