# -*- coding: utf-8 -*-
"""
Comprobación exacta de dos identidades de notas/2026-12-18_CLAUDE_analisis_LUMINA_e_integracion.md.
Agente: Claude Code (claude-opus-5-5), 2026-12-18.
(1) Para n y N-n libres de cuadrados: lambda(n)lambda(N-n) = sum_{dk=n, ab=N-n} (-2)^(omega(d)+omega(a)) = lambda(N^2-u^2), u = N-2n.
(2) Vaughan, tres primos r<s<t, M=rst: sum_{d|M, d<=D} mu(d) = 1 <=> 1<=D<r o st<=D<rst.
Estado: [N] comprobación de identidades demostradas en el texto. No se demuestra Goldbach.
Uso: uv run --system-certs --no-project python -I identidad_paridad_divisores_claude_code.py
"""
from itertools import combinations
LIM = 2 * 10**6
spf = list(range(LIM + 1))
for i in range(2, int(LIM**0.5) + 1):
    if spf[i] == i:
        for j in range(i*i, LIM + 1, i):
            if spf[j] == j: spf[j] = i
def fac(m):
    f = {}
    while m > 1:
        p = spf[m]; f[p] = f.get(p, 0) + 1; m //= p
    return f
def lam_grande(m):                       # lambda para m posiblemente > LIM (m = N^2-u^2): trial con primos pequeños
    s, p = 0, 2
    while p * p <= m:
        while m % p == 0: m //= p; s += 1
        p += 1 if p == 2 else 2
    if m > 1: s += 1
    return (-1) ** s
def suma_div(m):                         # sum_{d|m} (-2)^omega(d) para m libre de cuadrados
    w = len(fac(m)); return sum((-2)**k * len(list(combinations(range(w), k))) for k in range(w + 1))
fallos1 = tot1 = 0
for N in (1000, 2002, 10000, 99998):
    for n in range(1, N):
        f1, f2 = fac(n), fac(N - n)
        if any(e > 1 for e in f1.values()) or any(e > 1 for e in f2.values()): continue
        lam = (-1) ** (len(f1) + len(f2))
        tot1 += 1
        if not (lam == suma_div(n) * suma_div(N - n) == lam_grande(N*N - (N - 2*n)**2)): fallos1 += 1
print(f"(1) pares (N, n) comprobados: {tot1}; fallos: {fallos1}")
primos = [p for p in range(2, 200) if spf[p] == p]
fallos2 = tot2 = 0
for r, s, t in combinations(primos, 3):
    M = r * s * t
    divs = sorted([1, r, s, t, r*s, r*t, s*t, M])
    mu = {1: 1, r: -1, s: -1, t: -1, r*s: 1, r*t: 1, s*t: 1, M: -1}
    for D in range(1, M + 1, max(1, M // 4000)):
        H = sum(mu[d] for d in divs if d <= D)
        pred = 1 if (D < r or s*t <= D < M) else None
        tot2 += 1
        if (H == 1) != (pred == 1): fallos2 += 1
print(f"(2) comparaciones de Vaughan: {tot2}; fallos: {fallos2}")
print("No se demuestra Goldbach.")
