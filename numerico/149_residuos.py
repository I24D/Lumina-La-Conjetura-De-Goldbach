#!/usr/bin/env python3
"""Doc 149 — análisis de residuos de los κ♭(b) > 0 y de las clases ω.
Salida: salida_doc149_residuos.txt"""
import importlib.util
from collections import Counter, defaultdict
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "maq149", "/home/hatch/workspace/goldbach/149_maquinaria.py")
maq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maq)

out = []
def P(s=""):
    out.append(s)
    print(s, flush=True)

def residues(fr, b):
    """Residuos ρ = c∖b con c ∈ C, ρ ≠ ∅, ρ ⊆ P_{<p(b)} (los que ve A⁻)."""
    niv = fr.niv
    i0 = (b & (-b)).bit_length() - 1
    low = (1 << i0) - 1
    res = []
    for c in niv.C_masks:
        rho = c & ~b
        if rho != 0 and rho & ~low == 0:
            res.append((c, rho))
    return res

for (z, L) in [(71, 214122630), (71, 3015811), (71, 42476)]:
    niv = maq.Nivel(z, L)
    fr = maq.Frontera(niv)
    Pc = niv.Pc
    B = fr.boundary
    P()
    P(f"=== ({z}, {L}): |C| = {len(niv.C_masks)}, "
      f"ω(C) = {sorted(set(fr.pop[c] for c in niv.C_masks))}")
    # sumas exactas por clase ω(b)
    omg = defaultdict(Fraction)
    omg_n = Counter()
    omg_neg = Counter()
    for b in B:
        omg[fr.pop[b]] += fr.kflat[b] / fr.phi[b]
        omg_n[fr.pop[b]] += 1
        if fr.kflat[b] < 0:
            omg_neg[fr.pop[b]] += 1
    for w in sorted(omg):
        P(f"  ω(b)={w}: {omg_n[w]} elementos, {omg_neg[w]} negativos, "
          f"suma exacta = {float(omg[w]):+.6e}")
    pos = [b for b in B if fr.kflat[b] > 0]
    P(f"  positivos: {len(pos)}")
    # censo de residuos de los positivos
    cen = Counter()
    for b in pos:
        for (c, rho) in residues(fr, b):
            cen[(fr.pop[rho], fr.pop[c], fr.pop[c & b])] += 1
    P(f"  residuos (ω(ρ), ω(c), ω(c∩b)) en positivos: {dict(cen)}")
    # ¿algún b (positivo o no) con residuo ω(ρ)=2 y ω(c)=2?
    n22 = 0
    for b in B:
        for (c, rho) in residues(fr, b):
            if fr.pop[rho] == 2 and fr.pop[c] == 2:
                n22 += 1
    P(f"  pares (b, c) con ω(ρ)=2, ω(c)=2 en todo ∂S: {n22}")
    # los 3 positivos mayores: residuos completos
    for b in sorted(pos, key=lambda b: -fr.kflat[b] / fr.phi[b])[:3]:
        primes_b = [Pc[i] for i in range(niv.k) if (b >> i) & 1]
        P(f"  b = {fr.prod[b]} {primes_b}: κ♭/φ = "
          f"{float(fr.kflat[b]/fr.phi[b]):+.3e}, A⁻ = {float(fr.Aminus[b]):+.5f}")
        for (c, rho) in residues(fr, b):
            primes_c = [Pc[i] for i in range(niv.k) if (c >> i) & 1]
            primes_r = [Pc[i] for i in range(niv.k) if (rho >> i) & 1]
            P(f"      c = {fr.prod[c]} {primes_c} (ω={fr.pop[c]}), "
              f"ρ = {primes_r} (ω={fr.pop[rho]})")
    # los 3 negativos mayores en valor absoluto: estructura
    neg = sorted(B, key=lambda b: fr.kflat[b] / fr.phi[b])[:3]
    for b in neg:
        primes_b = [Pc[i] for i in range(niv.k) if (b >> i) & 1]
        P(f"  neg: b = {fr.prod[b]} {primes_b} ω={fr.pop[b]} "
          f"p(b)={Pc[(b & (-b)).bit_length() - 1]} enU={fr.inU[b]} "
          f"A⁻={float(fr.Aminus[b]):+.4f} A^C={float(fr.AC[b]):.4f} "
          f"A⁺={float(fr.Aplus[b]):.4f} κ♭/φ={float(fr.kflat[b]/fr.phi[b]):+.3e}")

with open("/home/hatch/workspace/goldbach/salida_doc149_residuos.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P()
P("salida escrita en salida_doc149_residuos.txt")
