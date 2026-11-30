#!/usr/bin/env python3
"""PRE-REGISTERED (notas/PREREG_20261130_150_z6_small5.md, written BEFORE running):
first support of the 99/149 series with a live small prime in the d-part.
N=182000006 (even, 3∤N, 5∤N), A=3, X=60666668, z=int(X**0.1)=6, small=[5].
New conductor family r divisible by 5 (h=5, 5s). Hot loops (sieve, counts mod r,
residues mod d) vectorized with numpy; character logic identical to 99/149.
Validity gate: identity S_r = M_r + Delta_r (doc 98) with max_rel_error < 1e-6.
Doc 99 sec. 6 task 1 ("familias donde z crezca"). Standard library + numpy only;
no Goldbach proof.
"""
import itertools
import math
import time

import numpy as np

N = 182000006
A = 3
KAPPAS = (1.0, 1.5, 2.0)
# baselines from docs 99 and 149 (kappa=1) for the pre-registered comparison:
DOC99 = {"net_rel_change": 7.777020e-4, "delta_over_BM": 1.404833e-5, "conductors": 33}
DOC149 = {"net_rel_change": -1.301e-4, "delta_over_BM": 3.15e-7, "conductors": 63}

def sieve_primes(n):
    a = np.ones(n + 1, dtype=bool)
    a[:2] = False
    for p in range(2, math.isqrt(n) + 1):
        if a[p]:
            a[p * p::p] = False
    return np.nonzero(a)[0]

