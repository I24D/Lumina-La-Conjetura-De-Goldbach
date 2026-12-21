"""Doc 223, analisis: validacion + descomposiciones por clase.

Parte 1 (rho_xT, unilateral): poblacion = pares gm no alineados; peso por par
w = 1/cnt_gm(N,p) (cada N pesa 1, como en g222/corr.py). Ley de covarianza
total por clase del socio:
  Cov(x3,T) = sum_c share_c * Cov_c  +  sum_c share_c*(xbar_c-xbar)(Tbar_c-Tbar)
            = WITHIN (residuo dentro de clase) + BETWEEN (efecto composicion/
              exclusion: reconstruible solo con pesos y medias por clase).
Parte 2 (gamma_33, alineado): peso por par u = 1/(N*Sfrak(N));
  gamma_33 = sum(u*x*y)/(EU2 * sum(u)); descomposicion analoga por clase de
  ambos lados (CC,CM,MC,MM): gamma = gamma_sel (medias por clase) + gamma_within.
"""
import sys
import numpy as np
import pandas as pd
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core

G = '/home/hatch/workspace/goldbach'
CLS = ['A', 'B', 'C0', 'M1', 'M2', 'M3', 'M4', 'M5', 'M6']

# ---------- VALIDACION ----------
unt = pd.read_csv(f'{G}/g223/223_un_tot.csv')
unf = pd.read_csv(f'{G}/g222/222_unfact.csv')
ux = pd.read_csv(f'{G}/g222/222_unx32.csv')
m = unt.merge(unf, on=['z', 'N', 'p'], suffixes=('_223', '_222')).merge(
    ux[['z', 'N', 'p', 'Sx32']], on=['z', 'N', 'p'])
print("VALIDACION unilateral vs g222 (max |dif|):")
for c in ['cnt_gm', 'Sx3', 'ST', 'Sx3T']:
    print(f"  {c}: {(m[c+'_223']-m[c+'_222']).abs().max():.3e}")
print(f"  filas comparadas: {len(m)} (esperadas 362775)")

alt = pd.read_csv(f'{G}/g223/223_al_tot.csv')
a33 = pd.read_csv(f'{G}/g222/222_a33.csv')
ma = alt.merge(a33, on=['z', 'N', 'p'])
print("VALIDACION alineado vs 222_a33 (max |dif|):")
print(f"  cnt_gm: {(ma.cnt_gm_x-ma.cnt_gm_y).abs().max()}")
print(f"  Sx3y3-(a33-b33): {(ma.Sx3y3-(ma.a33-ma.b33)).abs().max():.3e}")
print(f"  filas: {len(ma)} (esperadas 21241)")

def corr_stats(df, z, p):
    g = df[(df.z == z) & (df.p == p)]
    g = g[g.cnt_gm > 0]
    ex = (g.Sx3 / g.cnt_gm).mean(); eT = (g.ST / g.cnt_gm).mean()
    exT = (g.Sx3T / g.cnt_gm).mean()
    vx = (g.Sx32 / g.cnt_gm).mean() - ex ** 2
    vT = (g.ST2 / g.cnt_gm).mean() - eT ** 2 if 'ST2' in g else None
    return ex, eT, exT, np.sqrt(vx), (np.sqrt(vT) if vT is not None else np.nan)

unf2 = unf.merge(ux, on=['z', 'N', 'p', 'cnt_gm', 'Sx3'])
print("\ncorr stats (5,13) desde totales 223 (ST2 de g222 para sigma_T):")
ex, eT, exT, sx, _ = corr_stats(unt.merge(unf[['z', 'N', 'p', 'ST2']], on=['z', 'N', 'p']), 5, 13)
g = unf2[(unf2.z == 5) & (unf2.p == 13)]; g = g[g.cnt_gm > 0]
sT = np.sqrt((g.ST2 / g.cnt_gm).mean() - eT ** 2)
rho = (exT - ex * eT) / (sx * sT)
print(f"  e_x3={ex:+.3f} e_T={eT:+.3f} e_xT={exT:+.3f} sig_x={sx:.3f} sig_T={sT:.3f} rho={rho:+.3f} share_cov={1-ex*eT/exT:.3f}")
print("  (doc 222: +0.788, -0.119, -0.495, 2.145, 1.723, -0.109, 0.811)")

# momentos (z,p) de g222
mom = pd.read_csv(f'{G}/g222/222_momentos.csv')
def moments(z, p):
    g = mom[(mom.z == z) & (mom.p == p)]
    c = g.cnt.sum()
    return g.S_rhoUdp.sum() / c, g.S_rhoUdp2.sum() / c

