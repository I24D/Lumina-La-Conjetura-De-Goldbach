#!/usr/bin/env python3
"""Exact audit of the EXT-EXT layer-factorization in doc 130b.

For each n in N(L), m(n) is the number of layer conductors r|n.
The proposed W(r) sum counts the n-term m(n) times, whereas
EXT-EXT counts it once. All arithmetic below is Fraction/integer.
"""
import importlib.util
from fractions import Fraction as F
from collections import Counter

spec = importlib.util.spec_from_file_location(
    "d129a", "129a_descomposicion.py")
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)


def audit(z, L, example=None):
    ctx = d.build_level(z, L)
    N, capas = ctx["N"], ctx["capas"]
    phi_n, npf = ctx["phin"], ctx["npf"]
    qc = F(1)
    for p in ctx["lv"].allow:
        qc *= F(p*p - 3*p + 3, (p-1)*(p-1))

    unique = F(0)
    proposed = F(0)
    hist = Counter()
    example_data = None

    for n in N:
        pf = npf[n]
        mu_n = (-1) ** len(pf)
        if mu_n != 1:
            continue
        layer_divs = []
        for rp, dp, mu_d, dpf in d.gen_divs(pf):
            if rp in capas:
                layer_divs.append((rp, dp, mu_d, dpf))
        m = len(layer_divs)
        hist[m] += 1
        unique += F(2, phi_n[n])
        proposed += F(2*m, phi_n[n])

        if example == n:
            example_data = (pf, phi_n[n], layer_divs)

    assert proposed >= unique
    assert proposed - unique == sum(
        F(2*(m-1), phi_n[n])
        for n in N
        if (-1) ** len(npf[n]) == 1
        for m in [sum(1 for rp, dp, mu_d, dpf
                      in d.gen_divs(npf[n]) if rp in capas)]
    )

    print(f"z={z} L={L} |N|={len(N)}")
    print("multiplicity histogram for mu(n)=+1:", dict(sorted(hist.items())))
    print("n with m(n)>1:", sum(v for m, v in hist.items() if m > 1))
    print("EXT-EXT unique exact:", unique)
    print("sum over r exact:", proposed)
    print("overcount exact:", proposed - unique)
    print("unique/Qc:", float(unique/qc))
    print("sum_r/Qc:", float(proposed/qc))
    print("overcount/Qc:", float((proposed-unique)/qc))

    if example_data:
        pf, ph, rows = example_data
        print("example n:", example)
        print("prime factors descending:", pf)
        print("mu(n):", (-1)**len(pf), "phi(n):", ph)
        print("layer divisors:", [x[0] for x in rows])
        print("single EXT-EXT term 2/phi(n):", F(2, ph))
        for rp, dp, mu_d, dpf in rows:
            ld = d.lados(ctx["lv"], rp)
            assert dp in ld
            assert mu_d == (-1)**len(capas[rp] if isinstance(capas[rp], tuple) else d.enum if False else dpf)
            print("  r=", rp, "d'=", dp, "mu(d')=", mu_d,
                  "phi(r)*phi(d')=", capas[rp]*(ld[dp][3]))
    return unique, proposed


if __name__ == "__main__":
    audit(53, 2585, 9928765)
    audit(61, 3450)
