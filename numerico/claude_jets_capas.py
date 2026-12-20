#!/usr/bin/env python3
"""
claude_jets_capas.py — comprobación [N] de matematicas/14 §3: el polinomio de capas
F_{N,0}(z) (doc 11 con D = 0) en la variable w = 1 + z es

    F_{N,0}(w - 1) = -(1 - w) * P_N(w) + E_N(w),     P_N(w) = sum_{s>=1} C_s(N) w^{s-1},
    C_s(N) = sum_{n<N, (n,N)=1, omega(N-n)=s} Λ(n) log rad(N-n)     (coeficientes >= 0),

con E_N la contribución rala de los n = p^k, p | N. Por tanto
    F(-1) = -C_1 (≈ -R(N)),   F'(-1) = C_1 - C_2,   [w^j]F = C_j - C_{j+1}.
Goldbach equivale a P_N(0) = C_1 > 0.

Se calcula F literalmente (suma sobre divisores con (c,N)=1) y se compara con la fórmula.
Procedencia: Claude Code (claude-opus-5-5), 2026-11-24. ESTADO: [N], no es demostración.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import math
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from goldbach import guardar, serie_singular  # noqa: E402
from claude_soporte_ralo_12 import spf_hasta, factorizar  # noqa: E402


def capas_literales(N: int, spf, lam) -> dict[int, float]:
    """A_j(N,0) de doc 11: sum sobre n con Λ(n) != 0, d | N-n libre de cuadrados, ((N-n)/d, N) = 1."""
    A: dict[int, float] = {}
    for n in range(2, N):
        ln = lam[n]
        if ln == 0.0:
            continue
        m = N - n
        f = factorizar(m, spf)
        primos = list(f)
        for r in range(1, len(primos) + 1):
            for sub in combinations(primos, r):
                d = math.prod(sub)
                if math.gcd(m // d, N) == 1:
                    A[r] = A.get(r, 0.0) + ln * math.log(d)
    return A


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, nargs="+", default=[10 ** 4, 30030, 10 ** 5, 510510, 10 ** 6])
    args = ap.parse_args()
    M = max(args.N) + 5
    spf = spf_hasta(M)
    lam = np.zeros(M + 1)
    for n in range(2, M + 1):
        p = int(spf[n])
        m = n
        while m % p == 0:
            m //= p
        if m == 1:
            lam[n] = math.log(p)
    filas = []
    for N in args.N:
        S = serie_singular(N)
        NS = N * S
        C: dict[int, float] = {}
        E_raro = 0
        for n in range(2, N):
            if lam[n] == 0.0:
                continue
            if math.gcd(n, N) != 1:
                E_raro += 1
                continue
            m = N - n
            f = factorizar(m, spf)
            s = len(f)
            C[s] = C.get(s, 0.0) + lam[n] * sum(math.log(p) for p in f)
        A = capas_literales(N, spf, lam)
        smax = max(max(C), max(A))
        # F(z) literal y por la fórmula en varios z
        def F_lit(z):
            return sum(A.get(j, 0.0) * z ** j for j in range(1, smax + 1))

        def F_form(z):
            w = 1 + z
            return -(1 - w) * sum(C.get(s, 0.0) * w ** (s - 1) for s in range(1, smax + 1))
        zs = [-1.0, -0.75, -0.5, 0.0, 0.5, 1.0]
        R = sum(lam[n] * lam[N - n] for n in range(1, N))
        fila = {"N": N, "S(N)": S, "R/(N S)": R / NS,
                "C_s/(N S)": {s: C.get(s, 0.0) / NS for s in range(1, smax + 1)},
                "A_j/(N S) (doc 11, D=0)": {j: A.get(j, 0.0) / NS for j in range(1, smax + 1)},
                "F_literal(z)/(N S)": {z: F_lit(z) / NS for z in zs},
                "F_formula(z)/(N S)": {z: F_form(z) / NS for z in zs},
                "max |F_lit - F_form| / (N S) en z in [-1,1]": max(abs(F_lit(z) - F_form(z)) for z in np.linspace(-1, 1, 41)) / NS,
                "n=p^k con p|N (parte rala E_N), número de términos": E_raro,
                "C_1/R (≈1)": C.get(1, 0.0) / R,
                "media de s ponderada por C_s": sum(s * c for s, c in C.items()) / sum(C.values()),
                "log log N": math.log(math.log(N))}
        filas.append(fila)
        print({k: fila[k] for k in ("N", "R/(N S)", "C_s/(N S)", "max |F_lit - F_form| / (N S) en z in [-1,1]",
                                    "media de s ponderada por C_s", "log log N")})
    script = Path(__file__)
    datos = {"script": script.name,
             "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
             "fecha_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
             "agente": "Claude Code (claude-opus-5-5)",
             "estado_epistemologico": "EVIDENCIA NUMÉRICA — no es demostración (identidad en matematicas/14 §3)",
             "filas": filas}
    print("->", guardar("claude_jets_capas", datos).name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
