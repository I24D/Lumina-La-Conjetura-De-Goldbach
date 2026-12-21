"""Doc 225, analisis:
(0) Contraste: conteos por fila contra g224/224_pairs2.csv (cntA, wlL_A,
    wlwl_A identicos) y WL limpio (A y C) contra celda WL de x3.
(1) Descomposicion multiplicativa etapa A:
    R_A = R_rug x R_comp*,  R_rug = P(A,A)/P(A)^2 contra Cbar;
    dentro de (A,A): R_comp, a = P(noC|A,A), g = P(noC,noC|A,A)/a^2,
    identidad R_comp - 1 = a^2 (g-1) / (1-a)^2.
(2) Firmas por primo inactivo (q > B por fila, q != p), etapa A:
    r_rug (prediccion 1), r_nc (prediccion (q-1)/(q-2), A_nc ~ 1),
    r_comp (la cola; A_comp contra A_total del doc 224 y contra la
    prediccion kappa = (a/(1-a))^2: A_pred(q) = kappa*q*(q-2)/(q-1)^2).
(3) Dependencia en D: por terciles de D, a, kappa, A_comp medido y predicho.
(4) Reparto semiprimo / Omega>=3 dentro de (A,A): factores conjuntos y
    A de cola de los subeventos (2,2), (2,>=3)x2 ordenados, (>=3,>=3).
"""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
d = pd.read_csv(f'{G}/g225/225_pairs.csv')
p224 = pd.read_csv(f'{G}/g224/224_pairs2.csv')

def primes_upto(m_):
    s = [True] * (m_ + 1); s[0:2] = [False, False]
    for i in range(2, int(m_ ** 0.5) + 1):
        if s[i]: s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i, v in enumerate(s) if v]
SMALL = primes_upto(50)

def crt_factor(S, B):
    f = 1.0
    for q in SMALL:
        if q > B: break
        if q == 2: f *= 2.0 if S % 2 == 0 else 0.5
        elif S % q == 0: f *= 1.0 / (1 - 1.0 / q)
        else: f *= (1 - 2.0 / q) / (1 - 1.0 / q) ** 2
    return f

