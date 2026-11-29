#!/usr/bin/env python3
"""Exact decomposition and certified interval audit of Doc 142 at a selected level.

F(d), a(d), h(d), the short/long weighted sums, and the coefficients of
log(L/lambda) are exact Fractions.  K_infinity is enclosed by a finite
Euler product and a telescoping integer-tail bound.  Logarithms are
enclosed by the atanh series with an explicit rational remainder.
"""
import importlib.util
from collections import defaultdict
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction
from functools import lru_cache
from math import isqrt
import sys

spec = importlib.util.spec_from_file_location(
    "d129a", "129a_descomposicion.py")
d129 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d129)
build_level = d129.build_level
gen_divs = d129.gen_divs
lam_of_pf = d129.lam_of_pf


def phi_of_pf(pf):
    out = 1
    for p in pf:
        out *= p - 1
    return out


def h_of_pf(pf):
    out = Fraction(1)
    for p in pf:
        out *= Fraction(p * (p - 1), p * p - p + 1)
    return out


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for m in range(p * p, n + 1, p):
                sieve[m] = 0
    return [p for p in range(2, n + 1) if sieve[p]]


def atanh_log_interval(z, terms=36):
    """Enclose 2*atanh(z) by exact rational endpoints, 0<=z<=1/3."""
    if z == 0:
        return Fraction(0), Fraction(0)
    partial = 2 * sum(
        (z ** (2 * k + 1) / (2 * k + 1)
         for k in range(terms + 1)),
        Fraction(0))
    rem = (2 * z ** (2 * terms + 3) /
           ((2 * terms + 3) * (1 - z * z)))
    return partial, partial + rem


@lru_cache(maxsize=None)
def log_ratio_interval(num, den, terms=36):
    """Rational interval for ln(num/den), with num>den>0."""
    m = 0
    while num >= den * (1 << (m + 1)):
        m += 1
    y_num, y_den = num, den * (1 << m)
    z_y = Fraction(y_num - y_den, y_num + y_den)
    ln_y = atanh_log_interval(z_y, terms)
    ln_2 = atanh_log_interval(Fraction(1, 3), terms)
    return (m * ln_2[0] + ln_y[0],
            m * ln_2[1] + ln_y[1])


def interval_add_scaled(total, coeff, interval):
    lo, hi = interval
    if coeff >= 0:
        return total[0] + coeff * lo, total[1] + coeff * hi
    return total[0] + coeff * hi, total[1] + coeff * lo


def interval_mul(a, b):
    vals = (a[0] * b[0], a[0] * b[1],
            a[1] * b[0], a[1] * b[1])
    return min(vals), max(vals)


def dec(q, digits=42, rounding=None):
    with localcontext() as ctx:
        ctx.prec = digits
        if rounding is not None:
            ctx.rounding = rounding
        return Decimal(q.numerator) / Decimal(q.denominator)


def dec_down(q, digits=42):
    return dec(q, digits, ROUND_FLOOR)


def dec_up(q, digits=42):
    return dec(q, digits, ROUND_CEILING)


