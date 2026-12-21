"""Doc 222, paso 1: esqueleto exacto [T] de la descomposicion del dip.

Afirmacion: para el juego con signo v_sgn(S) = vA(S) - vB(S) (masa con signo
del kernel parcial S en ambos lados), Shapley es lineal, luego
  phi_i^B - phi_i^A = -phi_i(v_sgn),   phi_i(v_sgn) = S_ii + sum_{j!=i} S_ij
(alineado, juego cuadratico), y en el no alineado (juego lineal en el lado n)
  phi~_i^B - phi~_i^A = -U~_i,   U~_i = v_sgn({i}) = vA_{2^i} - vB_{2^i}.
Por tanto contrib_i^d = phi_i(v_sgn) - 2*U~_i exactamente.
Se verifica contra la tabla del doc 221 (contrib via juegos A/B separados).
"""
import numpy as np
import pandas as pd
from math import log

G = '/home/hatch/workspace/goldbach'
al = pd.read_csv(f'{G}/g221/221_datos.csv')
un = pd.read_csv(f'{G}/g221/221_unalineado.csv')
ser = pd.read_csv(f'{G}/219_defecto_serie.csv')
d220 = pd.read_csv(f'{G}/g220/220_datos.csv')
al = al.merge(d220[['z', 'N', 'p', 'A_mixN', 'B_mixN']], on=['z', 'N', 'p'])
al['B00'] = al.B_mixN - al.B_p
al['A00'] = al.A_mixN - al.A_p
sidx = ser.set_index('N')
un['B_mix'] = [sidx.loc[n, f'z{int(z)}_B_mix'] for n, z in zip(un.N, un.z)]
un['A_mix'] = [sidx.loc[n, f'z{int(z)}_A_mix'] for n, z in zip(un.N, un.z)]
un['B00'] = un.B_mix - 2 * un.B_sub
un['A00'] = un.A_mix - 2 * un.A_sub

def M(df, z, p, col):
    g = df[(df.z == z) & (df.p == p)]
    return (g[col] / (g.N * g.Sfrak)).mean()

print("Verificacion del esqueleto: contrib_i^d (doc 221, juegos A/B) vs phi_sgn - 2*U~")
print(f"{'z':>3} {'p':>3} {'i':>2} {'doc221':>9} {'esqueleto':>10} {'dif':>9}")
maxdif = 0.0
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        for i in (1, 2, 3):
            c_doc = (2 * M(un, z, p, f'phiB_{i}') - M(al, z, p, f'phiB_{i}')) - \
                    (2 * M(un, z, p, f'phiA_{i}') - M(al, z, p, f'phiA_{i}'))
            # phi_sgn alineado desde la matriz S_ij
            phisgn = sum(M(al, z, p, f'S_{i}{j}') for j in (1, 2, 3))
            # U~_i no alineado desde v({i}) con signo
            s_bit = 1 << (i - 1)
            Util = M(un, z, p, f'vA_{s_bit}') - M(un, z, p, f'vB_{s_bit}')
            c_skel = phisgn - 2 * Util
            maxdif = max(maxdif, abs(c_doc - c_skel))
            if p in (7, 13, 37) or z == 11 and p == 13:
                print(f"{z:>3} {p:>3} {i:>2} {c_doc:>+9.4f} {c_skel:>+10.4f} {c_doc-c_skel:>+9.2e}")
print(f"max |dif| en las 48 celdas (z,p,i): {maxdif:.2e}")

print("\nPiezas del esqueleto para i=3 (medias /(N*Sfrak)):")
print(f"{'z':>3} {'p':>3} {'S33':>8} {'S31':>8} {'S32':>8} {'phi3sgn':>9} {'U~3':>8} {'contrib3d':>10} {'kappa3d':>8}")
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        S33 = M(al, z, p, 'S_33'); S31 = M(al, z, p, 'S_31'); S32 = M(al, z, p, 'S_32')
        phisgn = S33 + S31 + S32
        Util = M(un, z, p, 'vA_4') - M(un, z, p, 'vB_4')
        c3 = phisgn - 2 * Util
        print(f"{z:>3} {p:>3} {S33:>+8.4f} {S31:>+8.4f} {S32:>+8.4f} {phisgn:>+9.4f} {Util:>+8.4f} {c3:>+10.4f} {c3*(p-1)/log(p):>+8.4f}")
