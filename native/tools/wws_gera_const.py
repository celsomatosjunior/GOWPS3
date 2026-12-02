"""wws_gera_const.py <dump> <saída.h>: das execuções gravadas (SPU_WWSDUMP) do gerenciador Wws das listas EDGE, o
estado estável que o executor nativo (GOWPS3 native/game/gow3_wws_exec.c) usa: o molde da região do gerenciador
no início de uma execução (LS 0-0x1700 e o trampolim de interrupção 0x3FEC0-0x40000), os quadwords que ele deixa
fixos na entrada do job, e os do fim. Confere cada regra em todas as execuções estáveis e para se uma falhar.
Também simula o executor (simula()) e compara LS de entrada e de fim com as gravações. Local: o cabeçalho tem dados
do gerenciador do jogo e não vai para o repositório."""
import sys, struct, collections
from wws_dump import runs, be32
from wws_sim import apply_gets

FIX_LO, FIX_HI = 0x0, 0x1700          # região do gerenciador comparada com o molde
TOP_LO, TOP_HI = 0x3FEC0, 0x40000     # trampolim de interrupção
# campos que mudam a cada execução (calculados pelo executor), em quadwords
VAR = [(0x080, 0x200), (0xC00, 0xD80), (0xEB0, 0xED0), (0x1340, 0x1350), (0x13A0, 0x13C0), (0x1400, 0x1410),
       (0x1430, 0x1450), (0x1460, 0x1470), (0x14C0, 0x14D0), (0x13F0, 0x1400), (0x1680, 0x1690)]
# por contexto (lista e SPU): aprendidos na primeira execução de cada contexto que bate com o molde no resto
POR_CTX = (0x1290, 0x1330, 0x1410, 0x1420, 0x1470, 0x14E0)
END_MOLDE = (0xEC0, 0x1460, 0x1680)   # variáveis na entrada que voltam ao molde no fim
ENTRY_HDR = 0x00900001                # entrada de job com cabeçalho de 0x90 bytes


def is_var(q):
    return any(a <= q < b for a, b in VAR)


def info(x):
    cm = [c for c in x['cmds'] if c['stage'] == 0]
    st = next((c for c in cm if c['cmd'] == 0xD0), None)
    if st is None: return None
    line = st['data']; idx = be32(line, 0x70) >> 16
    ent = next((c for c in cm if c['cmd'] == 0x40 and c['lsa'] == 0xD00), None)
    if ent is None: return None
    e0, e1 = be32(ent['data'], 8 * (idx & 15)), be32(ent['data'], 8 * (idx & 15) + 4)
    if e0 != ENTRY_HDR or 'entry' not in x: return None
    hd = next(c for c in cm if c['cmd'] == 0x40 and c['lsa'] == 0xC00)
    return dict(line_ea=st['ea'], line=line, idx=idx, base=be32(line, 0x3C), ent=ent['data'], hdr_ea=e1,
                hdr=hd['data'], inl=be32(hd['data'], 0x24))


def masked(ls):
    out = bytearray(ls[FIX_LO:FIX_HI])
    for a, b in VAR: out[a:b] = bytes(b - a)
    for o in POR_CTX: out[o:o + 16] = bytes(16)
    return bytes(out) + bytes(ls[TOP_LO:TOP_HI])


W = lambda b, o, v: b.__setitem__(slice(o, o + 4), struct.pack('>I', v & 0xFFFFFFFF))