def factor_powers(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out

def divisors_all(factors):
    out = [1]
    for p, e in factors:
        old = list(out)
        power = 1
        for _ in range(e):
            power *= p
            out += [x * power for x in old]
    return out

def phi(n):
    out = n
    for p, _ in factor_powers(n):
        out -= out // p
    return out

def mobius(n):
    f = factor_powers(n)
    if any(e > 1 for _, e in f):
        return 0
    return -1 if len(f) % 2 else 1

def primitive_root_odd_prime_power(p, e):
    m = p ** e
    ph = p ** (e - 1) * (p - 1)
    qfac = [q for q, _ in factor_powers(ph)]
    for g in range(2, m):
        if math.gcd(g, m) == 1 and all(pow(g, ph // q, m) != 1 for q in qfac):
            return g
    raise RuntimeError(f"primitive root not found for {m}")

def local_primitive_characters(p, e):
    m = p ** e
    if p == 2:
        if e == 1:
            return []
        if e == 2:
            return [("odd", lambda n: (1 + 0j) if n % 4 == 1 else (-1 + 0j))]
        order = 2 ** (e - 2)
        logs = {}
        x = 1
        for t in range(order):
            logs[x] = t
            x = x * 5 % m
        out = []
        for sign in (0, 1):
            for k in range(1, order, 2):
                def val(n, m=m, logs=logs, order=order, sign=sign, k=k):
                    n %= m
                    u = 0 if n % 4 == 1 else 1
                    x = n if u == 0 else (-n) % m
                    t = logs[x]
                    angle = 2 * math.pi * k * t / order
                    z = complex(math.cos(angle), math.sin(angle))
                    return (-1 if sign and u else 1) * z
                out.append(((sign, k), val))
        return out
    ph = p ** (e - 1) * (p - 1)
    g = primitive_root_odd_prime_power(p, e)
    logs = {}
    x = 1
    for t in range(ph):
        logs[x] = t
        x = x * g % m
    out = []
    for k in range(1, ph):
        if k % p == 0:
            continue
        def val(n, m=m, logs=logs, ph=ph, k=k):
            t = logs[n % m]
            angle = 2 * math.pi * k * t / ph
            return complex(math.cos(angle), math.sin(angle))
        out.append((k, val))
    return out

def primitive_characters(modulus):
    if modulus <= 1:
        return
    factors = factor_powers(modulus)
    local = [local_primitive_characters(p, e) for p, e in factors]
    if any(not x for x in local):
        return
    for choice in itertools.product(*local):
        funcs = tuple(item[1] for item in choice)
        def val(n, funcs=funcs):
            z = 1 + 0j
            for f in funcs:
                z *= f(n)
            return z
        yield None, val

def vplus(fs_desc, level):
    product = 1
    for j, p in enumerate(fs_desc, 1):
        product *= p
        if j % 2 == 1 and p * p * product >= level:
            return False
    return True

def squarefree_divisors(fs):
    out = [1]
    for p in fs:
        out += [x * p for x in out]
    return out

def delta_r(r):
    factors = factor_powers(r)
    delta = 0j
    for p, e in factors:
        q = r // p
        if e == 1 and q > 1:
            subtotal = 0j
            for _, chi in primitive_characters(q):
                pp = 0j
                x = p
                j = 1
                while x <= N:
                    pp += chi(p) ** j * math.log(p)
                    if x > N // p:
                        break
                    x *= p
                    j += 1
                subtotal += chi(N).conjugate() * pp
            delta += subtotal
    if len(factors) == 1 and factors[0][1] == 1:
        p = factors[0][0]
        x = p
        while x <= N:
            delta += math.log(p)
            if x > N // p:
                break
            x *= p
    return delta

def main():
    t0 = time.time()
    X = N // A
    D = math.isqrt(X)
    z = int(X ** 0.1)
    y = int(X ** (1 / 3))
    small_primes = [int(p) for p in sieve_primes(y - 1)]
    small = [p for p in small_primes if p < z and math.gcd(p, A * N) == 1]
    rows = []
    H = set()
    for s in small_primes:
        if not (z <= s < y) or math.gcd(s, A * N) != 1:
            continue
        L = D // s
        for mask in range(1 << len(small)):
            fs = [small[i] for i in range(len(small)) if (mask >> i) & 1]
            d = math.prod(fs)
            if d < L and vplus(sorted(fs, reverse=True), L):
                rows.append((s, d))
                H.update(squarefree_divisors([s] + fs))
    adivs = divisors_all(factor_powers(A))
    conductors = sorted({a * h for a in adivs for h in H
                         if math.gcd(a, h) == 1 and a * h > 1})
    print(f"PARAMS N={N} A={A} X={X} D={D} z={z} y={y} small={small}")
    print(f"SUPPORT rows={len(rows)} H={len(H)} conductors={len(conductors)}")
    print(f"SUPPORT d5_rows={sum(1 for _, d in rows if d > 1)} "
          f"conductors_5div={sum(1 for r in conductors if r % 5 == 0)}")
    # numpy lambda over all prime powers p^j <= N
    primes_all = sieve_primes(N)
    sq = math.isqrt(N)
    extra_vals, extra_bases = [], []
    for p in primes_all[primes_all <= sq]:
        p = int(p)
        x = p * p
        while x <= N:
            extra_vals.append(x)
            extra_bases.append(p)
            if x > N // p:
                break
            x *= p
    vals = np.concatenate([primes_all,
                           np.array(extra_vals, dtype=np.int64)])
    weights = np.concatenate([
        np.log(primes_all.astype(np.float64)),
        np.log(np.array(extra_bases, dtype=np.float64))])
    psi_total = float(weights.sum())
    print(f"LAMBDA entries={len(vals)} elapsed={time.time() - t0:.1f}s")
    divmap = {r: divisors_all(factor_powers(r)) for r in conductors}
    needed = sorted({d for ds in divmap.values() for d in ds})
    progress = {}
    for d in needed:
        target = N % d
        progress[d] = float(weights[(vals % d) == target].sum())
    print(f"PROGRESS divisors={len(needed)} elapsed={time.time() - t0:.1f}s")
    direct, M, Delta, errors = {}, {}, {}, {}
    for r in conductors:
        counts = np.bincount(vals % r, weights=weights, minlength=r)
        cop = [a for a in range(r) if math.gcd(a, r) == 1]
        wvals = counts[cop].tolist()
        Sr = 0j
        for _, chi in primitive_characters(r):
            psichi = 0j
            for a, w in zip(cop, wvals):
                psichi += w * chi(a)
            Sr += chi(N).conjugate() * psichi
        direct[r] = Sr
        mr = 0.0
        for d in divmap[r]:
            E = progress[d] - psi_total / phi(d)
            mr += mobius(r // d) * phi(d) * E
        M[r] = mr
        Delta[r] = delta_r(r)
        errors[r] = abs(Sr - (mr + Delta[r]))
    print(f"PRIMITIVE_SUMS nonzero={sum(abs(v) > 1e-8 for v in direct.values())} "
          f"elapsed={time.time() - t0:.1f}s")
    max_abs = max(errors.values())
    max_rel = max(errors[r] / max(1.0, abs(direct[r])) for r in conductors)
    print(f"IDENTITY max_abs_error={max_abs:.6e} max_rel_error={max_rel:.6e} "
          f"RUN_VALID={'1' if max_rel < 1e-6 else '0'}")
    for kappa in KAPPAS:
        R0 = math.log(N) ** kappa
        high = [r for r in conductors if r > R0]
        BM = sum(abs(M[r]) ** 2 / phi(r) for r in high)
        BD = sum(abs(Delta[r]) ** 2 / phi(r) for r in high)
        BC = sum(2 * (M[r] * Delta[r].conjugate()).real / phi(r) for r in high)
        Bcorr = BM + BD + BC
        Bdirect = sum(abs(direct[r]) ** 2 / phi(r) for r in high)
        if not high:
            print(f"kappa={kappa:.1f} R0={R0:.3f} high=0 BM=0 SKIPPED_empty_high")
            continue
        print(
            f"kappa={kappa:.1f} R0={R0:.3f} high={len(high)} "
            f"BM={BM:.9e} Bcross={BC:.9e} Bdelta={BD:.9e} "
            f"Bcorr={Bcorr:.9e} Bdirect={Bdirect:.9e} "
            f"cross_over_BM={BC / BM:.6e} delta_over_BM={BD / BM:.6e} "
            f"net_rel_change={(Bcorr - BM) / BM:.6e} "
            f"direct_rel_err={abs(Bcorr - Bdirect) / abs(Bcorr):.3e}"
        )
    print("HIGH_CONDUCTORS_kappa1",
          ",".join(str(r) for r in conductors if r > math.log(N)))
    # per-conductor distribution of B_M at kappa=1 (doc 149 protocol)
    R0 = math.log(N)
    high = sorted((r for r in conductors if r > R0),
                  key=lambda r: -abs(M[r]) ** 2 / phi(r))
    BM1 = sum(abs(M[r]) ** 2 / phi(r) for r in high)
    print(f"DIST kappa=1.0 high={len(high)} BM={BM1:.9e}")
    cum = 0.0
    for i, r in enumerate(high[:12], 1):
        share = abs(M[r]) ** 2 / phi(r) / BM1
        cum += share
        print(f"DIST rank={i} r={r} Mr={M[r]:.6e} share_BM={share:.6e} cum={cum:.6e}")
    if high:
        top1 = abs(M[high[0]]) ** 2 / phi(high[0]) / BM1
        print(f"DIST top1_share={top1:.6e} "
              f"top1_over_50pct={'YES' if top1 > 0.5 else 'NO'}")
        k4 = 0
        c = 0.0
        for r in high:
            c += abs(M[r]) ** 2 / phi(r) / BM1
            k4 += 1
            if c >= 0.5:
                break
        print(f"DIST conductors_to_50pct={k4} (CONCENTRATED if top1>50%, DISTRIBUIDA if >=4)")
    # H-E (new, pre-registered): mass of the live-small-prime family 5|r
    m5 = sum(abs(M[r]) ** 2 / phi(r) for r in high if r % 5 == 0)
    n5 = sum(1 for r in high if r % 5 == 0)
    print(f"FAMILY5 share_5div={m5 / BM1:.6e} n5={n5} "
          f"(H-E: >0.25 masa real de primos pequenos; <0.05 marginal)")
    print(f"COMPARE doc99(N=1e6): net={DOC99['net_rel_change']:.6e} "
          f"delta_over_BM={DOC99['delta_over_BM']:.6e} conductors={DOC99['conductors']}")
    print(f"COMPARE doc149(N=1e7): net={DOC149['net_rel_change']:.6e} "
          f"delta_over_BM={DOC149['delta_over_BM']:.6e} conductors={DOC149['conductors']}")
    print(f"RUN_EXIT=0 total_elapsed={time.time() - t0:.1f}s")

if __name__ == "__main__":
    main()
