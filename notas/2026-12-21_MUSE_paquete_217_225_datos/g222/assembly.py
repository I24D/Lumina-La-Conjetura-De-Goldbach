"""Doc 222, paso 3: ensamblaje de las constantes.
Para cada (z,p) y escala (diseno [2000,5e4] / grande [1e5,2e5]):
  contrib_3^d = S33 + S31 + S32 - 2*U~_3            [esqueleto T]
con factorizaciones:
  S33  = pred33 * gamma33,  pred33 = media_N[ cnt_gm * E[(rho U_{D/p})^2] / (N*Sfrak) ]
  S3j  = pred3j * gamma3j,  pred3j = media_N[ cnt_gm * x3bar * xjbar / (N*Sfrak) ]  (medias gm)
  U~_3 = predfact * R_U,    predfact = media_N[ cnt_gm * x3bar * Tbar / (N*Sfrak) ]  (no alineado)
  contrib_3^A = 2*tau~_A*vA_4 - tau_A*a33,  tau_A = phi_3^A/a33, tau~_A = phi~_3^A/vA_4
  kappa_d_teo = kappa_3 + (contrib_1 + contrib_2 + res + D00 medidos)*(p-1)/log p
Momentos E[(rho U)^2] etc.: de los CSV de momentos (apariciones), por (z,p)
agregando bloques D con peso cnt; en la escala grande, momentos propios.
"""
import numpy as np
import pandas as pd
from math import log

G = '/home/hatch/workspace/goldbach'

def load_design():
    al = pd.read_csv(f'{G}/g221/221_datos.csv')
    un = pd.read_csv(f'{G}/g221/221_unalineado.csv')
    a33 = pd.read_csv(f'{G}/g222/222_a33.csv')
    unf = pd.read_csv(f'{G}/g222/222_unfact.csv')
    gmm = pd.read_csv(f'{G}/g222/222_gmmeans.csv')
    mom = pd.read_csv(f'{G}/g222/222_momentos.csv')
    al = al.merge(a33, on=['z', 'N', 'p'])
    al = al.merge(gmm, on=['z', 'N', 'p'], suffixes=('', '_gm'))
    un = un.merge(unf, on=['z', 'N', 'p'], suffixes=('', '_f'))
    return al, un, mom

def load_big():
    al = pd.read_csv(f'{G}/g222/222_big_al.csv')
    un = pd.read_csv(f'{G}/g222/222_big_un.csv')
    mom = pd.read_csv(f'{G}/g222/222_big_mom.csv')
    return al, un, mom

def moments(mom, z, p):
    g = mom[(mom.z == z) & (mom.p == p)]
    c = g.cnt.sum()
    return dict(EU=g.S_rhoUdp.sum() / c, EU2=g.S_rhoUdp2.sum() / c,
                EAU=g.S_rhoAbsUdp.sum() / c, EM=g.S_rhoMD.sum() / c,
                EUD=g.S_rhoUD.sum() / c)

def M(df, z, p, col):
    g = df[(df.z == z) & (df.p == p)]
    return (g[col] / (g.N * g.Sfrak)).mean()

def assemble(al, un, mom, z, p, label):
    mo = moments(mom, z, p)
    ga = al[(al.z == z) & (al.p == p)]
    gu = un[(un.z == z) & (un.p == p)]
    nrm_a = ga.N * ga.Sfrak
    nrm_u = gu.N * gu.Sfrak
    # piezas medidas
    S33 = M(al, z, p, 'S_33'); S31 = M(al, z, p, 'S_31'); S32 = M(al, z, p, 'S_32')
    Util = M(un, z, p, 'vA_4') - M(un, z, p, 'vB_4')
    a33 = (ga.a33 / nrm_a).mean()
    phiA3 = M(al, z, p, 'phiA_3'); phiB3 = M(al, z, p, 'phiB_3')
    tphiA3 = M(un, z, p, 'phiA_3'); tphiB3 = M(un, z, p, 'phiB_3')
    vA4 = M(un, z, p, 'vA_4'); vB4 = M(un, z, p, 'vB_4')
    # predicciones factoriales
    pred33 = (ga.cnt_gm * mo['EU2'] / nrm_a).mean()
    x3b = ga.Sx3 / ga.cnt_gm.replace(0, np.nan)
    x1b = ga.Sx1 / ga.cnt_gm.replace(0, np.nan)
    x2b = ga.Sx2 / ga.cnt_gm.replace(0, np.nan)
    pred31 = (ga.cnt_gm * x3b * x1b / nrm_a).mean()
    pred32 = (ga.cnt_gm * x3b * x2b / nrm_a).mean()
    x3u = gu.Sx3 / gu.cnt_gm.replace(0, np.nan)
    Tu = gu.ST / gu.cnt_gm.replace(0, np.nan)
    predfact = (gu.cnt_gm * x3u * Tu / nrm_u).mean()
    g33 = S33 / pred33; g31 = S31 / pred31; g32 = S32 / pred32
    RU = Util / predfact
    tauA = phiA3 / a33 if a33 != 0 else np.nan
    tauA_t = tphiA3 / vA4 if vA4 != 0 else np.nan
    c3d = S33 + S31 + S32 - 2 * Util
    c3A = 2 * tphiA3 - phiA3
    c3B = 2 * tphiB3 - phiB3
    kap = (p - 1) / log(p)
    print(f"[{label}] z={z} p={p}: EU={mo['EU']:+.3f} EU2={mo['EU2']:.3f} EM={mo['EM']:+.4f} EUD={mo['EUD']:+.4f}")
    print(f"   S33={S33:+.4f} (pred {pred33:+.4f} x gamma33={g33:.3f}) | S31={S31:+.4f} (pred {pred31:+.4f} x g31={g31:.3f}) | S32={S32:+.4f} (pred {pred32:+.4f} x g32={g32:.3f})")
    print(f"   U~3={Util:+.4f} (fact {predfact:+.4f} x R_U={RU:.3f}) | contrib3d={c3d:+.4f} kappa3d={c3d*kap:+.4f}")
    print(f"   a33={a33:+.4f} phiA3={phiA3:+.4f} (tauA={tauA:.3f}) phiB3={phiB3:+.4f} | phiA3~={tphiA3:+.4f} vA4={vA4:+.4f} (tauA~={tauA_t:.3f}) phiB3~={tphiB3:+.4f} vB4={vB4:+.4f}")
    print(f"   contrib3A={c3A:+.4f} kappa3A={c3A*kap:+.4f} | contrib3B={c3B:+.4f}")
    return dict(c3d=c3d, c3A=c3A, kap=kap, mo=mo)

