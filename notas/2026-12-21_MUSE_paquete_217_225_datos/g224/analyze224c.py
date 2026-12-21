"""Doc 224, control del efecto de primos inactivos: ratios q|S con marginales
de bloque (en vez de por fila), primos placebo (29..47) y estratificacion
por terciles de D y de C_full. Etapa A, celdas (11,13) y (5,13)."""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
pr = pd.read_csv(f'{G}/g224/224_pairs2.csv')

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

for (z, p) in [(11, 13), (5, 13)]:
    g = pr[(pr.z == z) & (pr.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    g['w'] = g.u * g.cntA
    # marginal de bloque (z,p,D) etapa A
    agg = g.groupby('D')[['wlL_A', 'cntA']].sum()
    g['piA'] = g.D.map(agg.wlL_A / agg.cntA)
    g['pm_blk'] = g.cntA * g.piA ** 2
    g['pm_row'] = g.cntA * (g.wlL_A / g.cntA) ** 2
    g['B'] = np.maximum(z, g.D / p)
    g['Cf'] = [crt_factor(int(s), float(b)) for s, b in zip(g.S, g.B)]
    print(f"\n===== (z={z},p={p}) etapa A =====")
    for q in [13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        m1 = g.S % q == 0; m0 = ~m1
        if m1.sum() < 20: continue
        out = []
        for pm in ['pm_row', 'pm_blk']:
            r1 = (g.w[m1] * g.wlwl_A[m1]).sum() / (g.w[m1] * g[pm][m1]).sum()
            r0 = (g.w[m0] * g.wlwl_A[m0]).sum() / (g.w[m0] * g[pm][m0]).sum()
            out.append(f"{pm}: {r1/r0:.3f}")
        print(f"  q={q:2d} (n1={int(m1.sum())}): " + "   ".join(out))
    # estratificacion por terciles de D para q=17 y q=29
    qs = np.quantile(g.D, [1/3, 2/3])
    for q in [17, 29]:
        print(f"  -- q={q} por tercil de D (marginales de bloque):")
        for i, (lo, hi) in enumerate([(-1, qs[0]), (qs[0], qs[1]), (qs[1], 1e9)]):
            sel = (g.D > lo) & (g.D <= hi) if i else (g.D <= hi)
            gg = g[sel]; m1 = gg.S % q == 0
            if m1.sum() < 15 or (~m1).sum() < 15: continue
            r1 = (gg.w[m1] * gg.wlwl_A[m1]).sum() / (gg.w[m1] * gg.pm_blk[m1]).sum()
            r0 = (gg.w[~m1] * gg.wlwl_A[~m1]).sum() / (gg.w[~m1] * gg.pm_blk[~m1]).sum()
            print(f"     tercil {i+1}: cociente={r1/r0:.3f} (n1={int(m1.sum())})")
    # estratificacion por terciles de C_full para q=17
    qc = np.quantile(g.Cf, [1/3, 2/3])
    print("  -- q=17 por tercil de C_full (marginales de bloque):")
    for i, (lo, hi) in enumerate([(-1e9, qc[0]), (qc[0], qc[1]), (qc[1], 1e9)]):
        sel = (g.Cf > lo) & (g.Cf <= hi) if i else (g.Cf <= hi)
        gg = g[sel]; m1 = gg.S % 17 == 0
        if m1.sum() < 15 or (~m1).sum() < 15: continue
        r1 = (gg.w[m1] * gg.wlwl_A[m1]).sum() / (gg.w[m1] * gg.pm_blk[m1]).sum()
        r0 = (gg.w[~m1] * gg.wlwl_A[~m1]).sum() / (gg.w[~m1] * gg.pm_blk[~m1]).sum()
        print(f"     tercil {i+1}: cociente={r1/r0:.3f} (n1={int(m1.sum())})")
