#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LUMINA — comprobación exacta de la ventana q1^3 >= L para r=q*p.
Solo stdlib. Fracciones exactas.

Calcula, para q fijo y p en el rango 1/6 < log(p)/log(z) < 4/9:
  T_full(q1) = producto completo de la fibra de d'' con primos < q1,
  T_r(q1)    = suma truncada por r*q1*d'' < L,
  Err_tam    = T_full - T_r,
  A_q(q1)    = parte del anillo L/(q*p*q1) <= d'' < L/(p*q1),
  resto      = Err_tam - A_q.

En q1^3 >= L y q1>p, V y Vhat fallan ya en la primera
condición de Nathanson; por eso la fibra Out queda cortada solo
por tamaño. Las salidas son cocientes exactos contra Pi(qp).
"""

from fractions import Fraction
from math import isqrt, log


def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0] = sieve[1] = 0
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            start = p * p
            sieve[start:n + 1:p] = b"\x00" * (((n - start) // p) + 1)
    return [i for i, v in enumerate(sieve) if v]


def is_prime_mr(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # Deterministic for the < 2^64 levels used here.
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def actual_level(z):
    y = int(z ** (10.0 / 3.0))
    s = y - 1
    while not is_prime_mr(s):
        s -= 1
    return z ** 5 // s, s


def mobius_phi_data(nmax):
    spf = list(range(nmax + 1))
    for p in range(2, isqrt(nmax) + 1):
        if spf[p] == p:
            for j in range(p * p, nmax + 1, p):
                if spf[j] == j:
                    spf[j] = p

    mu = [0] * (nmax + 1)
    phi = [0] * (nmax + 1)
    maxpf = [0] * (nmax + 1)
    allowed = [False] * (nmax + 1)
    mu[1] = phi[1] = 1
    allowed[1] = True

    for n in range(2, nmax + 1):
        p = spf[n]
        m = n // p
        maxpf[n] = max(p, maxpf[m])
        allowed[n] = allowed[m] and p >= 5
        if m % p == 0:
            mu[n] = 0
            phi[n] = phi[m] * p
        else:
            mu[n] = -mu[m]
            phi[n] = phi[m] * (p - 1)
    return mu, phi, maxpf, allowed


def run(z, q=5):
    L, s = actual_level(z)
    P = [p for p in primes_upto(z - 1) if p > 3]
    candidates = [
        p for p in P
        if p > q and 1.0 / 6.0 < log(p) / log(z) < 4.0 / 9.0
    ]
    p = candidates[len(candidates) // 2]

    q1s = [q1 for q1 in P if q1 ** 3 >= L and q1 > p and q * p * q1 < L]
    if not q1s:
        raise RuntimeError("La ventana q1 está vacía")
    nmax = max((L - 1) // (p * q1) for q1 in q1s)
    mu, phi, maxpf, allowed = mobius_phi_data(nmax)

    actual = full = err = annulus = remainder = Fraction(0)
    for q1 in q1s:
        t_full = Fraction(1)
        for ell in P:
            if ell >= q1:
                break
            if ell not in (q, p):
                t_full *= Fraction(ell - 2, ell - 1)

        xmax = (L - 1) // (q * p * q1)
        t_actual = Fraction(0)
        for d2 in range(1, xmax + 1):
            if (allowed[d2] and maxpf[d2] < q1
                    and d2 % q and d2 % p and mu[d2]):
                t_actual += Fraction(mu[d2], phi[d2])

        dmin = (L + q * p * q1 - 1) // (q * p * q1)
        dmax = (L - 1) // (p * q1)
        a_q = Fraction(0)
        for d2 in range(dmin, dmax + 1):
            if (allowed[d2] and maxpf[d2] < q1
                    and d2 % q and d2 % p and mu[d2]):
                a_q += Fraction(mu[d2], phi[d2])

        e_tam = t_full - t_actual
        wt = Fraction(1, q1 - 1)
        actual += wt * t_actual
        full += wt * t_full
        err += wt * e_tam
        annulus += wt * a_q
        remainder += wt * (e_tam - a_q)

    pi_full = Fraction(1)
    for ell in P:
        pi_full *= Fraction(ell - 2, ell - 1)
    pi_r = pi_full * Fraction(q - 1, q - 2) * Fraction(p - 1, p - 2)

    vals = {
        "actual": actual / pi_r,
        "full": full / pi_r,
        "err_tam": err / pi_r,
        "A_q": annulus / pi_r,
        "err_tam_outside_A_q": remainder / pi_r,
    }
    print(f"z={z} L={L} s={s} q={q} p={p} xp={log(p)/log(z):.6f} fibers={len(q1s)}")
    for name, value in vals.items():
        print(f"  {name:24s} {float(value):.12f}")
    # Exact identity check.
    assert actual + err == full
    assert annulus + remainder == err
    return vals


if __name__ == "__main__":
    for z in (503, 1009, 2003, 5003, 10007, 25013):
        run(z)
