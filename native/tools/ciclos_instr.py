"""ciclos_instr.py <spu_recomp.c>...: instrumenta cada SPU_DIRECT entre funções de um módulo de job SPU já processado
pelo build (<trabalho>/projeto/spu_jobs_rl) com um contador atômico origem->destino; a cada 2^24 saltos do módulo
imprime '[gh] <módulo> total N: ORIG>DEST:n ...' (os 60 maiores). Usado pelo passo `ciclos` do gow3_build.py; o passo
`projeto` seguinte regrava as fontes sem a instrumentação. Só código: os números saem na máquina do usuário."""
import re, sys
PRE = r'''
/* DIAG gh_instr.py: saltos entre funções deste módulo */
#include <stdio.h>
#include <intrin.h>
static volatile long long gh_n[1 << 15]; static volatile long gh_k[1 << 15]; static volatile long long gh_tot;
static void gh_dump(void) {
    long long best[60]; long bk[60]; int nb = 0;
    for (int i = 0; i < (1 << 15); i++) { long k = gh_k[i]; if (!k) continue; long long v = gh_n[i];
        if (nb == 60 && v <= best[59]) continue;
        int j = nb < 60 ? nb++ : 59;
        while (j > 0 && best[j - 1] < v) { best[j] = best[j - 1]; bk[j] = bk[j - 1]; j--; }
        best[j] = v; bk[j] = k; }
    fprintf(stderr, "[gh] %s total %lld:", GH_MOD, gh_tot);
    for (int i = 0; i < nb; i++) fprintf(stderr, " %lX>%lX:%lld", (unsigned long)bk[i] >> 16, (unsigned long)bk[i] & 0xFFFF, best[i]);
    fprintf(stderr, "%c", 10);
}
static void gh_hit(unsigned from, unsigned to) {
    long k = (long)(((from & 0x7FFF) << 16) | (to & 0xFFFF)); unsigned h = ((unsigned)k * 2654435761u) >> 17;
    for (int t = 0; t < 256; t++, h = (h + 1) & 0x7FFF) {
        long c = gh_k[h];
        if (c == k) { _InterlockedIncrement64(&gh_n[h]); break; }
        if (!c) { long o = _InterlockedCompareExchange(&gh_k[h], k, 0); if (o == 0 || o == k) { _InterlockedIncrement64(&gh_n[h]); break; } }
    }
    if ((_InterlockedIncrement64(&gh_tot) & 0xFFFFFF) == 0) gh_dump();
}
'''
def instrumenta(p):
    """Instrumenta o arquivo p; devolve (módulo, saltos instrumentados)."""
    mod = p.replace(chr(92), '/').split('/')[-2]
    s = open(p, encoding='utf-8').read()
    if 'gh_hit(' in s: return mod, 0
    k = s.find('\nvoid ')
    s = s[:k] + '\n#define GH_MOD "%s"\n' % mod + PRE + s[k:]
    out = []; cur = None; n = 0
    for ln in s.split('\n'):
        m = re.match(r"^[^\n]*spu_func_([0-9A-F]{8})(?:__b)?\(spu_context\* ctx\)\s*\{$", ln)
        if m: cur = int(m.group(1), 16)
        if cur is not None and 'SPU_DIRECT' in ln:
            l2 = re.sub(r"(SPU_DIRECT(?:_PN|_TR)?\(ctx, 0x([0-9A-Fa-f]+),)", lambda mm: "gh_hit(0x%X, 0x%s); %s" % (cur, mm.group(2), mm.group(1)), ln)
            n += l2 != ln; ln = l2
        out.append(ln)
    open(p, 'w', encoding='utf-8').write('\n'.join(out))
    return mod, n


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(*instrumenta(p))
