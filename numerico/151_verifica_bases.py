#!/usr/bin/env python3
"""Doc 151 — verificación numérica de las dos bases nuevas:
 (i) Lema de truncamiento: c ∈ C, c' | c, c' > 1, c' en la banda
     (z·c' ≤ L y z³c'² > L²) ⟹ c' ∈ C. Chequeo exhaustivo de todos
     los divisores en varios niveles.
 (ii) Lema 5: para b ∈ ∂S ∩ U, |κ♭(b)| ≥ peso del Lema 5
      (Π_{<p0}·∏_{p∈e} 1/(p−2), e ⊆ P_{<p0}, e≠∅, e∉C), en 49 niveles.
Salida: salida_doc151_bases.txt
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

# ---------- (i) truncamiento ----------
P("== (i) Lema de truncamiento: divisores en banda de elementos de C ==")
tot_gen = tot_chk = 0
viol_t = []
for (z, L) in [(71, 14632), (53, 11380), (61, 302215487),
               (71, 214122630), (43, 521362), (53, 53 ** 5 // 5)]:
    niv = maq.Nivel(z, L)
    Cset = set(niv.C_masks)
    gen = chk = 0
    for c in niv.C_masks:
        # todos los divisores propios c' de c (submáscaras no vacías, ≠ c)
        sub = c
        while True:
            sub = (sub - 1) & c
            if sub == 0:
                break
            if sub == c:
                continue
            r = int(niv.prod[sub])
            if r <= 1:
                continue
            if z * r <= L and z ** 3 * r * r > L * L:
                gen += 1
                chk += 1
                if sub not in Cset:
                    viol_t.append((z, L, int(niv.prod[c]), r))
    tot_gen += gen
    tot_chk += chk
    P(f"({z},{L}): |C|={len(niv.C_masks)} divisores-en-banda "
      f"generados={gen} chequeados={chk}")
P(f"TOTAL truncamiento: generados={tot_gen} chequeados={tot_chk} "
  f"violaciones={len(viol_t)}")
for v in viol_t[:10]:
    P(f"  ¡VIOLACIÓN! nivel {v[0]},{v[1]}: c={v[2]} divisor en banda "
      f"c'={v[3]} ∉ C")
P()

# ---------- (ii) Lema 5 en 49 niveles ----------
P("== (ii) Lema 5 numérico: b ∈ ∂S ∩ U en 49 niveles ==")
totU = 0
vac = 0
viol5 = []
niv_ok = 0
for (z, L) in NIV49:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        continue
    if niv.k > 17:
        continue
    niv_ok += 1
    fr = maq.Frontera(niv)
    for b in fr.boundary:
        if not fr.inU[b]:
            continue
        totU += 1
        w, e = lib.lema5_peso(fr, b)
        if w == 0:
            vac += 1
        elif abs(fr.kflat[b]) < w:
            viol5.append((z, L, int(fr.prod[b]), float(w),
                          float(fr.kflat[b])))
    del fr
P(f"niveles={niv_ok} b∈U∩∂S generados=chequeados={totU} "
  f"peso vacuo={vac} violaciones={len(viol5)}")
for v in viol5[:10]:
    P(f"  ¡VIOLACIÓN L5! {v}")

with open("/home/hatch/workspace/goldbach/salida_doc151_bases.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc151_bases.txt")
