#!/usr/bin/env python3
"""Doc 151 — verificación de la identidad del Lema 6 (inclusión-exclusión
sobre ℛ' vía M, con M_term de 151_clasifica_W5b.py) en todos los casos
A⁻>0, b∉U con |ℛ'| ≤ 2 de los 46 niveles distintos, y del patrón de
signos en las instancias L6 (|ℛ'|=2, perfil (2,2), |∩|=1):
A⁻⁽Q⁾ = M(ρ₁)+M(ρ₂)−M(ρ₁∪ρ₂) con los tres sumandos firmados > 0.
Salida: salida_doc151_lema6.txt (solo resumen)."""
import importlib.util
from fractions import Fraction
from itertools import combinations

spec = importlib.util.spec_from_file_location(
    "lib151", "/home/hatch/workspace/goldbach/151_lib.py")
lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lib)
maq = lib.maq
spec2 = importlib.util.spec_from_file_location(
    "clas", "/home/hatch/workspace/goldbach/151_clasifica_W5b.py")
# no ejecutamos el script de clasificación; solo tomamos M_term de su fuente
import re
src = open("/home/hatch/workspace/goldbach/151_clasifica_W5b.py",
           encoding="utf-8").read()
m = re.search(r"def M_term.*?return .*?\n", src, re.S)
ns = {"Fraction": Fraction}
exec(m.group(0), ns)
M_term = ns["M_term"]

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

out = []
def P(s=""):
    out.append(s)
    print(s, flush=True)

n_id = n_id_ok = 0
n_l6 = n_l6_signos = n_l6_pos = 0
fallos = []
for (z, L) in NIV49:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or niv.k > 17:
        continue
    fr = maq.Frontera(niv)
    Pc = niv.Pc
    for b in fr.boundary:
        if fr.inU[b] or fr.Aminus[b] <= 0:
            continue
        mr = lib.minimal_residues(fr, b)
        partes = lib.lema3_partes(fr, b, mr)
        Rp = partes["Rp"]
        if not (1 <= len(Rp) <= 2):
            continue
        idxs = lib.low_primes_idx(fr, b)
        univ_idx = [i for i in idxs if Pc[i] not in partes["Q"]]
        tot = Fraction(0)
        for t in range(1, len(Rp) + 1):
            for comb in combinations(Rp, t):
                u = 0
                for r in comb:
                    u |= r
                tot += (1 if t % 2 else -1) * M_term(fr, u, univ_idx,
                                                     partes["Q"])
        n_id += 1
        if tot == partes["AmQ"]:
            n_id_ok += 1
        else:
            fallos.append((z, L, int(fr.prod[b]), "identidad"))
        if len(Rp) == 2:
            perfil = tuple(sorted(fr.pop[r] for r in Rp))
            inter = fr.pop[Rp[0] & Rp[1]]
            if perfil == (2, 2) and inter == 1:
                n_l6 += 1
                m1 = M_term(fr, Rp[0], univ_idx, partes["Q"])
                m2 = M_term(fr, Rp[1], univ_idx, partes["Q"])
                m12 = M_term(fr, Rp[0] | Rp[1], univ_idx, partes["Q"])
                if m1 > 0 and m2 > 0 and m12 < 0:
                    n_l6_signos += 1
                else:
                    fallos.append((z, L, int(fr.prod[b]), "signos L6"))
                if partes["AmQ"] > 0:
                    n_l6_pos += 1
                else:
                    fallos.append((z, L, int(fr.prod[b]), "AmQ L6"))
    del fr

P("== Doc 151: identidad del Lema 6 (inclusión-exclusión vía M) ==")
P(f"casos |ℛ'|∈{{1,2}} con A⁻>0: generados=chequeados={n_id}; "
  f"identidad A⁻⁽Q⁾=Σ(−1)^(|J|+1)M(∪J) exacta en {n_id_ok}/{n_id}")
P(f"instancias L6 (|ℛ'|=2, perfil (2,2), |∩|=1): {n_l6}; "
  f"patrón de signos M(ρ₁)>0, M(ρ₂)>0, M(ρ₁∪ρ₂)<0 en "
  f"{n_l6_signos}/{n_l6}; A⁻⁽Q⁾>0 en {n_l6_pos}/{n_l6}")
for f in fallos[:10]:
    P(f"  ¡FALLO! {f}")

with open("/home/hatch/workspace/goldbach/salida_doc151_lema6.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc151_lema6.txt")
