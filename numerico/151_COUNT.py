#!/usr/bin/env python3
"""Doc 151 — (COUNT): reducción a (COUNT″) y verificación exacta en
los 49 niveles de la serie.
  masa⁺ exacta  = Σ_{b∈𝒫} κ♭(b)/φ(b)          (𝒫: positivos, doc 150)
  masa⁺ UB      = Σ_{b∈𝒫} (A⁻⁺(b) + A^C(b))/φ(b)   [cota explícita ≥]
  masa⁻ LB      = Σ_{b∈U∩∂S, ω≥5} peso_L5(b)/φ(b)   [Lema 5, cota ≤ de
                                                    la masa⁻ verdadera]
(COUNT″) del nivel: masa⁻ LB ≥ masa⁺ UB. Si vale, (COUNT) vale en el
nivel con dos cotas probadas elemento a elemento.
Salida: salida_doc151_COUNT.txt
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

NIV49 = list(dict.fromkeys(NIV49))  # 46 niveles distintos (3 repetidos)

P("== Doc 151: (COUNT″) por nivel ==")
tot = Counter()
filas = []
for (z, L) in NIV49:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        continue
    if niv.k > 17:
        continue
    fr = maq.Frontera(niv)
    pos_ex = Fraction(0)
    pos_ub = Fraction(0)
    neg_lb = Fraction(0)
    neg_ex = Fraction(0)
    npos = 0
    nU5 = 0
    nU5_vac = 0
    for b in fr.boundary:
        v = fr.kflat[b] / fr.phi[b]
        if fr.kflat[b] > 0:
            npos += 1
            pos_ex += v
            mr = lib.minimal_residues(fr, b)
            ub = (lib.aminus_plus(fr, b, mr) + fr.AC[b]) / fr.phi[b]
            pos_ub += ub
            assert ub >= v
            tot["UB_check"] += 1
        if fr.inU[b] and fr.pop[b] >= 5:
            nU5 += 1
            neg_ex += -v
            w, e = lib.lema5_peso(fr, b)
            if w == 0:
                nU5_vac += 1
            else:
                neg_lb += w / fr.phi[b]
    tot["b"] += len(fr.boundary)
    tot["pos"] += npos
    tot["U5"] += nU5
    tot["U5_vac"] += nU5_vac
    ok_pp = neg_lb >= pos_ub
    if npos:
        filas.append((z, L, npos, nU5, nU5_vac, pos_ex, pos_ub,
                      neg_lb, neg_ex, ok_pp))
    P(f"({z},{L}): pos={npos} U5={nU5} (COUNT″)={'OK' if ok_pp else 'FALLA'}")
    del fr

P()
P(f"niveles con positivos: {len(filas)}; (COUNT″) vale en "
  f"{sum(1 for f in filas if f[9])}/{len(filas)}")
P(f"b generados=chequeados: {tot['b']}; positivos: {tot['pos']}; "
  f"U∩∂S∩{{ω≥5}}: {tot['U5']} (peso L5 vacuo en {tot['U5_vac']}); "
  f"cota UB verificada en {tot['UB_check']} positivos")
P()
P("— detalle por nivel: masa⁺exacta | masa⁺UB | masa⁻LB | masa⁻exacta "
  "| LB/UB | LB/exacta —")
peor_lb_ub = None
peor_lb_ex = None
for z, L, npos, nU5, nvac, pe, pu, nl, ne, ok in filas:
    r1 = float(nl / pu) if pu > 0 else float("inf")
    r2 = float(nl / pe) if pe > 0 else float("inf")
    if peor_lb_ub is None or r1 < peor_lb_ub[0]:
        peor_lb_ub = (r1, z, L)
    if peor_lb_ex is None or r2 < peor_lb_ex[0]:
        peor_lb_ex = (r2, z, L)
    P(f"({z},{L}): pos={npos} U5={nU5} vac={nvac} "
      f"m+={float(pe):.3e} UB={float(pu):.3e} LB={float(nl):.3e} "
      f"m−={float(ne):.3e} LB/UB={r1:.1f} LB/ex={r2:.1f} "
      f"{'OK' if ok else '¡FALLA!'}")
P()
P(f"peor LB/UB: {peor_lb_ub}; peor LB/exacta: {peor_lb_ex}")

with open("/home/hatch/workspace/goldbach/salida_doc151_COUNT.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc151_COUNT.txt")
