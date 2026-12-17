"""wws_gera_const_b260.py <despejo>[,<despejo>...] <saída.h>: as constantes do executor nativo da forma b260 da wid 4
(native/game/gow3_wws_exec_b260.inc: job de entrada 0xC928) e a CONFERÊNCIA em Python da mesma lógica do C (LS na
entrada do job e no fim) nas execuções aceitas. Os despejos são SPU_WWSDUMP=<arq>,<início s>,<n>,10 (só a wid 4) com
a chave desligada (GOW3_WWS_EXEC_WIDS=700), tirados em momentos diferentes do jogo (em 16/12: Gaia/God 100, 160 e
240 s e horda 60 e 140 s, 1500 execuções cada): um despejo curto só vê uma configuração de lista e o executor recusa
quase tudo. A saída contém dados do gerenciador do jogo: fica LOCAL (<trabalho>/wws_exec/gow3_wws_const_b260.h),
nunca vai ao repositório."""
import sys, collections, struct, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wws_dump import runs, be32
from wws_sim import apply_gets
R = [r for f in sys.argv[1].split(',') for r in runs(f) if 'entry' in r and r['entry'][2] == 0xC928 and 'end' in r]
QS = list(range(0, 0x1700, 16)) + list(range(0x3FEC0, 0x40000, 16))
cnt = {q: collections.Counter(r['start'][0][q:q+16] for r in R) for q in QS}
var = sorted(q for q in QS if cnt[q].most_common(1)[0][1] < 0.95 * len(R))
mold = bytearray(0x40000)
for q in QS: mold[q:q+16] = cnt[q].most_common(1)[0][0]
FORM = {0xF0, 0xEB0, 0x1340, 0x13A0, 0x13B0, 0x13F0, 0x1400, 0x1430, 0x1440, 0x1460, 0x14C0, 0x1680}
KEEP = sorted(set(var) | (FORM - {0xEB0, 0x1460, 0x1680}) | {0x1470, 0x1510} | set(range(0xC00, 0xD80, 16)) | set(range(0x80, 0x200, 16)))
GETQ = set(range(0x80, 0x100, 16)) | set(range(0xC20, 0xD80, 16))
def info(r):
    st = next(x for x in r['cmds'] if x['stage'] == 0 and x['cmd'] == 0xD0)
    en = next(x for x in r['cmds'] if x['stage'] == 0 and x['cmd'] == 0x40 and x['lsa'] == 0xD00)
    hd = next(x for x in r['cmds'] if x['stage'] == 0 and x['cmd'] == 0x40 and x['lsa'] == 0xC00)
    return st, en, hd
acc = []
for r in R:
    s = r['start'][0]; st, en, hd = info(r); idx = be32(st['data'], 0x70) >> 16
    if any(q not in var and s[q:q+16] != mold[q:q+16] for q in QS) or idx & 15 == 0 or any(s[0x1510:0x1520]): continue
    acc.append(r)
# cabeçalho: bytes fixos desde 0
hs = [info(r)[2]['data'] for r in acc]
nfix = 0x28
cmask = [int(all(h[b] == hs[0][b] for h in hs)) for b in range(nfix)]
print('cabeçalho: bytes variáveis em 0..0x27:', [hex(b) for b in range(nfix) if not cmask[b]])
# entrada: quadwords constantes na entrada (fora FORM e dos alvos de GET) que diferem do que a LS teria
def formulas(p, r, spu, wid):
    st, en, hd = info(r); L = st['data']; idx = be32(L, 0x70) >> 16; le = st['ea']; base = be32(L, 0x3C)
    cntv = (be32(r['start'][0], 0x1400) + 1) & 0xFFFFFFFF; cb = cntv & 0xFF
    def W(o, *v):
        for k, x in enumerate(v): p[o+4*k:o+4*k+4] = struct.pack('>I', x & 0xFFFFFFFF)
    W(0xEB0, 0x4808DC00 | cb, be32(hd['data'], 0x0C), 0, 0)
    W(0x1340, wid << 16 | idx, 1, le | 0x0A000003, wid << 16 | 0xFFFF)
    W(0x13A0, le | 3, 0xFFFF, idx, 1); W(0x1460, le | 3, 0xFFFF, idx, 1)
    W(0x13B0, idx, 0, 0, 0); W(0x1430, idx, 0, 0, 0); W(0x1400, cntv, cntv, cntv, cntv)
    W(0x14C0, base + 8 * (idx & ~15), 0, 0, 0)
    a = 8 * (idx & 14); pair = bytes(p[0xD00 + a:0xD00 + a + 16])
    if idx & 1: pair = pair[8:] + pair[:8]
    p[0x1440:0x1450] = pair
    for k in range(4): W(0x13F0 + 4*k, be32(pair, 4*k) >> 28); W(0x1680 + 4*k, be32(pair, 4*k) >> 28)
    return le, base, idx
