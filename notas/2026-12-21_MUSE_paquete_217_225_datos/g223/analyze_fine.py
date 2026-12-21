"""Doc 223, analisis fino: (a) gamma_33 por celdas de ventana dentro de MM y en
total; (b) covarianza dentro de M3 por subclase (rho x libre de cuadrados)."""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
mom = pd.read_csv(f'{G}/g222/222_momentos.csv')
def moments(z, p):
    g = mom[(mom.z == z) & (mom.p == p)]; c = g.cnt.sum()
    return g.S_rhoUdp.sum() / c, g.S_rhoUdp2.sum() / c

al221 = pd.read_csv(f'{G}/g221/221_datos.csv')[['z', 'N', 'p', 'Sfrak']]
alc = pd.read_csv(f'{G}/g223/223_al_cell.csv').merge(al221, on=['z', 'N', 'p'])

def cell_table(z, p, cp_filter=None):
    g = alc[(alc.z == z) & (alc.p == p)]
    if cp_filter is not None:
        g = g[g.cp == cp_filter]
    EU, EU2 = moments(z, p)
    wN = 1.0 / (g.N * g.Sfrak)
    tot_u = (wN * g.cnt).sum()
    rows = []
    num = 0.0; num_sel = 0.0
    for (a, b), gc in g.groupby(['cellL', 'cellR']):
        w = 1.0 / (gc.N * gc.Sfrak)
        Wc = (w * gc.cnt).sum()
        xc = (w * gc.Sx3).sum() / Wc; yc = (w * gc.Sy3).sum() / Wc
        xyc = (w * gc.Sx3y3).sum() / Wc
        rows.append((a, b, gc.cnt.sum(), Wc / tot_u, xc, yc, xyc, xyc - xc * yc,
                     Wc * (xyc - xc * yc) / (EU2 * tot_u)))
        num += Wc * xyc; num_sel += Wc * xc * yc
    gam = num / (EU2 * tot_u); gsel = num_sel / (EU2 * tot_u)
    return gam, gsel, gam - gsel, rows, EU2

for cp in ['MM', None]:
    gam, gsel, gwith, rows, EU2 = cell_table(5, 13, cp)
    lab = 'MM' if cp else 'TODOS'
    print(f"\n== gamma_33 (5,13) por celdas de ventana, clase-par {lab}: gamma={gam:.3f} sel_celdas={gsel:.3f} within_celdas={gwith:+.3f} ==")
    print(f"  {'celda':>9} {'pares':>8} {'peso':>6} {'xbar':>7} {'ybar':>7} {'E[xy]':>7} {'Cov_c':>7} {'aporte_gamma_within':>19}")
    for a, b, cntc, sh, xc, yc, xyc, covc, aport in sorted(rows, key=lambda r: -abs(r[8])):
        print(f"  {a+'x'+b:>9} {cntc:>8} {sh:>6.3f} {xc:>+7.3f} {yc:>+7.3f} {xyc:>+7.3f} {covc:>+7.3f} {aport:>+19.3f}")

# (b) M3 por subclase, pesos corr.py (1/cnt_gm)
unc = pd.read_csv(f'{G}/g223/223_un_class.csv')
unt = pd.read_csv(f'{G}/g223/223_un_tot.csv')
m3 = pd.read_csv(f'{G}/g223/223_un_m3.csv')
def m3_decomp(z, p):
    gt = unt[(unt.z == z) & (unt.p == p)]; gt = gt[gt.cnt_gm > 0]
    NN = len(gt); denom = gt.set_index('N').cnt_gm
    g3 = unc[(unc.z == z) & (unc.p == p) & (unc.cls == 'M3')]
    w3 = (g3.cnt.values / denom.reindex(g3.N.values).values).sum()
    x3_ = (g3.Sx3.values / denom.reindex(g3.N.values).values).sum() / w3
    T3 = (g3.ST.values / denom.reindex(g3.N.values).values).sum() / w3
    xT3 = (g3.Sx3T.values / denom.reindex(g3.N.values).values).sum() / w3
    cov3 = xT3 - x3_ * T3
    print(f"\n== Dentro de M3, z={z} p={p}: Cov_M3={cov3:+.3f} (xbar={x3_:+.3f}, Tbar={T3:+.3f}, peso en poblacion={w3/NN:.4f}) ==")
    gs = m3[(m3.z == z) & (m3.p == p)]
    bet = 0.0; wth = 0.0
    for s, gc in gs.groupby('sub'):
        w = (gc.cnt.values / denom.reindex(gc.N.values).values).sum()
        sh = w / w3
        xc = (gc.Sx3.values / denom.reindex(gc.N.values).values).sum() / w
        Tc = (gc.ST.values / denom.reindex(gc.N.values).values).sum() / w
        xTc = (gc.Sx3T.values / denom.reindex(gc.N.values).values).sum() / w
        covc = xTc - xc * Tc
        b_c = sh * (xc - x3_) * (Tc - T3); w_c = sh * covc
        bet += b_c; wth += w_c
        print(f"  sub {s}: peso_en_M3={sh:.3f} pares={gc.cnt.sum()} xbar={xc:+.3f} Tbar={Tc:+.3f} Cov_c={covc:+.3f} between={b_c:+.3f} within={w_c:+.3f}")
    print(f"  suma: between_sub={bet:+.3f} within_sub={wth:+.3f} total={bet+wth:+.3f} vs Cov_M3={cov3:+.3f}")
m3_decomp(5, 13)
m3_decomp(11, 13)
