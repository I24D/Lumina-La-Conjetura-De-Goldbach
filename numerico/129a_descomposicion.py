#!/usr/bin/env python3
# 129a_descomposicion.py  (Doc 129a)
# Descomposicion rigurosa de B(L) (Identidad C, doc 128a):
#   B(L) = B_ext + B_Rem  [T],  y el corolario
#   sum_capa delta/phi = B_ext  [T].
#   K0  Descomposicion exacta (enteros + Fractions) por nivel,
#       z = 37, 53, 61: B_ext + B_Rem = B(L) = Snet;
#       B_Rem (lado divisores) = -sum E_Rem/phi (lado capa);
#       B_ext = Sd = sum delta/phi; Pieza I == pares Rem
#       (multiconjunto exacto); suma completa de Mobius = 0;
#       n en capa dentro de N(L): 0 ocurrencias.
#   K1  Extremos: por n, terminos r'=1 y r'=n suman
#       (1+mu(n))/phi(n) (entero, exacto); B_ext^ext =
#       sum_{mu(n)=+1} 2/phi(n) contra Q_c, z = 37..83.
#   K2  Localizacion de B_ext^ne: distancias rho_1 (corte 1) y
#       du (banda de capa); masa lejana para kappa = 1.5, 2, 4,
#       por nivel y pooled; generados vs chequeados por pieza.
# Solo stdlib; importa la maquinaria de los docs 120a/123b sin
# tocarla (via 123b_outmass.py, como el doc 128a).
import importlib.util
import math
import sys
import time
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "d123b", "123b_outmass.py")
d123 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d123)

Level110 = d123.Level110
frame_levels = d123.frame_levels
level_sums = d123.level_sums
layer_records = d123.layer_records
lados = d123.lados

TOL = 1e-9
KAPPAS = (1.5, 2.0, 4.0)


def lam_of_pf(pf):
    """lambda del doc 113 sobre la lista decreciente pf
    (copia del doc 128a)."""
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


def gen_divs(primes):
    """Genera (r', d'', mu(d''), pf(d'')) para cada divisor r'
    de n = prod(primes), por recursion sobre la lista
    decreciente de primos."""
    k = len(primes)
    out = []

    def rec(i, rp, dp, cnt_d, dpf):
        if i == k:
            out.append((rp, dp, (-1) ** cnt_d, tuple(dpf)))
            return
        p = primes[i]
        rec(i + 1, rp * p, dp, cnt_d, dpf)          # p en r'
        rec(i + 1, rp, dp * p, cnt_d + 1, dpf + [p])  # p en d''
    rec(0, 1, 1, 0, [])
    return out



def build_level(z, L):
    """Construye capas, pares Rem, N(L) (todos los n con un
    divisor en capa y lambda(n) >= L) y la suma retenida A[n]
    desde los pares Out. Devuelve el contexto del nivel."""
    lnz = math.log(z)
    lv = Level110(z, 3, (), L)
    s = level_sums(lv, L, lnz)
    capas = {}
    rem_pairs = set()
    A = {}
    phin = {}
    npf = {}
    n_out_pairs = 0
    for (r, pf, phi, ur, Pi, dif, E, dl, d) in \
            layer_records(lv, L, lnz):
        capas[r] = phi
        ld = lados(lv, r)
        for dp, (cls, dpf, dmu, dphi) in ld.items():
            n = r * dp
            if cls == "Rem":
                rem_pairs.add((r, dp))
            if n not in phin:
                phin[n] = phi * dphi
                npf[n] = sorted(list(pf) + list(dpf),
                                reverse=True)
            if cls == "Neither":
                A[n] = A.get(n, 0) + dmu
                n_out_pairs += 1
    # N(L): solo n con lambda(n) >= L (los demas no entran en
    # la suma de la Identidad C; sus piezas se tratan aparte)
    N = {n for n in phin if lam_of_pf(npf[n]) >= L}
    return dict(lv=lv, s=s, qc=lv.qc, capas=capas,
                rem_pairs=rem_pairs, A=A, phin=phin, npf=npf,
                N=N, n_all=len(phin), n_out_pairs=n_out_pairs,
                lnz=lnz)


