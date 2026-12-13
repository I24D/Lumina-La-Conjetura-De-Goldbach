"""
paridad_P_T_claude_code.py

Procedencia: Claude Code (claude-opus-5-5), 2026-12-12.
Pre-registro: notas/PREREG_20261212_paridad_P_T_claude_code.md (escrito antes de correr).
Solo numpy. Sin red, sin secretos.

Mide R(N) = c1/(c1+c2) = (1 + P/T)/2 para N par y la compara con la prediccion de
Hardy-Littlewood R_pred(N) = 1/(1 + rho(N)), donde
    rho(N) = sum_{N^b <= q1 <= sqrt(N)} (pi(N/q1) - pi(q1) + 1) / (pi(N) - pi(N^b)).
c1 = #{p : n = N-p primo, n >= N^b};
c2 = #{p : n = N-p = q1*q2, N^b <= q1 <= q2 primos}.
"""

import math
import sys
import time

import numpy as np

NMAX = 20_000_000
BETAS = (1.0 / 3.0, 1.0 / 8.0)


def spf_sieve(n):
    spf = np.zeros(n + 1, dtype=np.int32)
    spf[1] = 1
    for p in range(2, int(n**0.5) + 1):
        if spf[p] == 0:
            block = spf[p * p :: p]
            mask = block == 0
            block[mask] = p
            spf[p * p :: p] = block
    zero = spf == 0
    idx = np.nonzero(zero)[0]
    spf[idx] = idx.astype(np.int32)
    spf[0] = 0
    return spf


def sample_Ns():
    Ns = set()
    rng = np.random.default_rng(20261212)
    for _ in range(80):
        Ns.add(int(rng.integers(500_000, NMAX // 2)) * 2)
    for k in range(20, 25):
        if 2**k <= NMAX:
            Ns.add(2**k)
    for m in (30030, 510510, 9699690):
        j = 1
        while m * j <= NMAX:
            if m * j >= 1_000_000 and m * j % 2 == 0:
                Ns.add(m * j)
            j += 1
            if j > 12:
                break
    # N = 2p con p primo (serie singular minima)
    return sorted(n for n in Ns if 1_000_000 <= n <= NMAX)


def main():
    t0 = time.time()
    spf = spf_sieve(NMAX)
    isprime = spf == np.arange(NMAX + 1, dtype=np.int32)
    isprime[:2] = False
    primes = np.nonzero(isprime)[0]
    pi_cum = np.cumsum(isprime).astype(np.int64)
    print(f"# criba hasta {NMAX}: {len(primes)} primos ({time.time() - t0:.1f}s)")

    Ns = sample_Ns()
    # anadir N = 2p hasta completar 120
    rng = np.random.default_rng(7)
    cand = primes[(primes > 500_000) & (primes < NMAX // 2)]
    while len(Ns) < 120:
        Ns.append(int(2 * cand[rng.integers(0, len(cand))]))
        Ns = sorted(set(Ns))
    Ns = Ns[:120]

    ok = {b: {"H1": True, "H2": True, "ratios": [], "Rmin": 1.0} for b in BETAS}
    print("# N | beta | c1 | c2 | R | R_pred | R/R_pred | P/T")
    for N in Ns:
        ps = primes[primes < N]
        n = N - ps
        for b in BETAS:
            lo = N**b
            spf_n = spf[n]
            m1 = isprime[n] & (n >= lo)
            comp = (~isprime[n]) & (spf_n >= lo)
            cof = n // np.maximum(spf_n, 1)
            m2 = comp & isprime[cof] & (cof >= spf_n)
            c1 = int(m1.sum())
            c2 = int(m2.sum())
            R = c1 / (c1 + c2)
            # prediccion HL
            qs = primes[(primes >= lo) & (primes <= math.isqrt(N))]
            num = (pi_cum[N // qs] - pi_cum[qs] + 1).sum()
            den = pi_cum[N] - pi_cum[int(lo)]
            rho = num / den
            Rp = 1.0 / (1.0 + rho)
            ratio = R / Rp
            ok[b]["ratios"].append(ratio)
            ok[b]["Rmin"] = min(ok[b]["Rmin"], R)
            if abs(ratio - 1) > 0.05:
                ok[b]["H1"] = False
            if R < 0.25:
                ok[b]["H2"] = False
            print(f"{N} | {b:.4f} | {c1} | {c2} | {R:.4f} | {Rp:.4f} | {ratio:.4f} | {2 * R - 1:+.4f}")

    allok = True
    for b in BETAS:
        r = np.array(ok[b]["ratios"])
        sd = float(r.std() / r.mean())
        h3 = sd <= 0.02
        Rinf = 1.0 / (1.0 + math.log((1 - b) / b))
        print(
            f"RESUMEN beta={b:.4f}: H1 {'PASS' if ok[b]['H1'] else 'FAIL'} "
            f"(max |R/Rpred-1| = {np.abs(r - 1).max():.4f}); "
            f"H2 {'PASS' if ok[b]['H2'] else 'FAIL'} (min R = {ok[b]['Rmin']:.4f}, min P/T = {2 * ok[b]['Rmin'] - 1:+.4f}); "
            f"H3 {'PASS' if h3 else 'FAIL'} (sd rel = {sd:.4f}); "
            f"media R/Rpred = {r.mean():.4f}; R_inf = {Rinf:.4f}"
        )
        allok &= ok[b]["H1"] and ok[b]["H2"] and h3
    print(f"ALL {'PASS' if allok else 'FAIL'} ({time.time() - t0:.1f}s, {len(Ns)} valores de N)")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
