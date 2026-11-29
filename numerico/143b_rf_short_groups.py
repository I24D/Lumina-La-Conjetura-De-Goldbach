#!/usr/bin/env python3
"""Certified short-fiber residual grouped by omega(d); cached log intervals."""
import importlib.util
import sys
from collections import defaultdict
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction
from functools import lru_cache
from math import isqrt

spec = importlib.util.spec_from_file_location("d129a", "129a_descomposicion.py")
d129 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d129)
build_level = d129.build_level
gen_divs = d129.gen_divs
lam_of_pf = d129.lam_of_pf


def phi_of_pf(pf):
    q = 1
    for p in pf:
        q *= p - 1
    return q


def h_of_pf(pf):
    q = Fraction(1)
    for p in pf:
        q *= Fraction(p * (p - 1), p * p - p + 1)
    return q


def primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if s[p]:
            for m in range(p * p, n + 1, p):
                s[m] = 0
    return [p for p in range(2, n + 1) if s[p]]


def log_series_interval(u, terms=24):
    if u == 0:
        return Fraction(0), Fraction(0)
    part = 2 * sum((u ** (2*k + 1) / (2*k + 1)
                    for k in range(terms + 1)), Fraction(0))
    rem = 2 * u ** (2*terms + 3) / (
        (2*terms + 3) * (1 - u*u))
    return part, part + rem


@lru_cache(maxsize=None)
def log_ratio_interval(L, lam):
    m = 0
    while L >= lam * (1 << (m + 1)):
        m += 1
    den = lam * (1 << m)
    u = Fraction(L - den, L + den)
    ly = log_series_interval(u)
    l2 = log_series_interval(Fraction(1, 3))
    return m*l2[0] + ly[0], m*l2[1] + ly[1]


def interval_mul(x, y):
    vals = (x[0]*y[0], x[0]*y[1], x[1]*y[0], x[1]*y[1])
    return min(vals), max(vals)


def interval_add(x, y):
    return x[0] + y[0], x[1] + y[1]


def dec(q, rounding, digits=24):
    with localcontext() as ctx:
        ctx.prec = digits
        ctx.rounding = rounding
        return Decimal(q.numerator) / Decimal(q.denominator)


def main():
    z = int(sys.argv[1]) if len(sys.argv) > 1 else 53
    L = int(sys.argv[2]) if len(sys.argv) > 2 else 83639098
    ctx = build_level(z, L)
    capas, N = ctx["capas"], ctx["N"]
    npf, phin = ctx["npf"], ctx["phin"]

    qc = Fraction(1)
    for p in primes_upto(z - 1):
        if p == 2 or 3 % p == 0:
            continue
        qc *= Fraction(p*p - 3*p + 3, (p - 1)**2)

    P = 50000
    kn = kd = 1
    for p in primes_upto(P):
        kn *= p*p - p + 1
        kd *= p*(p - 1)
    kp = Fraction(kn, kd)
    kint = (kp, kp * Fraction(P, P - 1))

    F = defaultdict(Fraction)
    pf_of_d = {}
    direct = Fraction(0)
    pairs = 0
    for n in N:
        fn = phin[n]
        for rp, d, mu_d, dpf in gen_divs(npf[n]):
            if rp == 1 or rp == n or rp in capas:
                continue
            F[d] += Fraction(1, fn // phi_of_pf(dpf))
            pf_of_d[d] = dpf
            direct += Fraction(mu_d, fn)
            pairs += 1

    total = Fraction(0)
    long_F = Fraction(0)
    group = defaultdict(lambda: [Fraction(0), Fraction(0), 0, 0, 0])
    named = (5, 7, 11, 13, 35, 55, 65, 77, 91, 143)
    named_interval = (Fraction(0), Fraction(0))
    prime_interval = (Fraction(0), Fraction(0))
    rows = []
    positive = negative = uncertain = 0
    for d, fd in F.items():
        pf = pf_of_d[d]
        omega = len(pf)
        a = Fraction((-1)**omega, phi_of_pf(pf))
        h = h_of_pf(pf)
        lam = lam_of_pf(pf)
        af = a * fd
        total += af
        if lam >= L:
            long_F += af
            continue
        li = log_ratio_interval(L, lam)
        model = interval_mul(kint, (h*li[0], h*li[1]))
        rf = (fd - model[1], fd - model[0])
        aw = interval_mul((a, a), rf)
        mid = (aw[0] + aw[1]) / 2
        rows.append((mid, aw, d, omega, lam))
        g = group[omega]
        g[0] += aw[0]
        g[1] += aw[1]
        g[2] += 1
        if aw[0] > 0:
            positive += 1
            g[3] += 1
        elif aw[1] < 0:
            negative += 1
            g[4] += 1
        else:
            uncertain += 1
        if d in named:
            named_interval = interval_add(named_interval, aw)
        if omega == 1:
            prime_interval = interval_add(prime_interval, aw)

    assert total == direct
    rows.sort(reverse=True)
    all_short = (sum((g[0] for g in group.values()), Fraction(0)),
                 sum((g[1] for g in group.values()), Fraction(0)))
    assert len(rows) == sum(g[2] for g in group.values())

    def qout(interval):
        return (dec(interval[0]/qc, ROUND_FLOOR),
                dec(interval[1]/qc, ROUND_CEILING))

    print(f"DOC 143b - certified omega profile z={z}, L={L}")
    print(f"pairs={pairs}; fibers={len(F)}; short={len(rows)}; "
          f"long={len(F)-len(rows)}; exact reaggregation PASS")
    print(f"short residual sign counts: positive={positive}; "
          f"negative={negative}; unresolved={uncertain}")
    print(f"cached distinct lambda logs={log_ratio_interval.cache_info().currsize}")
    print(f"all short weighted residual/Qc interval={qout(all_short)}")
    print(f"prime fibers (omega=1) residual/Qc interval={qout(prime_interval)}")
    print(f"original ten fibers residual/Qc interval={qout(named_interval)}")
    print("omega | count | positive | negative | residual/Qc interval")
    for omega in sorted(group):
        g = group[omega]
        print(f"{omega} | {g[2]} | {g[3]} | {g[4]} | "
              f"{qout((g[0], g[1]))}")
    print("Top 15 positive midpoint contributions:")
    shown = 0
    for mid, aw, d, omega, lam in rows:
        if aw[0] <= 0:
            continue
        print(f"d={d}; omega={omega}; lambda={lam}; "
              f"aRF/Qc~{dec(mid/qc, ROUND_FLOOR)}")
        shown += 1
        if shown == 15:
            break
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
