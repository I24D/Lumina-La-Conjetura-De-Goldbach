"""Validacion doc 222 (puerta obligatoria):
1) Identidad U_D(p n') = log p * M_D(n') + U_D(n') - U_{D/p}(n') en tests
   PROPIOS (semilla 222), con U_D y M_D por enumeracion de divisores y
   factorizacion directa (independiente de la criba de g220/core.py).
2) kappa_d medido (doc 219 sec.4) desde 219_defecto_serie.csv, rango completo
   [2000, 2e5]: dip(p)*(p-1)/log p para z=5 y z=11.
3) Tabla de aportes del doc 221 para p=13 (y kappa_3^A para todo p, z=5)
   reproducida desde g221/221_datos.csv + g221/221_unalineado.csv con la
   formula de fusion contrib_i = 2*phi~_i - phi_i, y el dip del rango del
   diseno [2000, 5e4] desde la serie del doc 219.
"""
import random
import numpy as np
import pandas as pd
from math import log, sqrt

G = '/home/hatch/workspace/goldbach'

# ---------- 1) identidad, implementacion independiente ----------
def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def mu_of(n):
    if n == 1:
        return 1
    f = factorize(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1

def lam_of(n):
    f = factorize(n)
    if len(f) == 1:
        return log(next(iter(f)))
    return 0.0

def divisors(n):
    ds = [1]
    for q, e in factorize(n).items():
        ds = ds + [d * q ** k for d in ds for k in range(1, e + 1)]
    return ds

def U_brute(D, n):
    s = lam_of(n)
    for d in divisors(n):
        if d <= D:
            s -= mu_of(d) * log(n / d)
    return s

def M_brute(D, n):
    return sum(mu_of(d) for d in divisors(n) if d > D)

random.seed(222)
tests = fails = 0
worst = 0.0
tries = 0
while tests < 150 and tries < 6000:
    tries += 1
    p = random.choice([7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43])
    n1 = random.randint(30, 4000)
    if n1 % p == 0:
        continue
    D = random.choice([22, 31, 40, 55, 80, 100, 111, 130])
    lhs = U_brute(D, p * n1)
    rhs = log(p) * M_brute(D, n1) + U_brute(D, n1) - U_brute(D // p, n1)
    err = abs(lhs - rhs)
    worst = max(worst, err)
    tests += 1
    if err > 1e-9:
        fails += 1
print(f"[V1] Identidad kernel (fuerza bruta independiente): {tests} tests, {fails} fallos, peor |err| = {worst:.2e}")

# ---------- 2) kappa_d rango completo ----------
ser = pd.read_csv(f'{G}/219_defecto_serie.csv')
s = ser[(ser.N >= 2000) & (ser.N <= 200000)]
print("[V2] kappa_d rango completo [2000, 2e5] (doc 219 sec.4: z=5 ~0.085-0.090):")
for z, zc in ((5, 'z5'), (11, 'z11')):
    d = s[f'{zc}_D_def'] / (s.N * s.Sfrak)
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        dip = d[s.N % p != 0].mean() - d[s.N % p == 0].mean()
        print(f"     z={z} p={p:2d}: dip={dip:.4f}  kappa={dip*(p-1)/log(p):.4f}")

# ---------- 3) tabla doc 221, p=13, desde los CSV de g221 ----------
al = pd.read_csv(f'{G}/g221/221_datos.csv')
un = pd.read_csv(f'{G}/g221/221_unalineado.csv')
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

sd = ser[(ser.N >= 2000) & (ser.N <= 50000)]
print("[V3] Tabla doc 221 reproducida (diseno [2000, 5e4]):")
for z in (5, 11):
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if p <= z:
            continue
        d = sd[f'z{z}_D_def'] / (sd.N * sd.Sfrak)
        dip_d = d[sd.N % p != 0].mean() - d[sd.N % p == 0].mean()
        cB = [2 * M(un, z, p, f'phiB_{i}') - M(al, z, p, f'phiB_{i}') for i in (1, 2, 3)]
        cA = [2 * M(un, z, p, f'phiA_{i}') - M(al, z, p, f'phiA_{i}') for i in (1, 2, 3)]
        cd = [cB[i] - cA[i] for i in range(3)]
        cresB = 2 * M(un, z, p, 'B_res') - M(al, z, p, 'B_res')
        cresA = 2 * M(un, z, p, 'A_res') - M(al, z, p, 'A_res')
        D00B = M(un, z, p, 'B00') - M(al, z, p, 'B00')
        D00A = M(un, z, p, 'A00') - M(al, z, p, 'A00')
        tot = sum(cd) + (cresB - cresA) + (D00B - D00A)
        k3A = cA[2] * (p - 1) / log(p)
        k3d = cd[2] * (p - 1) / log(p)
        print(f"     z={z} p={p:2d}: dip_d={dip_d:+.4f} | (i){cd[0]:+.4f} (ii){cd[1]:+.4f} (iii){cd[2]:+.4f} "
              f"res{cresB-cresA:+.4f} D00{D00B-D00A:+.4f} | suma={tot:+.4f} | kappa3A={k3A:+.4f} kappa3d={k3d:+.4f}")
