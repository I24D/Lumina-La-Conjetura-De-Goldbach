"""Doc 224, numeros finales para el documento:
- transiciones de etapa en conteos wlwl (crudos y con peso u);
- ajuste de la cola de primos grandes: A_q = (cociente-1)*(q-2) para q inactivo, q != p;
- R por etapa y medias C con pesos de etapa (reimpresion compacta);
- atenuacion gm sobre R y fraccion de pares WLWL de la etapa B que el filtro gm retira.
"""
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

for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    g = pr[(pr.z == z) & (pr.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    g['B'] = np.maximum(z, g.D / p)
    g['Cf'] = [crt_factor(int(s), float(b)) for s, b in zip(g.S, g.B)]
    print(f"\n===== (z={z},p={p}) =====")
    Rs = {}
    for st in 'ABC':
        w = (g.u * g[f'cnt{st}']).sum()
        P1 = (g.u * g[f'wlL_{st}']).sum() / w
        P2 = (g.u * g[f'wlwl_{st}']).sum() / w
        Rs[st] = P2 / P1 ** 2
        mC = (g.u * g[f'cnt{st}'] * g.Cf).sum() / w
        print(f"  etapa {st}: R={Rs[st]:.3f}  media C_full (pesos etapa)={mC:.3f}  "
              f"wlwl crudo={int(g[f'wlwl_{st}'].sum())}  cnt crudo={int(g[f'cnt{st}'].sum())}")
    print(f"  atenuacion gm sobre R: R_C/R_B = {Rs['C']/Rs['B']:.3f}; gen: R_B/R_A = {Rs['B']/Rs['A']:.3f}")
    print(f"  pares WLWL retirados por gm (crudo): {int(g.wlwl_B.sum() - g.wlwl_C.sum())} de {int(g.wlwl_B.sum())}"
          f" = {100*(1 - g.wlwl_C.sum()/g.wlwl_B.sum()):.1f}%  (pares totales B->C: {100*(1-g.cntC.sum()/g.cntB.sum()):.1f}%)")
    # cola de primos inactivos, etapa A, q != p
    g['wA'] = g.u * g.cntA
    g['pmA'] = g.cntA * (g.wlL_A / g.cntA) ** 2
    Aq = []
    for q in [13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        if q == p: continue
        m1 = g.S % q == 0
        if m1.sum() < 20: continue
        r1 = (g.wA[m1] * g.wlwl_A[m1]).sum() / (g.wA[m1] * g.pmA[m1]).sum()
        r0 = (g.wA[~m1] * g.wlwl_A[~m1]).sum() / (g.wA[~m1] * g.pmA[~m1]).sum()
        Aq.append((q, r1 / r0, (r1 / r0 - 1) * (q - 2)))
    print("  cola inactiva etapa A: " + "  ".join(f"q={q}: coc={r:.3f} A_q={a:.1f}" for q, r, a in Aq))
    if Aq:
        print(f"  A medio (q inactivo, q!=p): {np.mean([a for _, _, a in Aq]):.2f}")
