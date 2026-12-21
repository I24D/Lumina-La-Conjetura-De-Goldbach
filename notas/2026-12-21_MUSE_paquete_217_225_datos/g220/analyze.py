"""Analisis doc 220: cocientes de reescalado, candidatos, bandas de N, shares."""
import csv
import numpy as np

rows = []
with open('/home/hatch/workspace/goldbach/g220/220_datos.csv') as f:
    for r in csv.DictReader(f):
        rows.append({k: float(v) for k, v in r.items()})

BANDS = [(2000, 5000), (5000, 10000), (10000, 20000), (20000, 35000), (35000, 50001)]

def stats(x):
    x = np.asarray(x)
    if len(x) == 0:
        return "n=0"
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    return f"n={len(x)} med={med:.4f} IQR=[{q1:.4f},{q3:.4f}] relIQR={(q3-q1)/med if med!=0 else float('nan'):.3f}"

for z in (5, 11):
    rz = [r for r in rows if r['z'] == z]
    print(f"\n================ z={int(z)}  ({len(rz)} pares) ================")
    for mass, Mp in (('B', 'B_p'), ('A', 'A_p')):
        print(f"--- masa {mass} ---")
        for tag in ('1', '2', '3'):
            den = np.array([r[f'{mass}_M{tag}'] for r in rz])
            num = np.array([r[Mp] for r in rz])
            nz = den > 1e-9
            zero_both = int(((den <= 1e-9) & (num <= 1e-9)).sum())
            zero_den_only = int(((den <= 1e-9) & (num > 1e-9)).sum())
            R = num[nz] / den[nz]
            print(f"  R{tag} = {mass}^(p)/{mass}_mix(M;D{tag}): {stats(R)}   [den=0&num=0: {zero_both}, den=0<num: {zero_den_only}]")
    # share
    print("--- share B^(p)/B_mix(N) y A^(p)/A_mix(N) por p ---")
    for p in sorted({int(r['p']) for r in rz}):
        rp = [r for r in rz if r['p'] == p]
        sB = [r['B_p'] / r['B_mixN'] for r in rp if r['B_mixN'] > 1e-9]
        sA = [r['A_p'] / r['A_mixN'] for r in rp if r['A_mixN'] > 1e-9]
        print(f"  p={p:2d}: shareB med={np.median(sB):.4f} (1/(p-1)={1/(p-1):.4f}, 1/p={1/p:.4f}) | "
              f"shareA med={np.median(sA):.4f} (n={len(rp)})")

# Mejor variante: R1 para B, por p y por banda (z=5)
print("\n================ Detalle R1 (B, ingenuo D(N/p)) por p, z=5 ================")
rz = [r for r in rows if r['z'] == 5]
cands = {
    '1': lambda p, M: 1.0,
    '1/p': lambda p, M: 1 / p,
    '1/(p-1)': lambda p, M: 1 / (p - 1),
    'lnp/(p-1)': lambda p, M: np.log(p) / (p - 1),
    'p/(p-1)': lambda p, M: p / (p - 1),
    '(p-1)/p': lambda p, M: (p - 1) / p,
    'lnp/lnM': lambda p, M: np.log(p) / np.log(M),
}
for p in sorted({int(r['p']) for r in rz}):
    rp = [r for r in rz if r['p'] == p and r['B_M1'] > 1e-9]
    R = np.array([r['B_p'] / r['B_M1'] for r in rp])
    med = np.median(R)
    line = f"  p={p:2d}: med R1_B={med:.4f} relIQR={(np.percentile(R,75)-np.percentile(R,25))/med:.3f} | desv vs cand: "
    devs = []
    for name, f in cands.items():
        c = f(p, np.median([r['M'] for r in rp]))
        devs.append(f"{name}:{abs(med-c)/c*100:.0f}%")
    print(line + " ".join(devs))

print("\n================ Bandas de N: med R1_B y dispersion relativa (z=5) ================")
for lo, hi in BANDS:
    rb = [r for r in rz if lo <= r['N'] < hi and r['B_M1'] > 1e-9]
    R = np.array([r['B_p'] / r['B_M1'] for r in rb])
    print(f"  N in [{lo},{hi}): {stats(R)}")

print("\n================ Bandas de N: med R2_B (D(N)/p) y R3_B (D(N)) (z=5) ================")
for tag in ('2', '3'):
    for lo, hi in BANDS:
        rb = [r for r in rz if lo <= r['N'] < hi and r[f'B_M{tag}'] > 1e-9]
        R = np.array([r['B_p'] / r[f'B_M{tag}'] for r in rb])
        print(f"  R{tag} N in [{lo},{hi}): {stats(R)}")
    print()

print("\n================ A: bandas de N para R1_A (z=5) ================")
for lo, hi in BANDS:
    rb = [r for r in rz if lo <= r['N'] < hi and r['A_M1'] > 1e-9]
    R = np.array([r['A_p'] / r['A_M1'] for r in rb])
    print(f"  N in [{lo},{hi}): {stats(R)}")

print("\n================ z=11: bandas de N para R1_B ================")
rz11 = [r for r in rows if r['z'] == 11]
for lo, hi in BANDS:
    rb = [r for r in rz11 if lo <= r['N'] < hi and r['B_M1'] > 1e-9]
    R = np.array([r['B_p'] / r['B_M1'] for r in rb])
    print(f"  N in [{lo},{hi}): {stats(R)}")