def analyze_full(z, L):
    """Descomposicion exacta + localizacion en un nivel."""
    ctx = build_level(z, L)
    s, qc, capas = ctx["s"], ctx["qc"], ctx["capas"]
    A, phin, npf, N = ctx["A"], ctx["phin"], ctx["npf"], ctx["N"]
    Btot = Bext = BRem = Bext_ext = Fraction(0)
    partI_pairs = set()
    n_checked = 0
    terms_ext = terms_ne = 0
    n_in_capa = 0
    worst_full = 0
    worst_ret = 0
    worst_ext_n = 0
    # localizacion: por kappa, [abs_cercana, abs_lejana,
    # signo_lejana, lej_peq (u>3/2), lej_grande (u<1)]
    loc = {k: [0.0, 0.0, 0.0, 0.0, 0.0] for k in KAPPAS}
    ne_abs_tot = 0.0
    cut1_near_abs = 0.0   # rho_1 en [1/2, 2], sin mirar banda
    band_near_abs = 0.0   # z^du <= 2, sin mirar corte 1
    for n in N:
        primes = npf[n]
        k = len(primes)
        mu_n = (-1) ** k
        fn = phin[n]
        if n in capas:
            n_in_capa += 1
        full = ret = pI = ext = ext_ext = 0
        for (rp, dp, mu, dpf) in gen_divs(primes):
            full += mu
            if rp in capas:
                if rp * lam_of_pf(dpf) >= L:
                    ret += mu
                else:
                    pI += mu
                    partI_pairs.add((rp, dp))
            else:
                ext += mu
                terms_ext += 1
                if rp == 1 or rp == n:
                    ext_ext += mu
                else:
                    terms_ne += 1
                    w = mu / fn
                    rho1 = rp * lam_of_pf(dpf) / L
                    urp = math.log(L / rp) / ctx["lnz"]
                    du = max(0.0, 1.0 - urp, urp - 1.5)
                    aw = abs(w)
                    ne_abs_tot += aw
                    if 0.5 <= rho1 <= 2.0:
                        cut1_near_abs += aw
                    if z ** du <= 2.0:
                        band_near_abs += aw
                    for kap in KAPPAS:
                        near = (1.0 / kap <= rho1 <= kap) or \
                               (z ** du <= kap)
                        if near:
                            loc[kap][0] += aw
                        else:
                            loc[kap][1] += aw
                            loc[kap][2] += w
                            if urp > 1.5:
                                loc[kap][3] += aw
                            else:
                                loc[kap][4] += aw
        worst_full = max(worst_full, abs(full))
        worst_ret = max(worst_ret, abs(ret - A.get(n, 0)))
        worst_ext_n = max(worst_ext_n,
                          abs(ext_ext - (1 + mu_n)))
        n_checked += 1
        Btot += Fraction(full - ret, fn)
        Bext += Fraction(ext, fn)
        BRem += Fraction(pI, fn)
        Bext_ext += Fraction(ext_ext, fn)
    res = dict(ctx=ctx, Btot=Btot, Bext=Bext, BRem=BRem,
               Bext_ext=Bext_ext,
               Bext_ne=Bext - Bext_ext,
               partI_pairs=partI_pairs, n_checked=n_checked,
               terms_ext=terms_ext, terms_ne=terms_ne,
               n_in_capa=n_in_capa, worst_full=worst_full,
               worst_ret=worst_ret, worst_ext_n=worst_ext_n,
               loc=loc, ne_abs_tot=ne_abs_tot,
               cut1_near_abs=cut1_near_abs,
               band_near_abs=band_near_abs)
    return res



