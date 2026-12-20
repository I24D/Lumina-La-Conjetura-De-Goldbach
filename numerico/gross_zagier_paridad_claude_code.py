# -*- coding: utf-8 -*-
"""
Prueba decisiva de la pista de Gross–Zagier (ESTADO 27–28): ¿J(−p, −(N−p)) ve la paridad λ(N−p) más allá de la teoría
de géneros?
Agente: Claude Code (claude-opus-5-5), 2026-12-20. Proyecto Goldbach — LUMINA (investigación privada).
Pre-registro: notas/PREREG_20261220_gross_zagier_paridad_claude_code.md (sha256 75640e7e…).
J por la fórmula de Gross–Zagier («On singular moduli», 1985, Thm 1.3), con pruebas de implementación conocidas.
Uso: uv run --system-certs --no-project --with numpy python -I -u gross_zagier_paridad_claude_code.py [salida]
"""
import sys, math, time
import numpy as np
OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time()
NS = [4002, 5002, 6002, 7002, 8002]
MMAX = max(NS) ** 2 // 16 + 10
spf = np.zeros(MMAX + 1, dtype=np.int32)
for p in range(2, int(MMAX ** 0.5) + 1):
    if spf[p] == 0:
        blk = spf[p * p::p]; blk[blk == 0] = p
idx = np.arange(MMAX + 1, dtype=np.int32); spf[spf == 0] = idx[spf == 0]
spf = spf.tolist()
def factor(m):
    f = {}
    while m > 1:
        p = spf[m]; f[p] = f.get(p, 0) + 1; m //= p
    return f
def kron(d, l):
    """símbolo de Kronecker (d/l) para l primo"""
    if l == 2:
        if d % 2 == 0: return 0
        return 1 if d % 8 in (1, 7) else -1
    r = pow(d % l, (l - 1) // 2, l)
    return 0 if r == 0 else (1 if r == 1 else -1)
def J_fact(d1, d2):
    """factorización de |J(d1,d2)| (dict primo → exponente) por la fórmula de Gross–Zagier"""
    D = d1 * d2; acc = {}
    x = 0 if D % 2 == 0 else 1
    while x * x < D:
        if (D - x * x) % 4 == 0:
            m = (D - x * x) // 4; mult = 1 if x == 0 else 2           # ±x
            f = factor(m)
            eps = {l: (kron(d1, l) if d1 % l != 0 else kron(d2, l)) for l in f}
            E = {l: sum(eps[l] ** c for c in range(a + 1)) for l, a in f.items()}
            for l, a in f.items():
                prodE = 1
                for l2 in f:
                    if l2 != l: prodE *= E[l2]
                if prodE == 0: continue
                e = sum(b * eps[l] ** (a - b) for b in range(a + 1)) * prodE
                if e: acc[l] = acc.get(l, 0) + mult * e
        x += 2 if D % 2 == 1 else 1
    # acc es la factorización de J² ; dividir por 2
    assert all(v % 2 == 0 for v in acc.values()), acc
    return {l: v // 2 for l, v in acc.items() if v}
def val(fd): return math.prod(l ** e for l, e in fd.items())
t7_8 = val(J_fact(-7, -8)); t7_11 = val(J_fact(-7, -11))
say(f"== (G0) pruebas: |J(−7,−8)| = {t7_8} (esperado 11375); |J(−7,−11)| = {t7_11} (esperado 29393)")
assert t7_8 == 11375 and t7_11 == 29393
def classno(d):
    """número de clases de formas reducidas de discriminante d < 0 (primitivas)"""
    h = 0; a = 1
    while 3 * a * a <= -d:
        for b in range(-a + 1, a + 1):
            if (b * b - d) % (4 * a): continue
            c = (b * b - d) // (4 * a)
            if c < a: continue
            if b < 0 and a == c: continue
            if math.gcd(math.gcd(a, abs(b)), c) != 1: continue
            h += 1
        a += 1
    return h
def is_prime(n): return n > 1 and spf[n] == n
def sqfree(n): return all(e == 1 for e in factor(n).values())
def omega(n): return len(factor(n))
rows = []
for N in NS:
    t = time.time(); cnt = 0
    for p in range(7, N - 6):
        if p % 4 != 3 or not is_prime(p) or N % p == 0: continue
        n = N - p
        if n < 7 or n == p or not sqfree(n): continue
        fd = J_fact(-p, -n)
        lam = (-1) ** omega(n)
        logJ = sum(e * math.log(l) for l, e in fd.items())
        OmJ = sum(fd.values()); omJ = len(fd)
        h1, h2 = classno(-p), classno(-n)
        v2 = (h2 & -h2).bit_length() - 1
        rows.append((N, p, n, lam, logJ, OmJ, omJ, h1, h2, v2)); cnt += 1
    say(f"  N = {N}: {cnt} pares  [{time.time() - t:.0f} s]")
R = np.array(rows, dtype=float)
lam = R[:, 3]; logJ = R[:, 4]; OmJ = R[:, 5]; omJ = R[:, 6]; h1 = R[:, 7]; h2 = R[:, 8]; v2 = R[:, 9]
nP = len(R)
def z(x, y):
    x = x - x.mean(); y = y - y.mean()
    r = float(x @ y / math.sqrt((x @ x) * (y @ y)))
    return r, r * math.sqrt(nP)
X = np.column_stack([np.ones(nP), np.log(R[:, 1]), np.log(R[:, 2]), np.log(h1), np.log(h2), v2])
beta, *_ = np.linalg.lstsq(X, logJ, rcond=None); res = logJ - X @ beta
say(f"== Resultados agrupados ({nP} pares, {len(NS)} valores de N)")
r, zz = z(lam, (-1.0) ** OmJ); say(f"  G1 Q_par = (−1)^Ω(J):  r = {r:+.4f}, z = {zz:+.2f}")
r, zz = z(lam, res); say(f"  G1 Q_log residualizado: r = {r:+.4f}, z = {zz:+.2f}  (R² de la regresión: {1 - res.var() / logJ.var():.3f})")
r, zz = z(lam, (-1.0) ** omJ); say(f"  G1 Q_dist = (−1)^ω(J): r = {r:+.4f}, z = {zz:+.2f}")
r, zz = z(lam, (-1.0) ** v2); say(f"  G2 control de géneros (−1)^v₂(h(−n)): r = {r:+.4f}, z = {zz:+.2f}")
r, zz = z(lam, logJ); say(f"  (informativo) log|J| sin residualizar: r = {r:+.4f}, z = {zz:+.2f}")
rng = np.random.default_rng(20261220); sh = rng.permutation(lam)
r, zz = z(sh, (-1.0) ** OmJ); say(f"  control con λ permutada, Q_par: z = {zz:+.2f}")
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
