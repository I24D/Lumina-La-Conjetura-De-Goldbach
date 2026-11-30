#!/usr/bin/env python3
"""Doc 150 — el estrato peligroso 𝒟 = {ω(b) ≥ 5, b ∉ U, A⁺(b) = 0} y los
casi-ceros de κ♭ en ω ≥ 5, sobre los 49 niveles (14 del doc 149 + 35 de
la caza). Preguntas:
  (α′) en 𝒟: ¿A⁻(b) ≤ 0? ¿A⁻(b) + A^C(b) ≤ 0 (= (W5) en 𝒟)?
  ¿cómo es A^C en 𝒟?
  los 12 κ♭(ω≥5) más cercanos a 0: descomposición completa.
  residuos minimales exactos de los 4 contraejemplos de (α).
Salida: salida_doc150_alfa_prima.txt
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

NIV149 = [(53, 11380), (61, 11570), (71, int(71 ** 2.25)),
          (71, int(71 ** 2.5)), (71, int(71 ** 3.0)), (71, int(71 ** 3.5)),
          (71, 214122630), (53, 53 ** 5 // 5), (53, int(53 ** 4.5)),
          (61, int(61 ** 4.0)), (43, int(43 ** 4.5)), (89, int(89 ** 2.5)),
          (97, int(97 ** 2.75)), (79, int(79 ** 2.5))]
NIVCAZA = [(41, 1116707), (41, 2825761), (41, 45785010), (43, 521362),
           (43, 1335078), (43, 3418801), (43, 22418577), (43, 57408363),
           (47, 711774), (47, 1863661), (47, 4879681), (47, 12776617),
           (47, 33453407), (47, 87592077), (53, 401695), (53, 1083840),
           (53, 2924384), (53, 7890481), (53, 21289842), (53, 57443568),
           (53, 154992391), (59, 569205), (59, 1577546), (59, 4372149),
           (59, 12117361), (59, 33583120), (59, 93075215), (59, 257956844),
           (61, 634339), (61, 1772778), (61, 4954352), (61, 13845841),
           (61, 38694728), (61, 108139475), (61, 302215487)]

def minimal_residues(fr, b):
    niv = fr.niv
    i0 = (b & (-b)).bit_length() - 1
    low = (1 << i0) - 1
    res = set()
    for c in niv.C_masks:
        rho = c & ~b
        if rho != 0 and rho & ~low == 0:
            res.add(rho)
    return [r for r in res
            if not any(r2 != r and r2 & ~r == 0 for r2 in res)]

def primes_of(fr, m):
    Pc = fr.niv.Pc
    return [Pc[i] for i in range(fr.niv.k) if (m >> i) & 1]

P("== Doc 150: estrato peligroso 𝒟 y casi-ceros (49 niveles) ==")
cntD = Counter()
cerca = []
contra_alfa = []
for (z, L) in NIV149 + NIVCAZA:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        continue
    if niv.k > 17:
        continue
    fr = maq.Frontera(niv)
    for b in fr.boundary:
        if fr.pop[b] < 5 or fr.inU[b]:
            continue
        Am, AC, Ap, kf = fr.Aminus[b], fr.AC[b], fr.Aplus[b], fr.kflat[b]
        cerca.append((kf, z, L, b, Am, AC, Ap, fr))
        if Am > 0:
            contra_alfa.append((z, L, b, fr))
        if Ap == 0:
            cntD["en 𝒟"] += 1
            if Am > 0:
                cntD["𝒟 con A⁻>0"] += 1
            if Am == 0:
                cntD["𝒟 con A⁻=0"] += 1
            if Am < 0:
                cntD["𝒟 con A⁻<0"] += 1
            if AC > 0:
                cntD["𝒟 con A^C>0"] += 1
            if Am + AC > 0:
                cntD["𝒟 con A⁻+A^C>0"] += 1
    P(f"({z}, {L}): hecho")
P()
P(f"estrato 𝒟 (ω≥5, ∉U, A⁺=0): {dict(cntD)}")
P()
P(f"contraejemplos de (α) en 49 niveles: {len(contra_alfa)}")
for z, L, b, fr in contra_alfa:
    mr = minimal_residues(fr, b)
    P(f"  ({z},{L}) b={fr.prod[b]} {primes_of(fr, b)} "
      f"A⁻={fr.Aminus[b]} ≈ {float(fr.Aminus[b]):+.6f} "
      f"A⁺={float(fr.Aplus[b]):.5f} κ♭={float(fr.kflat[b]):+.5f} "
      f"minimales={[fr.prod[r] for r in mr]}")
P()
cerca.sort(key=lambda t: -t[0])
P("— los 12 κ♭(b) mayores con ω(b)≥5, b∉U (49 niveles) —")
for kf, z, L, b, Am, AC, Ap, fr in cerca[:12]:
    mr = minimal_residues(fr, b)
    P(f"({z},{L}) b={fr.prod[b]} {primes_of(fr, b)} ω={fr.pop[b]} "
      f"A⁻={float(Am):+.6f} A^C={float(AC):+.6f} A⁺={float(Ap):.6f} "
      f"κ♭={float(kf):+.6f} minimales={[fr.prod[r] for r in mr][:8]}")

with open("/home/hatch/workspace/goldbach/salida_doc150_alfa_prima.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc150_alfa_prima.txt")
