"""wws_dump.py: leitor do SPU_WWSDUMP (spu_wwstrace.c do ps3recomp). runs(path) -> lista de execuções, cada uma um
dict com wid, spu, start/entry/ret/end (LS bytes, regs bytes), cmds [(cmd, lsa, ea, size, tag, pc, data)] e
stats [(valor, pc)], na ordem; 'stage' de cada comando: 0 antes do job, 1 no job, 2 depois."""
import struct

LS = 0x40000
REGS = 128 * 16


def runs(path):
    out, cur, stage = [], None, 0
    with open(path, 'rb') as f:
        buf = f.read()
    p = 0
    while p + 16 <= len(buf):
        tag, a, b, n = struct.unpack_from('<4I', buf, p)
        p += 16
        pay = buf[p:p + n]
        p += n
        if tag == 1:
            cur = {'wid': a & 0x7FFFFFFF, 'spu': b & 0xFF, 'ie0': a >> 31, 'mask0': b >> 8,
                   'start': (pay[:LS], pay[LS:]), 'cmds': [], 'stats': []}
            out.append(cur)
            stage = 0
        elif cur is None:
            continue
        elif tag == 2:
            ea, size, t, pc = struct.unpack_from('<4I', pay, 0)
            cur['cmds'].append({'cmd': a, 'lsa': b, 'ea': ea, 'size': size, 'tag': t, 'pc': pc, 'data': pay[16:],
                                'stage': stage, 'i': len(cur['cmds'])})
        elif tag == 6:
            cur['stats'].append((a, b, stage, len(cur['cmds'])))
        elif tag == 7:
            cur.setdefault('chans', []).append({'ch': a & 0xFF, 'wr': a >> 8, 'v': b,
                                                'pc': struct.unpack_from('<I', pay, 0)[0], 'stage': stage,
                                                'i': len(cur['cmds'])})
        elif tag in (3, 4, 5):
            key = {3: 'entry', 4: 'ret', 5: 'end'}[tag]
            cur[key] = (pay[:LS], pay[LS:], a & 0x7FFFFFFF, b)   # (LS, regs, pc, b: máscara; no fim polls | máscara << 8)
            cur['ie_' + key] = a >> 31
            stage = {3: 1, 4: 2, 5: 3}[tag]
    return out


def reg(regs, i):
    """registrador i como 4 palavras (a ordem do u128 do runtime: _u32[0] é a palavra preferida)"""
    return struct.unpack_from('<4I', regs, 16 * i)


def be32(b, o):
    return struct.unpack_from('>I', b, o)[0]


def diff_ranges(a, b, lo=0, hi=None):
    """faixas [início, fim) onde a e b diferem"""
    hi = len(a) if hi is None else hi
    marks = []
    for blk in range(lo, hi, 4096):
        e = min(blk + 4096, hi)
        if a[blk:e] == b[blk:e]:
            continue
        for q in range(blk, e, 16):
            qe = min(q + 16, e)
            if a[q:qe] != b[q:qe]:
                for i in range(q, qe):
                    if a[i] != b[i]:
                        marks.append(i)
    r = []
    for i in marks:
        if r and r[-1][1] == i:
            r[-1][1] = i + 1
        else:
            r.append([i, i + 1])
    return [tuple(x) for x in r]
