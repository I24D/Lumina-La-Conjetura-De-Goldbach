"""
paridad_P_T_posthoc_claude_code.py  --  ANALISIS EXPLORATORIO POST HOC (NO pre-registrado)

Procedencia: Claude Code (claude-opus-5-5), 2026-12-12.
Motivo: el pre-registro (notas/PREREG_20261212_paridad_P_T_claude_code.md) dio FAIL en H1/H3
para beta = 1/8. Los N atipicos son multiplos de 510510. Hipotesis post hoc: el predictor
omitia el factor local en l = q1, q2. Si l | N, N - q1 q2 == 0 (mod l), asi que el factor es 0;
si l no divide a N, el factor es (l-1)/(l-2) relativo al caso "n primo".
Este script NO cambia el veredicto pre-registrado (FAIL). Solo mide si el factor local explica el residuo.

Predictores:
  A  = factor local en q1, q2 (pesos por conteo);
  AB = factor local + peso 1/log(N-n) (probabilidad de que N-n sea primo).
Misma muestra de N que el script pre-registrado (mismas semillas).
"""

import math
import sys

import numpy as np

sys.path.insert(0, ".")
from paridad_P_T_claude_code import NMAX, BETAS, spf_sieve, sample_Ns  # noqa: E402


def main():
    spf = spf_sieve(NMAX)
    ar = np.arange(NMAX + 1, dtype=np.int64)
    isprime = spf == ar.astype(np.int32)
    isprime[:2] = False
    primes = np.nonzero(isprime)[0]

    # todos los P2 = q1*q2 (q1 <= q2 primos) hasta NMAX
    cof = ar // np.maximum(spf, 1)
    isP2 = (~isprime) & (ar >= 4) & isprime[cof] & (cof >= spf)
    p2n = np.nonzero(isP2)[0]
    p2q1 = spf[p2n].astype(np.int64)
    p2q2 = p2n // p2q1

    Ns = sample_Ns()
    rng = np.random.default_rng(7)
    cand = primes[(primes > 500_000) & (primes < NMAX // 2)]
    while len(Ns) < 120:
        Ns.append(int(2 * cand[rng.integers(0, len(cand))]))
        Ns = sorted(set(Ns))
    Ns = Ns[:120]

    def wloc(q, N):
        w = (q - 1.0) / (q - 2.0)
        w[(N % q) == 0] = 0.0
        return w

    res = {b: {"A": [], "AB": []} for b in BETAS}
    for N in Ns:
        ps = primes[primes < N]
        n = N - ps
        for b in BETAS:
            lo = N**b
            m1 = isprime[n] & (n >= lo)
            spf_n = spf[n]
            cofn = n // np.maximum(spf_n, 1)
            m2 = (~isprime[n]) & (spf_n >= lo) & isprime[cofn] & (cofn >= spf_n)
            c1, c2 = int(m1.sum()), int(m2.sum())
            R = c1 / (c1 + c2)
            # predictor A / AB
            pr = primes[(primes >= lo) & (primes <= N - 2)]
            sel = (p2n <= N - 2) & (p2q1 >= lo)
            q1, q2, nn = p2q1[sel], p2q2[sel], p2n[sel]
            w = wloc(q1, N) * wloc(q2, N)
            e1A, e2A = float(len(pr)), float(w.sum())
            e1B = float((1.0 / np.log(N - pr)).sum())
            e2B = float((w / np.log(N - nn)).sum())
            res[b]["A"].append(R / (e1A / (e1A + e2A)))
            res[b]["AB"].append(R / (e1B / (e1B + e2B)))
    for b in BETAS:
        for k in ("A", "AB"):
            r = np.array(res[b][k])
            print(
                f"POSTHOC beta={b:.4f} predictor {k}: max |R/Rpred-1| = {np.abs(r - 1).max():.4f}; "
                f"sd rel = {r.std() / r.mean():.4f}; media = {r.mean():.4f}"
            )


if __name__ == "__main__":
    main()
