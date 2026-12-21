"""Analisis doc 221 (v2): descomposicion por fusion (merger) del dip.
Identidad combinatoria [T]: si p no | N, los pares con p|n y los pares con
p|(N-n) tienen la misma masa (biyeccion n -> N-n de J), luego
  B_mix = 2*B_sub + B^{00}   (p no | N),   B_mix = B^(p) + B^{00}  (p | N),
con B^{00} = masa sobre pares con p no | n y p no | (N-n). Por tanto
  dip_B = [2*media_un(B_sub) - media_al(B^(p))] + Delta^{00}_B,
y el aporte del termino i es 2*phi~_i - phi_i (Shapley no alineado/alineado).
Version de dos terminos: {log p * M_D, W = U_D - U_{D/p}} desde los v(S)
guardados: v({1}) y v({2,3}).
"""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
al = pd.read_csv(f'{G}/g221/221_datos.csv')
cols = ['z','N','p','Sfrak','A_sub','B_sub','A_gen','B_gen','A_res','B_res',
        'phiA_1','phiA_2','phiA_3','phiB_1','phiB_2','phiB_3',
        'vA_1','vA_6','vA_7','vB_1','vB_6','vB_7']
un = pd.read_csv(f'{G}/g221/221_unalineado.csv', usecols=cols)
d220 = pd.read_csv(f'{G}/g220/220_datos.csv')
ser = pd.read_csv(f'{G}/219_defecto_serie.csv')
PRIMES = [7,11,13,17,19,23,29,31,37]

al = al.merge(d220[['z','N','p','A_mixN','B_mixN']], on=['z','N','p'])
al['B00'] = al.B_mixN - al.B_p
al['A00'] = al.A_mixN - al.A_p
seridx = ser.set_index('N')
un['B_mix'] = [seridx.loc[n, f'z{int(z)}_B_mix'] for n, z in zip(un.N, un.z)]
un['A_mix'] = [seridx.loc[n, f'z{int(z)}_A_mix'] for n, z in zip(un.N, un.z)]
un['B00'] = un.B_mix - 2*un.B_sub
un['A00'] = un.A_mix - 2*un.A_sub
print(f"B00 no alineado: min = {un.B00.min():.3e} (debe ser >= 0 salvo error num.); "
      f"A00 min = {un.A00.min():.3e}; B00 alineado min = {al.B00.min():.3e}")

# Shapley de dos terminos {1, W} desde v({1}), v({2,3}), v(full)
for df in (al, un):
    df['phiW_B'] = 0.5*(df.vB_6 + df.vB_7 - df.vB_1)
    df['phi1_B'] = 0.5*(df.vB_1 + df.vB_7 - df.vB_6)
    df['phiW_A'] = 0.5*(df.vA_6 + df.vA_7 - df.vA_1)
    df['phi1_A'] = 0.5*(df.vA_1 + df.vA_7 - df.vA_6)

def M(df, z, p, col):
    g = df[(df.z == z) & (df.p == p)]
    return (g[col]/(g.N*g.Sfrak)).mean()

s = ser[(ser.N >= 2000) & (ser.N <= 50000)]
print("\n=== Descomposicion por fusion del dip (rango del diseno) ===")
print("contrib_i^d = [2*phi~_i^B - phi_i^B] - [2*phi~_i^A - phi_i^A];  dip_d = suma + Delta00_d")
res = {}
for z, zc in ((5,'z5'),(11,'z11')):
    b = s[f'{zc}_B_mix']/(s.N*s.Sfrak); a = s[f'{zc}_A_mix']/(s.N*s.Sfrak)
    for p in PRIMES:
        if p <= z: continue
        con = s.N % p == 0
        dipB = b[~con].mean() - b[con].mean()
        dipA = a[~con].mean() - a[con].mean()
        dipd = dipB - dipA
        c = {}
        for i in (1,2,3):
            cB = 2*M(un,z,p,f'phiB_{i}') - M(al,z,p,f'phiB_{i}')
            cA = 2*M(un,z,p,f'phiA_{i}') - M(al,z,p,f'phiA_{i}')
            c[i] = (cB, cA, cB - cA)
        cBres = 2*M(un,z,p,'B_res') - M(al,z,p,'B_res')
        cAres = 2*M(un,z,p,'A_res') - M(al,z,p,'A_res')
        cW_B = 2*M(un,z,p,'phiW_B') - M(al,z,p,'phiW_B')
        cW_A = 2*M(un,z,p,'phiW_A') - M(al,z,p,'phiW_A')
        c1_B = 2*M(un,z,p,'phi1_B') - M(al,z,p,'phi1_B')
        c1_A = 2*M(un,z,p,'phi1_A') - M(al,z,p,'phi1_A')
        D00B = M(un,z,p,'B00') - M(al,z,p,'B00')
        D00A = M(un,z,p,'A00') - M(al,z,p,'A00')
        tot = sum(c[i][2] for i in (1,2,3)) + (cBres - cAres) + (D00B - D00A)
        res[(z,p)] = dict(dipd=dipd, c=c, cres=(cBres-cAres), D00=(D00B-D00A),
                           cW=cW_B-cW_A, c1=c1_B-c1_A, tot=tot)
        print(f"z={z} p={p:2d}: dip_d={dipd:+.4f} | t1 {c[1][2]:+.4f} t2 {c[2][2]:+.4f} t3 {c[3][2]:+.4f} res {cBres-cAres:+.4f} D00 {D00B-D00A:+.4f} | suma={tot:+.4f} | "
              f"2-term: logpM {c1_B-c1_A:+.4f}  W {cW_B-cW_A:+.4f} | kappa_d={dipd*(p-1)/np.log(p):.4f} kappa_W={(cW_B-cW_A)*(p-1)/np.log(p):.4f} kappa_3={c[3][2]*(p-1)/np.log(p):.4f}")

print("\n=== Detalle B y A por separado (z=5) ===")
for z in (5,11):
    for p in PRIMES:
        if p <= z: continue
        cB = [2*M(un,z,p,f'phiB_{i}') - M(al,z,p,f'phiB_{i}') for i in (1,2,3)]
        cA = [2*M(un,z,p,f'phiA_{i}') - M(al,z,p,f'phiA_{i}') for i in (1,2,3)]
        cBres = 2*M(un,z,p,'B_res') - M(al,z,p,'B_res')
        cAres = 2*M(un,z,p,'A_res') - M(al,z,p,'A_res')
        print(f"z={z} p={p:2d}: contrib B: t1 {cB[0]:+.4f} t2 {cB[1]:+.4f} t3 {cB[2]:+.4f} res {cBres:+.4f} | contrib A: t1 {cA[0]:+.4f} t2 {cA[1]:+.4f} t3 {cA[2]:+.4f} res {cAres:+.4f}")
