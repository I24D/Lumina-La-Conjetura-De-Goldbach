#!/usr/bin/env python3
"""Doc 151 — dos complementos:
 (A) Censo compacto de casos A⁻>0 con |ℛ'| ≤ 2 en los 46 niveles
     (instancias del Lema 4 generalizado y del Lema 6).
 (B) Caza de la esquina en niveles NUEVOS fuera de la serie:
     z ∈ {67, 71} × u ∈ {3.0, 3.25, 3.5, 3.75} con |Pc| ≤ 17
     (la malla EXTRA de 151_esquina los había excluido por el
     prefiltro |Pc| ≤ 15), con los mismos chequeos: esquina,
     violaciones de (W5), estrato 𝒟, divisores en banda.
Salida: salida_doc151_extra.txt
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

P("== (A) censo |ℛ'| ≤ 2 con A⁻ > 0 ==")
tally = Counter()
for (z, L) in NIV49:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or niv.k > 17:
        continue
    fr = maq.Frontera(niv)
    for b in fr.boundary:
        if fr.inU[b] or fr.Aminus[b] <= 0:
            continue
        mr = lib.minimal_residues(fr, b)
        partes = lib.lema3_partes(fr, b, mr)
        Rp = partes["Rp"]
        if len(Rp) > 2:
            continue
        perfil = tuple(sorted(fr.pop[r] for r in Rp))
        inter = fr.pop[Rp[0] & Rp[1]] if len(Rp) == 2 else None
        llave = (len(Rp), perfil, inter, bool(partes["Q"]))
        tally[llave] += 1
        if len(Rp) == 2 and perfil == (2, 2) and inter == 1:
            tally["L6_instancias"] += 1
            if partes["AmQ"] <= 0:
                tally["L6_FALLA"] += 1
        if len(Rp) == 1:
            tally[f"solitario ω(ρ)={perfil[0]}"] += 1
    del fr
P(f"conteos (|ℛ'|, perfil, ∩, Q≠∅): {dict(tally)}")
P()

P("== (B) esquina en niveles nuevos (k ≤ 17) ==")
tot = Counter()
for z in [67, 71]:
    for u in [3.0, 3.25, 3.5, 3.75]:
        L = int(z ** u)
        k_pre = sum(1 for p in maq.allow_of(z) if p ** 3 < L)
        if k_pre > 17:
            P(f"({z},u={u}): k={k_pre} > 17, omitido")
            continue
        niv = maq.Nivel(z, L)
        if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
            P(f"({z},u={u},L={L}): sin capa compuesta, omitido")
            continue
        hay5 = any(not niv.inS[m] and niv.inS[m ^ (m & (-m))]
                   and niv.pop[m] >= 5 for m in range(1, niv.N))
        if not hay5:
            P(f"({z},u={u},L={L}): sin frontera ω≥5, omitido")
            continue
        tot["niveles"] += 1
        Cset = set(niv.C_masks)
        for c in niv.C_masks:
            sub = c
            while True:
                sub = (sub - 1) & c
                if sub == 0:
                    break
                r = int(niv.prod[sub])
                if r > 1 and z * r <= L and z ** 3 * r * r > L * L:
                    tot["div_gen"] += 1
                    tot["div_chk"] += 1
                    if sub not in Cset:
                        tot["div_viol"] += 1
        fr = maq.Frontera(niv)
        tot["b"] += len(fr.boundary)
        nD = 0
        for b in fr.boundary:
            w = fr.pop[b]
            if fr.kflat[b] > 0 and w >= 5:
                tot["violW5"] += 1
                P(f"  ¡W5! ({z},{L}) b={int(fr.prod[b])} "
                  f"κ♭={float(fr.kflat[b])}")
            if w >= 5 and fr.Aplus[b] == 0:
                nD += 1
                mr = lib.minimal_residues(fr, b)
                if not mr:
                    tot["esquina"] += 1
                    P(f"  ¡ESQUINA! ({z},{L}) b={int(fr.prod[b])} "
                      f"{lib.primes_of(fr, b)} A^C={fr.AC[b]}")
        tot["D"] += nD
        del fr
        P(f"({z},u={u},L={L}): |C|={len(niv.C_masks)} k={niv.k} 𝒟={nD}")
P(f"TOTAL extra: niveles={tot['niveles']} b={tot['b']} 𝒟={tot['D']} "
  f"esquina={tot['esquina']} violW5={tot['violW5']} "
  f"divisores-en-banda gen={tot['div_gen']} chk={tot['div_chk']} "
  f"viol={tot['div_viol']}")

with open("/home/hatch/workspace/goldbach/salida_doc151_extra.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc151_extra.txt")
