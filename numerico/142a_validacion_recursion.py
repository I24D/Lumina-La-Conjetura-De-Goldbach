#!/usr/bin/env python3
"""Exact Fraction checks for the parity-dual lambda recursion in Doc 142."""
from fractions import Fraction
from math import isqrt


def primes_up_to(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for m in range(p * p, n + 1, p):
                sieve[m] = False
    return [p for p in range(2, n + 1) if sieve[p]]


def smallest_prime_factors(nmax):
    spf = list(range(nmax + 1))
    for p in range(2, isqrt(nmax) + 1):
        if spf[p] == p:
            for m in range(p * p, nmax + 1, p):
                if spf[m] == m:
                    spf[m] = p
    return spf


def squarefree_factors(n, spf):
    factors = []
    while n > 1:
        p = spf[n]
        if n % (p * p) == 0:
            return None
        factors.append(p)
        n //= p
    return sorted(factors, reverse=True)


def lambda_state(factors, parity):
    product = 1
    best = 1
    for j, p in enumerate(factors, start=1):
        product *= p
        if (parity == "o" and j % 2 == 1) or (
                parity == "e" and j % 2 == 0):
            best = max(best, product * p * p)
    return max(best, product)


def a_h_exact(factors):
    mu = (-1) ** len(factors)
    phi = 1
    h = Fraction(1, 1)
    for p in factors:
        phi *= p - 1
        h *= Fraction(p * (p - 1), p * p - p + 1)
    return Fraction(mu, phi) * h


def check_level(t):
    spf = smallest_prime_factors(t)
    vals = []
    recurrences_ok = True
    for n in range(1, t + 1):
        factors = squarefree_factors(n, spf)
        if factors is None:
            continue
        lo = lambda_state(factors, "o")
        le = lambda_state(factors, "e")
        weight = a_h_exact(factors)
        vals.append((factors, lo, le, weight))

        if n > 1:
            p = factors[0]
            rest = factors[1:]
            lo_rest = lambda_state(rest, "o")
            le_rest = lambda_state(rest, "e")
            recurrences_ok &= (lo == max(p ** 3, p * le_rest))
            recurrences_ok &= (le == p * lo_rest)

    direct = sum((w for _, lo, _, w in vals if lo <= t),
                 Fraction(0, 1))
    rhs = Fraction(1, 1)
    for p in primes_up_to(isqrt(t) + 1):
        if p ** 3 > t:
            continue
        inner = sum(
            (w for factors, _, le, w in vals
             if (not factors or factors[0] < p) and le * p <= t),
            Fraction(0, 1)
        )
        rhs += a_h_exact([p]) * inner
    return direct, rhs, recurrences_ok


def main():
    ok = True
    print("DOC 142a — exact parity-dual recursion checks")
    for t in (10, 30, 100, 300, 1000, 3000):
        direct, rhs, rec_ok = check_level(t)
        same = direct == rhs
        ok &= same and rec_ok
        print(f"t={t}: B_o direct={direct}; recursion={rhs}; "
              f"lambda recurrences={'PASS' if rec_ok else 'FAIL'}; "
              f"B_o identity={'PASS' if same else 'FAIL'}")
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
