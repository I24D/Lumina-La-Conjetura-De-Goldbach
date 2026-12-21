"""Validacion doc 220 contra cifras publicadas de los docs 218-219."""
import sys, time
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
from core import build_T, sfrak, sums_for_N, mixed_masses

ok = True

# 1. Sfrak(30030)
s = sfrak(30030)
print(f"Sfrak(30030) = {s:.5f}   (doc 218/219: 5.12126)")
ok &= abs(s - 5.12126) < 5e-5

# 2. S_J(3000), z=5 (doc 219: 199.302215)
D3000 = int(3000 ** 0.5) // 2
T, Tcl, cl = build_T(5, D3000, 3000)
SJ, S0, A, B = sums_for_N(T, Tcl, 3000)
print(f"S_J(3000) z=5 = {SJ:.6f}   (doc 219: 199.302215)")
ok &= abs(SJ - 199.302215) < 1e-4

# 3. Diseccion N=12484, z=5 (doc 218/219: S -0.0494, S0 +0.0467, A 0.0502, B 0.0995)
N = 12484
D = int(N ** 0.5) // 2
T, Tcl, cl = build_T(5, D, N)
SJ, S0, A, B = sums_for_N(T, Tcl, N)
NS = N * sfrak(N)
Am, Bm = mixed_masses(T, cl, N)
print(f"N=12484 z=5: S/(NS)={SJ/NS:+.4f} S0/(NS)={S0/NS:+.4f} A/(NS)={A/NS:.4f} B/(NS)={B/NS:.4f}")
print(f"           A_mix/(NS)={Am/NS:.4f} B_mix/(NS)={Bm/NS:.4f}  (A-S0)/(NS)={(A-S0)/NS:.4f}")
for got, want in [(SJ/NS, -0.0494), (S0/NS, 0.0467), (A/NS, 0.0502), (B/NS, 0.0995)]:
    ok &= abs(got - want) < 6e-4
# identidad D = B_mix - A_mix = S0 - S_J
print(f"           identidad: B_mix-A_mix={Bm-Am:.4f} vs S0-S_J={S0-SJ:.4f}")
ok &= abs((Bm - Am) - (S0 - SJ)) < 1e-6 * NS

# 4. Contraste con el CSV de la serie 219 en tres N (z=5 y z=11)
import csv
rows = {}
with open('/home/hatch/workspace/goldbach/219_defecto_serie.csv') as f:
    for r in csv.DictReader(f):
        rows[int(r['N'])] = r
for Ntest in (2000, 2002, 5000):
    Dt = int(Ntest ** 0.5) // 2
    r = rows[Ntest]
    for z in (5, 11):
        T, Tcl, cl = build_T(z, Dt, Ntest)
        SJ, S0, A, B = sums_for_N(T, Tcl, Ntest)
        Am, Bm = mixed_masses(T, cl, Ntest)
        refSJ = float(r[f'z{z}_S_J']); refS0 = float(r[f'z{z}_S0'])
        refAm = float(r[f'z{z}_A_mix']); refBm = float(r[f'z{z}_B_mix'])
        err = max(abs(SJ-refSJ), abs(S0-refS0), abs(Am-refAm), abs(Bm-refBm))
        print(f"CSV N={Ntest} z={z}: max|err| vs serie 219 = {err:.2e}")
        ok &= err < 1e-3

print("VALIDACION RAPIDA:", "OK" if ok else "FALLO")
sys.exit(0 if ok else 1)
