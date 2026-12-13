"""
liouville_bv_claude_code.py

Procedencia: Claude Code (claude-opus-5-5), 2026-12-12. Solo numpy. Sin red.
Pre-registro: notas/PREREG_20261212_liouville_bv_claude_code.md (escrito antes de correr).
Mide R_lambda(N), R_Lambda(N) y S_lambda(N) (ver pre-registro) para 10 valores de N.
"""

import math
import sys
import time

import numpy as np

NMAX = 20_000_000


def spf_sieve(n):
    spf = np.zeros(n + 1, dtype=np.int32)
    spf[1] = 1
    for p in range(2, int(n**0.5) + 1):
        if spf[p] == 0:
            blk = spf[p * p :: p]
            blk[blk == 0] = p
    idx = np.nonzero(spf == 0)[0]
    spf[idx] = idx.astype(np.int32)
    return spf


def main():
    t0 = time.time()
    spf = spf_sieve(NMAX)
    ar = np.arange(NMAX + 1)
    isprime = spf == ar.astype(np.int32)
    isprime[:2] = False
    # Omega(n) y lambda(n)
    omega = np.zeros(NMAX + 1, dtype=np.int8)
    m = ar.copy()
    m[0] = 1
    while True:
        act = m > 1
        if not act.any():
            break
        omega[act] += 1
        m[act] = m[act] // spf[m[act]]
    lam = np.where(omega % 2 == 0, 1, -1).astype(np.int8)
    primes = np.nonzero(isprime)[0]
    # phi y mu^2 hasta sqrt(NMAX)
    DM = int(math.isqrt(NMAX))
    phi = np.arange(DM + 1, dtype=np.float64)
    sqf = np.ones(DM + 1, dtype=bool)
    for p in primes[primes <= DM]:
        phi[p::p] *= 1 - 1 / p
        sqf[p * p :: p * p] = False
    print(f"# preparacion {time.time() - t0:.1f}s", flush=True)

    base = [1_000_000, 2_000_000, 4_000_000, 10_000_000, 20_000_000]
    Ns = []
    for B in base:
        Ns.append(B)
        q = int(primes[np.searchsorted(primes, B // 2) - 1])  # primo < B/2 -> N = 2q
        Ns.append(2 * q)
    res = []
    print("# N | |A| | S_lambda | R_lambda | R_Lambda | R_lambda/R_Lambda", flush=True)
    for N in Ns:
        ps = primes[primes < N]
        ps = ps[(N % ps) != 0]
        ind = np.zeros(N + 1, dtype=np.int64)
        ind[N - ps] = 1
        A = int(ind.sum())
        w = ind * lam[: N + 1].astype(np.int64)
        S = abs(int(w.sum())) / A
        D = math.isqrt(N)
        Rl = 0.0
        RL = 0.0
        for d in range(1, D + 1):
            if not sqf[d] or math.gcd(d, N) != 1:
                continue
            Rl += abs(int(w[d::d].sum()))
            RL += abs(int(ind[d::d].sum()) - A / phi[d])
        Rl /= A
        RL /= A
        res.append((N, A, S, Rl, RL))
        print(f"{N} | {A} | {S:.5f} | {Rl:.4f} | {RL:.4f} | {Rl / RL:.3f}", flush=True)
    h1 = all(r[3] <= 2 * r[4] for r in res)
    h2 = (res[-1][3] + res[-2][3]) / 2 < (res[0][3] + res[1][3]) / 2
    h3 = all(r[2] <= 0.01 for r in res)
    print(f"H1 {'PASS' if h1 else 'FAIL'}; H2 {'PASS' if h2 else 'FAIL'}; H3 {'PASS' if h3 else 'FAIL'}")
    ok = h1 and h2 and h3
    print(f"ALL {'PASS' if ok else 'FAIL'} ({time.time() - t0:.1f}s)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
