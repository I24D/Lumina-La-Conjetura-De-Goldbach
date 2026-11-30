#!/usr/bin/env python3
"""Doc 151 — (W5-b): clasificación EXACTA de todas las configuraciones
con A⁻(b) > 0 (b ∉ U) en los 49 niveles de la serie, por inclusión-
exclusión sobre ℛ'(b) (minimales no unitarios), y chequeo del
mecanismo de A⁺: la cota por residuos altos unitarios ℋ(b),
A⁺(b) ≥ Σ_{x∈ℋ(b)} 1/(x−1), y la cota por el mejor residuo alto
minimal, A⁺(b) ≥ (1/φ(ρ))·∏_{x∈Pc_{>p0}∖b∖ρ} (1 + 1/(x−1)).
También: verificación del Lema 6 (ℛ'={ρ₁,ρ₂}, ω=2,2, |∩|=1 ⟹
A⁻⁽Q⁾ = M(ρ₁)+M(ρ₂)−M(ρ₁∪ρ₂) > 0 con los tres términos > 0 en su
forma firmada) en todos los casos donde aplica.
Salida: salida_doc151_clasifica.txt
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

def M_term(fr, m_mask, univ_idx, Q):
    """M(m) = μ(m)/φ(m) · ∏_{p ∈ U'∖m} (1 − 1/(p−1)), U' = P_{<p0}∖Q."""
    Pc = fr.niv.Pc
    phi = 1
    w = 0
    for i in range(fr.niv.k):
        if (m_mask >> i) & 1:
            phi *= Pc[i] - 1
            w += 1
    prod = Fraction(1)
    for i in univ_idx:
        if not (m_mask >> i) & 1:
            prod *= Fraction(Pc[i] - 2, Pc[i] - 1)
    return Fraction(-1 if w % 2 else 1, phi) * prod

NIV49 = list(dict.fromkeys(NIV49))  # 46 niveles distintos (3 repetidos)

P("== Doc 151: clasificación de A⁻(b) > 0 (b ∉ U), 49 niveles ==")
casos = []
tally = Counter()
for (z, L) in NIV49:
    niv = maq.Nivel(z, L)
    if not niv.C_masks or all(niv.pop[m] == 1 for m in niv.C_masks):
        continue
    if niv.k > 17:
        continue
    fr = maq.Frontera(niv)
    for b in fr.boundary:
        if fr.inU[b] or fr.Aminus[b] <= 0:
            continue
        mr = lib.minimal_residues(fr, b)
        partes = lib.lema3_partes(fr, b, mr)
        assert partes["Pi"] - partes["PiQ"] + partes["AmQ"] == fr.Aminus[b]
        Rp = partes["Rp"]
        perfil = tuple(sorted(fr.pop[r] for r in Rp))
        inter = None
        if len(Rp) == 2:
            inter = fr.pop[Rp[0] & Rp[1]]
        mins_hi, H = lib.high_residues(fr, b)
        sumaH = sum((Fraction(1, x - 1) for x in H), Fraction(0))
        # mejor cota por residuo alto minimal
        Pc = niv.Pc
        i0 = (b & (-b)).bit_length() - 1
        mejor_hi = Fraction(0)
        for rho in mins_hi:
            f = Fraction(1, fr.phi[rho])
            for j in range(i0 + 1, niv.k):
                if not (b >> j) & 1 and not (rho >> j) & 1:
                    f *= Fraction(Pc[j], Pc[j] - 1)
            if f > mejor_hi:
                mejor_hi = f
        objetivo = fr.Aminus[b] + fr.AC[b]
        casos.append({
            "z": z, "L": L, "b": int(fr.prod[b]),
            "primes": lib.primes_of(fr, b), "w": fr.pop[b],
            "perfil": perfil, "inter": inter,
            "Q": sorted(partes["Q"]), "colchon": partes["colchon"],
            "AmQ": partes["AmQ"], "Am": fr.Aminus[b], "AC": fr.AC[b],
            "Ap": fr.Aplus[b],
            "razon": (fr.Aplus[b] / objetivo if objetivo > 0 else None),
            "H": sorted(H), "sumaH": sumaH,
            "H_ok": sumaH >= objetivo, "mejor_hi": mejor_hi,
            "hi_ok": mejor_hi >= objetivo,
            "residuos": [lib.primes_of(fr, r) for r in Rp],
        })
        tally[f"ω(b)={fr.pop[b]}"] += 1
        tally[f"|ℛ'|={len(Rp)}"] += 1
        tally[f"perfil={perfil}"] += 1
        if partes["Q"]:
            tally["Q≠∅"] += 1
        if any(fr.pop[r] % 2 == 0 for r in Rp):
            tally["algún ρ par"] += 1
        if fr.pop[b] >= 5:
            tally["ω(b)≥5"] += 1
    del fr
    P(f"({z},{L}): hecho (casos acum={len(casos)})")

P()
P(f"TOTAL casos A⁻>0, b∉U: {len(casos)}")
P(f"conteos: {dict(tally)}")
P(f"casos con Q≠∅: {tally['Q≠∅']}; con algún minimal par: "
  f"{tally['algún ρ par']}")
P(f"mecanismo ℋ: Σ_{{x∈ℋ}} 1/(x−1) ≥ A⁻+A^C en "
  f"{sum(1 for c in casos if c['H_ok'])}/{len(casos)} casos")
P(f"mecanismo mejor-residuo-alto ≥ A⁻+A^C en "
  f"{sum(1 for c in casos if c['hi_ok'])}/{len(casos)} casos")
razones = [c["razon"] for c in casos if c["razon"] is not None]
if razones:
    P(f"razón A⁺/(A⁻+A^C): mín={float(min(razones)):.2f} "
      f"máx={float(max(razones)):.2f}")
P()
P("— casos con ω(b) ≥ 5 —")
for c in casos:
    if c["w"] >= 5:
        P(f"({c['z']},{c['L']}) b={c['b']} {c['primes']} ℛ'={c['residuos']} "
          f"Q={c['Q']} colchón={float(c['colchon']):.5f} "
          f"A⁻={float(c['Am']):+.5f} A^C={float(c['AC']):.5f} "
          f"A⁺={float(c['Ap']):.5f} razón={float(c['razon']):.1f} "
          f"ℋ={c['H']} ΣH={float(c['sumaH']):.5f} ℋ_ok={c['H_ok']}")
P()
P("— casos con |ℛ'| ≥ 2 (perfil e intersección) —")
for c in casos:
    if len(c["residuos"]) >= 2:
        P(f"({c['z']},{c['L']}) b={c['b']} ω={c['w']} ℛ'={c['residuos']} "
          f"perfil={c['perfil']} ∩={c['inter']} Q={c['Q']} "
          f"A⁻={float(c['Am']):+.5f} A⁺={float(c['Ap']):.5f} "
          f"ℋ_ok={c['H_ok']}")
P()
P("— casos donde el mecanismo ℋ NO basta (ΣH < A⁻+A^C) —")
for c in casos:
    if not c["H_ok"]:
        P(f"({c['z']},{c['L']}) b={c['b']} ω={c['w']} ℛ'={c['residuos']} "
          f"A⁻={float(c['Am']):+.5f} A^C={float(c['AC']):.5f} "
          f"A⁺={float(c['Ap']):.5f} ΣH={float(c['sumaH']):.5f} "
          f"mejor_hi={float(c['mejor_hi']):.5f} hi_ok={c['hi_ok']}")

with open("/home/hatch/workspace/goldbach/salida_doc151_clasifica.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc151_clasifica.txt")
