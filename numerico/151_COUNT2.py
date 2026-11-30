#!/usr/bin/env python3
"""Doc 151 — (COUNT) con el Lema 5′ (ambos lados): verificación
numérica elemento a elemento de |κ♭(b)| ≥ peso5′(b) en todo
b ∈ ∂S ∩ U de los 46 niveles distintos, y (COUNT″′) por nivel:
  masa⁻ LB′ = Σ_{b∈U∩∂S, ω≥5} peso5′(b)/φ(b)  ≥  masa⁺ UB.
Salida: salida_doc151_COUNT2.txt
"""
import importlib.util
from collections import Counter
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "lib151", "/home/hatch/workspace/goldbach/151_lib.py")
lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lib)
maq = lib.maq

out = []
def P(s=""):
    out.append(s)
    print(s, flush=True)

NIV49 = [(53, 11380), (61, 11570), (71, int(71 ** 2.25)),
         (71, int(71 ** 2.5)), (71, int(71 ** 3.0)), (71, int(71 ** 3.5)),
         (71, 214122630), (53, 53 ** 5 // 5), (53, int(53 ** 4.5)),
         (61, int(61 ** 4.0)), (43, int(43 ** 4.5)), (89, int(89 ** 2.5)),
         (97, int(97 ** 2.75)), (79, int(79 ** 2.5)),
         (41, 1116707), (41, 2825761), (41, 45785010), (43, 521362),
         (43, 1335078), (43, 3418801), (43, 22418577), (43, 57408363),
         (47, 711774), (47, 1863661), (47, 4879681), (47, 12776617),
         (47, 33453407), (47, 87592077), (53, 401695), (53, 1083840),
         (53, 2924384), (53, 7890481), (53, 21289842), (53, 57443568),
         (53, 154992391), (59, 569205), (59, 1577546), (59, 4372149),
         (59, 12117361), (59, 33583120), (59, 93075215), (59, 257956844),
         (61, 634339), (61, 1772778), (61, 4954352), (61, 13845841),
         (61, 38694728), (61, 108139475), (61, 302215487)]
NIV49 = list(dict.fromkeys(NIV49))

P("== Doc 151: Lema 5′ numérico y (COUNT″′) por nivel ==")
tot = Counter()
filas = []
for (z, L) in NIV49:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or niv.k > 17:
        continue
    fr = maq.Frontera(niv)
    pos_ex = Fraction(0)
    pos_ub = Fraction(0)
    neg_lb = Fraction(0)
    neg_ex = Fraction(0)
    npos = nU5 = nU5_vac = 0
    for b in fr.boundary:
        v = fr.kflat[b] / fr.phi[b]
        if fr.inU[b]:
            w = lib.lema5b_peso(fr, b)
            tot["U_chk"] += 1
            if w > 0 and abs(fr.kflat[b]) < w:
                tot["L5b_viol"] += 1
                if tot["L5b_viol"] <= 5:
                    P(f"  ¡VIOLACIÓN L5′! ({z},{L}) b={int(fr.prod[b])} "
                      f"peso={float(w)} |κ♭|={float(abs(fr.kflat[b]))}")
            if fr.pop[b] >= 5:
                nU5 += 1
                neg_ex += -v
                if w == 0:
                    nU5_vac += 1
                else:
                    neg_lb += w / fr.phi[b]
        if fr.kflat[b] > 0:
            npos += 1
            pos_ex += v
            mr = lib.minimal_residues(fr, b)
            pos_ub += (lib.aminus_plus(fr, b, mr) + fr.AC[b]) / fr.phi[b]
    tot["b"] += len(fr.boundary)
    tot["pos"] += npos
    tot["U5"] += nU5
    tot["U5_vac"] += nU5_vac
    if npos:
        filas.append((z, L, npos, nU5, nU5_vac, pos_ex, pos_ub,
                      neg_lb, neg_ex, neg_lb >= pos_ub))
    del fr
    P(f"({z},{L}): hecho")

P()
P(f"Lema 5′: b∈U∩∂S generados=chequeados={tot['U_chk']}, "
  f"violaciones={tot['L5b_viol']}")
P(f"(COUNT″′): niveles con positivos={len(filas)}, vale en "
  f"{sum(1 for f in filas if f[9])}/{len(filas)}")
P(f"positivos totales={tot['pos']}; U∩∂S∩{{ω≥5}}={tot['U5']} "
  f"(peso5′ vacuo en {tot['U5_vac']})")
P()
peor = None
for z, L, npos, nU5, nvac, pe, pu, nl, ne, ok in filas:
    r1 = float(nl / pu) if pu > 0 else float("inf")
    r2 = float(ne / pe) if pe > 0 else float("inf")
    if peor is None or r1 < peor[0]:
        peor = (r1, z, L)
    P(f"({z},{L}): pos={npos} U5={nU5} vac={nvac} "
      f"m+={float(pe):.3e} UB={float(pu):.3e} LB′={float(nl):.3e} "
      f"m−={float(ne):.3e} LB′/UB={r1:.2f} m−/m+={r2:.2f} "
      f"{'OK' if ok else '¡FALLA!'}")
P()
P(f"peor LB′/UB entre niveles con estrato ω≥5: "
  f"{[f for f in filas if f[3] > 0 and f[9]] and min((float(f[7]/f[6]), f[0], f[1]) for f in filas if f[3] > 0)}")

with open("/home/hatch/workspace/goldbach/salida_doc151_COUNT2.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc151_COUNT2.txt")
