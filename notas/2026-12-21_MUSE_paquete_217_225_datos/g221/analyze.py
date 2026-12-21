"""Analisis doc 221: validacion cruzada, dip en el rango del diseno,
contraste alineado/no-alineado por termino, formas."""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
al = pd.read_csv(f'{G}/g221/221_datos.csv')
cols = ['z','N','p','Sfrak','A_sub','B_sub','A_gen','B_gen','A_res','B_res',
        'phiA_1','phiA_2','phiA_3','phiB_1','phiB_2','phiB_3']
un = pd.read_csv(f'{G}/g221/221_unalineado.csv', usecols=cols)
d220 = pd.read_csv(f'{G}/g220/220_datos.csv')
ser = pd.read_csv(f'{G}/219_defecto_serie.csv')

print("=== 1) Validacion cruzada A_p/B_p vs doc 220 ===")
mg = al.merge(d220, on=['z','N','p'], suffixes=('','_220'))
for c in ('A_p','B_p'):
    d = (mg[c] - mg[c+'_220']).abs()
    rel = d / np.maximum(mg[c+'_220'].abs(), 1e-9)
    print(f"{c}: max|dif| = {d.max():.3e}   max rel (donde masa>1e-9) = {rel.max():.2e}   filas={len(mg)}")

print("\n=== 2) Consistencia interna: A_gen+A_res=A_p, suma phi = v[7] == masa generica ===")
print(f"A: max|A_gen+A_res-A_p| = {(al.A_gen+al.A_res-al.A_p).abs().max():.3e}")
print(f"B: max|B_gen+B_res-B_p| = {(al.B_gen+al.B_res-al.B_p).abs().max():.3e}")
print(f"A phi: max|sum phiA - vA_7| = {(al.phiA_1+al.phiA_2+al.phiA_3-al.vA_7).abs().max():.3e}")
print(f"B phi: max|sum phiB - vB_7| = {(al.phiB_1+al.phiB_2+al.phiB_3-al.vB_7).abs().max():.3e}")
print(f"un A: max|A_gen+A_res-A_sub| = {(un.A_gen+un.A_res-un.A_sub).abs().max():.3e}")
print(f"un B: max|B_gen+B_res-B_sub| = {(un.B_gen+un.B_res-un.B_sub).abs().max():.3e}")

print("\n=== 3) Dip en el rango del diseno [2000, 5e4] (serie doc 219) ===")
s = ser[(ser.N >= 2000) & (ser.N <= 50000)].copy()
PRIMES = [7,11,13,17,19,23,29,31,37]
dip = {}
for z, zc in ((5,'z5'),(11,'z11')):
    b = s[f'{zc}_B_mix']/(s.N*s.Sfrak); a = s[f'{zc}_A_mix']/(s.N*s.Sfrak)
    for p in PRIMES:
        if p <= z: continue
        con = s.N % p == 0
        dB = b[~con].mean() - b[con].mean()
        dA = a[~con].mean() - a[con].mean()
        dd = dB - dA
        kap = dd*(p-1)/np.log(p)
        dip[(z,p)] = (dB, dA, dd, kap)
        print(f"z={z} p={p:2d}: dip_B={dB:+.4f} dip_A={dA:+.4f} dip_d={dd:+.4f} kappa={kap:.4f}")

def means(df, z, p, pref_al=True):
    g = df[(df.z == z) & (df.p == p)]
    nrm = g.N * g.Sfrak
    out = {'n': len(g)}
    if pref_al:
        out['Btot'] = (g.B_p/nrm).mean(); out['Atot'] = (g.A_p/nrm).mean()
    else:
        out['Btot'] = (g.B_sub/nrm).mean(); out['Atot'] = (g.A_sub/nrm).mean()
    out['Bgen'] = (g.B_gen/nrm).mean(); out['Agen'] = (g.A_gen/nrm).mean()
    out['Bres'] = (g.B_res/nrm).mean(); out['Ares'] = (g.A_res/nrm).mean()
    for i in (1,2,3):
        out[f'phiB{i}'] = (g[f'phiB_{i}']/nrm).mean()
        out[f'phiA{i}'] = (g[f'phiA_{i}']/nrm).mean()
    return out

