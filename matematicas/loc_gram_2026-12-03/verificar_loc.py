"""Comprobaciones exactas para loc_goldbach.md. Codex (GPT-6), 2026-12-02.
Método: definición posicional de lambda e identidad original de J, con Fraction.
Estado [P]. Fuente: I24D/Lumina-La-Conjetura-De-Goldbach, commit 08ce0464.
Ejecutar con Python 3.8 o posterior. Sin dependencias externas.
"""

from fractions import Fraction
from itertools import combinations
from math import ceil, isqrt, prod


def primes_below(bound):
    return [p for p in range(5, ceil(bound)) if all(p % k for k in range(2, isqrt(p) + 1))]


def subsets(primes):
    ordered = sorted(primes)
    for size in range(len(ordered) + 1):
        for group in combinations(ordered, size):
            yield frozenset(group)


def threshold(group):
    prefix = 1
    level = 1
    for position, p in enumerate(sorted(group, reverse=True), 1):
        prefix *= p
        if position % 2:
            level = max(level, prefix * p**2)
    return max(prefix, level)


def weight(group):
    return Fraction(1, prod(p - 1 for p in group))


def pi_factor(allowed, group):
    return prod((Fraction(p - 2, p - 1) for p in allowed if p not in group),
                start=Fraction(1))


def real_layer(z, level, lattice):
    allowed = primes_below(z)
    result = set()
    for group in subsets(lattice):
        r = prod(group)
        if not group or not (threshold(group) < level and z * r <= level):
            continue
        absent = [p for p in allowed if p not in group]
        if (absent and level**2 < z**3 * r**2 and r * absent[0]**3 < level
                and pi_factor(allowed, group) < Fraction(1, 2)):
            result.add(group)
    return result


def energy(lattice, level, layer):
    """E según la suma original de J sobre divisores, sin invocar la recurrencia."""
    result = Fraction(0)
    for n in subsets(lattice):
        if threshold(n) < level or not any(c <= n for c in layer):
            continue
        j = sum((-1)**len(d) for d in subsets(n)
                if threshold(d) >= level and d != n and n - d not in layer)
        result += weight(n) * j
    return result


def terms(lattice, level, layer):
    s = min(lattice)
    rest = set(lattice) - {s}
    c0 = {c for c in layer if s not in c}
    c1 = {c - {s} for c in layer if s in c}
    masks = list(subsets(rest))
    f = {m: (-1)**len(m) * (threshold(m) >= level) for m in masks}
    g = {m: int(threshold(m) < level <= threshold(m | {s})) for m in masks}
    t = b = k = d = Fraction(0)
    for m in masks:
        u0 = any(c <= m for c in c0)
        u1 = u0 or any(c <= m for c in c1)
        if not u1:
            continue
        divisors = list(subsets(m))
        w = weight(m)
        if u0:
            k -= w * sum(f[v] for v in divisors)
        else:
            t += w * f[m]
        b -= w * sum(f[m - c] for c in c1 if c <= m)
        d += w * (sum(g[v] for v in divisors) - g[m]
                  - sum(g[m - c] for c in c0 if c <= m))
    return t, b, k, d


def check_step(lattice, level, layer):
    t, b, k, d = terms(lattice, level, layer)
    s = min(lattice)
    rest = set(lattice) - {s}
    q = weight({s})
    delta = t + b - k - d
    assert energy(lattice, level, layer) == (
        (1 - q) * energy(rest, level, {c for c in layer if s not in c}) + q * delta
    )
    return delta


def check_named_levels():
    # Capa hereditaria con conductores compuestos, cobertura y terna mínima.
    for z, level in [(509, 20000), (125, 125**2), (Fraction(251, 2), Fraction(251, 2)**2),
                     (126, 126**2),
                     (169, 169**2), (71, 14632)]:
        lattice = {p for p in primes_below(z) if p**3 < level}
        layer = real_layer(z, level, lattice)
        assert layer
        if level**2 < z**3:
            assert any(len(c) >= 2 for c in layer)
            assert all(frozenset({p}) in layer for c in layer for p in c)
        elif level <= z**2:
            assert all(any(c <= m for c in layer)
                       for m in subsets(lattice) if threshold(m) >= level)
        values = []
        while layer:
            s = min(lattice)
            values.append(check_step(lattice, level, layer))
            lattice.remove(s)
            layer = {c for c in layer if s not in c}
        assert max(values) <= 0
        print(f"z={z}, L={level}, {len(values)} pasos, mayor saldo {max(values)}")


def check_external_example():
    z, level = 131, 17782681067
    lattice = {103, 107, 109, 113, 127}
    assert lattice == {p for p in primes_below(z) if p >= 103 and p**3 < level}
    c = frozenset({103, 107, 109, 113})
    layer = real_layer(z, level, lattice)
    assert layer == {c}
    assert threshold(c) == 15088854631
    assert pi_factor(primes_below(z), c) == Fraction(76994496837675, 246290604621824)
    assert terms(lattice, level, layer) == (Fraction(1, 161554176), 0, 0, 0)
    assert check_step(lattice, level, layer) == Fraction(1, 161554176)
    assert energy(lattice, level, layer) == Fraction(1, 16478525952)
    print(f"z={z}, L={level}, s=103, saldo +1/161554176, fuera de L <= z^4")


def check_triple_criterion():
    # En esta capa de ensayo el cuarteto de R aporta +w(R) y las ternas lo absorben.
    lattice = {5, 7, 11, 13, 17}
    level = 6000
    layer = {c for c in subsets(lattice) if len(c) == 2}
    assert all((threshold(m) < level) == (len(m) <= 2) for m in subsets(lattice))
    rest = lattice - {5}
    triple_mass = sum(weight(t) for t in subsets(rest) if len(t) == 3)
    assert check_step(lattice, level, layer) == weight(rest) - 4 * triple_mass < 0


if __name__ == "__main__":
    assert pi_factor(primes_below(68), {7, 11, 13}) == Fraction(23311189395, 46690992128)
    assert pi_factor(primes_below(20), {13}) == Fraction(255, 512)
    check_named_levels()
    check_triple_criterion()
    check_external_example()
