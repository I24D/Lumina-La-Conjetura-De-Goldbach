#!/usr/bin/env python3
"""Doc 149 — validación de la maquinaria propia contra valores publicados.
Salida: salida_doc149_validacion.txt"""
import importlib.util
import sys
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "maq149", "/home/hatch/workspace/goldbach/149_maquinaria.py")
maq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maq)

out = []
def P(s=""):
    out.append(s)
    print(s)

P("== Doc 149: validación de la maquinaria ==")
P()
P("-- λ posicional contra doc 146 §1 --")
for n, desc, esp in [(3, [3], 27), (6, [3, 2], 27), (15, [5, 3], 125)]:
    v = maq.lam_of_prime_list(desc)
    P(f"λ({n}) = {v}  (doc 146: {esp})  {'OK' if v == esp else 'FALLO'}")
# λ por arrays contra λ por lista, exhaustivo en primos ≤ 13
plist = [2, 3, 5, 7, 11, 13]
lam, prod, pop = maq.lam_arrays(plist)
bad = 0
for m in range(1 << len(plist)):
    desc = sorted([plist[i] for i in range(len(plist)) if (m >> i) & 1],
                  reverse=True)
    if maq.lam_of_prime_list(desc) != lam[m]:
        bad += 1
P(f"λ arrays vs lista: {1 << len(plist)} máscaras generadas = chequeadas, "
  f"{bad} discrepancias")
# monotonicidad de λ bajo divisibilidad (doc 148 §3.1) en este retículo
viol = 0
pares = 0
for n in range(1 << len(plist)):
    d = n
    while True:
        pares += 1
        if lam[d] > lam[n]:
            viol += 1
        if d == 0:
            break
        d = (d - 1) & n
P(f"monotonicidad λ (r|d ⇒ λ(r) ≤ λ(d)): {pares} pares generados = "
  f"chequeados, {viol} violaciones")
P()
P("-- R1 directo (fibras una a una) contra lo publicado --")
for (z, L), esp_frac, esp_qc in [
        ((53, 11380), Fraction(33952979208283, 42643864682496000), None),
        ((53, 2585), None, -0.030007)]:
    E, Qc, C = maq.e_largo_directo(z, L)
    P(f"({z}, {L}): capa por predicado = {C}")
    if esp_frac is not None:
        P(f"  E_largo R1 = {E}  == publicado {esp_frac} : {E == esp_frac}")
    if esp_qc is not None:
        v = float(E / Qc)
        P(f"  E_largo/Q_c R1 = {v:.6f}  (publicado {esp_qc})  "
          f"{'OK' if abs(v - esp_qc) < 5e-7 else 'FALLO'}")
P()
P("-- capa: umbrales del doc 148 --")
for (z, L), esp in [((53, 9625), []), ((53, 9626), [77]),
                    ((53, 11380), [77, 91])]:
    niv = maq.Nivel(z, L)
    Cvals = sorted(niv.prod[m] for m in niv.C_masks)
    Cvals = [int(niv.prod[m]) if niv.prod[m] < L else None
             for m in niv.C_masks]
    # prod está capado en L; los r de capa son < L/z < L: exactos
    P(f"C({z}, {L}) = {Cvals}  (esperado {esp})  "
      f"{'OK' if Cvals == esp else 'FALLO'}")
P()
P("-- capa: Nivel (numpy) contra DFS exacto independiente y |C| publicado --")
def capa_dfs(z, L):
    allow = maq.allow_of(z)
    Pi_full = Fraction(1)
    for s in allow:
        Pi_full *= Fraction(s - 2, s - 1)
    C = set()
    def dfs(i, r, chosen):
        if r > 1 and z * r <= L and z ** 3 * r * r > L * L:
            if maq.lam_of_prime_list(sorted(chosen, reverse=True)) < L:
                Pi = Pi_full
                for s in chosen:
                    Pi /= Fraction(s - 2, s - 1)
                if Pi < Fraction(1, 2):
                    cs = set(chosen)
                    s1 = next(s for s in allow if s not in cs)
                    if r * s1 ** 3 < L:
                        C.add(r)
        for j in range(i, len(allow)):
            p = allow[j]
            if r * p > L // z:
                break
            chosen.append(p)
            dfs(j + 1, r * p, chosen)
            chosen.pop()
    dfs(0, 1, [])
    return C
for (z, L), pub in [((53, 11380), 2), ((53, 2585), 3), ((61, 11570), 2),
                    ((71, 14632), 2), ((71, 42476), 19),
                    ((71, 214122630), 894), ((89, 89 ** 4), 1076),
                    ((97, 97 ** 4), 1657)]:
    niv = maq.Nivel(z, L)
    cn = set(int(niv.prod[m]) for m in niv.C_masks)
    cd = capa_dfs(z, L)
    P(f"({z}, {L}): |C| Nivel = {len(cn)}, DFS = {len(cd)}, "
      f"publicado = {pub}, conjuntos iguales: {cn == cd}")

P()
P("-- E♭ por dos rutas (J y frontera) + descomposición de E_largo --")
for (z, L) in [(53, 2585), (53, 11380), (61, 11570)]:
    niv = maq.Nivel(z, L)
    Ef_J, J = niv.e_flat_via_J()
    fr = maq.Frontera(niv)
    Ef_F = fr.e_flat()
    Eret = fr.e_ret()
    X1 = fr.x1()
    Kb = maq.k_big(niv, fr)
    PiBig = Fraction(1)
    for p in niv.Big:
        PiBig *= Fraction(p - 2, p - 1)
    Efull = Eret + (1 - PiBig) * Kb
    Eret2 = Ef_J + (fr.G_Big - 1) * X1
    Cvals = sorted(int(niv.prod[m]) for m in niv.C_masks)
    P(f"({z}, {L}): C = {Cvals}, |Pc| = {niv.k}, |∂S∩Pc| = {len(fr.boundary)}")
    P(f"  E♭ vía J       = {Ef_J}  ({float(Ef_J):+.6e})")
    P(f"  E♭ vía frontera= {Ef_F}  iguales: {Ef_J == Ef_F}")
    P(f"  E_ret = E♭ + (G_Big−1)·X1 : {Eret == Eret2}   "
      f"(X1 = {float(X1):+.6e} ≤ 0: {X1 <= 0})")
    if z == 53:   # R1 directo factible (3^14 pares)
        E1, Qc, C1 = maq.e_largo_directo(z, L)
        P(f"  E_largo = E_ret + (1−Π_Big)·K_big : {Efull == E1} "
          f"contra R1 directo (capa R1 = {C1})")
    # J por fuerza bruta
    Jb = maq.J_bruteforce(niv)
    nbad = sum(1 for m in range(niv.N) if Jb[m] != int(J[m]))
    P(f"  J convolución vs fuerza bruta: {niv.N} máscaras generadas = "
      f"chequeadas, {nbad} discrepancias")
    # todo b ∈ ∂S tiene ω impar (informe 1, hecho (b))
    impar = all(fr.pop[b] % 2 == 1 for b in fr.boundary)
    P(f"  ω(b) impar en todo b ∈ ∂S∩Pc: {impar}")

with open("/home/hatch/workspace/goldbach/salida_doc149_validacion.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
P()
P("salida escrita en salida_doc149_validacion.txt")
