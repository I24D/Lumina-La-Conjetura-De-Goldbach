#!/usr/bin/env python3
"""Independent exact check of selected high-z frame-A levels.

The first implementation is the first-failure prefix regrouping in
130_lumina_prefijos_entero.py. The second enumerates admissible V and
reconstructs the layer sum from its divisor fibres. All arithmetic is
integer/Fraction; no floating-point comparisons enter the result.
"""
from importlib.util import spec_from_file_location, module_from_spec
from fractions import Fraction as F
from math import prod

spec = spec_from_file_location("prefix", "130_lumina_prefijos_entero.py")
m = module_from_spec(spec)
spec.loader.exec_module(m)


def independently(z, L):
    P = m.primes(z)
    D = prod(p-1 for p in P)
    U = prod(p-2 for p in P)
    V = [(1, (), 1, 1)]

    def rec(i, n, pf, phi):
        for j in range(i, len(P)):
            p = P[j]
            c = n*p
            ps = pf + (p,)
            if c >= L or (len(ps) % 2 and c*p*p >= L):
                continue
            V.append((c, ps, phi*(p-1), (-1)**len(ps)))
            rec(j+1, c, ps, phi*(p-1))

    P.reverse()
    rec(0, 1, (), 1)
    P.reverse()

    C = {}
    for r, pf, phi, mu in V:
        if r == 1 or r*z > L or L*L >= r*r*z**3:
            continue
        pi = F(U // prod(p-2 for p in pf), D // phi)
        if pi >= F(1, 2):
            continue
        if not any(q not in pf and r*q**3 < L for q in P):
            continue
        C[r] = (pf, phi, mu)

    S = 0
    for n, pf, phi, mu in V:
        divs = [(1, 1)]
        for p in pf:
            divs += [(d*p, -u) for d, u in divs]
        S += (D // phi) * sum(mu*u for d, u in divs if d in C)

    base = sum(U // prod(p-2 for p in pf)
               for pf, phi, mu in C.values())
    q = prod(p*p - 3*p + 3 for p in P)
    return F((S-base)*D, q), len(V), len(C), set(C)


def check(z, L, s):
    assert m.prime64(z) and m.prime64(s)
    assert z <= s and s**3 < z**10 and L == z**5 // s
    P = m.primes(z)
    C = m.layer(z, L, P)
    prefix_value, prefixes, active = m.net(z, L, P, C)
    qc = prod((1-F(1, p-1)+F(1, (p-1)**2) for p in P), start=F(1))
    independent, nv, nc, C2 = independently(z, L)
    assert C2 == {r for r, pf, phi in C}
    assert independent == prefix_value/qc
    print(f"z={z} L={L} s={s} V={nv} capa={nc} "
          f"prefixes={prefixes} active={active} "
          f"ratio={float(independent):.12f} exact_fraction_equality=PASS",
          flush=True)


if __name__ == "__main__":
    check(4999, 18742499, 166566693331)
    check(10007, 75105035, 1336135307141)
