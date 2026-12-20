#!/usr/bin/env python3
"""
claude_soporte_ralo_12.py — comprobación [N] de la Prop. 12.1/(12.5) de OpenClaw y de la
objeción E-12.1 de Claude (matematicas/14, §2):

  para todo a | rad(N) con a > 1, la pieza G_a(N) = sum_{p∤N, k>=1, a p^k < N} log p · Λ(N − a p^k)
  es rala: G_a(N) = 0 si a es compuesto, y 0 <= G_ℓ(N) <= log^2 N si a = ℓ es primo.

  En consecuencia (12.8) se reduce a  sum_{n<N} Λ(n) Q_N(N−n) = −G_1(N) + O(log^3 N) = −R(N) + O(log^3 N).

Procedencia: Claude Code (claude-opus-5-5), 2026-11-24.
ESTADO EPISTEMOLÓGICO: verificación numérica finita [N]. La prueba está en matematicas/14 §2.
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
from goldbach import guardar  # noqa: E402


def spf_hasta(M: int) -> np.ndarray:
    """Menor factor primo de cada n <= M."""
    spf = np.zeros(M + 1, dtype=np.int64)
    for p in range(2, M + 1):
        if spf[p] == 0:
            spf[p] = p
            if p * p <= M:
                bloque = spf[p * p:: p]
                bloque[bloque == 0] = p
    return spf


def factorizar(n: int, spf: np.ndarray) -> dict[int, int]:
    f: dict[int, int] = {}
    while n > 1:
        p = int(spf[n])
        f[p] = f.get(p, 0) + 1
        n //= p
    return f


def lam_de(n: int, spf: np.ndarray) -> float:
    if n < 2:
        return 0.0
    f = factorizar(n, spf)
    return math.log(next(iter(f))) if len(f) == 1 else 0.0


def mu_de(f: dict[int, int]) -> int:
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def Q_bruto(m: int, N: int, spf: np.ndarray) -> float:
    """Q_N(m) = sum_{d|m, (m/d, N)=1} mu(d) log d, por enumeración directa de divisores."""
    f = factorizar(m, spf)
    primos = list(f)
    total = 0.0
    for r in range(len(primos) + 1):  # divisores libres de cuadrados (los demás tienen mu = 0)
        for sub in combinations(primos, r):
            d = math.prod(sub)
            if math.gcd(m // d, N) == 1 and d > 1:
                total += (-1) ** r * math.log(d)
    return total


def Q_formula(m: int, N: int, spf: np.ndarray) -> float:
    """Clasificación (12.5) de OpenClaw."""
    f = factorizar(m, spf)
    P0 = [p for p in f if N % p == 0]
    P1 = [p for p in f if N % p != 0]
    if any(f[p] >= 2 for p in P0):
        return 0.0
    s, r0 = len(P1), len(P0)
    if s >= 2:
        return 0.0
    if s == 0:
        return (-1) ** r0 * sum(math.log(p) for p in P0)
    return (-1) ** (r0 + 1) * math.log(P1[0])


def G_a(N: int, a: int, spf: np.ndarray) -> tuple[float, int]:
    """G_a(N) y número de términos no nulos (recorre todas las potencias p^k con a p^k < N)."""
    total, nz = 0.0, 0
    for m in range(1, (N - 1) // a + 1):
        lm = lam_de(m, spf)
        if lm == 0.0:
            continue
        p = int(spf[m])
        if N % p == 0:
            continue
        v = lam_de(N - a * m, spf)
        if v:
            total += math.log(p) * v
            nz += 1
    return total, nz


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bruto-hasta", type=int, default=1500, help="verificación exhaustiva de (12.5) para N par <= este valor")
    ap.add_argument("--N", type=int, nargs="+",
                    default=[30030, 60060, 90090, 102102, 255255 * 2, 510510, 570570, 690690, 999990])
    args = ap.parse_args()
    M = max(max(args.N), args.bruto_hasta) + 10
    spf = spf_hasta(M)

    # 1) (12.5) exhaustiva
    fallos, casos = 0, 0
    for N in range(4, args.bruto_hasta + 1, 2):
        for m in range(1, N):
            casos += 1
            if abs(Q_bruto(m, N, spf) - Q_formula(m, N, spf)) > 1e-9:
                fallos += 1
    print(f"(12.5): {casos} casos (N par <= {args.bruto_hasta}, todo m<N), fallos = {fallos}")

    # 2) G_a para todos los a | rad(N), N con muchos primos impares
    filas = []
    for N in args.N:
        if N % 2:
            continue
        primos = list(factorizar(N, spf))
        L = math.log(N)
        G1, _ = G_a(N, 1, spf)
        R = sum(lam_de(n, spf) * lam_de(N - n, spf) for n in range(1, N))
        detalle = []
        max_otros = 0.0
        for r in range(1, len(primos) + 1):
            for sub in combinations(primos, r):
                a = math.prod(sub)
                g, nz = G_a(N, a, spf)
                detalle.append({"a": a, "omega(a)": r, "impar": a % 2 == 1, "G_a": g, "terminos_no_nulos": nz})
                max_otros = max(max_otros, g)
        compuestos_no_nulos = [d for d in detalle if d["omega(a)"] >= 2 and d["G_a"] != 0.0]
        primos_fuera_cota = [d for d in detalle if d["omega(a)"] == 1 and d["G_a"] > L * L]
        # identidad (12.8) completa:   sum_n Λ(n) Q_N(N-n)
        izq = 0.0
        for n in range(1, N):
            ln = lam_de(n, spf)
            if ln:
                izq += ln * Q_formula(N - n, N, spf)
        fila = {"N": N, "rad_primos": primos, "R(N)": R, "G_1(N)": G1,
                "sum_n Λ(n)Q_N(N-n)": izq,
                "izq + R(N)  (debe ser O(log^3 N))": izq + R,
                "log^3 N": L ** 3,
                "max_{a>1} G_a": max_otros,
                "a>1 compuestos con G_a != 0": len(compuestos_no_nulos),
                "a primos con G_a > log^2 N": len(primos_fuera_cota),
                "piezas_a_impar>1": [d for d in detalle if d["impar"]]}
        filas.append(fila)
        print({k: v for k, v in fila.items() if k != "piezas_a_impar>1"})

    script = Path(__file__)
    datos = {"script": script.name,
             "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
             "fecha_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
             "agente": "Claude Code (claude-opus-5-5)",
             "estado_epistemologico": "EVIDENCIA NUMÉRICA — no es demostración (prueba en matematicas/14 §2)",
             "verificacion_12_5": {"casos": casos, "fallos": fallos, "N_max": args.bruto_hasta},
             "piezas_G_a": filas}
    print("->", guardar("claude_soporte_ralo_12", datos).name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
