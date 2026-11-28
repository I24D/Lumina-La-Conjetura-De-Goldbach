#!/usr/bin/env python3
# 128a_signo_mp.py  (Doc 128a)
# Ruta con signo de la banda alta: identidades exactas de M - P y
# medicion del neto sum_capa (M-P)/phi contra Q_c.
#   K0  Identidad B y formas cerradas lejanas por instancia:
#       M_far - P_far = T_< - Pi(r); M_far, P_far contra
#       (1/2)[(B_r - U_<) -/+ (Pi - T_<)]; delta = E_Rem + M - P.
#   K1  Identidad C (z=37): el neto como suma de Mobius sobre el
#       reticulo de divisores de n = r*d'; enumeracion
#       independiente de divisores, sumas en enteros, frontera
#       de los dos cortes B(L) = Snet.
#   K2  Marcos extendidos del doc 123b (D = z^5, y = z^(10/3),
#       cap=4, near_u=2.0, mas L = z^5//5), z = 37..71:
#       max SM/Q_c (anclas del 123b), max Snet/Q_c,
#       max |Snet|/Q_c, pooled SP/SM y Snet/SM.
#   K3  Estiramiento: mismo marco en z = 83.
# Solo stdlib; importa la maquinaria de los docs 110/120a/123b
# sin tocarla.
import importlib.util
import math
import sys
import time

spec = importlib.util.spec_from_file_location(
    "d123b", "123b_outmass.py")
d123 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d123)

Level110 = d123.Level110
frame_levels = d123.frame_levels
level_sums = d123.level_sums
layer_records = d123.layer_records
lados = d123.lados

ANCHORS = {37: 0.1956, 53: 0.3152, 61: 0.1955, 67: 0.2089,
           71: 0.2598}
TOL = 1e-9


def lam_of_pf(pf):
    """lambda(d) del doc 113 sobre la lista decreciente pf:
    max(d, max_{m impar} p_m^2 * (p_1 ... p_m))."""
    if not pf:
        return 1
    best = 1
    prod = 1
    for i, p in enumerate(pf):
        m = i + 1
        prod *= p
        if m % 2 == 1:
            best = max(best, p * p * prod)
    return max(best, prod)


def check_K0():
    print("K0 identidades por instancia (forma cerrada lejana, "
          "Identidad B, delta = E_Rem + M - P):")
    ok = True
    worst = 0.0
    n_inst = 0
    for z in (37, 53):
        lnz = math.log(z)
        levels = frame_levels(z, z ** 5, int(z ** (10.0 / 3.0)),
                              4, 2.0)
        for L in levels:
            lv = Level110(z, 3, (), L)
            for (r, pf, phi, ur, Pi, dif, E, dl, d) in \
                    layer_records(lv, L, lnz):
                n_inst += 1
                base = d["B_r"] - d["U_lt"]
                mf = 0.5 * (base - (Pi - d["T_lt"]))
                pf_ = 0.5 * (base + (Pi - d["T_lt"]))
                e1 = abs(d["M_far"] - mf)
                e2 = abs(d["P_far"] - pf_)
                e3 = abs((d["M_far"] - d["P_far"])
                         - (d["T_lt"] - Pi))
                e4 = abs(dl - (d["E_Rem"] + d["M"] - d["P"]))
                worst = max(worst, e1, e2, e3, e4)
    ok &= worst < 1e-9
    print("  instancias: %d | error maximo: %.3e => %s"
          % (n_inst, worst, "PASS" if ok else "FAIL"))
    return ok


def check_K1():
    print("K1 Identidad C en z=37 (suma de Mobius sobre "
          "divisores, frontera de los dos cortes):")
    z = 37
    lnz = math.log(z)
    levels = frame_levels(z, z ** 5, int(z ** (10.0 / 3.0)),
                          4, 2.0)
    ok = True
    for L in levels:
        lv = Level110(z, 3, (), L)
        s = level_sums(lv, L, lnz)
        capas = {}
        A = {}      # n -> suma incluida de mu(n/r) (entero)
        phin = {}   # n -> phi(n)
        npf = {}    # n -> lista decreciente de primos
        for (r, pf, phi, ur, Pi, dif, E, dl, d) in \
                layer_records(lv, L, lnz):
            capas[r] = True
            ld = lados(lv, r)
            for dp, (cls, dpf, dmu, dphi) in ld.items():
                if cls != "Neither":
                    continue
                n = r * dp
                A[n] = A.get(n, 0) + dmu
                phin[n] = phi * dphi
                npf[n] = sorted(list(pf) + list(dpf),
                                reverse=True)
        if not A:
            continue
        # Snet directo contra -sum_n A[n]/phi(n)
        sumA = math.fsum(A[n] / phin[n] for n in A)
        e_id = abs(s["Snet"] + sumA)
        # Enumeracion independiente de divisores de cada n
        B = 0.0
        worst_full = 0
        worst_inc = 0
        for n, aval in A.items():
            primes = npf[n]
            k = len(primes)
            assert lam_of_pf(primes) >= L
            full = 0
            incl = 0
            for mask in range(1 << k):
                rp = 1
                dp_list = []
                for i in range(k):
                    if mask & (1 << i):
                        rp *= primes[i]
                    else:
                        dp_list.append(primes[i])
                mu = (-1) ** (k - bin(mask).count("1"))
                full += mu
                if rp in capas and \
                        rp * lam_of_pf(dp_list) >= L:
                    incl += mu
            worst_full = max(worst_full, abs(full))
            worst_inc = max(worst_inc, abs(incl - aval))
            B += (full - incl) / phin[n]
        e_b = abs(B - s["Snet"])
        okL = (e_id < TOL and e_b < TOL and worst_full == 0
               and worst_inc == 0)
        ok &= okL
        print("  L=%d: pares-Out n distintos=%d | |Snet + "
              "sum A/phi| = %.3e | |B(L) - Snet| = %.3e | "
              "suma completa de Mobius (max |.|) = %d | "
              "incluida vs pares (max dif) = %d => %s"
              % (L, len(A), e_id, e_b, worst_full, worst_inc,
                 "PASS" if okL else "FAIL"))
    print("  => %s" % ("PASS" if ok else "FAIL"))
    return ok


