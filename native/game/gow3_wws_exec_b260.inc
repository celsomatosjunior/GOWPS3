/* God of War III: executor nativo da forma b260 da wid 4 (job de entrada 0xC928, módulo de 3 GETs, contador de
 * fim com despertar pela linha SPURS) -- hipótese E4 de 16/12/2026, integrada em 17/12. Incluído pelo
 * gow3_wws_exec.c quando gow3_wws_const_b260.h (LOCAL, dados do jogo) existe; então o bit 0x10 entra no padrão de
 * GOW3_WWS_EXEC_WIDS (0x710). GOW3_WWS_EXEC_WIDS=700 volta a wid 4 ao gerenciador traduzido.
 *
 * Validação (17/12): reprodução isolada SPU_PMREPLAY (processo separado, entradas externas servidas do despejo):
 * traduzido x nativo com efeitos idênticos (DMA com bytes, atômicas, canais) em 1965/1965 execuções nativas, salvo
 * as 3 escritas no canal 21 do atalho dos GETs do módulo (os GETs saem iguais); o estado que fica diferente (pilha
 * do gerenciador, registradores de rascunho) não muda a execução seguinte (1962/1962); o nativo no jogo = o nativo
 * isolado em 848/848. 50 inicializações sem falha; A/B v1.4 horda +0,53 q/s (t 2,99), Gaia/God +0,65 (t 1,67).
 *
 * Regras conferidas fora do jogo (native/tools/wws_gera_const_b260.py, despejo de 1820 execuções):
 * entrada e fim idênticos em 1680/1680 execuções aceitas. Sequência de canais = a das 1785 execuções padrão
 * (w4_seq.py), com os laços de nova tentativa das PUTLLC do fim (código do gerenciador 0x2598 e 0x3850).
 * Recusa ANTES da reserva (o gerenciador traduzido faz a execução): LS fora do molde, entrada que não é 0x01000001,
 * idx&15 == 0, LS[0x1510] != 0 (caminho que mexe na linha SPURS antes da reserva), cabeçalho diferente, linha SPURS
 * com EA alto != 0, leitura de canal diferente da esperada. */
#include "gow3_wws_const_b260.h"

enum { B_JOB = 0xC928, B_TIPO = 0x01000001 };
enum { B_FRESH, B_MOLDE, B_ENT, B_IDX0, B_1510, B_CAB, B_SPURS, B_RES, B_CANAL, B_N };
static const char* const k_bnome[B_N] = { "contexto novo", "LS fora do molde", "entrada não é b260", "idx&15==0",
                                          "0x1510", "cabeçalho diferente", "linha SPURS", "reserva falhou",
                                          "canal antes da reserva" };
static volatile long s_bnat, s_brec[B_N], s_bdiv, s_bzero, s_bspurs;

static void g3b_stats(void)
{
    static volatile LONG64 s_last;
    const LONG64 now = (LONG64)GetTickCount64() / 1000, l = s_last;
    if (now - l < s_stats || InterlockedCompareExchange64(&s_last, now, l) != l) return;
    if (!l) return;
    fprintf(stderr, "[wws-exec b260] nativas %ld, divergências %ld, contador zerou %ld (linha SPURS %ld); recusadas:",
            s_bnat, s_bdiv, s_bzero, s_bspurs);
    for (int i = 0; i < B_N; i++) if (s_brec[i]) fprintf(stderr, " %s %ld,", k_bnome[i], s_brec[i]);
    fprintf(stderr, "%c", 10);
}

static inline uint32_t g3b_q(int i) { return i < 0x170 ? (uint32_t)i * 16u : 0x3FEC0u + (uint32_t)(i - 0x170) * 16u; }
static inline const uint8_t* g3b_m(int i) { return i < 0x170 ? g3b_molde_lo + i * 16 : g3b_molde_top + (i - 0x170) * 16; }
/* E4b: a conferência (quadwords fixos) e a reposição (fora de g3b_keep) por intervalos contíguos, montados uma vez
 * das mesmas tabelas: o mesmo conjunto de bytes, uma memcmp/memcpy por intervalo */