print("\n=== 4) Masas alineadas por termino (medias de phi/(N*Sfrak) sobre el diseno) ===")
for z in (5,11):
    for p in PRIMES:
        if p <= z: continue
        ma = means(al, z, p)
        print(f"z={z} p={p:2d} n={ma['n']:5d}: B_p={ma['Btot']:.4f} (gen {ma['Bgen']:.4f} = phi {ma['phiB1']:+.4f} {ma['phiB2']:+.4f} {ma['phiB3']:+.4f}; res {ma['Bres']:.4f}) | "
              f"A_p={ma['Atot']:.4f} (gen {ma['Agen']:.4f} = phi {ma['phiA1']:+.4f} {ma['phiA2']:+.4f} {ma['phiA3']:+.4f}; res {ma['Ares']:.4f})")

print("\n=== 5) Contraste por termino vs dip medido (contribucion al dip_d = cB_i - cA_i) ===")
for z in (5,11):
    for p in PRIMES:
        if p <= z: continue
        ma = means(al, z, p); mu = means(un, z, p, pref_al=False)
        cB = {i: mu[f'phiB{i}'] - ma[f'phiB{i}'] for i in (1,2,3)}
        cA = {i: mu[f'phiA{i}'] - ma[f'phiA{i}'] for i in (1,2,3)}
        cBres = mu['Bres'] - ma['Bres']; cAres = mu['Ares'] - ma['Ares']
        cBtot = mu['Btot'] - ma['Btot']; cAtot = mu['Atot'] - ma['Atot']
        cd = cBtot - cAtot
        dB, dA, dd, kap = dip[(z,p)]
        print(f"z={z} p={p:2d}: dipB medido={dB:+.4f} contraste={cBtot:+.4f} [t1 {cB[1]:+.4f} t2 {cB[2]:+.4f} t3 {cB[3]:+.4f} res {cBres:+.4f}] | "
              f"dipA medido={dA:+.4f} contraste={cAtot:+.4f} [t1 {cA[1]:+.4f} t2 {cA[2]:+.4f} t3 {cA[3]:+.4f} res {cAres:+.4f}] | dip_d medido={dd:+.4f} contraste_d={cd:+.4f}")

print("\n=== 6) Forma: kappa_i(p) = contrib_i * (p-1)/log p  (contribucion al dip_d por termino) ===")
for z in (5,11):
    for i in (1,2,3):
        ks = []
        for p in PRIMES:
            if p <= z: continue
            ma = means(al, z, p); mu = means(un, z, p, pref_al=False)
            ci = (mu[f'phiB{i}'] - ma[f'phiB{i}']) - (mu[f'phiA{i}'] - ma[f'phiA{i}'])
            ks.append(ci*(p-1)/np.log(p))
        ks = np.array(ks)
        print(f"z={z} termino {i}: kappa_i por p = {np.array2string(ks, precision=4)}  media={ks.mean():+.4f} std/|media|={abs(ks.std()/ks.mean()) if ks.mean()!=0 else float('nan'):.2f}")
    # residual
    ks = []
    for p in PRIMES:
        if p <= z: continue
        ma = means(al, z, p); mu = means(un, z, p, pref_al=False)
        ci = (mu['Bres'] - ma['Bres']) - (mu['Ares'] - ma['Ares'])
        ks.append(ci*(p-1)/np.log(p))
    ks = np.array(ks)
    print(f"z={z} residual  : kappa_r por p = {np.array2string(ks, precision=4)}  media={ks.mean():+.4f}")

print("\n=== 7) Sumas con signo S_ij alineadas (medias /(N*Sfrak), estrato generico mixto) ===")
for z in (5,11):
    g = al[al.z == z]
    nrm = g.N * g.Sfrak
    S = np.zeros((3,3))
    for i in (1,2,3):
        for j in (1,2,3):
            S[i-1,j-1] = (g[f'S_{i}{j}']/nrm).mean()
    print(f"z={z} (agregado sobre todos los p del diseno):")
    print(np.array2string(S, precision=4, suppress_small=False))
    print(f"  suma total (A_gen - B_gen firmado) = {S.sum():+.4f}")

print("\n=== 8) Flip de clasificacion: fraccion de la masa alineada generica con >=1 flip ===")
for z in (5,11):
    g = al[al.z == z]
    print(f"z={z}: B_flip/B_gen = {g.B_flip.sum()/g.B_gen.sum():.3f}   A_flip/A_gen = {g.A_flip.sum()/g.A_gen.sum():.3f}   "
          f"B_res/B_p = {g.B_res.sum()/g.B_p.sum():.3f}   A_res/A_p = {g.A_res.sum()/g.A_p.sum():.3f}")
