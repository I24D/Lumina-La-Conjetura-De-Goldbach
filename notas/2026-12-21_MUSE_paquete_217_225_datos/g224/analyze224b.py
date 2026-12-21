"""Doc 224, analisis corregido:
(1) Escaleras con el modelo de tamano estimado en su propia poblacion:
    etapa A (g_app) y etapa C (g_C). Descomposicion del enriquecimiento.
(2) Firma CRT por primo con residuos del modelo de marginales por etapa
    (sin g^): r(N,p) = wlwl/(cnt * (wlL/cnt)^2), agregado como razon de sumas
    con pesos u*cnt_etapa, separado por q|S / q no|S y por canal activo
    (q <= max(z, D/p)) / inactivo. Prediccion canal activo: (q-1)/(q-2).
(3) Media de C(S) con pesos de cada etapa contra R de la etapa.
"""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
pr = pd.read_csv(f'{G}/g224/224_pairs2.csv')
pr1 = pd.read_csv(f'{G}/g224/224_pairs.csv')
app223 = pd.read_csv(f'{G}/g223/223_app_cell.csv')

# contraste pares2 vs pares (conteos por etapa deben coincidir)
m = pr.merge(pr1, on=['z', 'N', 'p'], suffixes=('2', '1'))
for c in ['cntA', 'wlL_A', 'wlwl_A', 'cntB', 'wlL_B', 'wlwl_B', 'cntC', 'wlL_C', 'wlwl_C']:
    assert (m[f'{c}2'] == m[f'{c}1']).all(), c
print("contraste pares2 vs pares: conteos por etapa identicos en las 7.123 filas")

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
        if q == 2:
            f *= 2.0 if S % 2 == 0 else 0.5
        elif S % q == 0:
            f *= 1.0 / (1 - 1.0 / q)
        else:
            f *= (1 - 2.0 / q) / (1 - 1.0 / q) ** 2
    return f

print("\n=== (1) Escaleras corregidas (pesos u) ===")
for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    a223 = app223[(app223.z == z) & (app223.p == p)]
    Papp = a223[a223.cell == 'WL'].cnt.sum() / a223.cnt.sum()
    M0 = Papp ** 2
    g = pr[(pr.z == z) & (pr.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    out = {}
    for st, prd in [('A', 'predA'), ('C', 'predC')]:
        w = (g.u * g[f'cnt{st}']).sum()
        P1 = (g.u * g[f'wlL_{st}']).sum() / w
        P2 = (g.u * g[f'wlwl_{st}']).sum() / w
        Pt = (g.u * g[prd]).sum() / w
        out[st] = (P1, P2, Pt)
        print(f"({z},{p}) etapa {st}: P(WL)={P1:.4f} P(WL,WL)={P2:.4f} P_tam={Pt:.4f} "
              f"R={P2/P1**2:.3f} f_tam={Pt/P1**2:.3f} f_res={P2/Pt:.3f}")
    P1C, P2C, PtC = out['C']
    print(f"   DESCOMPOSICION (etapa C): enriquecimiento {P2C/M0:.3f} = "
          f"f_marg {P1C**2/M0:.3f} x f_tam {PtC/P1C**2:.3f} x f_res {P2C/PtC:.3f}")

print("\n=== (2) Firma CRT por primo (residuo de marginales, razon de sumas) ===")
for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    g = pr[(pr.z == z) & (pr.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    g['B'] = np.maximum(z, g.D / p)
    print(f"\n-- (z={z},p={p}) --")
    for st in ['A', 'C']:
        cnt = g[f'cnt{st}']; wl = g[f'wlL_{st}']; ww = g[f'wlwl_{st}']
        g[f'pm_{st}'] = cnt * (wl / cnt) ** 2
        g[f'w_{st}'] = g.u * cnt
    for q in [3, 5, 7, 11, 13, 17, 19, 23]:
        if q == 2: continue
        for st in ['A', 'C']:
            pm = g[f'pm_{st}']; w = g[f'w_{st}']; ww = g[f'wlwl_{st}']
            for act, lab in [(True, 'activo'), (False, 'inact.')]:
                sel = (g.B >= q) if act else (g.B < q)
                m1 = sel & (g.S % q == 0); m0 = sel & (g.S % q != 0)
                if m1.sum() < 25 or m0.sum() < 25: continue
                r1 = (w[m1] * ww[m1]).sum() / (w[m1] * pm[m1]).sum()
                r0 = (w[m0] * ww[m0]).sum() / (w[m0] * pm[m0]).sum()
                pred = (q - 1.0) / (q - 2.0) if act else 1.0
                print(f"   q={q:2d} etapa {st} {lab}: r(q|S)={r1:.3f} r(q no|S)={r0:.3f} "
                      f"cociente={r1/r0:.3f} (pred {pred:.3f})  n1={int(m1.sum())} n0={int(m0.sum())}")

print("\n=== (3) Media de C(S) contra R por etapa ===")
for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    g = pr[(pr.z == z) & (pr.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    g['B'] = np.maximum(z, g.D / p)
    g['Cf'] = [crt_factor(int(s), float(b)) for s, b in zip(g.S, g.B)]
    g['Cz'] = [crt_factor(int(s), float(z)) for s in g.S]
    for st in ['A', 'C']:
        w = g.u * g[f'cnt{st}']
        cnt = g[f'cnt{st}']; wl = g[f'wlL_{st}']; ww = g[f'wlwl_{st}']
        R = ((g.u * ww).sum() / (g.u * cnt).sum()) / (((g.u * wl).sum() / (g.u * cnt).sum()) ** 2)
        mCf = (w * g.Cf).sum() / w.sum(); mCz = (w * g.Cz).sum() / w.sum()
        print(f"({z},{p}) etapa {st}: R={R:.3f}   media C_full={mCf:.3f}   media C_z={mCz:.3f}")