typedef struct { uint32_t off, len; const uint8_t* m; } g3b_rg;
static g3b_rg s_bcmp[G3B_NQ], s_brep[G3B_NQ];
static int s_nbcmp, s_nbrep;
static INIT_ONCE s_g3b_once = INIT_ONCE_STATIC_INIT;
static void g3b_rg_add(g3b_rg* v, int* n, int i)
{
    const uint32_t o = g3b_q(i);
    if (*n && v[*n - 1].off + v[*n - 1].len == o && v[*n - 1].m + v[*n - 1].len == g3b_m(i)) { v[*n - 1].len += 16; return; }
    v[*n].off = o; v[*n].len = 16; v[*n].m = g3b_m(i); (*n)++;
}
static BOOL CALLBACK g3b_init_once(PINIT_ONCE o, PVOID p, PVOID* ctx)
{
    (void)o; (void)p; (void)ctx;
    for (int i = 0; i < G3B_NQ; i++) {
        if (!g3b_var[i]) g3b_rg_add(s_bcmp, &s_nbcmp, i);
        if (!g3b_keep[i]) g3b_rg_add(s_brep, &s_nbrep, i);
    }
    return TRUE;
}
static int g3b_no_molde(const uint8_t* ls)
{
    for (int k = 0; k < s_nbcmp; k++)
        if (memcmp(ls + s_bcmp[k].off, s_bcmp[k].m, s_bcmp[k].len)) return 0;
    return 1;
}

typedef struct { uint32_t wid, spu, line_ea, idx, base, hdr_ea, cnt, mod_ea, cea; int recusa, etapa; } g3b_run;
static SPU_THREAD_LOCAL g3b_run t_brun;