def sweep(z, anchors, big=True):
    lnz = math.log(z)
    levels = frame_levels(z, z ** 5, int(z ** (10.0 / 3.0)),
                          4, 2.0)
    if big:
        levels = sorted(set(levels) | {z ** 5 // 5})
    else:
        levels = sorted(set(levels))
    bestM = bestP = bestN = bestAN = -1.0
    argN = argAN = None
    pM = pP = pN = 0.0
    errB = 0.0
    for L in levels:
        lv = Level110(z, 3, (), L)
        s = level_sums(lv, L, lnz)
        qc = lv.qc
        if s["SM"] / qc > bestM:
            bestM = s["SM"] / qc
        bestP = max(bestP, s["SP"] / qc)
        if s["Snet"] / qc > bestN:
            bestN = s["Snet"] / qc
            argN = L
        if abs(s["Snet"]) / qc > bestAN:
            bestAN = abs(s["Snet"]) / qc
            argAN = L
        pM += s["SM"] / qc
        pP += s["SP"] / qc
        pN += s["Snet"] / qc
        for (r, pf, phi, ur, d) in s["recs"]:
            errB = max(errB, abs((d["M_far"] - d["P_far"])
                                 - (d["T_lt"] - d["Pi_r"])))
    line = ("  z=%d: max SM/Q_c = %.4f | max SP/Q_c = %.4f | "
            "max Snet/Q_c = %.4f (L=%s) | max |Snet|/Q_c = %.4f "
            "(L=%s) | pooled SP/SM = %.3f | pooled Snet/SM = "
            "%.3f | err Identidad B = %.2e"
            % (z, bestM, bestP, bestN, argN, bestAN, argAN,
               pP / max(pM, 1e-300), pN / max(pM, 1e-300), errB))
    print(line)
    ok = errB < 1e-9
    if anchors and z in ANCHORS:
        okA = abs(bestM - ANCHORS[z]) <= 0.005
        print("    ancla doc 123b: C(z) = %.4f -> %s"
              % (ANCHORS[z], "PASS" if okA else "FAIL"))
        ok &= okA
    return ok, dict(bestM=bestM, bestN=bestN, bestAN=bestAN,
                    ratioAN=bestAN / max(bestM, 1e-300))


def main():
    t0 = time.time()
    print("== DOC 128a: ruta con signo M - P: identidades y "
          "medicion del neto ==")
    if "k3" in sys.argv:
        print("K3 estiramiento z = 83 (marco capado cerca de "
              "u_L = 2; sin el nivel grande z^5//5, que nunca "
              "gana [doc 123b]):")
        ok3, r83 = sweep(83, False, big=False)
        print("  max |Snet|/Q_c en z=83: %.4f" % r83["bestAN"])
        print("  => %s" % ("PASS" if ok3 else "FAIL"))
        print("Tiempo K3: %.1f s" % (time.time() - t0))
        print("PASS" if ok3 else "FAIL")
        return 0 if ok3 else 1
    ok = True
    ok &= check_K0()
    print()
    ok &= check_K1()
    print()
    print("K2 marcos extendidos del doc 123b, z = 37..71:")
    res = {}
    for z in (37, 53, 61, 67, 71):
        okz, res[z] = sweep(z, True)
        ok &= okz
    print("  => %s" % ("PASS" if ok else "FAIL"))
    print()
    print("Resumen del neto: max |Snet|/Q_c por z: "
          + " | ".join("%d: %.4f" % (z, res[z]["bestAN"])
                       for z in sorted(res)))
    print("Tiempo total: %.1f s" % (time.time() - t0))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
