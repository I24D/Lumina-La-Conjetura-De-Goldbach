"""Doc 224, validacion (puerta): reproduce desde los CSV de g222/g223 las cifras
del doc 223 que el experimento debe reproducir:
  (z=5,p=13): peso apariciones WL = 0.1002, media x3 en WL = 7.04,
              apariciones = 16.000.051, E[rhoU]=-0.766, E[(rhoU)^2]=5.148;
              peso alineado gm (WL,WL) = 0.016 (pesos u=1/(N*Sfrak)),
              independencia = 0.0100, gamma_33 = 0.167, aporte (WL,WL) = 87%.
  Patron: gamma_33 (5,7) = 0.216, (11,13) = 0.073.
Ademas calcula la marginal alineada exacta P_al(WL) (peso u) para el paso M1.
"""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
app = pd.read_csv(f'{G}/g223/223_app_cell.csv')
mom = pd.read_csv(f'{G}/g222/222_momentos.csv')
al221 = pd.read_csv(f'{G}/g221/221_datos.csv')[['z', 'N', 'p', 'Sfrak']]
alc = pd.read_csv(f'{G}/g223/223_al_cell.csv').merge(al221, on=['z', 'N', 'p'])

def moments(z, p):
    g = mom[(mom.z == z) & (mom.p == p)]
    c = g.cnt.sum()
    return g.S_rhoUdp.sum() / c, g.S_rhoUdp2.sum() / c, int(c)

def app_stats(z, p):
    g = app[(app.z == z) & (app.p == p)]
    tot = g.cnt.sum()
    out = {}
    for cell, gc in g.groupby('cell'):
        out[cell] = (gc.cnt.sum() / tot, gc.Sx3.sum() / gc.cnt.sum())
    return tot, out

def aligned(z, p):
    g = alc[(alc.z == z) & (alc.p == p)].copy()
    EU, EU2, _ = moments(z, p)
    g['u'] = 1.0 / (g.N * g.Sfrak)
    tot_u = (g.u * g.cnt).sum()
    num = (g.u * g.Sx3y3).sum()
    gam = num / (EU2 * tot_u)
    cells = {}
    margL = 0.0
    for (a, b), gc in g.groupby(['cellL', 'cellR']):
        Wc = (gc.u * gc.cnt).sum()
        share = Wc / tot_u
        Exy = (gc.u * gc.Sx3y3).sum() / Wc if Wc > 0 else 0.0
        cells[(a, b)] = (share, Exy, int(gc.cnt.sum()))
        if a == 'WL':
            margL += share
    return gam, cells, margL, tot_u

print("=== APARICIONES (z=5,p=13) ===")
tot, st = app_stats(5, 13)
EU, EU2, mc = moments(5, 13)
print(f"apariciones app_cell total = {tot}  (doc 223: 16.000.051)")
print(f"momentos cnt total         = {mc}")
for c in ['W0', 'WL', 'WO']:
    print(f"  {c}: peso = {st[c][0]:.4f}   media x3 = {st[c][1]:+.3f}")
print(f"  E[rhoU] = {EU:+.3f} (doc: -0.766)   E[(rhoU)^2] = {EU2:.3f} (doc: 5.148)")
print(f"  independencia (WL,WL) = {st['WL'][0]**2:.4f} (doc: 0.0100)")

for (z, p, gdoc) in [(5, 13, 0.167), (5, 7, 0.216), (11, 13, 0.073)]:
    gam, cells, margL, tot_u = aligned(z, p)
    sh, Exy, cnt = cells[('WL', 'WL')]
    EU_, EU2_, _ = moments(z, p)
    aporte = sh * Exy / EU2_
    print(f"\n=== ALINEADO gm (z={z},p={p}) ===  gamma_33 = {gam:.3f} (doc 223: {gdoc})")
    print(f"  peso (WL,WL) = {sh:.4f} (pares crudos {cnt})   E[xy|WL,WL] = {Exy:.2f}")
    print(f"  aporte (WL,WL) a gamma = {aporte:.3f}  = {100*aporte/gam:.0f}% de gamma")
    print(f"  marginal alineada exacta P_al(WL) = {margL:.4f}  -> P_al(WL)^2 = {margL**2:.4f}")
    print(f"  enriquecimiento vs independencia apariciones: {sh / app_stats(z, p)[1]['WL'][0]**2:.3f}")
    print(f"  factor marginal M1 = P_al^2/P_app^2 = {margL**2 / app_stats(z, p)[1]['WL'][0]**2:.3f};"
          f"  factor conjunto dado marginales = {sh / margL**2:.3f}")
