#!/usr/bin/env python3
"""Doc 150 — (M3): caracterización exacta de los positivos (49 niveles) y
autopsia de la inyección b ↦ b·ρ (ρ = residuo minimal par de b).

Por nivel: masa+ (ω=3), masa− (ω≥5), cociente. Por positivo: perfil
completo (A⁺=0?, ∉U?, A⁻>0?, minimales: ¿todos pares?, ¿hay unitarios?,
¿ρ par único?). Para positivos con ρ par minimal único: b⁺ = b·ρ —
¿b⁺ ∈ ∂S? ¿b⁺ ∈ U? (Lema 1 ⇒ κ♭(b⁺) ≤ 0) y comparación de masas
|κ♭(b⁺)|/φ(b⁺) frente a κ♭(b)/φ(b).
Salida: salida_doc150_M3.txt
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

NIV149 = [(53, 11380), (61, 11570), (71, int(71 ** 2.25)),
          (71, int(71 ** 2.5)), (71, int(71 ** 3.0)), (71, int(71 ** 3.5)),
          (71, 214122630), (53, 53 ** 5 // 5), (53, int(53 ** 4.5)),
          (61, int(61 ** 4.0)), (43, int(43 ** 4.5)), (89, int(89 ** 2.5)),
          (97, int(97 ** 2.75)), (79, int(79 ** 2.5))]
NIVCAZA = [(41, 1116707), (41, 2825761), (41, 45785010), (43, 521362),
           (43, 1335078), (43, 3418801), (43, 22418577), (43, 57408363),
           (47, 711774), (47, 1863661), (47, 4879681), (47, 12776617),
           (47, 33453407), (47, 87592077), (53, 401695), (53, 1083840),
           (53, 2924384), (53, 7890481), (53, 21289842), (53, 57443568),
           (53, 154992391), (59, 569205), (59, 1577546), (59, 4372149),
           (59, 12117361), (59, 33583120), (59, 93075215), (59, 257956844),
           (61, 634339), (61, 1772778), (61, 4954352), (61, 13845841),
           (61, 38694728), (61, 108139475), (61, 302215487)]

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

P("== Doc 150: (M3) — caracterización de positivos e inyección b↦b·ρ ==")
perfil = Counter()
margenes = []
iny = Counter()
iny_ej = []
n_pos_tot = 0
for (z, L) in NIV149 + NIVCAZA:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        continue
    if niv.k > 17:
        continue
    fr = maq.Frontera(niv)
    masa_pos = Fraction(0)
    masa_neg5 = Fraction(0)
    pos_nivel = 0
    for b in fr.boundary:
        v = fr.kflat[b] / fr.phi[b]
        if fr.pop[b] >= 5 and fr.kflat[b] < 0:
            masa_neg5 += -v
        if fr.kflat[b] > 0:
            pos_nivel += 1
            if fr.pop[b] == 3:
                masa_pos += v
            # perfil del positivo
            perfil["total"] += 1
            if fr.pop[b] == 3:
                perfil["ω=3"] += 1
            if fr.Aplus[b] == 0:
                perfil["A⁺=0"] += 1
            if not fr.inU[b]:
                perfil["∉U"] += 1
            if fr.Aminus[b] > 0:
                perfil["A⁻>0"] += 1
            mr = minimal_residues(fr, b)
            if mr and all(fr.pop[r] % 2 == 0 for r in mr):
                perfil["minimales todos pares"] += 1
            if any(fr.pop[r] == 1 for r in mr):
                perfil["algún minimal unitario"] += 1
            pares = [r for r in mr if fr.pop[r] == 2]
            if len(pares) == 1 and len(mr) == 1:
                perfil["ρ par minimal único"] += 1
                # autopsia de la inyección
                rho = pares[0]
                bp = b | rho
                iny["con ρ único"] += 1
                if bp in fr.kflat:
                    iny["b·ρ ∈ ∂S"] += 1
                    razon = abs(fr.kflat[bp] / fr.phi[bp]) / v
                    if razon >= 1:
                        iny["masa(b·ρ) ≥ masa(b)"] += 1
                    if len(iny_ej) < 6:
                        iny_ej.append((z, L, b, rho, bp, v,
                                       fr.kflat[bp] / fr.phi[bp], fr))
                else:
                    iny["b·ρ ∉ ∂S"] += 1
                    if fr.inU[bp]:
                        iny["b·ρ ∉ ∂S pero ∈ U"] += 1
    n_pos_tot += pos_nivel
    if pos_nivel:
        razon = (float(masa_neg5 / masa_pos) if masa_pos > 0
                 else float("inf"))
        margenes.append((z, L, pos_nivel, float(masa_pos),
                         float(masa_neg5), razon))
    P(f"({z}, {L}): hecho (pos={pos_nivel})")
P()
P(f"positivos totales en 49 niveles: {n_pos_tot}")
P(f"perfil: {dict(perfil)}")
P()
P(f"autopsia inyección b↦b·ρ: {dict(iny)}")
for z, L, b, rho, bp, v, vb, fr in iny_ej:
    P(f"  ({z},{L}) b={fr.prod[b]} ρ={fr.prod[rho]} b·ρ={fr.prod[bp]} "
      f"masa(b)={float(v):+.3e} masa(b·ρ)={float(vb):+.3e}")
P()
P("— márgenes (M3) por nivel con positivos: "
  "masa−(ω≥5) / masa+(ω=3) —")
for z, L, npos, mp, mn, r in margenes:
    P(f"  ({z},{L}): pos={npos} masa+={mp:.3e} masa−={mn:.3e} "
      f"cociente={r:.1f}" if r != float("inf") else
      f"  ({z},{L}): pos={npos} masa+={mp:.3e} masa−=0 (sin estrato ω≥5)")

with open("/home/hatch/workspace/goldbach/salida_doc150_M3.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc150_M3.txt")
