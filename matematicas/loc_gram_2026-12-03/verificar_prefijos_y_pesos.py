"""Codex (GPT-6), 2026-12-03. Controles finitos de prefijos_y_pesos_de_criba.md.

Contrasta el cociente para un par y las fórmulas de los pesos por bloques.
Usa aritmética racional. Las cotas uniformes se demuestran en la nota.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod


def subsets(primes):
    for length in range(len(primes) + 1):
        yield from (frozenset(s) for s in combinations(primes, length))


def ratio(primes):
    return prod(Fraction(q, q - 1) for q in primes)


def phi(primes):
    return prod(q - 1 for q in primes)


def first_failure(primes, level):
    prefix = set()
    product = 1
    for q in sorted(primes, reverse=True):
        product *= q
        prefix.add(q)
        if len(prefix) % 2 and product * q**2 >= level:
            return frozenset(prefix)
    return None


def check_boundary(primes, level):
    by_minimum = {}
    for b in subsets(primes):
        if first_failure(b, level) == b:
            p = min(b)
            assert prod(b) * p**2 >= level > prod(b)
            by_minimum.setdefault(p, []).append(b)
    counts = Counter()
    for p, group in by_minimum.items():
        for b in group:
            denominator_b = prod(b - {p})
            diagonal = ratio(b) ** 2 / denominator_b
            for c in group:
                shared = b & c
                assert not (b < c or c < b)
                extra = c - shared
                pair = ratio(b) * ratio(c) / prod((b | c) - {p})
                assert pair / diagonal == 1 / (Fraction(phi(extra)) * ratio(b - shared))
                assert level <= prod(extra) * prod(shared) * p**2
                assert prod(extra) * prod(shared) < level
                counts["pares"] += 1
                counts["distintos"] += b != c
                counts["solapamiento_intermedio"] += b != c and len(shared) > 1
    return counts


def gram(support):
    rows = [(prod(d), Fraction((-1) ** len(d), phi(d))) for d in support]
    return sum(w * v * gcd(d, e) for d, w in rows for e, v in rows)


def mean(support):
    return sum(Fraction((-1) ** len(d), phi(d)) for d in support)


def check_residual_family():
    # k = 2 del ejemplo de la nota. Verificamos primalidad por divisiones.
    p = 131
    shared, left, right = [], [], []
    for x in (1, 2):
        chosen = []
        for q in range(p**x + 1, 2 * p**x + 1):
            if all(q % d for d in range(2, isqrt(q) + 1)):
                chosen.append(q)
                if len(chosen) == 3:
                    break
        low, middle, high = chosen
        shared.append(high)
        left.append(middle)
        right.append(low)
    b = frozenset([p] + shared + left)
    c = frozenset([p] + shared + right)
    assert first_failure(b, p**8) == b and first_failure(c, p**8) == c
    for first, second in ((b, c), (c, b)):
        assert [q in second for q in sorted(first - {p}, reverse=True)] == [True, False] * 2
    # La desigualdad de entropía, elevada a 200, es racional.
    assert Fraction(965, 1000)**200 * 200 * Fraction(200, 199)**199 < Fraction(997, 1000)**200


def check_split():
    # Un bloque grande con cruce exacto, otro pequeño con truncamiento activo.
    # El nivel final se fija con holgura para probar la inclusión de soportes.
    v = 17
    blocks = [(17, 19, 23, 29, 31), (5, 7, 11, 13), (3,)]
    primes = tuple(q for block in blocks for q in block)
    large_level = 29**3
    final_level = large_level * v**10
    local = [
        {d for d in subsets(blocks[0]) if first_failure(d, large_level) is None},
        {d for d in subsets(blocks[1]) if len(d) <= 2},
        set(subsets(blocks[2])),
    ]
    support = {a | b | c for a in local[0] for b in local[1] for c in local[2]}
    assert all(first_failure(d, final_level) is None for d in support)
    scores = [sum((-1) ** len(d) for d in support if d <= x) for x in subsets(primes)]
    assert scores[0] == 1 and min(scores) == 0 and max(scores) > 1
    assert gram(support) == prod(gram(block) for block in local)
    assert mean(support) == prod(mean(block) for block in local)
    assert mean(support) >= prod(1 - Fraction(1, q - 1) for q in primes)
    return len(support), len(scores)


if __name__ == "__main__":
    lattice = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    totals = Counter()
    for level in (17**3, 7**3 * 11 * 13, 130_001, 2_100_000):
        totals.update(check_boundary(lattice, level))
    assert totals["solapamiento_intermedio"] > 0
    check_residual_family()
    print("Prefijos:", dict(totals))
    print("Pesos por bloques: %d divisores, %d subconjuntos" % check_split())