def var_entry(p, x, i, spu):
    """os campos variáveis na entrada do job (o resto: DMAs, molde e constantes de entrada)"""
    P = bytearray(i['line'])
    struct.pack_into('>HH', P, 0x70, (i['idx'] + 1) & 0xFFFF, ((be32(i['line'], 0x70) & 0xFFFF) + 1) & 0xFFFF)
    struct.pack_into('>H', P, 0x74 + 2 * spu, i['idx'])
    p[0x80:0x100] = P
    p[0xC00:0xC38] = bytes(0x38)
    cnt = (be32(x['start'][0], 0x1400) + 1) & 0xFFFFFFFF
    idx, le = i['idx'], i['line_ea']
    for o, v in ((0xEB0, 0x480F0000 | (cnt & 0xFF)), (0xEB4, 0x00444600), (0xEB8, 0x08000B00 | (cnt & 0xFF)),
                 (0xEBC, i['inl'] | 1), (0xEC0, 0x80000000), (0xEC4, 1), (0xEC8, 0x08000000 | (cnt & 0xFF)),
                 (0xECC, 2),
                 (0x1340, x['wid'] << 16 | idx), (0x1344, 0), (0x1348, le | 0x08000003), (0x134C, x['wid'] << 16 | 0xFFFF),
                 (0x1500, 0), (0x1504, le), (0x1508, 0), (0x150C, 0),
                 (0x13A0, le | 3), (0x13A4, 0xFFFF), (0x13A8, idx), (0x13AC, 0), (0x13B0, idx), (0x13B4, 0),
                 (0x13B8, 0), (0x13BC, 0), (0x1400, cnt), (0x1404, cnt), (0x1408, cnt), (0x140C, cnt),
                 (0x1430, idx), (0x1434, 0), (0x1438, 0), (0x143C, 0), (0x1460, le | 3), (0x1464, 0xFFFF),
                 (0x1468, idx), (0x146C, 0), (0x14C0, i['base'] + 8 * (idx & ~15)), (0x14C4, 0), (0x14C8, 0),
                 (0x14CC, 0)):
        W(p, o, v)
    a = 8 * (idx & 14)
    pair = i['ent'][a:a + 16]
    if idx & 1: pair = pair[8:] + pair[:8]
    p[0x1440:0x1450] = pair
    # 0x13F0 = cada palavra do par >> 28 (rotmi -28 em 0x22B0); 0x1680 = a mesma, guardada por 0x3618
    for k in range(4):
        W(p, 0x13F0 + 4 * k, be32(pair, 4 * k) >> 28)
        W(p, 0x1680 + 4 * k, be32(pair, 4 * k) >> 28)


def var_end(p, x, i, spu):
    """os campos variáveis no fim (o resto volta ao molde)"""
    P = bytearray(i['line'])   # a linha da liberação: a da reserva com a lane de volta a 0xFFFF
    struct.pack_into('>HH', P, 0x70, (i['idx'] + 1) & 0xFFFF, ((be32(i['line'], 0x70) & 0xFFFF) + 1) & 0xFFFF)
    rel = next(c for c in x['cmds'] if c['stage'] == 2 and c['cmd'] == 0xB4)
    p[0x80:0x100] = rel['data']
    for o, v in ((0xEB0, 0), (0xEB4, 0x00444600), (0xEB8, 0), (0xEBC, i['inl'] | 1)):
        W(p, o, v)


