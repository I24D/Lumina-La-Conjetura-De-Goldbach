#!/usr/bin/env python3
"""Doc 150 — perfiles de residuos minimales según ω(b), b ∉ U (14 niveles).

Preguntas:
 (RES-5) ¿todo residuo minimal de un b con ω(b) ≥ 5 es unitario?
 ¿cuántos b tienen ℛ(b) = ∅ (⇒ A⁻ = 0 trivial)?
 Para ω(b) = 3: comparación (positivos vs no positivos).
Salida: salida_doc150_residuos_W5.txt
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

P("== Doc 150: residuos minimales por ω(b), b ∉ U ==")
stat5 = Counter()
stat3 = Counter()
ejemplos_par5 = []
ejemplos_A0_conres = []
for (z, L) in NIVELES:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        continue
    fr = maq.Frontera(niv)
    for b in fr.boundary:
        if fr.inU[b]:
            continue
        w = fr.pop[b]
        if w not in (3, 5, 7):
            continue
        mr = minimal_residues(fr, b)
        perfil = tuple(sorted(fr.pop[r] for r in mr))
        st = stat5 if w >= 5 else stat3
        if not mr:
            st["R vacío"] += 1
        elif all(fr.pop[r] == 1 for r in mr):
            st["todo unitario"] += 1
        else:
            st["algún minimal ω≥2"] += 1
            if w >= 5 and len(ejemplos_par5) < 12:
                ejemplos_par5.append((z, L, b, mr, fr))
        if w >= 5 and fr.Aminus[b] == 0 and mr:
            ejemplos_A0_conres.append((z, L, b, mr, fr))
    P(f"({z}, {L}): hecho")
P()
P(f"ω(b)≥5, b∉U: {dict(stat5)}")
P(f"ω(b)=3, b∉U: {dict(stat3)}")
P()
P("— ejemplos ω≥5 con algún residuo minimal de ω≥2 —")
for z, L, b, mr, fr in ejemplos_par5:
    P(f"({z},{L}) b={fr.prod[b]} {primes_of(fr, b)} ω={fr.pop[b]} "
      f"A⁻={float(fr.Aminus[b]):+.5f} κ♭={float(fr.kflat[b]):+.5f} "
      f"minimales={[fr.prod[r] for r in mr]}")
P()
P(f"ω≥5 con A⁻=0 pero ℛ≠∅: {len(ejemplos_A0_conres)}")
for z, L, b, mr, fr in ejemplos_A0_conres[:8]:
    P(f"({z},{L}) b={fr.prod[b]} {primes_of(fr, b)} "
      f"minimales={[fr.prod[r] for r in mr]} "
      f"perfil={sorted(fr.pop[r] for r in mr)}")

with open("/home/hatch/workspace/goldbach/salida_doc150_residuos_W5.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc150_residuos_W5.txt")