static void g3b_body(spu_context* c)
{
    g3b_run* r = &t_brun;
    uint8_t* ls = c->ls;
    c->host_depth++;
    t_div = 0; t_step = 0;
    WR(c, CH_EVMASK, 2);
    (void)RD(c, CH_DEC);
    dma(c, 0xD0, LINE_LS, r->line_ea, 0x80, 0);
    {   const uint32_t a = RD(c, CH_ATOMSTAT); if (a != 4) diverge(a, 4); }
    const uint32_t w70 = be32(ls + LINE_LS + 0x70);
    r->idx = w70 >> 16;
    r->base = be32(ls + LINE_LS + 0x3C);
    const uint32_t eline = r->base + 8 * (r->idx & ~15u);
    dma(c, 0x40, ENT_LS, eline, 0x80, 8);
    tagwait(c, 2, 0x100);
    const uint8_t* e = ls + ENT_LS + 8 * (r->idx & 15);
    if (be32(e) != B_TIPO) { r->recusa = B_ENT; goto out; }
    if (!(r->idx & 15)) { r->recusa = B_IDX0; goto out; }
    r->hdr_ea = be32(e + 4);
    {   const uint8_t* h = vm_base + r->hdr_ea;   /* os bytes do cabeçalho que o gerenciador usa (fixos nos despejos) */
        for (int b = 0; b < G3B_CAB_FIX; b++) if (g3b_cab_mask[b] && h[b] != g3b_cab[b]) { r->recusa = B_CAB; goto out; } }
    if (t_div) { r->recusa = B_CANAL; goto out; }
    wbe32(ls + LINE_LS + 0x70, ((r->idx + 1) & 0xFFFF) << 16 | ((w70 + 1) & 0xFFFF));
    ls[LINE_LS + 0x74 + 2 * r->spu] = (uint8_t)(r->idx >> 8);
    ls[LINE_LS + 0x75 + 2 * r->spu] = (uint8_t)r->idx;
    r->etapa = 1;
    dma(c, 0xB4, LINE_LS, r->line_ea, 0x80, 0);
    if (RD(c, CH_ATOMSTAT) != 0) { r->recusa = B_RES; goto out; }
    /* daqui em diante a execução é nossa */
    r->etapa = 2; r->recusa = -1;
    dma(c, 0x40, HDR_LS, r->hdr_ea, 0x100, 0);
    dma(c, 0x45, 0, SIG_LIST, 0x10, 0);
    { t_step += 100; const uint32_t q = irq(c); if (q != 1) diverge(q, 1); }
    tagwait(c, 0, 0x100); tagwait(c, 0, 0x8);
    tagwait(c, 0, 0x8); tagwait(c, 0, 0x20);
    if (s_atalho > 0 && g_spu_jobcap_live <= 0) {
        mod_get(c, 0x4000, r->mod_ea, 0x4000); mod_get(c, 0x8000, r->mod_ea + 0x4000, 0x4000);
        mod_get(c, 0xC000, r->mod_ea + 0x8000, 0xDC0);
    } else {
        dma(c, 0x40, 0x4000, r->mod_ea, 0x4000, 1);
        dma(c, 0x40, 0x8000, r->mod_ea + 0x4000, 0x4000, 1);
        dma(c, 0x40, 0xC000, r->mod_ea + 0x8000, 0xDC0, 1);
    }
    { t_step += 100; const uint32_t q = irq(c); if (q != 0) diverge(q, 0); }
    tagwait(c, 0, 0x20); tagwait(c, 0, 0x2);
    (void)RD(c, CH_DEC);
    tagwait(c, 2, 0x80);
    /* o estado que o gerenciador deixa na entrada do job (w4_gera_const.py) */
    for (size_t i = 0; i < sizeof g3b_entrada / sizeof g3b_entrada[0]; i++) memcpy(ls + g3b_entrada[i].off, g3b_entrada[i].v, 16);
    r->cnt = be32(ls + 0x1400) + 1;
    const uint32_t idx = r->idx, le = r->line_ea;
    wq(ls + 0x1500, 0, le, 0, 0);
    wq(ls + 0xEB0, 0x4808DC00 | (r->cnt & 0xFF), r->mod_ea, 0, 0);
    wq(ls + 0x1340, r->wid << 16 | idx, 1, le | 0x0A000003, r->wid << 16 | 0xFFFF);
    wq(ls + 0x13A0, le | 3, 0xFFFF, idx, 1);
    wq(ls + 0x1460, le | 3, 0xFFFF, idx, 1);
    wq(ls + 0x13B0, idx, 0, 0, 0);
    wq(ls + 0x1430, idx, 0, 0, 0);
    wq(ls + 0x1400, r->cnt, r->cnt, r->cnt, r->cnt);
    wq(ls + 0x14C0, eline, 0, 0, 0);
    {   const uint8_t* p = ls + ENT_LS + 8 * (idx & 14);
        uint8_t pair[16];
        if (idx & 1) { memcpy(pair, p + 8, 8); memcpy(pair + 8, p, 8); } else memcpy(pair, p, 16);
        memcpy(ls + 0x1440, pair, 16);
        for (int k = 0; k < 4; k++) {
            const uint32_t s28 = be32(pair + 4 * k) >> 28;
            wbe32(ls + 0x13F0 + 4 * k, s28); wbe32(ls + 0x1680 + 4 * k, s28);
        } }
    /* os registros que o job recebe (w4_regs.py; reprodução com os outros envenenados: 0/512 diferenças) */
    memset(&c->gpr[0], 0, sizeof c->gpr[0]); c->gpr[0]._u32[0] = JOB_RET;
    memset(&c->gpr[1], 0, sizeof c->gpr[1]); c->gpr[1]._u32[0] = 0x3F990; c->gpr[1]._u32[1] = 0x1980;
    c->gpr[5]._u32[0] = B_JOB; c->gpr[5]._u32[1] = 0x2E2A0; c->gpr[5]._u32[2] = 0x680; c->gpr[5]._u32[3] = 0x20;
    for (int k = 0; k < 4; k++) {
        c->gpr[3]._u32[k] = 0x1330;
        c->gpr[4]._u32[k] = be32(ls + 0x13F0 + 4 * k);
        c->gpr[8]._u32[k] = be32(ls + 0x1620 + 4 * k);
    }
    t_job = spu_lifted_lookup(c, B_JOB);
    if (!t_job) { fprintf(stderr, "[wws-exec b260] job sem código traduzido em 0x%X%c", B_JOB, 10); t_div = 1; goto out; }
    c->pc = B_JOB;
    c->int_enable = 1;   /* o bisl do gerenciador liga as interrupções ao entrar no job (antes do registro da entrada) */
    if (g_wwstrace_on) spu_wwstrace_branch(c);
    r->etapa = 3;
    g_spu_stop_pc = JOB_RET;
    t_job(c);
    spu_drain_call(c, JOB_RET);
    r->etapa = 4;
out:
    c->host_depth--;
}