def main():
    R = runs(sys.argv[1])
    steady = [(x, info(x)) for x in R]
    steady = [(x, i) for x, i in steady if i]
    # molde: o estado mascarado mais comum no início
    tm = collections.Counter(masked(x['start'][0]) for x, i in steady)
    tmpl, n = tm.most_common(1)[0]
    print(f'{len(R)} execuções, {len(steady)} com job tipo 1; molde em {n}')
    use = [(x, i) for x, i in steady if masked(x['start'][0]) == tmpl]
    # constantes de entrada: quadwords fixos (fora do VAR e dos destinos de DMA) iguais em todas as entradas
    ent = None
    for x, i in use:
        e = x['entry'][0]
        q = {o: e[o:o + 16] for o in range(FIX_LO, FIX_HI, 16) if not is_var(o)}
        q.update({o: e[o:o + 16] for o in range(TOP_LO, TOP_HI, 16)})
        ent = q if ent is None else {o: v for o, v in ent.items() if q.get(o) == v}
    S0 = use[0][0]['start'][0]
    econst = sorted((o, v) for o, v in ent.items() if v != S0[o:o + 16] and o != 0x1500)
    if len(sys.argv) > 3:   # conferir as regras deste despejo em outro (outra lista): o molde deste, os contextos de lá
        R2 = runs(sys.argv[3])
        use = [(x, i) for x, i in ((x, info(x)) for x in R2) if i and masked(x['start'][0]) == tmpl]
        print('outro despejo:', len(R2), 'execuções,', len(use), 'no molde')
    print('constantes de entrada:', len(econst), [hex(o) for o, v in econst])
    # simulação do executor: entrada e fim
    okE = okF = 0; bad = collections.Counter()
    for x, i in use:
        p = apply_gets(x['start'][0], x['cmds'], 0)
        for o, v in econst: p[o:o + 16] = v
        var_entry(p, x, i, x['spu'])
        e = x['entry'][0]
        d = [o for o in range(0, 0x3F9A0, 16) if p[o:o + 16] != e[o:o + 16]]
        if not d: okE += 1
        for o in d: bad['E%05X' % o] += 1
        f = bytearray(x['ret'][0])
        f = apply_gets(f, x['cmds'], 2)
        st0 = x['start'][0]
        for o in range(FIX_LO, FIX_HI, 16):          # o molde (= início) fora dos campos variáveis
            if not is_var(o): f[o:o + 16] = st0[o:o + 16]
        f[TOP_LO:TOP_HI] = st0[TOP_LO:TOP_HI]
        f[0x1680:0x1690] = st0[0x1680:0x1690]        # o salvamento de 0x3618 volta ao do molde
        for o in END_MOLDE: f[o:o + 16] = st0[o:o + 16]
        var_end(f, x, i, x['spu'])
        # o que não é do molde nem variável fica como o job deixou (f já é a LS do retorno)
        g = x['end'][0]
        d = [o for o in list(range(0, 0x3F960, 16)) + list(range(TOP_LO, TOP_HI, 16)) if f[o:o + 16] != g[o:o + 16]]
        if not d: okF += 1
        for o in d: bad['F%05X' % o] += 1
    print(f'simulação: entrada idêntica {okE}/{len(use)}, fim idêntico {okF}/{len(use)}', dict(bad.most_common(12)))
    if len(sys.argv) > 2:
        S0 = use[0][0]['start'][0]
        hdr = bytearray(use[0][1]['hdr'][:0x40]); hdr[0x24:0x28] = bytes(4)
        assert all(bytes(i['hdr'][:0x24]) == bytes(hdr[:0x24]) and bytes(i['hdr'][0x28:0x40]) == bytes(hdr[0x28:0x40]) for x, i in use)
        NL = chr(10)
        arr = lambda nm, b: ('static const uint8_t %s[0x%X] = {' % (nm, len(b)) + NL +
                             ''.join('    ' + ', '.join('0x%02X' % c for c in b[k:k + 16]) + ',' + NL
                                     for k in range(0, len(b), 16)) + '};' + NL)
        L = ['/* Gerado por native/tools/wws_gera_const.py de execuções gravadas do gerenciador Wws das',
             ' * listas EDGE (SPU_WWSDUMP). LOCAL: dados do gerenciador do jogo, fora do repositório. */',
             '#define G3W_FIX_HI 0x%X' % FIX_HI, '#define G3W_TOP_LO 0x%X' % TOP_LO]
        txt = NL.join(L) + NL + arr('g3w_molde', S0[FIX_LO:FIX_HI]) + arr('g3w_topo', S0[TOP_LO:TOP_HI]) + \
            arr('g3w_cab', hdr)
        L = ['static const uint32_t g3w_var[][2] = {'] + ['    { 0x%X, 0x%X },' % ab for ab in VAR] + \
            ['};', 'static const uint32_t g3w_por_ctx[] = { %s };   /* aprendidos por contexto */' %
             ', '.join('0x%X' % o for o in POR_CTX),
             'static const uint32_t g3w_fim_molde[] = { %s };' % ', '.join('0x%X' % o for o in END_MOLDE),
             'static const struct { uint32_t off; uint8_t v[16]; } g3w_entrada[%d] = {' % len(econst)] + \
            ['    { 0x%05X, { %s } },' % (o, ', '.join('0x%02X' % b for b in v)) for o, v in econst] + ['};']
        for r in (4, 8):
            w = [struct.unpack_from('<I', use[0][0]['entry'][1], 16 * r + 4 * k)[0] for k in range(4)]
            L.append('static const uint32_t g3w_r%d[4] = { 0x%08X, 0x%08X, 0x%08X, 0x%08X };' % (r, *w))
        txt += NL.join(L) + NL
        with open(sys.argv[2], 'w', encoding='utf-8') as f:
            f.write(txt)
        print('gravado', sys.argv[2])


if __name__ == '__main__':
    main()
