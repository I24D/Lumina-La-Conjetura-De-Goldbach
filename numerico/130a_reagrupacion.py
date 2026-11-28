#!/usr/bin/env python3
# 130a_reagrupacion.py  (Doc 130a)
# Reagrupacion de EXT-FAR por el complemento d'':
#   FAR(kappa) = sum_{d''} a(d'') F_kappa(d''),  a = mu/phi,
#   F_kappa(d'') = sum_{r' en A_kappa(d'')} 1/phi(r')  >= 0.
#   K1  Reagrupado == directo, fracciones exactas (dif. 0),
#       kappa en {1.5, 2, 4}, niveles del doc 129a.
#   K2  Fibra completa: sum a(d'') F(d'') == B_ext^ne exacto.
#   K3  F(d'') > 0 en toda fibra completa no vacia (no existe
#       fibra completa que sume 0).
#   K4  Extremos en la agrupacion dual: G1 + sum mu(n)/phi(n)
#       == B_ext^ext exacto; fibras compartidas a kappa = 2.
#   K5  Soporte [M]: masa de EXT-FAR con lambda(d'') < z/k^2
#       y reparto lado (u<1 / u>3/2) x rho_1 (bajo / alto).
# Solo stdlib; importa la maquinaria del doc 129a sin tocarla.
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
gen_divs = d129.gen_divs
lam_of_pf = d129.lam_of_pf
levels_of = d129.levels_of

KAPPAS = (1.5, 2.0, 4.0)


def phi_of_pf(pf):
    out = 1
    for p in pf:
        out *= (p - 1)
    return out


def analyze(z, L):
    ctx = build_level(z, L)
    capas, phin, npf, N = ctx["capas"], ctx["phin"], \
        ctx["npf"], ctx["N"]
    qc, lnz = ctx["qc"], ctx["lnz"]
    Bext = Bext_ext = Fraction(0)
    G1 = R1 = Fraction(0)
    far_int = {k: 0 for k in KAPPAS}          # por nivel, luego /phi(n)
    FAR_dir = {k: Fraction(0) for k in KAPPAS}
    Ffar_cnt = {k: {} for k in KAPPAS}        # d'' -> Counter(phi(r'))
    Ffull_cnt = {}                            # d'' -> Counter(phi(r'))
    dpf_of = {}                               # d'' -> pf(d'')
    gen_n = len(N)
    gen_terms = 0
    chk_terms = 0
    # soporte [M], flotante, por kappa:
    # [masa_total, masa_lam_peq, (G,low), (G,high), (P,low), (P,high)]
    sup = {k: [0.0] * 6 for k in KAPPAS}
    for n in N:
        primes = npf[n]
        fn = phin[n]
        mu_n = (-1) ** len(primes)
        G1 += Fraction(1, fn)
        R1 += Fraction(mu_n, fn)
        ext = ext_ext = 0
        far_mu = {k: 0 for k in KAPPAS}
        for (rp, dp, mu, dpf) in gen_divs(primes):
            if rp in capas:
                continue
            if rp == 1 or rp == n:
                ext_ext += mu
                ext += mu
                continue
            ext += mu
            gen_terms += 1
            chk_terms += 1
            phid = phi_of_pf(dpf)
            phirp = fn // phid
            if dp not in dpf_of:
                dpf_of[dp] = dpf
            Ffull_cnt.setdefault(dp, Counter())[phirp] += 1
            rho1 = rp * lam_of_pf(dpf) / L
            urp = math.log(L / rp) / lnz
            du = max(0.0, 1.0 - urp, urp - 1.5)
            lam_d = lam_of_pf(dpf)
            aw = 1.0 / fn
            for kap in KAPPAS:
                near = (1.0 / kap <= rho1 <= kap) or \
                       (z ** du <= kap)
                if near:
                    continue
                far_mu[kap] += mu
                Ffar_cnt[kap].setdefault(
                    dp, Counter())[phirp] += 1
                s = sup[kap]
                s[0] += aw
                if lam_d < z / kap ** 2:
                    s[1] += aw
                low = rho1 < 1.0 / kap
                if urp < 1.0:
                    s[2 if low else 3] += aw
                else:
                    s[4 if low else 5] += aw
        Bext += Fraction(ext, fn)
        Bext_ext += Fraction(ext_ext, fn)
        for kap in KAPPAS:
            FAR_dir[kap] += Fraction(far_mu[kap], fn)
    Bext_ne = Bext - Bext_ext

    def fiber_sum(cnt):
        return {d: sum(Fraction(c, ph) for ph, c in cnt_d.items())
                for d, cnt_d in cnt.items()}

    Ffull = fiber_sum(Ffull_cnt)
    regroup_full = sum(
        Fraction((-1) ** len(dpf_of[d]), phi_of_pf(dpf_of[d]))
        * F for d, F in Ffull.items())
    res = dict(ctx=ctx, qc=qc, Bext_ne=Bext_ne,
               Bext_ext=Bext_ext, G1=G1, R1=R1,
               gen_n=gen_n, gen_terms=gen_terms,
               chk_terms=chk_terms, sup=sup,
               K2=(regroup_full == Bext_ne),
               K3=all(F > 0 for F in Ffull.values()),
               n_fibers=len(Ffull),
               K4=(G1 + R1 == Bext_ext))
    res["K1"] = {}
    res["FAR"] = {}
    res["shared"] = {}
    for kap in KAPPAS:
        Ff = fiber_sum(Ffar_cnt[kap])
        reg = sum(
            Fraction((-1) ** len(dpf_of[d]),
                     phi_of_pf(dpf_of[d])) * F
            for d, F in Ff.items())
        res["K1"][kap] = (reg == FAR_dir[kap])
        res["FAR"][kap] = FAR_dir[kap]
        if kap == 2.0:
            shared = [d for d in Ff if d in N and Ff[d] > 0]
            res["shared"] = dict(
                count=len(shared),
                far_mass=sum(abs(Fraction(
                    (-1) ** len(dpf_of[d]),
                    phi_of_pf(dpf_of[d]))) * Ff[d]
                    for d in shared),
                combined=sum(Fraction(
                    (-1) ** len(dpf_of[d]),
                    phi_of_pf(dpf_of[d])) * (1 + Ff[d])
                    for d in shared))
    return res