static void g3b_tail(spu_context* c)
{
    g3b_run* r = &t_brun;
    uint8_t* ls = c->ls;
    c->host_depth++;
    c->pc = JOB_RET;
    if (g_wwstrace_on) spu_wwstrace_branch(c);
    tagwait(c, 2, 0x80);
    (void)RD(c, CH_DEC);
    tagwait(c, 0, 0x80); tagwait(c, 0, 0x20);
    /* a liberação da lane */
    for (int tries = 0; ; tries++) {
        dma(c, 0xD0, LINE_LS, r->line_ea, 0x80, 0);
        { const uint32_t a = RD(c, CH_ATOMSTAT); if (a != 4) diverge(a, 4); }
        ls[LINE_LS + 0x74 + 2 * r->spu] = 0xFF; ls[LINE_LS + 0x75 + 2 * r->spu] = 0xFF;
        dma(c, 0xB4, LINE_LS, r->line_ea, 0x80, 0);
        if (RD(c, CH_ATOMSTAT) == 0) break;
        if (tries > 100000) { t_div = 1; break; }
    }
    /* o contador do cabeçalho (gerenciador 0x2598): -1; se era 1, o despertar pela linha SPURS (0x3850) */
    {   const uint32_t off = r->cea & 127, lea = r->cea & ~127u;
        uint32_t old = 0, bpos = 0, bval = 0;
        for (int tries = 0; ; tries++) {
            dma(c, 0xD0, LINE_LS, lea, 0x80, 0);
            (void)RD(c, CH_ATOMSTAT);
            uint8_t* h = ls + LINE_LS + off;
            old = (uint32_t)h[0] << 8 | h[1];
            const uint32_t nv = (old - 1) & 0xFFFF;
            bpos = h[2]; bval = h[3];
            h[0] = (uint8_t)(nv >> 8); h[1] = (uint8_t)nv;
            dma(c, 0xB4, LINE_LS, lea, 0x80, 0);
            if (!(RD(c, CH_ATOMSTAT) & 1)) break;
            if (tries > 100000) { t_div = 1; break; }
        }
        if (old == 1) {
            __atomic_add_fetch(&s_bzero, 1, __ATOMIC_RELAXED);
            memset(ls + 0x1560, 0, 16);
            if (bval) {
                __atomic_add_fetch(&s_bspurs, 1, __ATOMIC_RELAXED);
                const uint32_t sea = be32(ls + 0x1C4);
                for (int tries = 0; ; tries++) {
                    dma(c, 0xD0, 0x100, sea, 0x80, 0);
                    (void)RD(c, CH_ATOMSTAT);
                    ls[0x100 + (bpos & 15)] = (uint8_t)bval;
                    dma(c, 0xB4, 0x100, sea, 0x80, 0);
                    if (RD(c, CH_ATOMSTAT) == 0) break;
                    if (tries > 100000) { t_div = 1; break; }
                }
            }
        } }
    dma(c, 0x45, 0, SIG_LIST, 0x10, 5);
    { t_step += 100; const uint32_t q = irq(c); if (q != 0x20) diverge(q, 0x20); }
    tagwait(c, 0, 0x20); tagwait(c, 0, 0x20);
    if (spu_rchcnt(c, CH_EVSTAT)) (void)irq(c);
    tagwait(c, 0, 0x20); tagwait(c, 0, 0x20);
    tagwait(c, 2, 0x80);
    (void)RD(c, CH_DEC);
    WR(c, CH_EVMASK, 0);
    /* o estado do fim: o molde fora do que o job e as PUTLLC deixam */
    for (int k = 0; k < s_nbrep; k++) memcpy(ls + s_brep[k].off, s_brep[k].m, s_brep[k].len);
    g_spurs_pm_polls = 1;
    g_spurs_pm_exited = 1;
    c->gpr[3]._u32[0] = 0xB00;
    c->pc = SPURS_PM_EXIT_TO_KERNEL_LS;
    c->status = SPU_STATUS_STOPPED_BY_STOP;
    r->etapa = 5;
    c->host_depth--;
}

