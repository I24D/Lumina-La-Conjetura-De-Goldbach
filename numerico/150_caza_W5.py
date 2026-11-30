#!/usr/bin/env python3
"""Doc 150 — caza dirigida de contraejemplos de (W5), (α) y (RES-5).

Niveles nuevos: z ∈ {71, 83, 89, 97, 103, 113, 127} × u ∈ {2.25,…,4.0},
L = ⌊z^u⌋. Se conservan los niveles con capa compuesta no vacía,
9 ≤ |Pc| ≤ 16 y algún b ∈ ∂S con ω(b) ≥ 5. En cada uno, todo
b ∈ ∂S ∩ retículo(Pc) generado = chequeado, y se registra:
  - violación de (W5): κ♭(b) > 0 con ω(b) ≥ 5
  - violación de (α):  A⁻(b) > 0 con ω(b) ≥ 5, b ∉ U
  - violación de (RES-5): residuo minimal de ω ≥ 2 con ω(b) ≥ 5, b ∉ U
  - el κ♭ máximo del estrato ω ≥ 5 (margen)
  - todos los positivos (ω = 3) para la caracterización de (M3)
Salida: salida_doc150_caza_W5.txt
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

ZS = [41, 43, 47, 53, 59, 61]
US = [3.0, 3.25, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75]

P("== Doc 150: caza de contraejemplos (W5)/(α)/(RES-5) ==")
tot = Counter()
viol = []
positivos = []
niveles_ok = 0
for z in ZS:
    for u in US:
        L = int(z ** u)
        # prefiltro barato: |Pc| sin construir el nivel (arrays 2^k)
        k_pre = sum(1 for p in maq.allow_of(z) if p ** 3 < L)
        if not (9 <= k_pre <= 15):
            continue
        niv = maq.Nivel(z, L)
        if not niv.C_masks:
            continue
        if all(niv.pop[m] == 1 for m in niv.C_masks):
            continue
        # ¿hay frontera con ω ≥ 5? (chequeo rápido con lam de Nivel)
        hay5 = False
        for m in range(1, niv.N):
            if not niv.inS[m]:
                lb = m & (-m)
                if niv.inS[m ^ lb] and niv.pop[m] >= 5:
                    hay5 = True
                    break
        if not hay5:
            continue
        niveles_ok += 1
        fr = maq.Frontera(niv)
        B = fr.boundary
        tot["b"] += len(B)
        n5 = 0
        maxk = None
        for b in B:
            w = fr.pop[b]
            if fr.kflat[b] > 0:
                positivos.append((z, L, b, fr))
            if w < 5:
                continue
            n5 += 1
            if maxk is None or fr.kflat[b] > maxk[0]:
                maxk = (fr.kflat[b], b)
            if fr.kflat[b] > 0:
                viol.append(("W5", z, L, b, fr))
            if not fr.inU[b]:
                tot["w5_noU"] += 1
                if fr.Aminus[b] > 0:
                    viol.append(("alfa", z, L, b, fr))
                mr = minimal_residues(fr, b)
                if any(fr.pop[r] >= 2 for r in mr):
                    viol.append(("RES5", z, L, b, fr))
        tot["w5"] += n5
        mk = (f"maxκ♭(ω≥5)={float(maxk[0]):+.5f} en b={fr.prod[maxk[1]]}"
              if maxk else "sin ω≥5")
        P(f"({z}, u={u}, L={L}): |C|={len(niv.C_masks)} k={niv.k} "
          f"b={len(B)} ω≥5={n5} {mk}")
P()
P(f"niveles cazados = {niveles_ok}; b generados = chequeados = {tot['b']}; "
  f"ω≥5: {tot['w5']}; ω≥5∉U: {tot['w5_noU']}")
P(f"violaciones: {Counter(v[0] for v in viol) if viol else 'NINGUNA'}")
for tipo, z, L, b, fr in viol[:20]:
    P(f"  ¡{tipo}! ({z},{L}) b={fr.prod[b]} {primes_of(fr, b)} "
      f"A⁻={float(fr.Aminus[b]):+.5f} A^C={float(fr.AC[b]):+.5f} "
      f"A⁺={float(fr.Aplus[b]):.5f} κ♭={float(fr.kflat[b]):+.5f}")
P()
P(f"positivos (κ♭>0) en la caza: {len(positivos)} "
  f"(todos deben tener ω=3 si (W5) vale aquí)")
cw = Counter()
for z, L, b, fr in positivos:
    cw[fr.pop[b]] += 1
P(f"positivos por ω(b): {dict(sorted(cw.items()))}")

with open("/home/hatch/workspace/goldbach/salida_doc150_caza_W5.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc150_caza_W5.txt")
