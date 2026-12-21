"""Analisis 2 doc 220: test restringido a regimen maduro (M >= 2000), split por v_p,
cociente en densidad (factor p * Sfrak(N)/Sfrak(M)), y share por bandas de N."""
import csv, sys
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
from core import sfrak

rows = []
with open('/home/hatch/workspace/goldbach/g220/220_datos.csv') as f:
    for r in csv.DictReader(f):
        rows.append({k: float(v) for k, v in r.items()})
for r in rows:
    N, p = int(r['N']), int(r['p'])
    v = 0; m = N
    while m % p == 0:
        m //= p; v += 1
    r['vp'] = v
    r['sfN'] = sfrak(N); r['sfM'] = sfrak(int(r['M']))

def stats(x):
    x = np.asarray(x)
    if len(x) == 0: return "n=0"
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    return f"n={len(x)} med={med:.4f} relIQR={(q3-q1)/med if med else float('nan'):.3f}"

print("=== Test restringido M>=2000, z=5, masa B ===")
rz = [r for r in rows if r['z'] == 5 and r['M'] >= 2000]
print(f"pares con M>=2000: {len(rz)}; con B_M1=0: {sum(1 for r in rz if r['B_M1']<=1e-9)}")
for p in sorted({int(r['p']) for r in rz}):
    for vplab, vf in (('v=1', lambda v: v == 1), ('v>=2', lambda v: v >= 2)):
        rp = [r for r in rz if r['p'] == p and vf(r['vp']) and r['B_M1'] > 1e-9]
        if len(rp) < 10: continue
        R = np.array([r['B_p'] / r['B_M1'] for r in rp])
        Rd = np.array([r['B_p'] / (p * (r['sfN'] / r['sfM']) * r['B_M1']) for r in rp])
        print(f"  p={p:2d} {vplab}: R1 crudo {stats(R)} | R1 densidad {stats(Rd)}")

print("\n=== Test restringido M>=2000, z=5, masa A ===")
for p in sorted({int(r['p']) for r in rz}):
    rp = [r for r in rz if r['p'] == p and r['A_M1'] > 1e-9]
    if len(rp) < 10: continue
    R = np.array([r['A_p'] / r['A_M1'] for r in rp])
    Rd = np.array([r['A_p'] / (p * (r['sfN'] / r['sfM']) * r['A_M1']) for r in rp])
    print(f"  p={p:2d}: R1 crudo {stats(R)} | R1 densidad {stats(Rd)}")

print("\n=== z=11, M>=2000, masa B: denominadores ===")
rz11 = [r for r in rows if r['z'] == 11 and r['M'] >= 2000]
print(f"pares: {len(rz11)}; B_M1=0 en {sum(1 for r in rz11 if r['B_M1']<=1e-9)}; "
      f"B_M2=0 en {sum(1 for r in rz11 if r['B_M2']<=1e-9)}; B_M3=0 en {sum(1 for r in rz11 if r['B_M3']<=1e-9)}; "
      f"B^(p)>0 en {sum(1 for r in rz11 if r['B_p']>1e-9)}")

print("\n=== Share B por banda de N (z=5): shareB * sqrt(p) ===")
rz5 = [r for r in rows if r['z'] == 5]
for lo, hi in [(2000, 10000), (10000, 25000), (25000, 50001)]:
    line = f"  N in [{lo},{hi}): "
    for p in (7, 13, 19, 29, 37):
        rp = [r for r in rz5 if r['p'] == p and lo <= r['N'] < hi and r['B_mixN'] > 1e-9]
        if len(rp) < 10: continue
        s = np.median([r['B_p'] / r['B_mixN'] for r in rp])
        line += f"p{p}: {s:.3f} (x√p={s*np.sqrt(p):.2f})  "
    print(line)

print("\n=== Cociente B^(p) / (p * B_mix(M;D1)) global por p (z=5, todos los M, den>0) ===")
for p in sorted({int(r['p']) for r in rz5}):
    rp = [r for r in rz5 if r['p'] == p and r['B_M1'] > 1e-9]
    R = np.array([r['B_p'] / (p * r['B_M1']) for r in rp])
    print(f"  p={p:2d}: {stats(R)}")
