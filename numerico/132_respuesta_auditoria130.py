#!/usr/bin/env python3
# 132_respuesta_auditoria130.py  (Doc 132)
# Verificacion del error de sobreconteo que la auditoria de
# Lumina Chat afirma en el doc 130b §2: la "factorizacion"
#   EXT-EXT = sum_{r en capa} (2/phi(r)) * W(r),
#   W(r) = sum_{d' en lados(r), mu(d')=mu(r), lam(r d')>=L}
#          1/phi(d')
# contaria varias veces un mismo n en N(L) cuando n tiene
# mas de un divisor en la capa. Nivel de su contraejemplo:
# z = 53, L = 2585; n0 = 9928765 = 5*7*11*17*37*41.
# Checos (aritmetica exacta, Fractions):
#   C1 EXT-EXT por n unicos (definicion del 129a).
#   C2 suma por W(r) con la definicion operativa de lados(r)
#      (doc 114 via 120a: TODOS los d' coprimos con r del
#      enum, clasificados Add/Rem/Both/Neither).
#   C3 multiplicidad m(n) de cada n: pares admisibles
#      (r, d') con r*d' = n; sobreconteo = C2 - C1 debe ser
#      sum_n (m(n)-1) * 2/phi(n).
#   C4 factorizacion corregida con peso 1/m(n):
#      EXT-EXT = sum_r (2/phi(r)) * Wt(r)  [exacto].
#   C5 la instancia n0: divisores de capa admisibles,
#      d' en lados(r), signos, lambda.
# Cobertura: generados vs chequeados declarados por conteo
# de pares. Solo stdlib; importa la maquinaria del 129a.
import importlib.util
import math
import sys
import time
from collections import Counter
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "d129a", "129a_descomposicion.py")
d129 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d129)
build_level = d129.build_level
lados = d129.lados
lam_of_pf = d129.lam_of_pf

OUT = "salida_doc132_local.txt"
LINES = []


def log(s=""):
    print(s, flush=True)
    LINES.append(s)


def main():
    t0 = time.time()
    z, L = 53, 2585
    log("== DOC 132: verificacion del sobreconteo del "
        "130b §2 (z=%d, L=%d) ==" % (z, L))
    ctx = build_level(z, L)
    lv, qc = ctx["lv"], ctx["qc"]
    capas, N = ctx["capas"], ctx["N"]
    phin, npf = ctx["phin"], ctx["npf"]
    info = {r: (pf, mu, phi)
            for (r, pf, mu, phi) in lv.enum}
    log("Q_c = %.10f | |capa| = %d | |N(L)| = %d"
        % (qc, len(capas), len(N)))

    # C1: EXT-EXT por n unicos (definicion del 129a).
    ext_unique = Fraction(0)
    npos = 0
    for n in N:
        if (-1) ** len(npf[n]) == 1:
            ext_unique += Fraction(2, phin[n])
            npos += 1
    log("C1 EXT-EXT (n unicos) = %.10f | /Q_c = %.7f | "
        "n con mu=+1: %d"
        % (float(ext_unique), float(ext_unique) / qc, npos))

    # Pasada 1: fibras admisibles por r y multiplicidades.
    fibers = {}
    mult = Counter()
    gen_pairs = 0
    adm_pairs = 0
    for r in sorted(capas):
        pf_r, mu_r, phi_r = info[r]
        ld = lados(lv, r)
        lst = []
        for dp, (cls, dpf, dmu, dphi) in ld.items():
            gen_pairs += 1
            if dmu != mu_r:
                continue
            npf_n = sorted(list(pf_r) + list(dpf),
                           reverse=True)
            if lam_of_pf(npf_n) < L:
                continue
            n = r * dp
            adm_pairs += 1
            mult[n] += 1
            lst.append((dp, dmu, dphi, n))
        fibers[r] = lst
    log("pares (r,d') generados = %d | admisibles "
        "(signo+lambda) chequeados = %d | n distintos "
        "alcanzados = %d"
        % (gen_pairs, adm_pairs, len(mult)))
    setN_pos = {n for n in N if (-1) ** len(npf[n]) == 1}
    log("consistencia {n alcanzados} == {n en N, mu=+1}: %s"
        % (set(mult) == setN_pos))

    # C2 + C4: suma por W(r) y suma corregida con 1/m(n).
    Wsum = Fraction(0)
    Wcsum = Fraction(0)
    for r, lst in fibers.items():
        phi_r = info[r][2]
        Wr = Fraction(0)
        Wtr = Fraction(0)
        for dp, dmu, dphi, n in lst:
            Wr += Fraction(1, dphi)
            Wtr += Fraction(1, dphi * mult[n])
        Wsum += Fraction(2, phi_r) * Wr
        Wcsum += Fraction(2, phi_r) * Wtr
    log("C2 suma por W(r) = %.10f | /Q_c = %.7f"
        % (float(Wsum), float(Wsum) / qc))
    over = Wsum - ext_unique
    log("sobreconteo C2-C1 = %.10f | /Q_c = %.7f"
        % (float(over), float(over) / qc))

    # C3: el sobreconteo es exactamente sum (m(n)-1)*2/phi(n).
    over_check = sum(Fraction(2 * (m - 1), phin[n])
                     for n, m in mult.items() if m >= 2)
    dist = Counter(mult.values())
    n_multi = sum(1 for m in mult.values() if m >= 2)
    log("C3 sum_n (m(n)-1)*2/phi(n) == sobreconteo: %s | "
        "distribucion de m: %s | n con m>=2: %d | m max: %d"
        % (over_check == over, dict(sorted(dist.items())),
           n_multi, max(mult.values())))
    log("C4 factorizacion corregida (peso 1/m(n)): "
        "sum_r (2/phi(r))*Wt(r) = %.10f | == EXT-EXT "
        "exacto: %s | diferencia racional: %s"
        % (float(Wcsum), Wcsum == ext_unique,
           Wcsum - ext_unique))

    # C5: la instancia n0 de la auditoria.
    n0 = 9928765
    log("C5 n0 = %d: en N(L): %s | pf = %s | mu = %+d | "
        "lambda(n0) = %d >= L: %s | m(n0) = %d"
        % (n0, n0 in N, npf.get(n0),
           (-1) ** len(npf[n0]) if n0 in npf else 0,
           lam_of_pf(npf[n0]) if n0 in npf else -1,
           n0 in N, mult.get(n0, 0)))
    for r, lst in sorted(fibers.items()):
        for dp, dmu, dphi, n in lst:
            if n == n0:
                log("   via r=%d: d'=%d en lados(%d): True | "
                    "mu(d')=%+d mu(r)=%+d | termino "
                    "2/phi(n0) = %.7f de Q_c"
                    % (r, dp, r, dmu, info[r][1],
                       float(Fraction(2, phin[n0])) / qc))
    divs_capa_n0 = [r for r in capas if n0 % r == 0]
    log("   divisores de n0 que estan en la capa: %s"
        % divs_capa_n0)
    ok = (over > 0 and over_check == over
          and Wcsum == ext_unique
          and set(mult) == setN_pos and mult.get(n0) == 2)
    log("Tiempo: %.1f s" % (time.time() - t0))
    log("VEREDICTO SCRIPT: %s" % ("PASS" if ok else "FAIL"))
    with open(OUT, "w") as fh:
        fh.write("\n".join(LINES) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
