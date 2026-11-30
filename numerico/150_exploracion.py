#!/usr/bin/env python3
"""Doc 150 — exploración del estrato ω(b) ≥ 5 en los 14 niveles del doc 149.

Para cada nivel (capa compuesta), todo b ∈ ∂S ∩ retículo(Pc)
generado = chequeado. Sobre b con ω(b) ≥ 5 y b ∉ U se registra:
  A⁻, A^C, A⁺, κ♭, perfil de residuos minimales (multiconjunto de ω),
  y se chequean los sub-enunciados candidatos:
    (α) A⁻(b) ≤ 0
    (β) A^C(b) ≤ A⁺(b)
    (γ) κ♭(b) ≤ 0   [= (W5) en estos niveles]
  y qué rasgo separa los κ♭ más cercanos a 0.
Salida: salida_doc150_exploracion.txt
"""
import importlib.util
from collections import Counter, defaultdict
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

P("== Doc 150: exploración ω ≥ 5 (niveles doc 149) ==")
tot = {"b": 0, "w5": 0, "w5_noU": 0}
viol = {"alfa": [], "beta": [], "gamma": []}
cerca = []   # (κ♭, z, L, b, A⁻, A^C, A⁺, perfil)
for (z, L) in NIVELES:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        P(f"({z}, {L}): capa no compuesta — fuera")
        continue
    fr = maq.Frontera(niv)
    B = fr.boundary
    tot["b"] += len(B)
    n_w5 = n_w5_noU = 0
    maxk = None
    for b in B:
        if fr.pop[b] < 5:
            continue
        n_w5 += 1
        if fr.inU[b]:
            continue
        n_w5_noU += 1
        Am, AC, Ap, kf = fr.Aminus[b], fr.AC[b], fr.Aplus[b], fr.kflat[b]
        if Am > 0:
            viol["alfa"].append((z, L, fr.prod[b]))
        if AC > Ap:
            viol["beta"].append((z, L, fr.prod[b]))
        if kf > 0:
            viol["gamma"].append((z, L, fr.prod[b]))
        if maxk is None or kf > maxk[0]:
            maxk = (kf, b)
        cerca.append((kf, z, L, b, Am, AC, Ap))
    tot["w5"] += n_w5
    tot["w5_noU"] += n_w5_noU
    mk = ""
    if maxk is not None:
        kf, b = maxk
        mk = (f"max κ♭(ω≥5,∉U) = {float(kf):+.6f} en b={fr.prod[maxk[1]]} "
              f"{primes_of(fr, maxk[1])}")
    P(f"({z}, {L}): |C|={len(niv.C_masks)} b={len(B)} ω≥5={n_w5} "
      f"ω≥5∉U={n_w5_noU} {mk}")
P()
P(f"TOTAL: b generados = chequeados = {tot['b']}; ω≥5: {tot['w5']}; "
  f"ω≥5 ∉ U: {tot['w5_noU']}")
P(f"violaciones (α) A⁻>0 en ω≥5∉U: {len(viol['alfa'])}")
P(f"violaciones (β) A^C>A⁺ en ω≥5∉U: {len(viol['beta'])}")
P(f"violaciones (γ)=(W5) κ♭>0 en ω≥5∉U: {len(viol['gamma'])}")
# los 15 κ♭ más cercanos a 0 (o positivos) con descomposición y residuos
cerca.sort(key=lambda t: -t[0])
P()
P("— los 15 κ♭(b) mayores con ω(b)≥5, b∉U (todos los niveles) —")
cache = {}
for kf, z, L, b, Am, AC, Ap in cerca[:15]:
    if (z, L) not in cache:
        niv = maq.Nivel(z, L)
        cache[(z, L)] = maq.Frontera(niv)
    fr = cache[(z, L)]
    mr = minimal_residues(fr, b)
    perfil = sorted(Counter(fr.pop[r] for r in mr).items())
    P(f"({z},{L}) b={fr.prod[b]} {primes_of(fr, b)} ω={fr.pop[b]} "
      f"A⁻={float(Am):+.5f} A^C={float(AC):+.5f} A⁺={float(Ap):.5f} "
      f"κ♭={float(kf):+.6f} residuos_min_ω={perfil} "
      f"residuos={[fr.prod[r] for r in mr][:6]}")
# distribución de A⁻ en ω≥5 ∉U: ¿cuántos tienen A⁻ > 0 y cuánto?
nposA = [(float(fr2), z, L) for (kf, z, L, b, Am, AC, Ap) in cerca if Am > 0
         for fr2 in [Am]]
P()
P(f"ω≥5∉U con A⁻>0: {len(nposA)} de {len(cerca)}; "
  f"A⁻ máximo entre ellos: {max([a for a, _, _ in nposA], default=0):.5f}")

with open("/home/hatch/workspace/goldbach/salida_doc150_exploracion.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc150_exploracion.txt")