QS = [13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
CELLS = [(5, 13), (5, 7), (11, 13)]

print("=== (0) Contraste con el doc 224 ===")
m = d.merge(p224, on=['z', 'N', 'p'], suffixes=('225', '224'))
for c in ['cntA', 'wlL_A', 'wlwl_A']:
    assert (m[f'{c}225'] == m[f'{c}224']).all(), c
print("cntA, wlL_A, wlwl_A identicos fila a fila en las 7.123 filas: OK")
for (z, p) in CELLS:
    g = d[(d.z == z) & (d.p == p)].copy(); g['u'] = 1.0 / (g.N * g.Sfrak)
    w = (g.u * g.cntA).sum()
    p_wl = (g.u * g.wlL_A).sum() / w; p_cl = (g.u * g.clL).sum() / w
    p_ww = (g.u * g.wlwl_A).sum() / w; p_cc = (g.u * g.clcl).sum() / w
    chk = int((g.ss + g.s23 + g.s32 + g.tt).sum()) == int(g.clcl.sum())
    print(f"({z},{p}): P(WL celda)={p_wl:.5f} vs P(WL limpio)={p_cl:.5f} "
          f"(razon {p_cl/p_wl:.4f}); P(WL,WL)={p_ww:.5f} vs limpio={p_cc:.5f} "
          f"(razon {p_cc/p_ww:.4f}); ss+s23+s32+tt == clcl crudo: {chk}")

def tail(g, num, den_cnt, marg_cnt, wcol, label, pred):
    """Firma por primo inactivo: razon de sumas de num/(den*(marg/den)^2)
    con pesos u*den_cnt, separado por q|S. pred: 'uno', 'crt' o numero kappa."""
    g = g[g[den_cnt] > 0].copy()
    g['pm'] = g[den_cnt] * (g[marg_cnt] / g[den_cnt]) ** 2
    g['w'] = g.u * g[wcol]
    out = {}
    for q in QS:
        if q == g.p.iloc[0]: continue
        sel = g.B < q
        m1 = sel & (g.S % q == 0); m0 = sel & (g.S % q != 0)
        if m1.sum() < 20 or m0.sum() < 20: continue
        r1 = (g.w[m1] * g[num][m1]).sum() / (g.w[m1] * g.pm[m1]).sum()
        r0 = (g.w[m0] * g[num][m0]).sum() / (g.w[m0] * g.pm[m0]).sum()
        out[q] = r1 / r0
    if out:
        Aq = {q: (c - 1) * (q - 2) for q, c in out.items()}
        print(f"   {label}: " + "  ".join(f"q={q}:{c:.3f}" for q, c in out.items()))
        print(f"   {label}: A_q = " + "  ".join(f"{q}:{a:.2f}" for q, a in Aq.items())
              + f"   A medio = {np.mean(list(Aq.values())):.2f}")
    return out

print("\n=== (1) Descomposicion etapa A ===")
res = {}
for (z, p) in CELLS:
    g = d[(d.z == z) & (d.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    g['Cf'] = [crt_factor(int(s), float(b)) for s, b in zip(g.S, g.B)]
    W = (g.u * g.cntA).sum(); WA = (g.u * g.aa).sum()
    RA = ((g.u * g.clcl).sum() / W) / ((g.u * g.clL).sum() / W) ** 2
    RA_cell = ((g.u * g.wlwl_A).sum() / W) / ((g.u * g.wlL_A).sum() / W) ** 2
    Rrug = ((g.u * g.aa).sum() / W) / ((g.u * g.aL).sum() / W) ** 2
    Cbar = (g.u * g.cntA * g.Cf).sum() / W
    a = (g.u * g.aa_ncL).sum() / WA
    pCC = (g.u * g.clcl).sum() / WA
    pCL = (g.u * g.aa_wlL).sum() / WA
    Rcomp = pCC / pCL ** 2
    pncB = (g.u * g.aa_ncB).sum() / WA
    gfac = pncB / a ** 2
    Rcomp_star = pCC / ((g.u * g.clL).sum() / (g.u * g.aL).sum()) ** 2
    ident = a ** 2 * (gfac - 1) / (1 - a) ** 2
    pr_frac = (g.u * g.aa_prL).sum() / (g.u * g.aa_ncL).sum()
    pp_frac = (g.u * g.aa_ppL).sum() / (g.u * g.aa_ncL).sum()
    print(f"\n-- ({z},{p}): R_A(limpio)={RA:.3f}  R_A(celda)={RA_cell:.3f}")
    print(f"   R_rug={Rrug:.3f}  Cbar={Cbar:.3f}  R_rug/Cbar={Rrug/Cbar:.3f}")
    print(f"   dentro de (A,A): a=P(noC)={a:.4f} (primo {pr_frac:.3f}, pot.primo "
          f"{pp_frac:.3f} de noC); g(noC,noC)={gfac:.3f}")
    print(f"   R_comp={Rcomp:.3f}; identidad a^2(g-1)/(1-a)^2 = {ident:.3f} "
          f"vs R_comp-1 = {Rcomp-1:.3f}")
    print(f"   R_rug x R_comp* = {Rrug*Rcomp_star:.3f} (contra R_A={RA:.3f}); "
          f"kappa=(a/(1-a))^2 = {(a/(1-a))**2:.3f}")
    res[(z, p)] = (g, a, (a / (1 - a)) ** 2)

print("\n=== (2) Firmas por primo inactivo, etapa A ===")
for (z, p) in CELLS:
    g, a, kappa = res[(z, p)]
    print(f"\n-- ({z},{p}) (kappa={kappa:.2f}) --")
    tail(g, 'aa', 'cntA', 'aL', 'cntA', 'r_rug  ', 'uno')
    tail(g, 'aa_ncB', 'aa', 'aa_ncL', 'aa', 'r_noC  ', 'crt')
    oc = tail(g, 'clcl', 'aa', 'aa_wlL', 'aa', 'r_comp ', 'kappa')
    if oc:
        Apred = {q: kappa * q * (q - 2) / (q - 1) ** 2 for q in oc}
        print(f"   r_comp prediccion kappa: A_pred(q) = "
              + "  ".join(f"{q}:{v:.2f}" for q, v in Apred.items())
              + f"   A_pred medio = {np.mean(list(Apred.values())):.2f}")

print("\n=== (3) Terciles de D: a, kappa, A_comp medido vs predicho ===")
for (z, p) in CELLS:
    g, _, _ = res[(z, p)]
    qs = np.quantile(g.D, [1/3, 2/3])
    print(f"\n-- ({z},{p}) --")
    for i, (lo, hi) in enumerate([(-1, qs[0]), (qs[0], qs[1]), (qs[1], 1e9)]):
        sel = (g.D > lo) & (g.D <= hi) if i else (g.D <= hi)
        gg = g[sel].copy()
        WA = (gg.u * gg.aa).sum()
        a = (gg.u * gg.aa_ncL).sum() / WA
        kappa = (a / (1 - a)) ** 2
        gg['pm'] = gg.aa * (gg.aa_wlL / gg.aa) ** 2
        gg['w'] = gg.u * gg.aa
        Aq = []
        for q in QS:
            if q == p: continue
            s2 = gg.B < q
            m1 = s2 & (gg.S % q == 0); m0 = s2 & (gg.S % q != 0)
            if m1.sum() < 15 or m0.sum() < 15: continue
            r1 = (gg.w[m1] * gg.clcl[m1]).sum() / (gg.w[m1] * gg.pm[m1]).sum()
            r0 = (gg.w[m0] * gg.clcl[m0]).sum() / (gg.w[m0] * gg.pm[m0]).sum()
            Aq.append((r1 / r0 - 1) * (q - 2))
        print(f"   tercil D {i+1} (D<={hi if hi<1e8 else ''}): a={a:.3f} "
              f"kappa={kappa:.2f}  A_comp medido={np.mean(Aq):.2f} (n_q={len(Aq)})")

print("\n=== (4) Reparto semiprimo / Omega>=3 dentro de (A,A) ===")
for (z, p) in CELLS:
    g, _, _ = res[(z, p)]
    WA = (g.u * g.aa).sum()
    tot = (g.u * g.clcl).sum() / WA
    print(f"\n-- ({z},{p}): P(C,C|A,A)={tot:.5f} --")
    for lab, num, marg in [('(2,2)', 'ss', 'aa_c2L'), ('(>=3,>=3)', 'tt', 'aa_c3L')]:
        pm_ = (g.u * g[marg]).sum() / WA
        pj = (g.u * g[num]).sum() / WA
        print(f"   {lab}: P={pj:.5f}  marginal izq={pm_:.5f}  "
              f"factor conjunto={pj/pm_**2:.3f}  (fraccion de la masa C,C: {pj/tot:.3f})")
    # cruzados ordenados: prediccion producto de marginales distintas
    p2 = (g.u * g.aa_c2L).sum() / WA; p3 = (g.u * g.aa_c3L).sum() / WA
    for lab, num in [('(2,>=3)', 's23'), ('(>=3,2)', 's32')]:
        pj = (g.u * g[num]).sum() / WA
        print(f"   {lab}: P={pj:.5f}  factor cruzado={pj/(p2*p3):.3f}  "
              f"(fraccion de la masa C,C: {pj/tot:.3f})")
    print("   A de cola por subevento (primos inactivos):")
    tail(g, 'ss', 'aa', 'aa_c2L', 'aa', '  A(2,2) ', 'x')
    tail(g, 'tt', 'aa', 'aa_c3L', 'aa', '  A(3,3) ', 'x')
