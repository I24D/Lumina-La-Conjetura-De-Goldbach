#!/usr/bin/env python3
"""Doc 140: finite checks for the Dirichlet factorizations of A and A_h.

This script is numerical support only. The asymptotic bound is proved in
matematicas/140_factorizacion_dirichlet_Ah_y_errfluct.md using the classical
zero-free region for zeta.
"""
import math
import sys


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
    c_a = 2.0 * math.exp(-gamma) * k2 * math.log(2.0)
    c_h = 2.0 * math.exp(-gamma) * kh / 3.0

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
    print(f"2e^(-gamma) K2 log 2={c_a:.16f}")
    print(f"2e^(-gamma) Kh / 3={c_h:.16f}")
    print(f"max local expansion error (first 100 primes)={max_local_error:.3e}")
    print("x,A(x),A_h(x),A(x)*log(x)^2,A_h(x)*log(x)")
    for x in (10, 100, 1_000, 10_000, 100_000, 1_000_000):
        if x <= nmax:
            lx = math.log(x)
            print(f"{x},{A[x]:+.10e},{Ah[x]:+.10e},"
                  f"{A[x] * lx * lx:+.10e},{Ah[x] * lx:+.10e}")


if __name__ == "__main__":
    main()
