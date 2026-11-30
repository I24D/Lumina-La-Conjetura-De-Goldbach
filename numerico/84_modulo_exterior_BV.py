#!/usr/bin/env python3
"""Verificacion finita de las identidades del doc 84.

H1: d|v bajo m=N-Qv equivale exactamente a m=N (mod Qd), 1<=m<N.
H2: si (d,QN)=1, la clase N mod Qd es reducida y phi multiplica.
H3: para Q fijo, d -> Qd es inyectiva y respeta el techo QD.

Estas son identidades finitas; no prueban Bombieri--Vinogradov ni Chen.
"""

from math import gcd


LIMIT_N = 2_000
LIMIT_D = 80


def sieve(n: int):
    prime = bytearray(b"\x01") * (n + 1)
    prime[0:2] = b"\x00\x00"
    for p in range(2, int(n**0.5) + 1):
        if prime[p]:
            prime[p * p : n + 1 : p] = b"\x00" * (((n - p * p) // p) + 1)
    return [p for p in range(2, n + 1) if prime[p]]


def phi(n: int) -> int:
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result


def selector(N: int, r: int, odd_primes):
    qs = []
    for q in odd_primes:
        if N % q:
            qs.append(q)
            if len(qs) == r:
                break
    Q = 1
    for q in qs:
        Q *= q
    return Q


def main():
    odd_primes = sieve(LIMIT_N)[1:]
    h1 = h2 = h3 = 0
    for N in range(4, LIMIT_N + 1, 2):
        for k in (2, 3, 4):
            Q = selector(N, k - 1, odd_primes)
            assert gcd(Q, N) == 1
            images = set()
            for d in range(1, LIMIT_D + 1):
                vmax = (N - 1) // Q
                left = {N - Q * v for v in range(d, vmax + 1, d)}
                right = {N - Q * d * j for j in range(1, (N - 1) // (Q * d) + 1)}
                assert left == right, (N, k, Q, d, left ^ right)
                h1 += len(left) + 1

                image = Q * d
                assert image not in images
                images.add(image)
                assert image <= Q * LIMIT_D
                h3 += 1

                if gcd(d, Q * N) == 1:
                    assert gcd(N, Q * d) == 1
                    assert phi(Q * d) == phi(Q) * phi(d)
                    h2 += 1

    print(f"PASS H1={h1} H2={h2} H3={h3}")


if __name__ == "__main__":
    main()
