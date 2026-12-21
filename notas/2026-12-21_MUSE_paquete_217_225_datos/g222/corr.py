"""Doc 222, paso 4: estadistica por par de la correlacion unilateral.
Por (z,p): e_x = media_N[Sx3/cnt], e_T = media_N[ST/cnt], e_xT = media_N[Sx3T/cnt],
var_x, var_T (diseno: con Sx32 y ST2), rho = Cov/(sigma_x sigma_T),
share_corr = 1 - e_x*e_T/e_xT (fraccion de U~_3 que es covarianza).
"""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
un = pd.read_csv(f'{G}/g221/221_unalineado.csv')[['z', 'N', 'p']]
unf = pd.read_csv(f'{G}/g222/222_unfact.csv')
ux = pd.read_csv(f'{G}/g222/222_unx32.csv')
d = unf.merge(ux.drop(columns=['cnt_gm', 'Sx3']), on=['z', 'N', 'p'])
print("DISENO [2000,5e4], estrato generico mixto no alineado, estadistica por par:")
print(f"{'z':>3} {'p':>3} {'e_x3':>8} {'e_T':>8} {'e_xT':>9} {'sig_x':>7} {'sig_T':>7} {'rho':>7} {'share_cov':>9}")
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        g = d[(d.z == z) & (d.p == p)]
        g = g[g.cnt_gm > 0]
        ex = (g.Sx3 / g.cnt_gm).mean(); eT = (g.ST / g.cnt_gm).mean()
        exT = (g.Sx3T / g.cnt_gm).mean()
        vx = (g.Sx32 / g.cnt_gm).mean() - ex ** 2
        vT = (g.ST2 / g.cnt_gm).mean() - eT ** 2
        rho = (exT - ex * eT) / np.sqrt(vx * vT)
        print(f"{z:>3} {p:>3} {ex:>+8.3f} {eT:>+8.3f} {exT:>+9.3f} {np.sqrt(vx):>7.3f} {np.sqrt(vT):>7.3f} {rho:>+7.3f} {1-ex*eT/exT:>9.3f}")

ub = pd.read_csv(f'{G}/g222/222_big_un.csv')
print("\nGRANDE [1e5,2e5] (sin sigmas; share_cov y medias por par):")
print(f"{'z':>3} {'p':>3} {'e_x3':>8} {'e_T':>8} {'e_xT':>9} {'share_cov':>9}")
for z, p in [(5, 7), (5, 13), (11, 13)]:
    g = ub[(ub.z == z) & (ub.p == p)]
    g = g[g.cnt_gm > 0]
    ex = (g.Sx3 / g.cnt_gm).mean(); eT = (g.ST / g.cnt_gm).mean()
    exT = (g.Sx3T / g.cnt_gm).mean()
    print(f"{z:>3} {p:>3} {ex:>+8.3f} {eT:>+8.3f} {exT:>+9.3f} {1-ex*eT/exT:>9.3f}")