ent = {}
for r in acc:
    e = r['entry'][0]; p = apply_gets(r['start'][0], r['cmds'], 0)
    for q in QS:
        if q in FORM or q in GETQ: continue
        v = e[q:q+16]
        if q not in ent: ent[q] = v if v != p[q:q+16] else None
        elif ent[q] is not None and ent[q] != v: ent[q] = 'X'
        elif ent[q] is None and v != p[q:q+16]: ent[q] = 'X'
bad = [q for q, v in ent.items() if v == 'X']
entrada = sorted((q, v) for q, v in ent.items() if v not in (None, 'X'))
print(f"aceitas {len(acc)}/{len(R)}; variáveis {len(var)}; cabeçalho fixo 0..0x{nfix:X}; entrada {len(entrada)} quadwords; sem regra: {[hex(q) for q in bad]}")
# alerta: palavras que parecem EAs de dados (linha, base, cabeçalho) dentro das constantes
eas = set()
for r in acc[:50]:
    st, en, hd = info(r); eas |= {st['ea'], be32(st['data'], 0x3C), hd['ea']}
for q, v in entrada:
    for k in range(4):
        w = be32(v, 4*k)
        if w and (w & ~0x7F) in {x & ~0x7F for x in eas}: print(f"  ALERTA entrada 0x{q:X} palavra {k} = {w:08X} parece EA de dados")
# conferência Python da lógica do C
okE = okF = 0; dE = collections.Counter(); dF = collections.Counter()
keepset = set(KEEP)
for r in acc:
    p = apply_gets(r['start'][0], r['cmds'], 0)
    st = info(r)[0]; L = bytearray(st['data']); idx = be32(L, 0x70) >> 16
    struct.pack_into('>HH', L, 0x70, (idx + 1) & 0xFFFF, ((be32(L, 0x70) & 0xFFFF) + 1) & 0xFFFF)
    struct.pack_into('>H', L, 0x74 + 2 * r['spu'], idx); p[0x80:0x100] = L
    for q, v in entrada: p[q:q+16] = v
    formulas(p, r, r['spu'], r['wid'])
    e = r['entry'][0]
    d = [q for q in range(0, 0x40000, 16) if not (0x4000 <= q < 0x3FEC0) and p[q:q+16] != e[q:q+16]]
    okE += not d
    for q in d: dE[q] += 1
    f = r['end'][0]; g = bytearray(apply_gets(r['ret'][0], r['cmds'], 2))
    for c in r['cmds']:
        if c['stage'] == 2 and c['cmd'] == 0xB4: g[c['lsa']:c['lsa'] + 0x80] = c['data']
    for q in QS:
        if q not in keepset: g[q:q+16] = mold[q:q+16]
    d = [q for q in QS if g[q:q+16] != f[q:q+16]]
    okF += not d
    for q in d: dF[q] += 1
print(f"CONFERÊNCIA: entrada idêntica {okE}/{len(acc)} {dict(list(dE.items())[:8])}; fim idêntico {okF}/{len(acc)} {dict(list(dF.items())[:8])}")
bm = lambda S: ",".join(str(int(q in S)) for q in QS)
with open(sys.argv[2], 'w') as f:
    f.write("/* gerado por native/tools/wws_gera_const_b260.py -- LOCAL, dados do jogo: nunca para o repositório */\n")
    f.write(f"#define G3B_NQ {len(QS)}\n#define G3B_CAB_FIX 0x{nfix:X}\n")
    f.write("static const uint8_t g3b_molde_lo[0x1700] = {" + ",".join(map(str, mold[:0x1700])) + "};\n")
    f.write("static const uint8_t g3b_molde_top[0x140] = {" + ",".join(map(str, mold[0x3FEC0:0x40000])) + "};\n")
    f.write("static const uint8_t g3b_var[G3B_NQ] = {" + bm(set(var)) + "};\n")
    f.write("static const uint8_t g3b_keep[G3B_NQ] = {" + bm(keepset) + "};\n")
    f.write("static const struct { uint32_t off; uint8_t v[16]; } g3b_entrada[] = {" +
            ",".join("{0x%X,{%s}}" % (q, ",".join(map(str, v))) for q, v in entrada) + "};\n")
    f.write("static const uint8_t g3b_cab[G3B_CAB_FIX] = {" + ",".join(map(str, hs[0][:nfix])) + "};\n")
    f.write("static const uint8_t g3b_cab_mask[G3B_CAB_FIX] = {" + ",".join(map(str, cmask)) + "};\n")
print("escrito", sys.argv[2])
