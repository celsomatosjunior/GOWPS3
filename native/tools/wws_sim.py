"""wws_sim.py: aplica os DMAs (GET, GETL, GETLLAR) de uma etapa sobre a LS, como o MFC."""
import struct
from wws_dump import *
def apply_gets(ls, cmds, stage):
    ls = bytearray(ls)
    for c in cmds:
        if c['stage'] != stage: continue
        k, d = c['cmd'], c['data']
        if k == 0xD0:
            ls[c['lsa'] & ~127:(c['lsa'] & ~127) + 128] = d[:128]
        elif k in (0x40, 0x41, 0x42):
            ls[c['lsa']:c['lsa'] + c['size']] = d[:c['size']]
        elif k in (0x44, 0x45, 0x46):
            n = c['size']; lst = d[:n]; p = n; at = c['lsa']
            for i in range(0, n, 8):
                sz = struct.unpack_from('>H', lst, i + 2)[0] & 0x7FFF
                ea = struct.unpack_from('>I', lst, i + 4)[0]
                at = (at & ~15) | (ea & 15) if sz >= 16 else at
                ls[at:at + sz] = d[p:p + sz]; p += sz; at += sz
    return ls
