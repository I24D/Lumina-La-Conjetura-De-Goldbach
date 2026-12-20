# -*- coding: utf-8 -*-
"""
Configuraciones de factores lisos de la identidad de Heath-Brown que no cubre el kit uniforme en el residuo (Lichtman Prop. 5.2 con q primo grande, Prop. 3.2, tipo I trivial).
Agente: Claude Code (claude-opus-5-5), 2026-12-14.
Método: enumeración exacta de particiones de 1 en partes >= 1-c-t (rejilla 1/1000) y comprobación de todos los subproductos.
Estado: [N] obstáculo de un método.
Fuentes: J. D. Lichtman, arXiv:2309.08522, Prop. 3.2 y 5.2; salida de colocacion_lichtman52_claude_code.py.
No se demuestra Goldbach. Parte de la sección 8 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I configs_lisas_claude_code.py
"""
# Configuraciones de factores lisos (coef. 1_{P^- >= z0}) de suma 1 que NO cubre el kit uniforme en a:
#  tipo II (Lichtman Prop 5.2 con q primo ~ x^t): algun subproducto S con min(S,1-S) en [eps,1-c-t) U (t,1-c)
#  Prop 3.2: dos factores con n1+n2 >= 3c/2 ; tipo I trivial: un factor > c.
# Un factor < 1-c-t ya es un n cubierto, asi que basta enumerar partes >= 1-c-t.  Rejilla 1/1000 (enteros).
from itertools import combinations
U = 1000
c = 510                      # 0.51 * 1000
def parts(total, minp, maxk, start):
    if total == 0: yield (); return
    if maxk == 0: return
    for p in range(start, total + 1):
        if p < minp: continue
        for rest in parts(total - p, minp, maxk - 1, p):
            yield (p,) + rest
def uncovered(cfg, t):
    lo, hi = U - c - t, t          # hueco tipo II: [1-c-t, t] ; cubierto si n < 1-c-t o t < n < 1-c
    for k in range(1, len(cfg)):
        for sub in combinations(cfg, k):
            S = sum(sub); n = min(S, U - S)
            if 0 < n < U - c - t or t < n < U - c: return False
    if any(a + b >= 3 * c / 2 for a, b in combinations(cfg, 2)): return False
    if any(a > c for a in cfg): return False
    return True
for t_real in [0.254, 0.255, 0.311, 0.320, 0.329]:
    t = round(t_real * U)
    minp = U - c - t
    bad = [cfg for cfg in parts(U, minp, 8, minp) if len(cfg) >= 2 and uncovered(cfg, t)]
    by_len = {}
    for cfg in bad: by_len.setdefault(len(cfg), []).append(cfg)
    print(f"t = {t_real}: {len(bad)} configuraciones sin cubrir (rejilla 1/1000)")
    for L in sorted(by_len):
        cf = by_len[L]
        rng = [(min(x[i] for x in cf) / U, max(x[i] for x in cf) / U) for i in range(L)]
        print(f"   {L} factores: {len(cf)} casos; rango de cada parte (ordenadas): " + ", ".join(f"[{a:.4f},{b:.4f}]" for a, b in rng))
assert uncovered((250, 250, 250, 250), 311) and uncovered((250, 250, 500), 311)
print("FIN")
