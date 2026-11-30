#!/usr/bin/env python3
"""Doc 149 — descomposición de κ♭(b) en niveles de capa compuesta.

Para cada nivel: todos los b ∈ ∂S ∩ retículo(Pc) generados = chequeados;
se lista cuántos tienen κ♭(b) > 0, su estructura (ω(b), p(b), b ∈ U?),
y se prueban las agrupaciones candidatas a saturación:
  FAM(b') : suma sobre la familia {b : b/p(b) = b'} ≤ 0 ?
  COL(p0) : suma sobre la columna {b : p(b) = p0} ≤ 0 ?
  ω-clase : suma sobre {b : ω(b) = w} ≤ 0 ?
Salida: salida_doc149_descomposicion.txt
"""
import importlib.util
from collections import defaultdict
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "maq149", "/home/hatch/workspace/goldbach/149_maquinaria.py")
maq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maq)

out = []
def P(s=""):
    out.append(s)
    print(s, flush=True)

NIVELES = [(53, 11380), (61, 11570), (71, int(71 ** 2.5)),
           (71, int(71 ** 3.5)), (71, 214122630), (53, 53 ** 5 // 5)]

P("== Doc 149: descomposición de κ♭(b) ==")
for (z, L) in NIVELES:
    niv = maq.Nivel(z, L)
    fr = maq.Frontera(niv)
    Pc = niv.Pc
    B = fr.boundary
    pos = [b for b in B if fr.kflat[b] > 0]
    Cvals = sorted(int(niv.prod[m]) for m in niv.C_masks)
    P()
    P(f"--- ({z}, {L}): |C| = {len(Cvals)}, ω(C) = "
      f"{sorted(set(fr.pop[c] for c in niv.C_masks))}, |Pc| = {niv.k}")
    P(f"    C = {Cvals if len(Cvals) <= 12 else str(Cvals[:12]) + ' …'}")
    P(f"    b ∈ ∂S∩Pc generados = chequeados = {len(B)}; "
      f"κ♭(b) > 0: {len(pos)}; κ♭(b) = 0: "
      f"{sum(1 for b in B if fr.kflat[b] == 0)}; κ♭(b) < 0: "
      f"{sum(1 for b in B if fr.kflat[b] < 0)}")
    P(f"    E♭ = {fr.e_flat()} ({float(fr.e_flat()):+.6e})")
    # positivos: estructura
    if pos:
        enU = sum(1 for b in pos if fr.inU[b])
        P(f"    positivos con b ∈ U: {enU}  (el lema 1 predice 0)")
        from collections import Counter
        cw = Counter(fr.pop[b] for b in pos)
        cp = Counter(Pc[(b & (-b)).bit_length() - 1] for b in pos)
        P(f"    positivos por ω(b): {dict(sorted(cw.items()))}")
        P(f"    positivos por p(b): {dict(sorted(cp.items()))}")
        masa_pos = sum((fr.kflat[b] / fr.phi[b] for b in pos), Fraction(0))
        P(f"    masa positiva total Σ κ♭⁺/φ = {float(masa_pos):+.6e}")
        for b in sorted(pos, key=lambda b: -fr.kflat[b] / fr.phi[b])[:8]:
            primes_b = [Pc[i] for i in range(niv.k) if (b >> i) & 1]
            P(f"      b = {fr.prod[b]} primos {primes_b} ω={fr.pop[b]} "
              f"p(b)={Pc[(b & (-b)).bit_length() - 1]} enU={fr.inU[b]} "
              f"A⁻={float(fr.Aminus[b]):+.4f} A^C={float(fr.AC[b]):.4f} "
              f"A⁺={float(fr.Aplus[b]):.4f} κ♭/φ={float(fr.kflat[b]/fr.phi[b]):+.3e}")
    # agrupaciones
    fam = defaultdict(Fraction)
    for b in B:
        fam[b ^ (b & (-b))] += fr.kflat[b] / fr.phi[b]
    fam_pos = {b2: v for b2, v in fam.items() if v > 0}
    col = defaultdict(Fraction)
    for b in B:
        col[(b & (-b)).bit_length() - 1] += fr.kflat[b] / fr.phi[b]
    col_pos = {i: v for i, v in col.items() if v > 0}
    omg = defaultdict(Fraction)
    for b in B:
        omg[fr.pop[b]] += fr.kflat[b] / fr.phi[b]
    omg_pos = {w: v for w, v in omg.items() if v > 0}
    P(f"    FAM(b'): {len(fam)} familias generadas = chequeadas; "
      f"con suma > 0: {len(fam_pos)}")
    for b2, v in sorted(fam_pos.items(), key=lambda kv: -kv[1])[:6]:
        P(f"      familia b' = {fr.prod[b2]}: suma = {float(v):+.6e}")
    P(f"    COL(p0): {len(col)} columnas; con suma > 0: {len(col_pos)} "
      f"{[(Pc[i], float(v)) for i, v in sorted(col_pos.items())]}")
    P(f"    ω-clases con suma > 0: "
      f"{[(w, float(v)) for w, v in sorted(omg_pos.items())]}")
    # familias con b' ∈ U: todas ≤ 0 por el lema 1?
    famU_pos = sum(1 for b2, v in fam.items() if v > 0 and fr.inU[b2])
    P(f"    familias con b' ∈ U y suma > 0: {famU_pos} (lema 1 ⇒ 0)")

with open("/home/hatch/workspace/goldbach/salida_doc149_descomposicion.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P()
P("salida escrita en salida_doc149_descomposicion.txt")
