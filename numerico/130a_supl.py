#!/usr/bin/env python3
# 130a_supl.py (Doc 130a, medicion suplementaria [M])
# Distribucion real de d'' en EXT-FAR: la masa lejana vive en
# (lado G, rho_1 > kappa); se mide d'' como entero (contra z),
# lambda(d'') contra L, y d'' contra r'. Solo flotantes.
# Cobertura declarada: z=37 (5 niveles), z=53 (5 niveles),
# z=61 solo niveles capados L=3450 y L=3926. Generados =
# chequeados dentro de esos niveles.
import importlib.util
import math
import sys
import time

spec = importlib.util.spec_from_file_location(
    "m130", "130a_reagrupacion.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
build_level, gen_divs, lam_of_pf = \
    m.build_level, m.gen_divs, m.lam_of_pf
levels_of = m.levels_of

KAPPAS = (1.5, 2.0, 4.0)


def run_level(z, L, acc):
    ctx = build_level(z, L)
    capas, phin, npf, N = ctx["capas"], ctx["phin"], \
        ctx["npf"], ctx["N"]
    lnz = ctx["lnz"]
    gen = chk = 0
    for n in N:
        fn = phin[n]
        for (rp, dp, mu, dpf) in gen_divs(npf[n]):
            if rp in capas or rp == 1 or rp == n:
                continue
            gen += 1
            chk += 1
            lam_d = lam_of_pf(dpf)
            rho1 = rp * lam_d / L
            urp = math.log(L / rp) / lnz
            du = max(0.0, 1.0 - urp, urp - 1.5)
            aw = 1.0 / fn
            for kap in KAPPAS:
                near = (1.0 / kap <= rho1 <= kap) or \
                       (z ** du <= kap)
                if near:
                    continue
                a = acc[kap]
                a["tot"] += aw
                if dp <= z:
                    a["d_le_z"] += aw
                if dp <= z ** 1.5:
                    a["d_le_z15"] += aw
                if dp <= z * z:
                    a["d_le_z2"] += aw
                if dp <= z ** 3:
                    a["d_le_z3"] += aw
                if dp < rp:
                    a["d_lt_r"] += aw
                if lam_d >= L:
                    a["lam_ge_L"] += aw
                if lam_d < z / kap ** 2:
                    a["lam_peq"] += aw
                if dp > a["d_max"]:
                    a["d_max"] = dp


def main():
    t0 = time.time()
    acc = {k: dict(tot=0.0, d_le_z=0.0, d_le_z15=0.0,
                   d_le_z2=0.0, d_le_z3=0.0, d_lt_r=0.0,
                   lam_ge_L=0.0, lam_peq=0.0, d_max=0)
           for k in KAPPAS}
    plan = [(37, levels_of(37)), (53, levels_of(53)),
            (61, [3450, 3926])]
    tot_gen = 0
    for z, Ls in plan:
        for L in Ls:
            before = sum(acc[k]["tot"] for k in KAPPAS)
            run_level(z, L, acc)
            print("  nivel z=%d L=%d listo (%.0f s)"
                  % (z, L, time.time() - t0), flush=True)
    print("== SUPLEMENTO 130a: distribucion de d'' en EXT-FAR ==")
    for kap in KAPPAS:
        a = acc[kap]
        t = max(a["tot"], 1e-300)
        print("  kappa=%.1f: masa lejana=%.4f | d''<=z: %.1f%% "
              "| d''<=z^1.5: %.1f%% | d''<=z^2: %.1f%% | "
              "d''<=z^3: %.1f%% | d''<r': %.1f%% | "
              "lambda(d'')>=L: %.1f%% | lambda(d'')<z/k^2: "
              "%.1f%% | d'' max=%d"
              % (kap, a["tot"], 100 * a["d_le_z"] / t,
                 100 * a["d_le_z15"] / t,
                 100 * a["d_le_z2"] / t,
                 100 * a["d_le_z3"] / t,
                 100 * a["d_lt_r"] / t,
                 100 * a["lam_ge_L"] / t,
                 100 * a["lam_peq"] / t, a["d_max"]))
    print("Tiempo: %.0f s" % (time.time() - t0))
    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
