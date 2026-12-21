"""Tablas finales doc 221: piezas de la fusion y kappas por lado."""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
al = pd.read_csv(f'{G}/g221/221_datos.csv')
cols = ['z','N','p','Sfrak','A_sub','B_sub','A_res','B_res',
        'phiA_1','phiA_2','phiA_3','phiB_1','phiB_2','phiB_3']
un = pd.read_csv(f'{G}/g221/221_unalineado.csv', usecols=cols)
d220 = pd.read_csv(f'{G}/g220/220_datos.csv')
ser = pd.read_csv(f'{G}/219_defecto_serie.csv')
PRIMES = [7,11,13,17,19,23,29,31,37]
al = al.merge(d220[['z','N','p','A_mixN','B_mixN']], on=['z','N','p'])
al['B00'] = al.B_mixN - al.B_p; al['A00'] = al.A_mixN - al.A_p
seridx = ser.set_index('N')
un['B_mix'] = [seridx.loc[n, f'z{int(z)}_B_mix'] for n, z in zip(un.N, un.z)]
un['A_mix'] = [seridx.loc[n, f'z{int(z)}_A_mix'] for n, z in zip(un.N, un.z)]
un['B00'] = un.B_mix - 2*un.B_sub; un['A00'] = un.A_mix - 2*un.A_sub

def M(df, z, p, col):
    g = df[(df.z == z) & (df.p == p)]
    return (g[col]/(g.N*g.Sfrak)).mean()

s = ser[(ser.N >= 2000) & (ser.N <= 50000)]
for z, zc in ((5,'z5'),(11,'z11')):
    b = s[f'{zc}_B_mix']/(s.N*s.Sfrak); a = s[f'{zc}_A_mix']/(s.N*s.Sfrak)
    print(f"--- z={z} ---")
    for p in PRIMES:
        if p <= z: continue
        con = s.N % p == 0
        dipB = b[~con].mean() - b[con].mean(); dipA = a[~con].mean() - a[con].mean()
        f = (p-1)/np.log(p)
        c3B = 2*M(un,z,p,'phiB_3') - M(al,z,p,'phiB_3')
        c3A = 2*M(un,z,p,'phiA_3') - M(al,z,p,'phiA_3')
        c3d = c3B - c3A
        print(f"p={p:2d}: B: dip {dipB:+.4f} = 2Bsub {2*M(un,z,p,'B_sub'):+.4f} - Bal {M(al,z,p,'B_p'):.4f} + D00 {M(un,z,p,'B00')-M(al,z,p,'B00'):+.4f} | "
              f"A: dip {dipA:+.4f} = 2Asub {2*M(un,z,p,'A_sub'):+.4f} - Aal {M(al,z,p,'A_p'):.4f} + D00 {M(un,z,p,'A00')-M(al,z,p,'A00'):+.4f} | "
              f"t3: cB {c3B:+.4f} (k {c3B*f:+.4f}) cA {c3A:+.4f} (k {c3A*f:+.4f}) cd {c3d:+.4f} (k {c3d*f:+.4f}) share_d {c3d/(dipB-dipA)*100:.0f}%")
