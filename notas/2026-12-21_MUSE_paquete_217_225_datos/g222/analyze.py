"""Doc 222, paso 2: contrastes y factorizaciones.
- a33 - b33 vs S_33 (g221); Sx3T vs U~_3 (desde v's).
- Test de factorizacion de U~_3: media_N[ Sx3T ] vs media_N[ cnt_gm * x3bar * Tbar ]
  (medias por par sobre el estrato generico mixto no alineado).
- Momentos sobre n' por (z,p): E[rho*U_{D/p}], E[rho*U_{D/p}^2], E[rho|U|],
  E[rho*M_D], E[rho*U_D], E[rho*W^2] (agregados sobre bloques D, peso cnt).
- gamma_33(p) = [S_33/cnt_gm alineado] / E[(rho U_{D/p})^2].
- phi_3^A vs a33; phi~_3^A vs vA_4 (masa pura unilateral).
"""
import numpy as np
import pandas as pd
from math import log

G = '/home/hatch/workspace/goldbach'
al = pd.read_csv(f'{G}/g221/221_datos.csv')
un = pd.read_csv(f'{G}/g221/221_unalineado.csv')
a33 = pd.read_csv(f'{G}/g222/222_a33.csv')
unf = pd.read_csv(f'{G}/g222/222_unfact.csv')
mom = pd.read_csv(f'{G}/g222/222_momentos.csv')

def M(df, z, p, col, norm=True):
    g = df[(df.z == z) & (df.p == p)]
    if norm:
        return (g[col] / (g.N * g.Sfrak)).mean()
    return g[col].mean()

# --- contraste a33-b33 vs S_33 ---
mg = a33.merge(al[['z', 'N', 'p', 'S_33']], on=['z', 'N', 'p'])
dif = (mg.a33 - mg.b33) - mg.S_33
print(f"[X1] a33-b33 vs S_33 (g221): max|dif| = {dif.abs().max():.3e} sobre {len(mg)} filas")
mg2 = unf.merge(un[['z', 'N', 'p', 'vA_4', 'vB_4']], on=['z', 'N', 'p'])
dif2 = mg2.Sx3T - (mg2.vA_4 - mg2.vB_4)
print(f"[X2] Sx3T vs U~_3=vA_4-vB_4 (g221): max|dif| = {dif2.abs().max():.3e} sobre {len(mg2)} filas")

# --- momentos por (z,p) ---
print("\nMomentos sobre n' (agregado por bloques D, peso=apariciones):")
print(f"{'z':>3} {'p':>3} {'E[rhoU]':>9} {'E[rhoU^2]':>10} {'E[rho|U|]':>10} {'E[rhoMD]':>9} {'E[rhoUD]':>9} {'E[rhoW2]':>9} {'cnt(M)':>8}")
momz = {}
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        g = mom[(mom.z == z) & (mom.p == p)]
        c = g.cnt.sum()
        momz[(z, p)] = dict(
            EU=(g.S_rhoUdp.sum() / c), EU2=(g.S_rhoUdp2.sum() / c),
            EAU=(g.S_rhoAbsUdp.sum() / c), EM=(g.S_rhoMD.sum() / c),
            EUD=(g.S_rhoUD.sum() / c), EW2=(g.S_rhoW2.sum() / c), cnt=c)
        m = momz[(z, p)]
        print(f"{z:>3} {p:>3} {m['EU']:>+9.4f} {m['EU2']:>10.3f} {m['EAU']:>10.3f} {m['EM']:>+9.4f} {m['EUD']:>+9.4f} {m['EW2']:>9.3f} {c/1e6:>8.2f}")

# --- factorizacion de U~_3 ---
print("\nFactorizacion U~_3 (no alineado): U~_3 real vs cnt*x3bar*Tbar (medias /(N*Sfrak)):")
print(f"{'z':>3} {'p':>3} {'U~3 real':>9} {'factoriz':>9} {'razon':>7} {'corr resid':>10}")
unf2 = unf.merge(un[['z', 'N', 'p', 'Sfrak']], on=['z', 'N', 'p'])
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        g = unf2[(unf2.z == z) & (unf2.p == p)]
        nrm = g.N * g.Sfrak
        real = (g.Sx3T / nrm).mean()
        with np.errstate(divide='ignore', invalid='ignore'):
            pred = (g.cnt_gm * (g.Sx3 / g.cnt_gm.replace(0, np.nan)) * (g.ST / g.cnt_gm.replace(0, np.nan)) / nrm)
        pred = pred.replace([np.inf, -np.inf], np.nan).dropna()
        print(f"{z:>3} {p:>3} {real:>+9.4f} {pred.mean():>+9.4f} {real/pred.mean():>7.3f}")

# --- gamma_33 y la pieza alineada ---
print("\ngamma_33 = (S_33/cnt_gm) / E[(rho U_{D/p})^2];  densidades alineadas:")
alg = a33.merge(al[['z', 'N', 'p', 'Sfrak', 'S_33', 'phiA_3', 'phiB_3']], on=['z', 'N', 'p'])
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        g = alg[(alg.z == z) & (alg.p == p)]
        nrm = g.N * g.Sfrak
        s33 = (g.S_33 / nrm).mean()
        a33m = (g.a33 / nrm).mean(); b33m = (g.b33 / nrm).mean()
        cntm = (g.cnt_gm / g.N).mean()  # pares genericos mixtos por unidad de N
        prod_medio = (g.S_33 / g.cnt_gm.replace(0, np.nan)).replace([np.inf, -np.inf], np.nan).dropna().mean()
        gam = prod_medio / momz[(z, p)]['EU2']
        phiA3 = (g.phiA_3 / nrm).mean(); phiB3 = (g.phiB_3 / nrm).mean()
        print(f"z={z} p={p:2d}: S33={s33:+.4f} a33={a33m:+.4f} b33={b33m:+.4f} cnt/N={cntm:.4f} "
              f"E[x3y3|par]={prod_medio:+.3f} gamma33={gam:+.3f} | phiA3={phiA3:+.4f} (a33: x{phiA3/a33m:.2f}) phiB3={phiB3:+.4f} (b33: x{phiB3/b33m if b33m!=0 else float('nan'):.2f})")

# --- unilateral puro vs Shapley ---
print("\nUnilateral termino 3: phi~_3^A (Shapley) vs vA_4 (masa pura x3*T):")
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        pA = M(un, z, p, 'phiA_3'); vA = M(un, z, p, 'vA_4')
        pB = M(un, z, p, 'phiB_3'); vB = M(un, z, p, 'vB_4')
        print(f"z={z} p={p:2d}: phiA~={pA:+.4f} vA4={vA:+.4f} (x{pA/vA if vA!=0 else float('nan'):.2f}) | phiB~={pB:+.4f} vB4={vB:+.4f} (x{pB/vB if vB!=0 else float('nan'):.2f})")