print("=== ESCALA DISENO [2000, 5e4] ===")
al, un, mom = load_design()
res_d = {}
for z, p in [(5, 7), (5, 13), (5, 37), (11, 13), (11, 37)]:
    res_d[(z, p)] = assemble(al, un, mom, z, p, 'diseno')

print("\n=== ESCALA GRANDE [1e5, 2e5] ===")
alb, unb, momb = load_big()
res_b = {}
for z, p in [(5, 7), (5, 13), (11, 13)]:
    res_b[(z, p)] = assemble(alb, unb, momb, z, p, 'grande')

print("\n=== kappa_d completo a escala grande (sumando contrib 1, 2, res, D00 medidos del doc 221 a escala diseno como correccion) ===")
# A escala grande, contrib_1+contrib_2+res+D00 se calculan de los propios CSV grandes:
ser = pd.read_csv(f'{G}/219_defecto_serie.csv')
for (z, p) in [(5, 7), (5, 13), (11, 13)]:
    ga = alb[(alb.z == z) & (alb.p == p)]
    gu = unb[(unb.z == z) & (unb.p == p)]
    # D00 a escala grande: B00_al = B_mix(N) - B_p ; B00_un = B_mix(N) - 2*B_sub
    sidx = ser.set_index('N')
    Bmix = np.array([sidx.loc[n, f'z{z}_B_mix'] for n in ga.N])
    Amix = np.array([sidx.loc[n, f'z{z}_A_mix'] for n in ga.N])
    B00a = (Bmix - ga.B_p.values) / (ga.N.values * ga.Sfrak.values)
    A00a = (Amix - ga.A_p.values) / (ga.N.values * ga.Sfrak.values)
    Bmixu = np.array([sidx.loc[n, f'z{z}_B_mix'] for n in gu.N])
    Amixu = np.array([sidx.loc[n, f'z{z}_A_mix'] for n in gu.N])
    B00u = (Bmixu - 2 * gu.B_sub.values) / (gu.N.values * gu.Sfrak.values)
    A00u = (Amixu - 2 * gu.A_sub.values) / (gu.N.values * gu.Sfrak.values)
    D00 = (B00u.mean() - B00a.mean()) - (A00u.mean() - A00a.mean())
    c1 = (2 * M(unb, z, p, 'phiB_1') - M(alb, z, p, 'phiB_1')) - (2 * M(unb, z, p, 'phiA_1') - M(alb, z, p, 'phiA_1'))
    c2 = (2 * M(unb, z, p, 'phiB_2') - M(alb, z, p, 'phiB_2')) - (2 * M(unb, z, p, 'phiA_2') - M(alb, z, p, 'phiA_2'))
    cres = (2 * M(unb, z, p, 'B_res') - M(alb, z, p, 'B_res')) - (2 * M(unb, z, p, 'A_res') - M(alb, z, p, 'A_res'))
    r = res_b[(z, p)]
    tot = r['c3d'] + c1 + c2 + cres + D00
    print(f"z={z} p={p}: contrib3d={r['c3d']:+.4f} c1={c1:+.4f} c2={c2:+.4f} res={cres:+.4f} D00={D00:+.4f} -> dip_d={tot:+.4f} kappa_d_teo={tot*r['kap']:+.4f}")
    dd = ser[(ser.N >= 100000) & (ser.N <= 200000)]
    dser = dd[f'z{z}_D_def'] / (dd.N * dd.Sfrak)
    dip_med = dser[dd.N % p != 0].mean() - dser[dd.N % p == 0].mean()
    print(f"        contraste serie en [1e5,2e5]: dip_d={dip_med:+.4f} kappa={dip_med*r['kap']:+.4f}")
