#!/usr/bin/env python3
"""Doc 140: finite checks for the Dirichlet factorizations of A and A_h.

This script is numerical support only. The asymptotic bound is proved in
matematicas/140_factorizacion_dirichlet_Ah_y_errfluct.md using the classical
zero-free region for zeta.
"""
import math
import sys
from fractions import Fraction


def linear_sieve(nmax):
    mu = [0] * (nmax + 1)
    phi = [0] * (nmax + 1)
    spf = [0] * (nmax + 1)
    primes = []
    mu[1] = 1
    phi[1] = 1
    for n in range(2, nmax + 1):
        if spf[n] == 0:
            spf[n] = n
            primes.append(n)
            mu[n] = -1
            phi[n] = n - 1
        for p in primes:
            m = n * p
            if m > nmax:
                break
            spf[m] = p
            if n % p == 0:
                mu[m] = 0
                phi[m] = phi[n] * p
                break
            mu[m] = -mu[n]
            phi[m] = phi[n] * (p - 1)
    return mu, phi, spf, primes


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    mu, phi, spf, primes = linear_sieve(nmax)

    h = [1.0] * (nmax + 1)
    a = [0.0] * (nmax + 1)
    ah = [0.0] * (nmax + 1)
    a[1] = ah[1] = 1.0

    for n in range(2, nmax + 1):
        p = spf[n]
        m = n // p
        if m % p == 0:
            h[n] = h[m]
        else:
            h[n] = h[m] * (p * (p - 1)) / (p * p - p + 1)
            if mu[n]:
                a[n] = mu[n] / phi[n]
                ah[n] = a[n] * h[n]

    A = [0.0] * (nmax + 1)
    Ah = [0.0] * (nmax + 1)
    for n in range(1, nmax + 1):
        A[n] = A[n - 1] + a[n]
        Ah[n] = Ah[n - 1] + ah[n]

    k2 = 1.0
    kh = 1.0
    for p in primes:
        if p >= 3:
            k2 *= 1.0 - 1.0 / ((p - 1) ** 2)
            kh *= 1.0 - 1.0 / (p * p - p + 1)

    gamma = 0.5772156649015329
    h0_prime = 2.0 * math.log(2.0) * k2
    hh0 = (2.0 / 3.0) * kh
    c_a = math.exp(-gamma) * h0_prime
    c_h = math.exp(-gamma) * hh0

    # Exact rational checks at s=0, including the exceptional p=2.
    local_ok = True
    for p in (2, 3, 5, 7, 11, 13):
        q0 = Fraction(p * (p - 2), (p - 1) ** 2)
        qh = ((Fraction(1, 1)
               - Fraction(p, p * p - p + 1))
              / Fraction(p - 1, p))
        hp = Fraction(p * (p - 1), p * p - p + 1)
        local_ok &= (qh == hp)
        if p == 2:
            local_ok &= (q0 == 0)
        else:
            local_ok &= (q0 == Fraction((p - 1) ** 2 - 1,
                                        (p - 1) ** 2))

    # Check local Euler factors and their absolutely convergent
    # coefficient expansions at a positive real s.
    s = 0.37
    max_local_error = 0.0
    for p in primes[:100]:
        x = p ** (-s)
        den = 1.0 - p ** (-1.0 - s)
        direct0 = (1.0 - x / (p - 1)) / den
        directh = (1.0 - (p / (p * p - p + 1)) * x) / den
        exp0 = 1.0 - sum(
            (1.0 / (p ** k * (p - 1))) * (p ** (-k * s))
            for k in range(1, 100)
        )
        exph = 1.0 - sum(
            ((p - 1) / (p ** k * (p * p - p + 1))) * (p ** (-k * s))
            for k in range(1, 100)
        )
        max_local_error = max(max_local_error,
                              abs(direct0 - exp0), abs(directh - exph))

    print("DOC 140 — Dirichlet factorization finite checks")
    print(f"N={nmax}; primes={len(primes)}")
    print(f"K2={k2:.16f}")
    print(f"Kh={kh:.16f}")
    print("local s=0 rational checks (including p=2)=%s"
          % ("PASS" if local_ok else "FAIL"))
    print("H0(0)=0 (p=2 zero)")
    print(f"H0'(0)=2 log(2) K2={h0_prime:.16f}")
    print(f"Hh(0)=(2/3) Kh={hh0:.16f}")
    print(f"e^(-gamma) H0'(0)={c_a:.16f}")
    print(f"e^(-gamma) Hh(0)={c_h:.16f}")
    print(f"max local expansion error (first 100 primes)={max_local_error:.3e}")
    print("x,A(x),A_h(x),A(x)*log(x)^2,A_h(x)*log(x)")
    for x in (10, 100, 1_000, 10_000, 100_000, 1_000_000):
        if x <= nmax:
            lx = math.log(x)
            print(f"{x},{A[x]:+.10e},{Ah[x]:+.10e},"
                  f"{A[x] * lx * lx:+.10e},{Ah[x] * lx:+.10e}")


if __name__ == "__main__":
    main()
