#!/usr/bin/env python3
"""Doc 150 — (α): ¿A⁻(b) ≤ 0 para todo ω(b) ≥ 5, b ∉ U? Distribución exacta
y detalle de las violaciones de (β) A^C ≤ A⁺ en ese estrato.
Niveles: los 14 del doc 149. Todo en Fraction.
Salida: salida_doc150_alfa_beta.txt
"""
import importlib.util
from collections import Counter
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "maq149", "/home/hatch/workspace/goldbach/149_maquinaria.py")
maq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maq)

out = []
def P(s=""):
    out.append(s)
    print(s, flush=True)

NIVELES = [(53, 11380), (61, 11570), (71, int(71 ** 2.25)),
           (71, int(71 ** 2.5)), (71, int(71 ** 3.0)), (71, int(71 ** 3.5)),
           (71, 214122630), (53, 53 ** 5 // 5), (53, int(53 ** 4.5)),
           (61, int(61 ** 4.0)), (43, int(43 ** 4.5)), (89, int(89 ** 2.5)),
           (97, int(97 ** 2.75)), (79, int(79 ** 2.5))]

def primes_of(fr, m):
    Pc = fr.niv.Pc
    return [Pc[i] for i in range(fr.niv.k) if (m >> i) & 1]

P("== Doc 150: distribución exacta de A⁻ en ω≥5, b∉U; violaciones de (β) ==")
cnt = Counter()
beta_viol = []
maxAm = None   # (A⁻, z, L, b)
minAm_neg = None
for (z, L) in NIVELES:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        continue
    fr = maq.Frontera(niv)
    for b in fr.boundary:
        if fr.pop[b] < 5 or fr.inU[b]:
            continue
        Am, AC, Ap = fr.Aminus[b], fr.AC[b], fr.Aplus[b]
        if Am == 0:
            cnt["A⁻=0"] += 1
        elif Am < 0:
            cnt["A⁻<0"] += 1
        else:
            cnt["A⁻>0"] += 1
        if maxAm is None or Am > maxAm[0]:
            maxAm = (Am, z, L, b, fr)
        if AC > Ap:
            beta_viol.append((z, L, b, Am, AC, Ap, fr))
    P(f"({z}, {L}): hecho")
P()
P(f"conteo exacto ω≥5∉U: {dict(cnt)}")
if maxAm:
    Am, z, L, b, fr = maxAm
    P(f"A⁻ máximo exacto: {Am} ≈ {float(Am):+.6f} en ({z},{L}) "
      f"b={fr.prod[b]} {primes_of(fr, b)}")
P()
P(f"violaciones de (β) A^C≤A⁺ en ω≥5∉U: {len(beta_viol)}")
for z, L, b, Am, AC, Ap, fr in sorted(beta_viol,
                                      key=lambda t: -(t[4] - t[5]))[:25]:
    exceso = AC - Ap
    P(f"  ({z},{L}) b={fr.prod[b]} {primes_of(fr, b)} ω={fr.pop[b]} "
      f"A⁻={float(Am):+.5f} A^C−A⁺={float(exceso):+.5f} "
      f"κ♭={float(Am + AC - Ap):+.5f} "
      f"margen |A⁻|/(A^C−A⁺) = "
      f"{float(-Am / exceso) if exceso > 0 else float('inf'):.1f}")

with open("/home/hatch/workspace/goldbach/salida_doc150_alfa_beta.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc150_alfa_beta.txt")
