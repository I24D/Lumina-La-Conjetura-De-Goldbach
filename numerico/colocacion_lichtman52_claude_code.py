# -*- coding: utf-8 -*-
"""
Prueba de colocación exacta del primo grande q ~ x^t de una fibra de Chen en la Prop. 5.2 de Lichtman (uniforme en |a| < x^(1+eps)).
Agente: Claude Code (claude-opus-5-5), 2026-12-14.
Método: para cada rango de tipo II n y cada coordenada que recibe a q, LP en 2 variables resuelto por enumeración de vértices con Fraction; rejilla de n de paso 1/1000.
Estado: [N] obstáculo de un método (estas proposiciones), no condición necesaria.
Fuentes: J. D. Lichtman, arXiv:2309.08522, Prop. 5.2 y Prop. 3.2; theta = 7/32 (Kim–Sarnak).
No se demuestra Goldbach. Parte de la sección 8 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I colocacion_lichtman52_claude_code.py
"""
# Prueba de colocacion (exacta, Fraction) del primo grande q ~ x^t en la Prop. 5.2 de
# Lichtman (arXiv:2309.08522), version uniforme en |a| < x^(1+eps); exponentes en base x.
#   (i)   q1 < n
#   (ii)  2n + q2 + 2q3 < 1
#   (iii) th*A + n + q1 + 5q2 + 2q3 < 2          (A = exponente de a; a = N ~ x => A = 1)
#   (iv)  2th(n + q3 - q2) + n + q1 + 5q2 + 2q3 < 2
# Modulo q*d, q primo ~ x^t, d bien factorizable de nivel x^(c-t): q cae entero en una
# coordenada (q_i >= t), el resto c-t se reparte libremente.  LP 2D resuelto por vertices.
from fractions import Fraction as F
from itertools import combinations
TH = F(7, 32)
def solve3(rows):
    (a1, b1, c1, d1), (a2, b2, c2, d2), (a3, b3, c3, d3) = rows
    det = a1*(b2*c3-b3*c2) - b1*(a2*c3-a3*c2) + c1*(a2*b3-a3*b2)
    if det == 0: return None
    dx = d1*(b2*c3-b3*c2) - b1*(d2*c3-d3*c2) + c1*(d2*b3-d3*b2)
    dy = a1*(d2*c3-d3*c2) - d1*(a2*c3-a3*c2) + c1*(a2*d3-a3*d2)
    dz = a1*(b2*d3-b3*d2) - b1*(a2*d3-a3*d2) + d1*(a2*b3-a3*b2)
    return dx/det, dy/det, dz/det
def max_slack(n, t, c, place, A=1):
    # variables (q1, q2, s); q3 = c - q1 - q2.  Fila: (coef q1, coef q2, coef s, cota)
    R = []
    # (i) q1 + s <= n
    R.append((F(1), F(0), F(1), n))
    # (ii) 2n + q2 + 2(c-q1-q2) + s <= 1  ->  -2q1 - q2 + s <= 1 - 2n - 2c
    R.append((F(-2), F(-1), F(1), 1 - 2*n - 2*c))
    # (iii) TH*A + n + q1 + 5q2 + 2(c-q1-q2) + s <= 2 -> -q1 + 3q2 + s <= 2 - TH*A - n - 2c
    R.append((F(-1), F(3), F(1), 2 - TH*A - n - 2*c))
    # (iv) 2TH(n + c - q1 - 2q2) + n + q1 + 5q2 + 2(c - q1 - q2) + s <= 2
    #   -> (-2TH - 1) q1 + (-4TH + 3) q2 + s <= 2 - 2TH(n + c) - n - 2c
    R.append((-2*TH - 1, 3 - 4*TH, F(1), 2 - 2*TH*(n + c) - n - 2*c))
    # no negatividad y colocacion
    R += [(F(-1), F(0), F(0), F(0)), (F(0), F(-1), F(0), F(0)), (F(1), F(1), F(0), c)]
    if place == 1: R.append((F(-1), F(0), F(0), -t))
    if place == 2: R.append((F(0), F(-1), F(0), -t))
    if place == 3: R.append((F(1), F(1), F(0), c - t))       # q3 >= t
    R.append((F(0), F(0), F(1), F(1)))                         # s <= 1 (acotar)
    best = None
    for tri in combinations(R, 3):
        sol = solve3(tri)
        if sol is None: continue
        if all(r[0]*sol[0] + r[1]*sol[1] + r[2]*sol[2] <= r[3] for r in R):
            if best is None or sol[2] > best: best = sol[2]
    return best
def covered(n, t, c, A=1):
    res = {}
    for p in (1, 2, 3):
        m = max_slack(n, t, c, p, A)
        res[p] = (m is not None and m > 0)
    return res
c = F(51, 100)
STEP = F(1, 1000)
print("c = 51/100, theta = 7/32, |a| ~ x.  Rango Tipo II n en (0, 1/2]; cubierto = alguna colocacion factible")
for t in [F(0), F(5089, 20000), F(311, 1000), F(320, 1000), F(329, 1000)]:
    cov, prev, start = [], None, None
    n = STEP
    while n <= F(1, 2):
        r = covered(n, t, c)
        ok = any(r.values()) if t > 0 else covered(n, F(0), c)[1]
        if ok and start is None: start = n
        if not ok and start is not None: cov.append((start, n - STEP)); start = None
        n += STEP
    if start is not None: cov.append((start, F(1, 2)))
    txt = ", ".join(f"[{float(a):.3f}, {float(b):.3f}]" for a, b in cov)
    lab = "sin primo grande (t=0)" if t == 0 else f"t = {float(t):.5f}"
    print(f"  {lab:24s} n cubierto: {txt}")
    if t > 0:
        s = c - t
        print(f"      prediccion analitica: Q3 si n < 1-c-t = {float(1-c-t):.3f}; Q1 si t < n < 1-c = {float(1-c):.3f}; Q2 nunca")
# configuracion (1/4)^4 de cuatro factores lisos x^(1/4)
print("Configuracion (1/4)^4 (cuatro factores x^(1/4), coef. 1_{P^- >= z0}):")
for t in [F(311, 1000), F(320, 1000), F(329, 1000)]:
    r14, r12 = covered(F(1, 4), t, c), covered(F(1, 2), t, c)
    print(f"  t={float(t):.3f}: n=1/4 -> {r14}; n=1/2 -> {r12}; Prop 3.2 exige n1+n2 >= 3c/2 = {float(3*c/2)}, max par = 0.5; Tipo I trivial exige factor > c")
# frontera: para que t deja de haber hueco en n=1/4
print("Hueco [1-c-t, t] contiene 1/4 para todo t >= 1/4 cuando c >= 1/2:", (1 - c - F(1, 4)) <= F(1, 4))
# asserts de la conclusion (exactos en la rejilla 1/1000)
for t in [F(5089, 20000), F(311, 1000), F(320, 1000), F(329, 1000)]:
    assert not any(covered(F(1, 4), t, c).values()), "n=1/4 deberia quedar sin cubrir"
    assert not any(covered(F(1, 2), t, c).values())
    assert not covered(F(1, 4), t, c)[2] and not covered(F(1, 10), t, c)[2]   # Q2 nunca
    assert covered(1 - c - t - F(1, 1000), t, c)[3] and not any(covered(1 - c - t + F(1, 1000), t, c).values())
    assert covered(t + F(1, 1000), t, c)[1] and not any(covered(t - F(1, 1000), t, c).values())
assert covered(F(1, 4), F(0), c)[1]   # sin primo grande, n=1/4 si se cubre
print("FIN: todas las comprobaciones de colocacion pasaron.")
