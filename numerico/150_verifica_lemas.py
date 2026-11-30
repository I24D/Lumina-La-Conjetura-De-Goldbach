#!/usr/bin/env python3
"""Doc 150 — verificación numérica exacta de:
  Lema 3 [T]: A⁻(b) = (Π_{<p0} − Π^{(Q)}_{<p0}) + A⁻^{(Q)}(b), con
    Q = {q : {q} ∈ ℛ(b)} y A⁻^{(Q)} el funcional A⁻ sobre el universo
    P_{<p0}∖Q con los residuos minimales no unitarios.
  Lema 4 [T]: si ℛ(b) = {ρ} (único minimal), A⁻(b) =
    μ(ρ)/φ(ρ) · ∏_{p∈P_{<p0}∖ρ} (1 − 1/(p−1)).
  E♭(71,14632) (nivel degenerado sin estrato ω≥5).
  2 ejemplos de positivos con A⁻ ≤ 0 (impulsados por A^C).
Salida: salida_doc150_verifica_lemas.txt
"""
import importlib.util
from fractions import Fraction
from math import prod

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

def mu_phi_list(primes):
    """[(máscara local, μ/φ)] sobre subconjuntos de la lista de primos."""
    n = len(primes)
    res = []
    for m in range(1 << n):
        s = Fraction(1)
        for i in range(n):
            if (m >> i) & 1:
                s *= Fraction(-1, primes[i] - 1)
        res.append((m, s))
    return res

P("== Doc 150: verificación de Lemas 3 y 4 ==")
nL3 = okL3 = 0
nL4 = okL4 = 0
for (z, L) in [(71, int(71 ** 3.5)), (61, 302215487), (53, int(53 ** 4.5)),
               (47, 12776617)]:
    niv = maq.Nivel(z, L)
    fr = maq.Frontera(niv)
    for b in fr.boundary:
        if fr.pop[b] < 3 or fr.inU[b]:
            continue
        mr = minimal_residues(fr, b)
        if not mr:
            continue
        p0 = min(primes_of(fr, b))
        Plow = [p for p in niv.allow if p < p0]
        idx = {p: i for i, p in enumerate(Plow)}
        # --- Lema 3
        Q = [r for r in mr if fr.pop[r] == 1]
        Qprimes = set()
        for r in Q:
            Qprimes.update(primes_of(fr, r))
        Pi_full = prod(Fraction(p - 2, p - 1) for p in Plow)
        Pi_Q = prod(Fraction(p - 2, p - 1) for p in Plow
                    if p not in Qprimes)
        nonunit = [r for r in mr if fr.pop[r] >= 2]
        resto = [p for p in Plow if p not in Qprimes]
        A_red = Fraction(0)
        for m, s in mu_phi_list(resto):
            primes_e = {resto[i] for i in range(len(resto))
                        if (m >> i) & 1}
            if any(all(q in primes_e for q in primes_of(fr, r))
                   for r in nonunit):
                A_red += s
        nL3 += 1
        if (Pi_full - Pi_Q) + A_red == fr.Aminus[b]:
            okL3 += 1
        # --- Lema 4
        if len(mr) == 1:
            rho = mr[0]
            rhoprimes = primes_of(fr, rho)
            mu = -1 if fr.pop[rho] % 2 else 1
            phi_rho = prod(p - 1 for p in rhoprimes)
            form = Fraction(mu, phi_rho) * prod(
                Fraction(p - 2, p - 1) for p in Plow
                if p not in rhoprimes)
            nL4 += 1
            if form == fr.Aminus[b]:
                okL4 += 1
    P(f"({z}, {L}): hecho")
P(f"Lema 3: {okL3}/{nL3} exactos")
P(f"Lema 4: {okL4}/{nL4} exactos")
P()
niv = maq.Nivel(71, 14632)
fr = maq.Frontera(niv)
Eb = sum(fr.kflat[b] / fr.phi[b] for b in fr.boundary)
P(f"E♭(71,14632) = {float(Eb):+.6e} (signo {'negativo' if Eb < 0 else 'POSITIVO'})")
P()
P("— positivos con A⁻ ≤ 0 (impulsados por A^C): ejemplos —")
n_ej = 0
for (z, L) in [(43, 521362), (61, 38694728), (59, 33583120)]:
    niv = maq.Nivel(z, L)
    fr = maq.Frontera(niv)
    for b in fr.boundary:
        if fr.kflat[b] > 0 and fr.Aminus[b] <= 0 and n_ej < 4:
            P(f"({z},{L}) b={fr.prod[b]} {primes_of(fr, b)} "
              f"A⁻={float(fr.Aminus[b]):+.6f} A^C={float(fr.AC[b]):+.6f} "
              f"A⁺={float(fr.Aplus[b]):.6f} κ♭={float(fr.kflat[b]):+.6f}")
            n_ej += 1

with open("/home/hatch/workspace/goldbach/salida_doc150_verifica_lemas.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P("salida escrita en salida_doc150_verifica_lemas.txt")