def main():
    z = int(sys.argv[1]) if len(sys.argv) > 1 else 53
    L = int(sys.argv[2]) if len(sys.argv) > 2 else 2585
    ctx = build_level(z, L)
    capas, N = ctx["capas"], ctx["N"]
    npf, phin = ctx["npf"], ctx["phin"]
    qc_exact = Fraction(1)
    for p in primes_upto(z - 1):
        if p == 2 or 3 % p == 0:
            continue
        qc_exact *= Fraction(p * p - 3 * p + 3, (p - 1) ** 2)
    assert abs(float(qc_exact) - ctx["qc"]) < 1e-14

    F = defaultdict(Fraction)
    pf_of_d = {}
    pairs = 0
    direct_sum = Fraction(0)
    for n in N:
        fn = phin[n]
        for rp, d, mu_d, dpf in gen_divs(npf[n]):
            if rp == 1 or rp == n or rp in capas:
                continue
            phi_rp = fn // phi_of_pf(dpf)
            F[d] += Fraction(1, phi_rp)
            pf_of_d[d] = dpf
            direct_sum += Fraction(mu_d, fn)
            pairs += 1

    short_F = Fraction(0)
    long_F = Fraction(0)
    long_coeff = Fraction(0)
    coeff_by_lam = defaultdict(Fraction)
    coeff_by_omega_lam = defaultdict(Fraction)
    short_af_by_omega_lam = defaultdict(Fraction)
    count_by_omega_lam = defaultdict(int)
    short_by_omega = defaultdict(Fraction)
    long_by_omega = defaultdict(Fraction)
    short_count_by_omega = defaultdict(int)
    short_rows = []
    all_total = Fraction(0)
    for d in sorted(F):
        pf = pf_of_d[d]
        omega = len(pf)
        mu = (-1) ** omega
        a = Fraction(mu, phi_of_pf(pf))
        h = h_of_pf(pf)
        lam = lam_of_pf(pf)
        af = a * F[d]
        all_total += af
        if lam < L:
            short_F += af
            short_by_omega[omega] += af
            short_count_by_omega[omega] += 1
            coeff_by_lam[lam] += a * h
            coeff_by_omega_lam[(omega, lam)] += a * h
            short_af_by_omega_lam[(omega, lam)] += af
            count_by_omega_lam[(omega, lam)] += 1
            short_rows.append((d, lam, a, h, F[d], af, a * h))
        else:
            long_F += af
            long_coeff += a * h
            long_by_omega[omega] += af

    assert short_F + long_F == all_total
    assert all_total == direct_sum
    if (z, L) == (53, 2585):
        assert len(short_rows) == 10
        assert all_total == Fraction(-1857644937680857,
                                     8528772936499200)

    print(f"DOC 142 exact decomposition audit - z={z}, L={L}")
    print(f"pairs={pairs}; fibers={len(F)}; short={len(short_rows)}")
    print(f"sum_all_aF={all_total}")
    print(f"direct pair sum={direct_sum}; reaggregation exact: PASS")
    print(f"sum_short_aF={short_F}")
    print(f"sum_long_aF={long_F}")
    print(f"short+long exact identity: "
          f"{'PASS' if short_F + long_F == all_total else 'FAIL'}")
    if len(short_rows) <= 20:
        print("\nShort fibers: exact rational data")
        print("d | lambda | a=mu/phi | h | F | aF | a*h")
        for row in short_rows:
            d, lam, a, h, fd, af, ah = row
            print(f"{d} | {lam} | {a} | {h} | {fd} | {af} | {ah}")
    else:
        ds = [row[0] for row in short_rows]
        print(f"\nShort-fiber d range: {min(ds)}..{max(ds)}")
        print("First 8 short d: " + ", ".join(map(str, ds[:8])))
        print("Last 8 short d: " + ", ".join(map(str, ds[-8:])))

    print("\nGrouped logarithmic coefficients C_lambda=sum_{lambda(d)=lambda} a(d)h(d)")
    print(f"distinct lambda groups={len(coeff_by_lam)}")
    lambdas = sorted(coeff_by_lam)
    show = lambdas if len(lambdas) <= 20 else lambdas[:8] + lambdas[-8:]
    for lam in show:
        print(f"lambda={lam}: C_lambda={coeff_by_lam[lam]}")

    clog = (Fraction(0), Fraction(0))
    for lam, coeff in coeff_by_lam.items():
        clog = interval_add_scaled(
            clog, coeff, log_ratio_interval(L, lam))
    print("\nCertified log-sum interval:")
    print(f"C_log lower={dec_down(clog[0])}")
    print(f"C_log upper={dec_up(clog[1])}")

    # K_P <= K_infinity <= K_P * P/(P-1):
    # log tail <= sum_{p>P}1/(p(p-1))
    #            <= sum_{n>P}1/(n(n-1)) = 1/P,
    # and exp(1/P) <= 1/(1-1/P).
    P = 50000
    num = den = 1
    ps = primes_upto(P)
    for p in ps:
        num *= p * p - p + 1
        den *= p * (p - 1)
    kp = Fraction(num, den)
    k_interval = (kp, kp * Fraction(P, P - 1))
    print(f"\nK_infinity interval, P={P}, primes={len(ps)}")
    print(f"K lower={dec_down(k_interval[0])}")
    print(f"K upper={dec_up(k_interval[1])}")

    model_interval = interval_mul(k_interval, clog)
    rf_interval = (all_total - model_interval[1],
                   all_total - model_interval[0])
    q_interval = (dec_down(rf_interval[0] / qc_exact),
                  dec_up(rf_interval[1] / qc_exact))

    # Boundary variant ell_1: add ln(z) to every lambda >= L.
    lnz_interval = log_ratio_interval(z, 1)
    clog1 = interval_add_scaled(clog, long_coeff, lnz_interval)
    model1_interval = interval_mul(k_interval, clog1)
    rf1_interval = (all_total - model1_interval[1],
                    all_total - model1_interval[0])
    q1_interval = (dec_down(rf1_interval[0] / qc_exact),
                   dec_up(rf1_interval[1] / qc_exact))
    edge_weight = interval_add_scaled(
        (Fraction(0), Fraction(0)), -long_coeff, lnz_interval)
    edge_interval = interval_mul(k_interval, edge_weight)
    edge_q_interval = (dec_down(edge_interval[0] / qc_exact),
                       dec_up(edge_interval[1] / qc_exact))

    # Certified short-budget residual grouped by omega(d).
    omega_residuals = {}
    for omega, s_omega in short_by_omega.items():
        c_omega = (Fraction(0), Fraction(0))
        for (om, lam), coeff in coeff_by_omega_lam.items():
            if om == omega:
                c_omega = interval_add_scaled(
                    c_omega, coeff, log_ratio_interval(L, lam))
        m_omega = interval_mul(k_interval, c_omega)
        r_omega = (s_omega - m_omega[1], s_omega - m_omega[0])
        omega_residuals[omega] = r_omega

    prime_residual = omega_residuals.get(1, (Fraction(0), Fraction(0)))
    composite_residual = (
        sum((v[0] for om, v in omega_residuals.items() if om >= 2), Fraction(0)),
        sum((v[1] for om, v in omega_residuals.items() if om >= 2), Fraction(0)))
    short_residual = (rf_interval[0] - long_F,
                      rf_interval[1] - long_F)

    print(f"\nExact Q_c={qc_exact}")
    print(f"Exact long coefficient sum C_long={long_coeff}")
    print("\nCertified residual interval ell_0 (absolute):")
    print(f"RF lower={dec_down(rf_interval[0])}")
    print(f"RF upper={dec_up(rf_interval[1])}")
    print("Certified residual interval / exact Q_c:")
    print(f"RF/Qc lower={q_interval[0]}")
    print(f"RF/Qc upper={q_interval[1]}")
    print(f"ell_0 positive sign certified: {rf_interval[0] > 0}")
    print("\nCertified residual interval ell_1 (absolute):")
    print(f"RF1 lower={dec_down(rf1_interval[0])}")
    print(f"RF1 upper={dec_up(rf1_interval[1])}")
    print("Certified residual interval ell_1 / exact Q_c:")
    print(f"RF1/Qc lower={q1_interval[0]}")
    print(f"RF1/Qc upper={q1_interval[1]}")
    print(f"ell_1 positive sign certified: {rf1_interval[0] > 0}")
    print("Certified boundary difference (R1-R0)/Q_c:")
    print(f"edge/Qc lower={edge_q_interval[0]}")
    print(f"edge/Qc upper={edge_q_interval[1]}")
    print("Certified short residual by omega(d):")
    for omega in sorted(omega_residuals):
        iv = omega_residuals[omega]
        print(f"omega={omega}; count={short_count_by_omega[omega]}; "
              f"Rshort/Qc=[{dec_down(iv[0]/qc_exact)}, "
              f"{dec_up(iv[1]/qc_exact)}]")
    print("Certified prime block Rshort/Qc:")
    print(f"[{dec_down(prime_residual[0]/qc_exact)}, "
          f"{dec_up(prime_residual[1]/qc_exact)}]")
    print("Certified composite short block Rshort/Qc:")
    print(f"[{dec_down(composite_residual[0]/qc_exact)}, "
          f"{dec_up(composite_residual[1]/qc_exact)}]")
    print(f"cached logarithm intervals={log_ratio_interval.cache_info().currsize}")
    print("Exact omega=2 groups (lambda=p^3):")
    for (om, lam) in sorted(count_by_omega_lam):
        if om != 2:
            continue
        p = round(lam ** (1/3))
        assert p*p*p == lam
        coeff = coeff_by_omega_lam[(om, lam)]
        s_group = short_af_by_omega_lam[(om, lam)]
        li = log_ratio_interval(L, lam)
        mg = interval_mul(k_interval, (coeff*li[0], coeff*li[1]))
        rg = (s_group - mg[1], s_group - mg[0])
        print(f"p={p}; pairs={count_by_omega_lam[(om, lam)]}; "
              f"S_F={s_group}; C_2,p3={coeff}; "
              f"R_group/Qc=[{dec_down(rg[0]/qc_exact)}, "
              f"{dec_up(rg[1]/qc_exact)}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
