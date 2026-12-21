"""Doc 225, reconciliacion de estimadores y heuristica de a:
(1) Para q inactivo fijo (17 y 23) y celda (11,13) y (5,7): contraste
    q|S vs q no|S (filas inactivas, pesos u) de cada factor:
    P(A), P(A,A)/P(A)^2, P(C|A_L), P(C,C|A,A)/P(C_L|A,A)^2 y el
    residuo total estilo doc 224. Identifica donde vive la diferencia
    entre A_total (doc 224) y A_comp (condicionado a (A,A)).
(2) Heuristica de a: a_h = [1/ln(S/2)] / prod_{q<=B}(1-1/q) promediada
    por fila con pesos u*aa, contra el a medido por celda.
"""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
d = pd.read_csv(f'{G}/g225/225_pairs.csv')

def primes_upto(m_):
    s = [True] * (m_ + 1); s[0:2] = [False, False]
    for i in range(2, int(m_ ** 0.5) + 1):
        if s[i]: s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i, v in enumerate(s) if v]
PR = primes_upto(50)

def rough_dens(B):
    f = 1.0
    for q in PR:
        if q > B: break
        f *= 1 - 1.0 / q
    return f

for (z, p) in [(11, 13), (5, 7), (5, 13)]:
    g = d[(d.z == z) & (d.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    print(f"\n===== ({z},{p}) =====")
    for q in [17, 23]:
        sel = g.B < q
        for lab, m in [('q|S', sel & (g.S % q == 0)), ('q no|S', sel & (g.S % q != 0))]:
            gg = g[m]
            W = (gg.u * gg.cntA).sum(); WA = (gg.u * gg.aa).sum()
            PA = (gg.u * gg.aL).sum() / W
            Rrug = ((gg.u * gg.aa).sum() / W) / PA ** 2
            PcA = (gg.u * gg.clL).sum() / (gg.u * gg.aL).sum()
            pCL = (gg.u * gg.aa_wlL).sum() / WA
            Rcomp = ((gg.u * gg.clcl).sum() / WA) / pCL ** 2
            PWL = (gg.u * gg.wlL_A).sum() / W
            Rtot = ((gg.u * gg.wlwl_A).sum() / W) / PWL ** 2
            print(f"  q={q} {lab:7s}: P(A)={PA:.4f} R_rug={Rrug:.3f} "
                  f"P(C|A)={PcA:.4f} R_comp={Rcomp:.3f} R_total={Rtot:.3f}")
    # (2) heuristica de a
    gg = g[g.aa > 0]
    w = gg.u * gg.aa
    ah = [ (1.0 / np.log(s / 2.0)) / rough_dens(b) for s, b in zip(gg.S, gg.B)]
    a_h = (w * ah).sum() / w.sum()
    a_m = (w * (gg.aa_ncL / gg.aa)).sum() / w.sum()
    print(f"  a heuristico (PNT/Mertens) = {a_h:.3f}   a medido = {a_m:.3f}   "
          f"kappa_h = {(a_h/(1-a_h))**2:.2f}   kappa medido = {(a_m/(1-a_m))**2:.2f}")
