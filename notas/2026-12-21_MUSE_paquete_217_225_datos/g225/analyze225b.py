"""Doc 225, contraste suplementario:
(1) A_noC por terciles de D (atenuacion de la serie de pares primos).
(2) Prediccion a nivel de fila de la firma de r_comp: por fila,
    P(CC)_mod = (1-a_r)^2 + a_r^2 (c * gmod_r - 1), con a_r medido,
    gmod_r = prod_{B<q<=300, q!=p} f_q(S) (factores locales de pares
    primos: q|S -> q/(q-1); q no|S -> q(q-2)/(q-1)^2), y c un escalar
    por celda que calibra el nivel: c = g_medido / media(gmod).
    La firma predicha usa solo la FORMA de gmod; se compara con la medida.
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
PR = primes_upto(300)
QS = [13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

def gmod(S, B, p):
    f = 1.0
    for q in PR:
        if q <= B or q == p: continue
        if S % q == 0: f *= q / (q - 1.0)
        else: f *= q * (q - 2.0) / (q - 1.0) ** 2
    return f

for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    g = d[(d.z == z) & (d.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    g = g[g.aa > 0].copy()
    g['a_r'] = g.aa_ncL / g.aa
    g['pm'] = g.aa * (g.aa_wlL / g.aa) ** 2
    g['w'] = g.u * g.aa
    g['gmod'] = [gmod(int(s), float(b), p) for s, b in zip(g.S, g.B)]
    WA = g.w.sum()
    a = (g.w * g.a_r).sum() / WA
    gmeas = ((g.w * (g.aa_ncB / g.aa)).sum() / WA) / a ** 2
    c = gmeas / ((g.w * g.gmod).sum() / WA)
    g['pcc_mod'] = (1 - g.a_r) ** 2 + g.a_r ** 2 * (c * g.gmod - 1)
    g['num_mod'] = g.aa * g.pcc_mod
    print(f"\n===== ({z},{p}): a={a:.3f}  g_medido={gmeas:.3f}  "
          f"media gmod={((g.w*g.gmod).sum()/WA):.3f}  c={c:.3f} =====")
    Aq_m, Aq_p = [], []
    for q in QS:
        if q == p: continue
        sel = g.B < q
        m1 = sel & (g.S % q == 0); m0 = sel & (g.S % q != 0)
        if m1.sum() < 20 or m0.sum() < 20: continue
        r1 = (g.w[m1] * g.clcl[m1]).sum() / (g.w[m1] * g.pm[m1]).sum()
        r0 = (g.w[m0] * g.clcl[m0]).sum() / (g.w[m0] * g.pm[m0]).sum()
        p1 = (g.w[m1] * g.num_mod[m1]).sum() / (g.w[m1] * g.pm[m1]).sum()
        p0 = (g.w[m0] * g.num_mod[m0]).sum() / (g.w[m0] * g.pm[m0]).sum()
        Aq_m.append((r1 / r0 - 1) * (q - 2)); Aq_p.append((p1 / p0 - 1) * (q - 2))
        print(f"  q={q:2d}: A_comp medido={(r1/r0-1)*(q-2):6.2f}   "
              f"A_comp predicho(fila)={(p1/p0-1)*(q-2):6.2f}")
    print(f"  A medio: medido={np.mean(Aq_m):.2f}  predicho(fila)={np.mean(Aq_p):.2f}")
    # (1) A_noC por terciles de D
    g['pmnc'] = g.aa * (g.aa_ncL / g.aa) ** 2
    qs = np.quantile(g.D, [1/3, 2/3])
    print("  A_noC por tercil de D:")
    for i, (lo, hi) in enumerate([(-1, qs[0]), (qs[0], qs[1]), (qs[1], 1e9)]):
        sel = (g.D > lo) & (g.D <= hi) if i else (g.D <= hi)
        gg = g[sel]
        Aq = []
        for q in QS:
            if q == p: continue
            s2 = gg.B < q
            m1 = s2 & (gg.S % q == 0); m0 = s2 & (gg.S % q != 0)
            if m1.sum() < 15 or m0.sum() < 15: continue
            r1 = (gg.w[m1] * gg.aa_ncB[m1]).sum() / (gg.w[m1] * gg.pmnc[m1]).sum()
            r0 = (gg.w[m0] * gg.aa_ncB[m0]).sum() / (gg.w[m0] * gg.pmnc[m0]).sum()
            Aq.append((r1 / r0 - 1) * (q - 2))
        aa_t = (gg.w * gg.a_r).sum() / gg.w.sum()
        print(f"    tercil {i+1}: a={aa_t:.3f}  A_noC={np.mean(Aq):.2f} (n_q={len(Aq)})")
