#!/usr/bin/env python3
"""Doc 151 — librería común: residuos bajos/altos, descomposición del
Lema 3 (doc 150) por fuerza bruta, cota A⁻⁺, peso del Lema 5."""
import importlib.util
from fractions import Fraction
from itertools import combinations

spec = importlib.util.spec_from_file_location(
    "maq149", "/home/hatch/workspace/goldbach/149_maquinaria.py")
maq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maq)


def primes_of(fr, m):
    Pc = fr.niv.Pc
    return [Pc[i] for i in range(fr.niv.k) if (m >> i) & 1]


def idx_of(fr, m):
    return [i for i in range(fr.niv.k) if (m >> i) & 1]


def minimal_residues(fr, b):
    """ℛ(b): residuos minimales bajos (ρ = c∖b ⊆ P_{<p(b)}), como máscaras."""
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


def high_residues(fr, b):
    """Residuos minimales altos puros: ρ = c∖b ⊆ Pc_{>p(b)}∖b (máscaras)
    y el conjunto ℋ(b) de primos x con residuo exactamente {x}."""
    niv = fr.niv
    i0 = (b & (-b)).bit_length() - 1
    low_and_b = ((1 << (i0 + 1)) - 1) | b
    res = set()
    for c in niv.C_masks:
        rho = c & ~b
        if rho != 0 and rho & low_and_b == 0:
            res.add(rho)
    mins = [r for r in res
            if not any(r2 != r and r2 & ~r == 0 for r2 in res)]
    H = set()
    for r in res:
        if r & (r - 1) == 0:
            H.add(niv.Pc[r.bit_length() - 1])
    return mins, H


def low_primes_idx(fr, b):
    i0 = (b & (-b)).bit_length() - 1
    return list(range(i0))          # índices de Pc menores que p(b)


def prod_pi(fr, idxs, excluir=()):
    """Π sobre primos de Pc con índice en idxs: ∏ (1 − 1/(p−1)),
    excluyendo los primos del conjunto `excluir` (valores)."""
    Pc = fr.niv.Pc
    out = Fraction(1)
    for i in idxs:
        if Pc[i] not in excluir:
            out *= Fraction(Pc[i] - 2, Pc[i] - 1)
    return out


def lema3_partes(fr, b, mr=None):
    """Descomposición del Lema 3 (doc 150) por fuerza bruta exacta.
    Devuelve dict con Q (primos unitarios minimales), Π, Π⁽Q⁾,
    colchón = Π⁽Q⁾ − Π ≥ 0, A⁻⁽Q⁾ (bruto sobre el universo reducido),
    ℛ' (minimales no unitarios)."""
    if mr is None:
        mr = minimal_residues(fr, b)
    Pc = fr.niv.Pc
    idxs = low_primes_idx(fr, b)
    Q = set()
    Rp = []
    for r in mr:
        if r & (r - 1) == 0:
            Q.add(Pc[r.bit_length() - 1])
        else:
            Rp.append(r)
    Pi = prod_pi(fr, idxs)
    PiQ = prod_pi(fr, idxs, excluir=Q)
    # A⁻⁽Q⁾ bruto: e ⊆ P_{<p0}∖Q, signo μ(e)/φ(e), condición ∃ρ∈ℛ': ρ⊆e
    univ = [i for i in idxs if Pc[i] not in Q]
    AmQ = Fraction(0)
    for t in range(len(univ) + 1):
        for comb in combinations(univ, t):
            e = 0
            for i in comb:
                e |= 1 << i
            if any(rho & ~e == 0 for rho in Rp):
                phi = 1
                for i in comb:
                    phi *= Pc[i] - 1
                AmQ += Fraction(-1 if t % 2 else 1, phi)
    return {"Q": Q, "Pi": Pi, "PiQ": PiQ, "colchon": PiQ - Pi,
            "AmQ": AmQ, "Rp": Rp, "mr": mr}


def aminus_plus(fr, b, mr=None):
    """Cota superior explícita de A⁻(b): suma de 1/φ(e) sobre los
    e ⊆ P_{<p0} con ω(e) par y ∃ρ ∈ ℛ(b) (minimal) con ρ ⊆ e."""
    if mr is None:
        mr = minimal_residues(fr, b)
    Pc = fr.niv.Pc
    idxs = low_primes_idx(fr, b)
    tot = Fraction(0)
    for t in range(0, len(idxs) + 1, 2):
        for comb in combinations(idxs, t):
            e = 0
            for i in comb:
                e |= 1 << i
            if any(rho & ~e == 0 for rho in mr):
                phi = 1
                for i in comb:
                    phi *= Pc[i] - 1
                tot += Fraction(1, phi)
    return tot


def lema5b_peso(fr, b):
    """Peso del Lema 5′ (ambos lados) para b ∈ U:
    Π_{<p0} · ( Σ_{e₀⊆P_{<p0}, e₀≠∅, e₀∉C} ∏_{p∈e₀} 1/(p−2)
              + Σ_{x∈Pc_{>p0}∖b, {x}∉C} 1/(x−1) ).
    Primera suma: eventos disjuntos {X_< = e₀} fuera de 𝒞_∅;
    segunda: un sumando por cada t={x} con {x}∉C, acotado por el
    evento {X_< = ∅} de probabilidad Π_{<p0}."""
    Pc = fr.niv.Pc
    i0 = (b & (-b)).bit_length() - 1
    idxs = list(range(i0))
    Pi = prod_pi(fr, idxs)
    low_mask = (1 << i0) - 1
    tot = Fraction(1)
    for i in idxs:
        tot *= Fraction(Pc[i] - 1, Pc[i] - 2)   # 1 + 1/(p−2)
    low = tot - 1
    for c in fr.niv.C_masks:
        if c != 0 and c & ~low_mask == 0:
            den = 1
            for i in idxs:
                if (c >> i) & 1:
                    den *= Pc[i] - 2
            low -= Fraction(1, den)
    high = Fraction(0)
    for j in range(i0 + 1, fr.niv.k):
        if not (b >> j) & 1 and not fr.inC[1 << j]:
            high += Fraction(1, Pc[j] - 1)
    return Pi * (low + high)


def lema5_peso(fr, b):
    """Peso del Lema 5 para b ∈ U: máx de Π_{<p0}·∏_{p∈e} 1/(p−2)
    sobre e ⊆ P_{<p0}, e ≠ ∅, e ∉ C. Devuelve (peso, e_elegido) o
    (0, None) si no hay e válido. Búsqueda por ∏(p−2) creciente."""
    Pc = fr.niv.Pc
    idxs = low_primes_idx(fr, b)
    if not idxs:
        return Fraction(0), None
    Pi = prod_pi(fr, idxs)
    # cualquier e válido da una cota válida; buscamos el de menor
    # ∏(p−2) por tamaños crecientes (t=1 en orden ascendente basta
    # salir al primer válido; t≥2 se escanea completo, es raro).
    for t in range(1, min(len(idxs), 3) + 1):
        mejor = None
        for comb in combinations(idxs, t):
            e = 0
            den = 1
            for i in comb:
                e |= 1 << i
                den *= Pc[i] - 2
            if not fr.inC[e] and (mejor is None or den < mejor[0]):
                mejor = (den, e)
                if t == 1:
                    break
        if mejor is not None:
            return Pi / mejor[0], mejor[1]
    return Fraction(0), None