static int g3b_native(spu_context* c, uint32_t wid, uint32_t spu, int first)
{
    if (s_stats) g3b_stats();
    if (first) { __atomic_add_fetch(&s_brec[B_FRESH], 1, __ATOMIC_RELAXED); return -1; }
    uint8_t* ls = c->ls;
    InitOnceExecuteOnce(&s_g3b_once, g3b_init_once, NULL, NULL);
    {   /* olhada sem efeito na próxima entrada da lista, antes da conferência do molde (E4b) */
        const uint8_t* L = vm_base + c->gpr[4]._u32[1];
        const uint32_t idx = be32(L + 0x70) >> 16, base = be32(L + 0x3C);
        const uint8_t* e = vm_base + base + 8 * idx;
        if (be32(e) != B_TIPO) { __atomic_add_fetch(&s_brec[B_ENT], 1, __ATOMIC_RELAXED); return -1; }
        if (!(idx & 15)) { __atomic_add_fetch(&s_brec[B_IDX0], 1, __ATOMIC_RELAXED); return -1; } }
    if (!g3b_no_molde(ls)) { __atomic_add_fetch(&s_brec[B_MOLDE], 1, __ATOMIC_RELAXED); return -1; }
    for (int k = 0; k < 16; k++) if (ls[0x1510 + k]) { __atomic_add_fetch(&s_brec[B_1510], 1, __ATOMIC_RELAXED); return -1; }
    if (be32(ls + 0x1C0)) { __atomic_add_fetch(&s_brec[B_SPURS], 1, __ATOMIC_RELAXED); return -1; }
    g3b_run* r = &t_brun;
    memset(r, 0, sizeof *r);
    r->wid = wid; r->spu = spu; r->line_ea = c->gpr[4]._u32[1];
    r->mod_ea = be32(g3b_cab + 0x0C); r->cea = be32(g3b_cab + 0x14);
    u128 keep[9]; memcpy(keep, c->gpr, sizeof keep);
    const uint32_t keep_pc = (uint32_t)c->pc;
    r->recusa = B_CANAL;
    int halted = spu_run_with_halt(g3b_body, c);
    g_spu_stop_pc = 0;
    if (r->recusa < 0 && r->etapa == 3 && !halted && ((uint32_t)c->pc & SPU_LS_MASK) == JOB_RET) r->etapa = 4;
    if (r->recusa < 0 && r->etapa == 4) {
        c->int_enable = 0;
        halted = spu_run_with_halt(g3b_tail, c);
    }
    if (r->recusa < 0 && r->etapa < 5) {
        static volatile long s_n;
        if (__atomic_add_fetch(&s_n, 1, __ATOMIC_RELAXED) <= 16)
            fprintf(stderr, "[wws-exec b260] parou na etapa %d (halted=%d, pc 0x%05X): spu %u job %X%c", r->etapa, halted,
                    (uint32_t)c->pc & SPU_LS_MASK, spu, r->idx, 10);
        __atomic_add_fetch(&s_bnat, 1, __ATOMIC_RELAXED);
        return halted;
    }
    if (r->recusa >= 0) {
        __atomic_add_fetch(&s_brec[r->recusa], 1, __ATOMIC_RELAXED);
        memcpy(c->gpr, keep, sizeof keep);
        c->pc = keep_pc;
        c->status = 0;
        return -1;
    }
    __atomic_add_fetch(&s_bnat, 1, __ATOMIC_RELAXED);
    if (t_div) {
        const long n = __atomic_add_fetch(&s_bdiv, 1, __ATOMIC_RELAXED);
        if (n <= 8) fprintf(stderr, "[wws-exec b260] divergência num canal: spu %u job %X passo %u lido %08X esperado %08X%c",
                            spu, r->idx, t_div_at, t_div_got, t_div_exp, 10);
    }
    return halted;
}