def levels_of(z, big=True):
    lv = frame_levels(z, z ** 5, int(z ** (10.0 / 3.0)), 4, 2.0)
    if big and z <= 71:
        lv = sorted(set(lv) | {z ** 5 // 5})
    return lv


def extremes_only(z, L):
    """B_ext^ext desde la forma cerrada, sin enumerar
    divisores: sum_{n en N(L), mu(n)=+1} 2/phi(n)."""
    ctx = build_level(z, L)
    tot = Fraction(0)
    npos = 0
    for n in ctx["N"]:
        if (-1) ** len(ctx["npf"][n]) == 1:
            tot += Fraction(2, ctx["phin"][n])
            npos += 1
    return ctx, tot, npos


def main():
    t0 = time.time()
    print("== DOC 129a: descomposicion de B(L) = B_ext + "
          "B_Rem; extremos; localizacion ==")
    ok = True
    full_res = {}
    print("K0/K1/K2 descomposicion exacta y localizacion "
          "(z = 37, 53, 61):")
    for z in (37, 53, 61):
        for L in levels_of(z):
            r = analyze_full(z, L)
            full_res[(z, L)] = r
            ctx, s, qc = r["ctx"], r["ctx"]["s"], r["ctx"]["qc"]
            e1 = abs(float(r["Btot"]) - s["Snet"])
            e2 = abs(float(r["BRem"]) + s["SEr"])
            e3 = abs(float(r["Bext"]) - s["Sd"])
            okL = (r["Bext"] + r["BRem"] == r["Btot"]
                   and e1 < TOL and e2 < TOL and e3 < TOL
                   and r["worst_full"] == 0
                   and r["worst_ret"] == 0
                   and r["worst_ext_n"] == 0
                   and r["n_in_capa"] == 0
                   and r["partI_pairs"] == ctx["rem_pairs"])
            ok &= okL
            print("  z=%d L=%d: |N| gen=%d cheq=%d | pares "
                  "Out=%d | term ext=%d (ne=%d) | B/Qc=%.4f "
                  "Bext/Qc=%.4f BRem/Qc=%.4f Bext^ext/Qc=%.4f "
                  "Bext^ne/Qc=%.4f | e_Snet=%.1e e_BRem=%.1e "
                  "e_Bext-Sd=%.1e | PiezaI==Rem: %s | n en "
                  "capa: %d => %s"
                  % (z, L, len(ctx["N"]), r["n_checked"],
                     ctx["n_out_pairs"], r["terms_ext"],
                     r["terms_ne"], float(r["Btot"]) / qc,
                     float(r["Bext"]) / qc,
                     float(r["BRem"]) / qc,
                     float(r["Bext_ext"]) / qc,
                     float(r["Bext_ne"]) / qc, e1, e2, e3,
                     r["partI_pairs"] == ctx["rem_pairs"],
                     r["n_in_capa"],
                     "PASS" if okL else "FAIL"))
    print("  => %s" % ("PASS" if ok else "FAIL"))
    print()
    print("K1 extremos en marcos extendidos (z = 67, 71, 83; "
          "forma cerrada):")
    for z in (67, 71, 83):
        for L in levels_of(z, big=(z <= 71)):
            ctx, tot, npos = extremes_only(z, L)
            qc = ctx["qc"]
            print("  z=%d L=%d: |N|=%d | n con mu=+1: %d | "
                  "Bext^ext/Qc = %.4f | (contexto) Snet/Qc = "
                  "%.4f, Sd/Qc = %.4f"
                  % (z, L, len(ctx["N"]), npos,
                     float(tot) / qc, ctx["s"]["Snet"] / qc,
                     ctx["s"]["Sd"] / qc))
    print()
    print("K2 localizacion pooled (z = 37, 53, 61; masa "
          "absoluta de B_ext^ne y pieza lejana):")
    for kap in KAPPAS:
        near = sum(r["loc"][kap][0] for r in full_res.values())
        far = sum(r["loc"][kap][1] for r in full_res.values())
        fars = sum(r["loc"][kap][2] for r in full_res.values())
        farp = sum(r["loc"][kap][3] for r in full_res.values())
        farg = sum(r["loc"][kap][4] for r in full_res.values())
        tot = near + far
        print("  kappa=%.1f: masa ne total=%.4f | lejana abs="
              "%.4f (%.1f%%) | lejana con signo pooled=%.4f | "
              "lejana lado u>3/2: %.4f | lado u<1: %.4f"
              % (kap, tot, far, 100.0 * far / max(tot, 1e-300),
                 fars, farp, farg))
    ne = sum(r["ne_abs_tot"] for r in full_res.values())
    c1 = sum(r["cut1_near_abs"] for r in full_res.values())
    bn = sum(r["band_near_abs"] for r in full_res.values())
    print("  masa ne con rho_1 en [1/2,2] (sin mirar banda): "
          "%.4f (%.1f%%) | con z^du <= 2 (sin mirar corte 1): "
          "%.4f (%.1f%%)"
          % (c1, 100.0 * c1 / max(ne, 1e-300), bn,
             100.0 * bn / max(ne, 1e-300)))
    print("Tiempo total: %.1f s" % (time.time() - t0))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