# gamma_33 via formula de assembly con totales 223
al221 = pd.read_csv(f'{G}/g221/221_datos.csv')[['z', 'N', 'p', 'Sfrak']]
altm = alt.merge(al221, on=['z', 'N', 'p'])
def gamma33(df, z, p):
    g = df[(df.z == z) & (df.p == p)]
    EU, EU2 = moments(z, p)
    S33 = (g.Sx3y3 / (g.N * g.Sfrak)).mean()
    pred = (g.cnt_gm * EU2 / (g.N * g.Sfrak)).mean()
    return S33 / pred, EU ** 2 / EU2, EU, EU2
g33, g33i, EU, EU2 = gamma33(altm, 5, 13)
print(f"\ngamma_33 (5,13) diseno desde 223: {g33:.3f} (doc 222: 0.167); indep: {g33i:.3f} (doc: 0.114)")

# ---------- PARTE 1: descomposicion de rho_xT ----------
unc = pd.read_csv(f'{G}/g223/223_un_class.csv')
tot = unt.set_index(['z', 'N', 'p'])

def decomp_un(z, p, verbose=False):
    g = unc[(unc.z == z) & (unc.p == p)]
    rows = []
    NN = 0; Cov = None
    # globales con peso 1/cnt
    gt = unt[(unt.z == z) & (unt.p == p)]; gt = gt[gt.cnt_gm > 0]
    NN = len(gt)
    ex = (gt.Sx3 / gt.cnt_gm).mean(); eT = (gt.ST / gt.cnt_gm).mean()
    exT = (gt.Sx3T / gt.cnt_gm).mean()
    Cov = exT - ex * eT
    sx = np.sqrt((gt.Sx32 / gt.cnt_gm).mean() - ex ** 2)
    bet = 0.0; wth = 0.0
    for c in CLS:
        gc = g[g.cls == c]
        if len(gc) == 0:
            continue
        cntN = gc.set_index('N').cnt
        denom = gt.set_index('N').cnt_gm
        w = (cntN / denom.reindex(cntN.index)).sum()          # peso total (en unidades de N)
        share = w / NN
        xc = ((gc.Sx3 / denom.reindex(gc.N.values).values)).sum() / w
        Tc = ((gc.ST / denom.reindex(gc.N.values).values)).sum() / w
        xTc = ((gc.Sx3T / denom.reindex(gc.N.values).values)).sum() / w
        covc = xTc - xc * Tc
        b_c = share * (xc - ex) * (Tc - eT)
        w_c = share * covc
        bet += b_c; wth += w_c
        rawshare = gc.cnt.sum() / gt.cnt_gm.sum()
        rows.append((c, rawshare, share, xc, Tc, covc, b_c, w_c))
    if verbose:
        print(f"\n== DESCOMPOSICION rho_xT  z={z} p={p} (diseno) ==")
        print(f"  N(N)={NN}  e_x3={ex:+.3f} e_T={eT:+.3f} Cov={Cov:+.4f}")
        print(f"  {'clase':>5} {'peso_pares':>10} {'peso_w':>7} {'xbar_c':>8} {'Tbar_c':>8} {'Cov_c':>8} {'between':>9} {'within':>9}")
        for c, rs, sh, xc, Tc, covc, b_c, w_c in rows:
            print(f"  {c:>5} {rs:>10.4f} {sh:>7.4f} {xc:>+8.3f} {Tc:>+8.3f} {covc:>+8.3f} {b_c:>+9.4f} {w_c:>+9.4f}")
        print(f"  TOTAL: between={bet:+.4f} ({bet/Cov*100:.1f}%)  within={wth:+.4f} ({wth/Cov*100:.1f}%)  suma={bet+wth:+.4f} vs Cov={Cov:+.4f}")
        print(f"  rho={Cov/(sx*sT_g(z,p)):+.3f}  rho_between={bet/(sx*sT_g(z,p)):+.3f}  rho_within={wth/(sx*sT_g(z,p)):+.3f}")
    return Cov, bet, wth, sx

def sT_g(z, p):
    g = unf2[(unf2.z == z) & (unf2.p == p)]; g = g[g.cnt_gm > 0]
    eT = (g.ST / g.cnt_gm).mean()
    return np.sqrt((g.ST2 / g.cnt_gm).mean() - eT ** 2)

decomp_un(5, 13, verbose=True)
print("\nResumen todas las celdas (unilateral): Cov, %between, %within")
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z: continue
        Cov, bet, wth, sx = decomp_un(z, p)
        print(f"  z={z} p={p:>2}: Cov={Cov:+.4f} between={bet/Cov*100:6.1f}% within={wth/Cov*100:6.1f}%")

