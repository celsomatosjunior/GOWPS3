"""ciclos_specs.py <log> [fração=0.004] [profundidade=6] (passo `ciclos` do gow3_build.py): das linhas [gh] (gh_instr.py), as especificações do
--spu-fundir-ciclo: para cada origem de um salto quente (>= fração dos saltos do módulo), os destinos alcançáveis
por saltos quentes (busca em largura até a profundidade), uma especificação por linha."""
import re, sys, collections
log = sys.argv[1]; FR = float(sys.argv[2]) if len(sys.argv) > 2 else 0.004; D = int(sys.argv[3]) if len(sys.argv) > 3 else 6
last = {}
for ln in open(log, encoding='utf-8', errors='replace'):
    m = re.match(r"\[gh\] jobmod_(\w+?)_e\w+ total (\d+):(.*)", ln)
    if m: last[m.group(1)] = (int(m.group(2)), m.group(3))
for mod, (tot, rest) in last.items():
    g = collections.defaultdict(list)
    for a, b, n in re.findall(r" ([0-9A-F]+)>([0-9A-F]+):(\d+)", rest):
        if int(n) >= FR * tot: g[a].append((int(n), b))
    for a in g: g[a].sort(reverse=True)
    for host in sorted(g, key=lambda h: -sum(n for n, _ in g[h])):
        seen, order, q = {host}, [], collections.deque([(host, 0)])
        while q:
            x, d = q.popleft()
            if d >= D: continue
            for n, y in g.get(x, []):
                if y not in seen:
                    seen.add(y); order.append(y); q.append((y, d + 1))
        if order: print(f"{mod}:{host}:{','.join(order)}")
