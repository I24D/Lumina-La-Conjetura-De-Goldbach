#!/usr/bin/env python3
"""Exploratory per-fiber profile; aggregate certification is in 143_rf_interval_audit.py.

F(d), a(d), h(d), and the pair reaggregation are exact Fractions.
Only the per-fiber ranking uses the midpoint of the certified K_infinity
interval and binary64 logarithms; do not use this profile as a proof.
"""
import importlib.util
import math
import sys
from collections import defaultdict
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
    k_hi = kp * Fraction(P, P - 1)
    k_mid = float((kp + k_hi) / 2)
    qcf = float(qc)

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
    prime_exact_rows = []
    omega_groups = defaultdict(list)
    for d, fd in F.items():
        pf = pf_of_d[d]
        a = Fraction((-1)**len(pf), phi_of_pf(pf))
        h = h_of_pf(pf)
        lam = lam_of_pf(pf)
        af = a * fd
        total += af
        if lam < L:
            short_F += af
            rf = float(fd) - k_mid * float(h) * math.log(L / lam)
            w = float(a) * rf
            row = (w, d, len(pf), lam, rf, float(af))
            rows.append(row)
            omega_groups[len(pf)].append(w)
            if len(pf) == 1:
                prime_exact_rows.append((d, lam, fd, a, af))
        else:
            long_F += af

    assert total == direct
    assert short_F + long_F == total
    rows.sort(reverse=True)
    short_sum = math.fsum(row[0] for row in rows)
    positive = [r for r in rows if r[0] > 0]
    negative = [r for r in rows if r[0] < 0]
    named = {5, 7, 11, 13, 35, 55, 65, 77, 91, 143}
    named_sum = math.fsum(r[0] for r in rows if r[1] in named)
    prime10 = {5, 7, 11, 13, 17, 19, 23, 29, 31, 37}
    prime10_sum = math.fsum(r[0] for r in rows if r[1] in prime10)

    print(f"DOC 143a - short-fiber profile z={z}, L={L}")
    print(f"pairs={pairs}; fibers={len(F)}; short={len(rows)}; "
          f"long={len(F)-len(rows)}; exact reaggregation PASS")
    print(f"K_mid={k_mid:.14f}; Q_c={qcf:.14f}")
    print(f"short a(d)R_F(d)/Q_c approx={short_sum/qcf:.9f}")
    print(f"long exact S_>/Q_c={float(long_F)/qcf:.9f}")
    print(f"combined R_F/Q_c approx={(short_sum+float(long_F))/qcf:.9f}")
    print(f"short weighted signs: positive={len(positive)}, "
          f"negative={len(negative)}")
    print(f"original ten fibers contribution/Q_c={named_sum/qcf:.9f}")
    print(f"ten smallest prime fibers contribution/Q_c={prime10_sum/qcf:.9f}")
    for k in (10, 25, 50, 100):
        top = math.fsum(r[0] for r in positive[:k])
        print(f"top {k} positive midpoint contributions/Q_c={top/qcf:.9f}")
    print("Top 20 positive contributions:")
    for w, d, om, lam, rf, af in positive[:20]:
        print(f"d={d}; omega={om}; lambda={lam}; "
              f"aRF/Qc={w/qcf:.9f}; RF={rf:.9g}; aF={af:.9g}")
    print("Top 12 negative contributions:")
    for w, d, om, lam, rf, af in sorted(negative)[:12]:
        print(f"d={d}; omega={om}; lambda={lam}; "
              f"aRF/Qc={w/qcf:.9f}; RF={rf:.9g}; aF={af:.9g}")
    print("Exact prime-fiber rational data (d, lambda, F(d), a(d), a(d)F(d)):")
    for d, lam, fd, a, af in sorted(prime_exact_rows):
        print(f"d={d}; lambda={lam}; F={fd}; a={a}; aF={af}")
    print("Omega-group contribution/Q_c:")
    for om in sorted(omega_groups):
        print(f"omega={om}: count={len(omega_groups[om])}; contribution/Q_c={math.fsum(omega_groups[om])/qcf:.9f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