# contribuciones por clase a U~_3 normalizado (5,13)
print("\nContribucion por clase a U~_3 = media_N[Sx3T/(N*Sfrak)] (5,13):")
un221 = pd.read_csv(f'{G}/g221/221_unalineado.csv')[['z', 'N', 'p', 'Sfrak']]
uncm = unc.merge(un221, on=['z', 'N', 'p'])
g = uncm[(uncm.z == 5) & (uncm.p == 13)]
totU = 0.0
for c in CLS:
    gc = g[g.cls == c]
    v = (gc.Sx3T / (gc.N * gc.Sfrak)).groupby(gc.N).sum()
    full = v.reindex(sorted(un221[(un221.z == 5) & (un221.p == 13)].N.unique()), fill_value=0.0)
    totU += full.mean()
    print(f"  {c:>3}: {full.mean():+.5f}")
print(f"  suma clases: {totU:+.5f}")

# ---------- split por estado del lado n (5,13) ----------
ns = pd.read_csv(f'{G}/g223/223_un_nstate.csv')
g = ns[(ns.z == 5) & (ns.p == 13)]
print("\nSplit por estado del lado n (5,13), pares brutos:")
for ncl in (1, 0):
    gg = g[g.n_clasificado == ncl]
    tt = gg.cnt.sum()
    print(f"  lado n {'CLASIFICADO' if ncl else 'no clasificado'}: pares={tt}")
    for grp in ['AB', 'C0', 'M']:
        ggg = gg[gg.grp == grp]
        print(f"    socio {grp:>3}: {ggg.cnt.sum():>8} ({ggg.cnt.sum()/tt*100:5.1f}%)  xbar3={ggg.Sx3.sum()/max(ggg.cnt.sum(),1):+.3f}")

# ---------- PARTE 2: descomposicion de gamma_33 ----------
alc = pd.read_csv(f'{G}/g223/223_al_class.csv')
alc = alc.merge(al221.rename(columns={'Sfrak': 'Sf'}), on=['z', 'N', 'p'])
def decomp_al(z, p, verbose=False):
    g = alc[(alc.z == z) & (alc.p == p)]
    EU, EU2 = moments(z, p)
    # peso por par u_pair = 1/(N*Sf); las sumas del CSV ya agregan por (N,clase)
    tot_u = 0.0; num = 0.0; num_sel = 0.0; num_with = 0.0; out = []
    for cp in ['CC', 'CM', 'MC', 'MM']:
        gc = g[g.cp == cp]
        if len(gc) == 0: continue
        wN = 1.0 / (gc.N * gc.Sf)          # peso de cada par en ese N (todos igual)
        Wc = (wN * gc.cnt).sum()
        xc = (wN * gc.Sx3).sum() / Wc
        yc = (wN * gc.Sy3).sum() / Wc
        xyc = (wN * gc.Sx3y3).sum() / Wc
        covc = xyc - xc * yc
        tot_u += Wc; num += Wc * xyc; num_sel += Wc * xc * yc; num_with += Wc * covc
        out.append((cp, gc.cnt.sum(), Wc, xc, yc, xyc, covc))
    gam = num / (EU2 * tot_u); gsel = num_sel / (EU2 * tot_u); gwith = num_with / (EU2 * tot_u)
    if verbose:
        print(f"\n== DESCOMPOSICION gamma_33  z={z} p={p} (diseno) ==")
        print(f"  EU={EU:+.3f} EU2={EU2:.3f} gamma_indep={EU**2/EU2:.3f}")
        print(f"  {'clase':>4} {'pares':>8} {'peso_u':>8} {'xbar':>8} {'ybar':>8} {'E[xy]':>8} {'Cov_c':>8}")
        for cp, cntc, Wc, xc, yc, xyc, covc in out:
            print(f"  {cp:>4} {cntc:>8} {Wc:>8.4f} {xc:>+8.3f} {yc:>+8.3f} {xyc:>+8.3f} {covc:>+8.3f}")
        print(f"  gamma_33={gam:.3f} = gamma_sel {gsel:.3f} + gamma_within {gwith:.3f}")
        exc = gam - EU ** 2 / EU2
        print(f"  exceso sobre independencia: {exc:+.3f}; via seleccion (medias/pesos): {gsel-EU**2/EU2:+.3f}; via covarianza dentro de clase: {gwith:+.3f}")
    return gam, gsel, gwith, EU ** 2 / EU2

decomp_al(5, 13, verbose=True)
print("\nResumen alineado todas las celdas: gamma, gamma_sel, gamma_within, gamma_indep")
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z: continue
        gam, gsel, gwith, gi = decomp_al(z, p)
        print(f"  z={z} p={p:>2}: gamma={gam:.3f} sel={gsel:.3f} within={gwith:+.3f} indep={gi:.3f}")
