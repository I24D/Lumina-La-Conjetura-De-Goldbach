#!/usr/bin/env python3
"""Doc 151 — (W5-a): caza de la esquina ℛ(b)=∅ ∧ A⁺(b)=0 ∧ ω(b)≥5
(en tal esquina κ♭ = A^C: si A^C>0, (W5-a) y (W5) son FALSAS),
descomposición del Lema 3 sobre el estrato 𝒟 = {ω≥5, A⁺=0}, y censo
de divisores-en-banda (hipótesis del Lema de truncamiento) en todos
los niveles recorridos.
Niveles: los 49 de la serie + malla extra z∈{67,71,73,79,83,89,97,
103,113,127} × u∈{2.25,…,3.5} con prefiltros de la caza del doc 150.
Salida: salida_doc151_esquina.txt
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

EXTRA = []
for z in [67, 71, 73, 79, 83, 89, 97, 103, 113, 127]:
    for u in [2.25, 2.5, 2.75, 3.0, 3.25, 3.5]:
        EXTRA.append((z, int(z ** u)))
NIV49 = list(dict.fromkeys(NIV49))  # 46 niveles distintos (3 repetidos)
vistos = set(NIV49)
EXTRA = [t for t in EXTRA if t not in vistos]

vistos_extra = set(EXTRA)
P("== Doc 151: esquina de (W5-a) y descomposición en 𝒟 ==")
tot = Counter()
esquinas = []
violW5 = []
peor = {"suma": None, "razon": None, "q0": None}
for (z, L) in NIV49 + EXTRA:
    es_extra = (z, L) in vistos_extra
    if es_extra:
        k_pre = sum(1 for p in maq.allow_of(z) if p ** 3 < L)
        if not (9 <= k_pre <= 15):
            continue
    niv = maq.Nivel(z, L)
    if not niv.C_masks:
        continue
    if niv.k > 17:
        continue
    if es_extra:
        if all(niv.pop[m] == 1 for m in niv.C_masks):
            continue
        hay5 = False
        for m in range(1, niv.N):
            if not niv.inS[m]:
                lb = m & (-m)
                if niv.inS[m ^ lb] and niv.pop[m] >= 5:
                    hay5 = True
                    break
        if not hay5:
            continue
    tot["niveles"] += 1
    if all(niv.pop[m] == 1 for m in niv.C_masks):
        tot["niveles_prima"] += 1
    # censo de divisores en banda (truncamiento)
    Cset = set(niv.C_masks)
    for c in niv.C_masks:
        sub = c
        while True:
            sub = (sub - 1) & c
            if sub == 0:
                break
            r = int(niv.prod[sub])
            if r > 1 and z * r <= L and z ** 3 * r * r > L * L:
                tot["div_banda_gen"] += 1
                tot["div_banda_chk"] += 1
                if sub not in Cset:
                    tot["div_banda_viol"] += 1
    fr = maq.Frontera(niv)
    tot["b"] += len(fr.boundary)
    nD = 0
    for b in fr.boundary:
        w = fr.pop[b]
        if fr.kflat[b] > 0 and w >= 5:
            violW5.append((z, L, int(fr.prod[b]),
                           lib.primes_of(fr, b), float(fr.kflat[b])))
        if w < 5 or fr.Aplus[b] != 0:
            continue
        # estrato 𝒟 (A⁺=0 ⟹ b∉U: si b∈U, A⁺≥1 por el término e=∅)
        assert not fr.inU[b]
        nD += 1
        tot["D"] += 1
        mr = lib.minimal_residues(fr, b)
        if not mr:
            tot["esquina"] += 1
            esquinas.append((z, L, int(fr.prod[b]),
                             lib.primes_of(fr, b), fr.AC[b], fr.Aminus[b]))
            continue
        partes = lib.lema3_partes(fr, b, mr)
        # chequeo de la identidad del Lema 3
        assert partes["Pi"] - partes["PiQ"] + partes["AmQ"] == fr.Aminus[b]
        tot["L3_check"] += 1
        suma = fr.Aminus[b] + fr.AC[b]
        if peor["suma"] is None or suma > peor["suma"][0]:
            peor["suma"] = (suma, z, L, int(fr.prod[b]))
        if partes["colchon"] > 0:
            razon = (partes["AmQ"] + fr.AC[b]) / partes["colchon"]
            tot["D_colchon"] += 1
            if peor["razon"] is None or razon > peor["razon"][0]:
                peor["razon"] = (razon, z, L, int(fr.prod[b]))
        else:
            tot["D_Qvacio"] += 1
            if peor["q0"] is None or suma > peor["q0"][0]:
                peor["q0"] = (suma, z, L, int(fr.prod[b]))
    tot["D_niveles"] += (1 if nD else 0)
    del fr
    P(f"({z},{L}): hecho (𝒟 nivel={nD})", )

P()
P(f"niveles recorridos: {tot['niveles']} (de ellos con capa solo "
  f"prima: {tot['niveles_prima']}); b generados=chequeados: "
  f"{tot['b']}")
P(f"estrato 𝒟 (ω≥5, A⁺=0): {tot['D']} elementos en "
  f"{tot['D_niveles']} niveles")
P(f"ESQUINA (𝒟 ∧ ℛ=∅): {tot['esquina']} elementos")
for z, L, bv, pr, ac, am in esquinas:
    P(f"  ¡ESQUINA! ({z},{L}) b={bv} {pr} A⁻={am} A^C={ac} "
      f"κ♭={am + ac}")
P(f"violaciones de (W5) (κ♭>0, ω≥5): {len(violW5)}")
for v in violW5[:10]:
    P(f"  ¡W5! {v}")
P(f"identidad Lema 3 verificada en {tot['L3_check']} elementos de 𝒟")
P(f"𝒟 con colchón>0 (Q≠∅): {tot['D_colchon']}; peor razón "
  f"(A⁻⁽Q⁾+A^C)/colchón = "
  f"{float(peor['razon'][0]) if peor['razon'] else '—'} "
  f"en {peor['razon'][1:] if peor['razon'] else ''}")
P(f"𝒟 con Q=∅: {tot['D_Qvacio']}; peor A⁻+A^C en Q=∅ = "
  f"{float(peor['q0'][0]) if peor['q0'] else '—'} "
  f"en {peor['q0'][1:] if peor['q0'] else ''}")
P(f"peor A⁻+A^C en todo 𝒟 = "
  f"{float(peor['suma'][0]) if peor['suma'] else '—'} "
  f"en {peor['suma'][1:] if peor['suma'] else ''}")
P(f"divisores-en-banda de C: generados={tot['div_banda_gen']} "
  f"chequeados={tot['div_banda_chk']} violaciones truncamiento="
  f"{tot['div_banda_viol']}")

with open("/home/hatch/workspace/goldbach/salida_doc151_esquina.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc151_esquina.txt")
