#!/usr/bin/env python3
"""Doc 149 — estructura de los κ♭(b) > 0 en 14 niveles de capa compuesta.

Por nivel, todo b ∈ ∂S ∩ retículo(Pc) generado = chequeado:
- ¿todo κ♭(b) > 0 cumple ω(b)=3, A⁺_Pc(b)=0, b∉U?
- ¿κ♭(b) ≤ 0 para todo ω(b) ≥ 5?
- residuos minimales de los positivos: ¿todos de ω par?
- lema 2: b ∉ U con todo residuo minimal unitario ⇒ A⁻(b) ≤ 0 (chequeo).
Salida: salida_doc149_estructura.txt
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
           (71, int(71 ** 3.0)), (71, int(71 ** 3.5)), (71, 214122630),
           (53, 53 ** 5 // 5), (53, int(53 ** 4.5)), (61, int(61 ** 4.0)),
           (43, int(43 ** 4.5)), (89, int(89 ** 2.5)), (97, int(97 ** 2.75)),
           (71, int(71 ** 2.25)), (79, int(79 ** 2.5))]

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

P("== Doc 149: estructura de los positivos de κ♭ ==")
tot_b = tot_pos = 0
tot_viol = []
for (z, L) in NIVELES:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        P(f"({z}, {L}): capa no compuesta — fuera de esta batería")
        continue
    fr = maq.Frontera(niv)
    B = fr.boundary
    pos = [b for b in B if fr.kflat[b] > 0]
    tot_b += len(B)
    tot_pos += len(pos)
    v_w3 = [b for b in pos if fr.pop[b] != 3]
    v_aplus = [b for b in pos if fr.Aplus[b] != 0]
    v_enU = [b for b in pos if fr.inU[b]]
    v_w5 = [b for b in B if fr.pop[b] >= 5 and fr.kflat[b] > 0]
    # residuos minimales de los positivos
    par_ok = True
    for b in pos:
        for r in minimal_residues(fr, b):
            if fr.pop[r] % 2 == 1:
                par_ok = False
    # lema 2: b ∉ U, minimales unitarios ⇒ A⁻ ≤ 0
    n_unit = 0
    unit_bad = 0
    for b in B:
        if fr.inU[b]:
            continue
        mr = minimal_residues(fr, b)
        if mr and all(fr.pop[r] == 1 for r in mr):
            n_unit += 1
            if fr.Aminus[b] > 0:
                unit_bad += 1
    P(f"({z}, {L}): |C|={len(niv.C_masks)} ω(C)="
      f"{sorted(set(int(niv.pop[m]) for m in niv.C_masks))} |Pc|={niv.k} "
      f"b generados=chequeados={len(B)} pos={len(pos)}")
    P(f"   pos con ω≠3: {len(v_w3)}; pos con A⁺≠0: {len(v_aplus)}; "
      f"pos en U: {len(v_enU)}; κ♭>0 con ω(b)≥5: {len(v_w5)}; "
      f"residuos minimales de pos todos pares: {par_ok}")
    P(f"   b∉U con minimales unitarios: {n_unit}; de ellos A⁻>0: {unit_bad} "
      f"(lema 2 ⇒ 0)")
    for nombre, v in [("ω≠3", v_w3), ("A⁺≠0", v_aplus), ("enU", v_enU),
                      ("ω≥5 pos", v_w5)]:
        if v:
            tot_viol.append((z, L, nombre, len(v)))
P()
P(f"TOTAL: b generados = chequeados = {tot_b}; positivos = {tot_pos}; "
  f"violaciones estructurales: {tot_viol if tot_viol else 'ninguna'}")

with open("/home/hatch/workspace/goldbach/salida_doc149_estructura.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc149_estructura.txt")
