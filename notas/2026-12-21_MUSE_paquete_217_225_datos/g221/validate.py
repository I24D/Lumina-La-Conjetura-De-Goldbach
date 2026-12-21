"""Validacion doc 221 (puerta obligatoria):
1) Identidad del kernel U_D(p n') = log p * M_D(n') + U_D(n') - U_{D/p}(n')
   en tests aleatorios PROPIOS (semilla 221), M_D por enumeracion de divisores.
2) Dip de 13|N del doc 219 (z=5, D(N)/N, [2000, 2e5]): 0.1258 -> 0.0982 (-22%),
   reproducido desde 219_defecto_serie.csv.
"""
import sys, random
import numpy as np
import pandas as pd
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import build_T, _init_global

_init_global(200000)

# ---------- 1) identidad ----------
def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i * i != n:
                ds.append(n // i)
        i += 1
    return ds

random.seed(221)
cacheU = {}
def U_of(D, nmax=200000):
    if D not in cacheU:
        cacheU[D] = build_T(1, D, nmax)[0]
    return cacheU[D]

tests = 0; fails = 0; worst = 0.0
tries = 0
while tests < 300 and tries < 3000:
    tries += 1
    p = random.choice([7, 11, 13, 17, 19, 23, 29, 31, 37])
    n1 = random.randint(50, 3000)
    if n1 % p == 0:
        continue
    D = random.choice([22, 23, 31, 40, 55, 57, 80, 100, 111])
    if p * n1 > 200000:
        continue
    UDpn = U_of(D)[p * n1]
    UD = U_of(D)[n1]
    UDp = U_of(D // p)[n1]
    MD = sum(int(core._mu[d]) for d in divisors(n1) if d > D)
    rhs = np.log(p) * MD + UD - UDp
    err = abs(UDpn - rhs)
    worst = max(worst, err)
    tests += 1
    if err > 1e-8:
        fails += 1
print(f"Identidad kernel: {tests} tests, {fails} fallos, peor |err| = {worst:.2e}")

# ---------- 2) dip de 13|N (doc 219) ----------
s = pd.read_csv('/home/hatch/workspace/goldbach/219_defecto_serie.csv')
s = s[(s.N >= 2000) & (s.N <= 200000)]
r = s['z5_D_def'] / s['N']
con = r[s.N % 13 == 0].mean()
sin = r[s.N % 13 != 0].mean()
print(f"Dip 13|N z=5 [2000,2e5]: sin={sin:.4f} con={con:.4f}  cambio={100*(con-sin)/sin:+.1f}%  (doc 219: 0.1258 -> 0.0982, -22%)")
# tambien d(N) normalizado, z=5 y z=11, p=13
for zc in ('z5', 'z11'):
    rr = s[f'{zc}_D_def'] / (s['N'] * s['Sfrak'])
    c = rr[s.N % 13 == 0].mean(); sn = rr[s.N % 13 != 0].mean()
    print(f"  dip d(N) p=13 {zc}: {sn:.4f} -> {c:.4f} (dip={sn-c:.4f})")
