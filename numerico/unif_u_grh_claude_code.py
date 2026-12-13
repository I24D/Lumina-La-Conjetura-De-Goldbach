"""
unif_u_grh_claude_code.py

Procedencia: Claude Code (claude-opus-5-5), 2026-12-12.
Acompaña a investigacion-unif-u-grh-claude-code.md.
Solo numpy. Sin red, sin secretos.

Qué comprueba. Son controles de consistencia, no evidencia asintótica.

G1 (cota puntual tipo GRH a escala finita)
    Para N par en {10^7, 2^24, 9699690} y todo 3 <= q <= QMAX con mcd(q, N) = 1,
    se calcula E(N; q, N) = theta(N; q, N) - theta(N)/phi(q),
    con theta(N; q, a) = suma de log p sobre p <= N, p = a (mod q).
    Criterio, declarado antes de correr:
        max_q |E| / (sqrt(N) * ln(N)^2) < 1 en los tres N  ->  PASS.
    GRH da |E| <= C sqrt(N) ln(N)^2. Aquí solo se mira que la escala sea compatible.

G2 (tabla de exponentes: geometría x conteo de módulos)
    Cociente entre la cota GRH puntual del resto por selector y el objetivo (89.8),
        objetivo = (N/A) / ln(N)^2,   A = N^c,
    en cuatro variantes:
        V1: nivel completo  D_A = (N/A)^{1/2} / ln(N/A)^{C0},  módulos contados = A*D_A  (doc 91 sec. 4)
        V2: nivel completo,                                    módulos contados = kappa*D_A
        V3: nivel reducido  D_A = N^{1/2} / (A ln(N)^B),       módulos contados = A*D_A
        V4: nivel reducido,                                    módulos contados = kappa*D_A  (este doc)
    con kappa = 1 + ln(10/3), B = C0 = 5, y la constante GRH tomada como 1
    (indicativa: solo importan los exponentes).
    Criterio, declarado antes de correr:
        a N = 10^100: V1, V2 y V3 > 1 (fallan) y V4 < 1;
        V4 < 1 en todos los N de la tabla  ->  PASS.
"""

import math
import sys
import time

import numpy as np

QMAX = 3000
NS = [10**7, 2**24, 9699690]
C_STAR = 0.039884
B = 5
C0 = 5
KAPPA = 1.0 + math.log(10.0 / 3.0)


def primes_upto(n):
    sieve = np.ones(n + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(n**0.5) + 1):
        if sieve[p]:
            sieve[p * p :: p] = False
    return np.nonzero(sieve)[0]


def phi(q):
    r, m, p = q, q, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def g1():
    ok = True
    for N in NS:
        t0 = time.time()
        ps = primes_upto(N)
        ps = ps[ps < N]
        logp = np.log(ps.astype(np.float64))
        theta = logp.sum()
        scale = math.sqrt(N) * math.log(N) ** 2
        worst, worst_q, ratios = 0.0, None, []
        for q in range(3, QMAX + 1):
            if math.gcd(q, N) != 1:
                continue
            res = ps % q
            th_q = logp[res == (N % q)].sum()
            E = th_q - theta / phi(q)
            r = abs(E) / scale
            ratios.append(r)
            if r > worst:
                worst, worst_q = r, q
        med = float(np.median(ratios))
        status = "PASS" if worst < 1 else "FAIL"
        ok &= worst < 1
        print(
            f"G1 N={N}: #q={len(ratios)} max|E|/(sqrt(N) ln^2 N)={worst:.4e} (q={worst_q}) "
            f"mediana={med:.4e} [{status}] ({time.time() - t0:.1f}s)"
        )
    return ok


def log10_ratio(N_log10, c, variant):
    lnN = N_log10 * math.log(10)
    lnA = c * lnN
    lnNA = lnN - lnA
    # log10 del objetivo (N/A)/ln(N)^2
    tgt = (lnNA - 2 * math.log(lnN)) / math.log(10)
    if variant in ("V1", "V2"):
        lnD = 0.5 * lnNA - C0 * math.log(lnNA)
    else:
        lnD = 0.5 * lnN - lnA - B * math.log(lnN)
    if variant in ("V1", "V3"):
        ln_count = lnA + lnD
    else:
        ln_count = math.log(KAPPA) + lnD
    # cota GRH puntual: count * sqrt(N) * ln(N)^2, constante 1
    bound = (ln_count + 0.5 * lnN + 2 * math.log(lnN)) / math.log(10)
    return bound - tgt


def g2():
    ok = True
    for c in (0.02, C_STAR):
        for nl in (12, 24, 100, 1000):
            row = {v: log10_ratio(nl, c, v) for v in ("V1", "V2", "V3", "V4")}
            print(
                f"G2 c={c:.6f} N=10^{nl}: log10 cociente  "
                + "  ".join(f"{v}={row[v]:+.2f}" for v in row)
            )
            ok &= row["V4"] < 0
            if nl == 100:
                ok &= row["V1"] > 0 and row["V2"] > 0 and row["V3"] > 0
    print(f"G2 {'PASS' if ok else 'FAIL'}")
    return ok


if __name__ == "__main__":
    t0 = time.time()
    a = g1()
    b = g2()
    print(f"ALL {'PASS' if (a and b) else 'FAIL'}  ({time.time() - t0:.1f}s)")
    sys.exit(0 if (a and b) else 1)