def main():
    t0 = time.time()
    print("== DOC 130a: reagrupacion de EXT-FAR por d'' ==")
    ok = True
    pooled_sup = {k: [0.0] * 6 for k in KAPPAS}
    pooled_far = {k: Fraction(0) for k in KAPPAS}
    pooled_qc = 0.0
    tot_gen = tot_chk = 0
    pooled_shared_count = 0
    pooled_shared_farmass = Fraction(0)
    pooled_shared_comb = Fraction(0)
    for z in (37, 53, 61):
        for L in levels_of(z):
            r = analyze(z, L)
            qc = r["qc"]
            pooled_qc += qc
            tot_gen += r["gen_terms"]
            tot_chk += r["chk_terms"]
            for kap in KAPPAS:
                pooled_far[kap] += r["FAR"][kap]
                for i in range(6):
                    pooled_sup[kap][i] += r["sup"][kap][i]
            pooled_shared_count += r["shared"]["count"]
            pooled_shared_farmass += r["shared"]["far_mass"]
            pooled_shared_comb += r["shared"]["combined"]
            okL = all(r["K1"].values()) and r["K2"] and \
                r["K3"] and r["K4"]
            ok &= okL
            print("  z=%d L=%d: n gen=%d | terminos ne gen=%d "
                  "cheq=%d | fibras=%d | FAR(2)/Qc=%+.4f "
                  "FAR(1.5)/Qc=%+.4f FAR(4)/Qc=%+.4f | "
                  "G1/Qc=%.4f Bext^ext/Qc=%.4f | K1=%s K2=%s "
                  "K3=%s K4=%s => %s"
                  % (z, L, r["gen_n"], r["gen_terms"],
                     r["chk_terms"], r["n_fibers"],
                     float(r["FAR"][2.0]) / qc,
                     float(r["FAR"][1.5]) / qc,
                     float(r["FAR"][4.0]) / qc,
                     float(r["G1"]) / qc,
                     float(r["Bext_ext"]) / qc,
                     all(r["K1"].values()), r["K2"], r["K3"],
                     r["K4"], "PASS" if okL else "FAIL"))
    print()
    print("Pooled (suma sobre los 15 niveles): terminos ne "
          "generados=%d chequeados=%d" % (tot_gen, tot_chk))
    for kap in KAPPAS:
        s = pooled_sup[kap]
        print("  kappa=%.1f: FAR/Qc_pooled=%+.4f | masa lejana "
              "abs=%.4f | con lambda(d'')<z/k^2: %.4f (%.1f%%) "
              "| (G,rho bajo)=%.4f (G,rho alto)=%.4f "
              "(P,rho bajo)=%.4f (P,rho alto)=%.4f"
              % (kap, float(pooled_far[kap]) / pooled_qc,
                 s[0], s[1],
                 100.0 * s[1] / max(s[0], 1e-300),
                 s[2], s[3], s[4], s[5]))
    print("  Fibras compartidas (kappa=2, pooled): %d | masa "
          "lejana en ellas (abs)=%.4f | combinado a(d'')(1+F) "
          "con signo=%.4f (unidades crudas sumadas)"
          % (pooled_shared_count,
             float(pooled_shared_farmass),
             float(pooled_shared_comb)))
    print("Tiempo total: %.1f s" % (time.time() - t0))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
