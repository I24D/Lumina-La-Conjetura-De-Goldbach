# -*- coding: utf-8 -*-
"""
¿Qué invariantes de n = N - p, calculables sin factorizar n, ven la paridad lambda(n)?
Agente: Claude Code (claude-opus-5-5), 2026-12-15. Pre-registro: notas/PREREG_20261215_objetos_paridad_claude_code.md
Método: N = 100000; todos los primos impares p < N con n = N - p > 1 libre de cuadrados.
  G1 (comprobación): (-1)^(t-1), t = omega(D), D = disc(Q(sqrt(-n))): por teoría de géneros, lambda(n) = (-1)^(t-1) * s(n mod 4).
  G2: (-1)^(v2(h(D))), h(D) = número de formas reducidas de discriminante D (podría calcularse sin factorizar n,
      p. ej. con la fórmula analítica y la reciprocidad de Jacobi; el algoritmo usado aquí es irrelevante para la conclusión).
  C1: Legendre (n/l); C2: signo de Disc(f_n); C3: (Disc f_n / l), f_n = polinomio de dígitos de n en base 10.
  R: +-1 pseudoaleatorio (semilla fija).
Estado: [N] medición; G1 es un teorema y sirve de control del código.
Fuentes: teoría de géneros de Gauss; Stickelberger-Swan; Lema R (notas/2026-12-15_CLAUDE_fase1_lectura_Alpoge_puente.md).
No se demuestra Goldbach.
Uso: uv run --system-certs --no-project --with sympy python -I objetos_paridad_claude_code.py
"""
import math, random
from sympy import Poly, symbols, discriminant

N = 100_000
LIM = 2 * N + 10          # m = (b^2 - D)/4 <= |D|/3 <= 4n/3 < 2N
spf = list(range(LIM + 1))
for i in range(2, int(LIM ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, LIM + 1, i):
            if spf[j] == j:
                spf[j] = i

def factor(m):
    f = {}
    while m > 1:
        p = spf[m]; f[p] = f.get(p, 0) + 1; m //= p
    return f

def divisores(m):
    ds = [1]
    for p, e in factor(m).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return ds

def h_formas(D):
    """Número de formas reducidas (a,b,c), b^2-4ac = D < 0 fundamental."""
    absD = -D
    h = 0
    bmax = math.isqrt(absD // 3)
    for b in range(D & 1, bmax + 1, 2):
        m = (b * b - D) // 4
        r = math.isqrt(m)
        for a in divisores(m):
            if a < max(b, 1) or a > r:
                continue
            c = m // a
            if b == 0 or b == a or a == c:
                h += 1
            else:
                h += 2
    return h

def v2(x):
    return (x & -x).bit_length() - 1

def legendre(a, l):
    a %= l
    if a == 0:
        return 0
    return 1 if pow(a, (l - 1) // 2, l) == 1 else -1

x = symbols('x')
def disc_digitos(n):
    ds = [int(c) for c in str(n)][::-1]
    if len(ds) < 2:
        return None
    return int(discriminant(Poly(list(reversed(ds)), x)))

rng = random.Random(20261215)
primos = [p for p in range(3, N) if spf[p] == p]
L = [3, 5, 7, 11, 13]
acc = {k: [0, 0] for k in ["G1", "G2", "C2", "R"] + [f"C1_{l}" for l in L] + [f"C3_{l}" for l in L]}
n_val = 0
g1_fallos = 0
for p in primos:
    n = N - p
    if n <= 1:
        continue
    f = factor(n)
    if any(e > 1 for e in f.values()):
        continue
    n_val += 1
    lam = (-1) ** len(f)
    s = 1 if n % 4 == 1 else -1
    D = -n if n % 4 == 3 else -4 * n
    t = len(f) + (1 if n % 4 == 1 else 0)
    g1 = (-1) ** (t - 1) * s
    g1_fallos += (g1 != lam)
    acc["G1"][0] += lam * g1; acc["G1"][1] += 1
    hD = h_formas(D)
    acc["G2"][0] += lam * s * (-1) ** v2(hD); acc["G2"][1] += 1
    for l in L:
        acc[f"C1_{l}"][0] += lam * legendre(n, l); acc[f"C1_{l}"][1] += 1
    dd = disc_digitos(n)
    if dd is not None and dd != 0:
        acc["C2"][0] += lam * (1 if dd > 0 else -1); acc["C2"][1] += 1
        for l in L:
            acc[f"C3_{l}"][0] += lam * legendre(dd, l); acc[f"C3_{l}"][1] += 1
    acc["R"][0] += lam * rng.choice((-1, 1)); acc["R"][1] += 1

print(f"N = {N}; n = N - p libres de cuadrados válidos: {n_val}; fallos de G1 (debe ser 0): {g1_fallos}")
print(f"{'prueba':>8} {'correlación':>12} {'error típico':>13} {'|c|/et':>7}  lectura")
for k, (sm, cnt) in acc.items():
    if cnt == 0:
        continue
    c = sm / cnt; se = 1 / math.sqrt(cnt)
    lect = {"G1": "teorema (géneros): control", "G2": "grupo de clases, sin factorizar n"}.get(k, "")
    if k not in ("G1", "G2"):
        lect = "SEÑAL (>4 et)" if abs(c) / se > 4 else "nulo"
    print(f"{k:>8} {c:>12.4f} {se:>13.4f} {abs(c)/se:>7.1f}  {lect}")
print("No se demuestra Goldbach.")
