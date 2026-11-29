#!/usr/bin/env python3
"""Certified per-fiber profile of the short-budget R_F contribution."""
import importlib.util
import sys
from collections import defaultdict
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction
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


def log_series_interval(z, terms=36):
    if z == 0:
        return Fraction(0), Fraction(0)
    part = 2 * sum((z ** (2*k + 1) / (2*k + 1)
                    for k in range(terms + 1)), Fraction(0))
    rem = 2 * z ** (2*terms + 3) / (
        (2*terms + 3) * (1 - z*z))
    return part, part + rem


def log_ratio_interval(num, den):
    m = 0
    while num >= den * (1 << (m + 1)):
        m += 1
    yden = den * (1 << m)
    zy = Fraction(num - yden, num + yden)
    ly = log_series_interval(zy)
    l2 = log_series_interval(Fraction(1, 3))
    return m*l2[0] + ly[0], m*l2[1] + ly[1]


def mul_interval(x, y):
    vals = (x[0]*y[0], x[0]*y[1], x[1]*y[0], x[1]*y[1])
    return min(vals), max(vals)


def add_interval(x, y):
    return x[0] + y[0], x[1] + y[1]


def dec(q, rounding, digits=18):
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
    short_F = Fraction(0)
    long_F = Fraction(0)
    rows = []
    groups = defaultdict(lambda: [Fraction(0), Fraction(0)])
    for d, fd in F.items():
        pf = pf_of_d[d]
        a = Fraction((-1)**len(pf), phi_of_pf(pf))
        h = h_of_pf(pf)
        lam = lam_of_pf(pf)
        af = a * fd
        total += af
        if lam < L:
            short_F += af
            rows.append((d, len(pf), lam, a, h, fd))
        else:
            long_F += af
    assert total == direct
    assert short_F + long_F == total

    P = 50000
    kp_num = kp_den = 1
    for p in primes_upto(P):
        kp_num *= p*p - p + 1
        kp_den *= p*(p - 1)
    kp = Fraction(kp_num, kp_den)
    kint = (kp, kp * Fraction(P, P - 1))

    weighted = []
    for d, omega, lam, a, h, fd in rows:
        li = log_ratio_interval(L, lam)
        model = (h*li[0], h*li[1])
        model = mul_interval(kint, model)
        rf = (fd - model[1], fd - model[0])
        aw = mul_interval((a, a), rf)
        mid = (aw[0] + aw[1]) / 2
        weighted.append((mid, aw, d, omega, lam))
        groups[omega][0] += aw[0]
        groups[omega][1] += aw[1]

    weighted.sort(reverse=True)
    positive = sum(1 for _, w, *_ in weighted if w[0] > 0)
    negative = sum(1 for _, w, *_ in weighted if w[1] < 0)
    uncertain = len(weighted) - positive - negative

    def sum_interval(items):
        lo = sum((w[0] for w in items), Fraction(0))
        hi = sum((w[1] for w in items), Fraction(0))
        return lo, hi

    top10 = sum_interval(weighted[:10])
    top25 = sum_interval(weighted[:25])
    top50 = sum_interval(weighted[:50])
    allshort = sum_interval(weighted)

    # The ten fibers identified at L=2585.
    named = sum_interval([x for x in weighted if x[2] in
                          (5, 7, 11, 13, 35, 55, 65, 77, 91, 143)])
    primes10 = sum_interval([x for x in weighted if x[2] in
                             (5, 7, 11, 13, 17, 19, 23, 29, 31, 37)])

    print(f"DOC 143a - short-fiber profile z={z}, L={L}")
    print(f"pairs={pairs}; fibers={len(F)}; short={len(rows)}; "
          f"long={len(F)-len(rows)}; exact reaggregation PASS")
    print(f"short weighted residual sign counts: positive={positive}; "
          f"negative={negative}; unresolved={uncertain}")
    print(f"short exact sum aF={short_F}")
    print(f"long exact sum aF={long_F}")
    print("Weighted a(d)R_F(d)/Q_c intervals (outward rounded):")
    for name, interval in (("top10", top10), ("top25", top25),
                           ("top50", top50), ("all_short", allshort),
                           ("ten_original", named), ("ten_small_primes", primes10)):
        print(f"{name}: [{dec(interval[0]/qc, ROUND_FLOOR)}, "
              f"{dec(interval[1]/qc, ROUND_CEILING)}]")
    print("Top 20 positive midpoint contributions, in units Q_c:")
    shown = 0
    for mid, interval, d, omega, lam in weighted:
        if interval[0] <= 0:
            continue
        print(f"d={d}; omega={omega}; lambda={lam}; "
              f"aRF/Qc~{dec(mid/qc, ROUND_FLOOR)}")
        shown += 1
        if shown == 20:
            break
    print("Omega-group intervals aRF/Q_c:")
    for omega in sorted(groups):
        lo, hi = groups[omega]
        print(f"omega={omega}: [{dec(lo/qc, ROUND_FLOOR)}, "
              f"{dec(hi/qc, ROUND_CEILING)}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
