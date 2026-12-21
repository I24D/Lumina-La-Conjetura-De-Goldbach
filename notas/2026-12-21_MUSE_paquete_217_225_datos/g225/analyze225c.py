"""Doc 225, contraste final: el modelo de fila (a_r medido, gmod = producto
CRT ideal de factores locales de pares primos, escalar de nivel c) aplicado
a la firma de noC,noC. Si reproduce A_noC medido (0,52/0,86/0,78), la
atenuacion aparente de la serie de pares primos es agregacion del diseno
(pesos u y mezcla de filas), no un factor ausente."""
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

DOC_NC = {(5, 13): 0.52, (5, 7): 0.86, (11, 13): 0.78}
for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    g = d[(d.z == z) & (d.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    g = g[g.aa > 0].copy()
    g['a_r'] = g.aa_ncL / g.aa
    g['pmnc'] = g.aa * (g.aa_ncL / g.aa) ** 2
    g['w'] = g.u * g.aa
    g['gmod'] = [gmod(int(s), float(b), p) for s, b in zip(g.S, g.B)]
    WA = g.w.sum()
    a = (g.w * g.a_r).sum() / WA
    gmeas = ((g.w * (g.aa_ncB / g.aa)).sum() / WA) / a ** 2
    c = gmeas / ((g.w * g.gmod).sum() / WA)
    g['numnc_mod'] = g.aa * g.a_r ** 2 * c * g.gmod
    Aq_m, Aq_p = [], []
    det = []
    for q in QS:
        if q == p: continue
        sel = g.B < q
        m1 = sel & (g.S % q == 0); m0 = sel & (g.S % q != 0)
        if m1.sum() < 20 or m0.sum() < 20: continue
        r1 = (g.w[m1] * g.aa_ncB[m1]).sum() / (g.w[m1] * g.pmnc[m1]).sum()
        r0 = (g.w[m0] * g.aa_ncB[m0]).sum() / (g.w[m0] * g.pmnc[m0]).sum()
        p1 = (g.w[m1] * g.numnc_mod[m1]).sum() / (g.w[m1] * g.pmnc[m1]).sum()
        p0 = (g.w[m0] * g.numnc_mod[m0]).sum() / (g.w[m0] * g.pmnc[m0]).sum()
        Aq_m.append((r1 / r0 - 1) * (q - 2)); Aq_p.append((p1 / p0 - 1) * (q - 2))
        det.append(f"q={q}:{(r1/r0-1)*(q-2):.2f}/{(p1/p0-1)*(q-2):.2f}")
    print(f"({z},{p}): A_noC medido={np.mean(Aq_m):.2f} (doc225 analisis: "
          f"{DOC_NC[(z, p)]})  A_noC predicho(modelo fila)={np.mean(Aq_p):.2f}")
    print("   medido/predicho por q: " + "  ".join(det))
