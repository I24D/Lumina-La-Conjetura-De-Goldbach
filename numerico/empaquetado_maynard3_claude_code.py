# -*- coding: utf-8 -*-
"""
Búsqueda exhaustiva en rejilla de contraejemplos al empaquetado en 3 cajas del soporte superior de Rosser para usar Maynard III, Teor. 1.2.
Agente: Claude Code (claude-opus-5-5), 2026-12-14.
Método: enumeración del soporte (beta = 2, condiciones impares) con a lo sumo KMAX primos >= YMIN/2000, y búsqueda exacta de asignación a cajas (B1, B2, B3) en la región de Maynard con delta = 0,00099.
Estado: [N] evidencia, no prueba: no cubre primos < YMIN/2000 ni más de KMAX primos.
Fuentes: J. Maynard, Primes in arithmetic progressions to large moduli III: uniform residue classes, arXiv:2006.08250, Teor. 1.2; H. Iwaniec, soporte del criba lineal de Rosser.
No se demuestra Goldbach. Parte de la sección 8 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I empaquetado_maynard3_claude_code.py KMAX YMIN t1,t2,...
"""
# Busqueda exhaustiva (rejilla) de contraejemplos al empaquetado en 3 cajas del soporte superior de Rosser (beta=2)
# para usar Maynard III Thm 1.2 (uniforme en el residuo, valores absolutos) en fibras de Chen q ~ x^t.
#   c = 1/2 + delta, delta = 0.00099 ; L = c - t (nivel de d) ; cajas: B1 = L - (q2+q3) (va con q), B2 = q2, B3 = q3
#   region de Maynard: 40d < q2 < 1/20 - 7d ;  1/10 + 12d - q2 < q3 < 1/10 - 4d - 0.6 q2
#   soporte Rosser superior: y1 >= y2 >= ... ; para m impar: y1+...+y_{m-1} + 3 y_m < L
# Evidencia [N], no prueba: rejilla de 1/2000, a lo sumo KMAX primos, todos >= YMIN.
from itertools import product
from functools import lru_cache
H = 2000
d = 0.00099; c = 0.5 + d
def boxes():
    out = []
    for i in range(1, 400):
        q2 = 40*d + i*(0.05 - 7*d - 40*d)/400
        lo, hi = 0.1 + 12*d - q2, 0.1 - 4*d - 0.6*q2
        if lo < hi:
            for j in (0.001, 0.5, 0.999):
                out.append((q2, lo + j*(hi - lo)))
    return out
BOX = boxes()
def packable(items, L):
    for q2, q3 in BOX:
        caps = (int((L - q2 - q3) * H + 1e-9), int(q2 * H + 1e-9), int(q3 * H + 1e-9))
        if caps[0] < 0: continue
        # DFS asignacion
        def dfs(i, f):
            if i == len(items): return True
            seen = set()
            for b in range(3):
                if f[b] >= items[i] and f[b] not in seen:
                    seen.add(f[b])
                    g = list(f); g[b] -= items[i]
                    if dfs(i + 1, tuple(g)): return True
            return False
        if dfs(0, caps): return True
    return False
def support(L, KMAX, YMIN):
    Lh = L * H
    res = []
    def rec(prefix, s, maxy):
        if prefix: res.append(tuple(prefix))
        if len(prefix) == KMAX: return
        m = len(prefix) + 1
        for y in range(min(maxy, int(Lh / 3 + 1)), YMIN - 1, -1):
            if m % 2 == 1 and not (s + 3 * y < Lh): continue
            if s + y >= Lh: continue
            prefix.append(y); rec(prefix, s + y, y); prefix.pop()
    rec([], 0, 10**9)
    return res
import sys
KMAX, YMIN = int(sys.argv[1]), int(sys.argv[2])
for t in [float(v) for v in sys.argv[3].split(",")]:
    L = c - t
    sup = support(L, KMAX, YMIN)
    bad = [s for s in sup if not packable(s, L)]
    ex = bad[0] if bad else None
    print(f"t={t:.4f} L={L:.5f}: soporte {len(sup)} elementos (<= {KMAX} primos, y >= {YMIN/H}); sin empaquetar: {len(bad)}" + (f"; ej. {[round(v/H,4) for v in ex]}" if ex else ""))
