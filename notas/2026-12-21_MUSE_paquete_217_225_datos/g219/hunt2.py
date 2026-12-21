#!/usr/bin/env python3
"""Doc 219 follow-up: anatomy of the p|N dip (primes p > z) in d(N)."""
import numpy as np, math, json

G = "/home/hatch/workspace/goldbach/g219/"
data = np.load(G + "series.npz")
sfrak_cache = {int(k): v for k, v in json.load(open(G + "sfrak_cache.json")).items()}

BINS = [(2000, 20000), (20000, 50000), (50000, 100000), (100000, 200001)]
def dip(vals, mask):
    return float(vals[~mask].mean() - vals[mask].mean())

for z, primes in [(5, [7, 11, 13, 17, 19, 23, 29, 37, 47]), (11, [13, 17, 19, 23, 29, 37, 47])]:
    arr = data[f"z{z}"]
    Ns = arr[:, 0].astype(int); S = arr[:, 1]; S0 = arr[:, 2]; Am = arr[:, 3]; Bm = arr[:, 4]
    sel = Ns >= 2000
    Ns, Am, Bm = Ns[sel], Am[sel], Bm[sel]
    Sf = np.array([sfrak_cache[int(n)] for n in Ns])
    d = (Bm - Am) / (Ns * Sf)
    bn = Bm / (Ns * Sf); an = Am / (Ns * Sf)
    print(f"\n===== z={z} =====")
    print("mean d by range:", {f"{a}-{b}": round(float(d[(Ns >= a) & (Ns < b)].mean()), 4) for a, b in BINS})
    print("mean B_mix/(NSf) by range:", {f"{a}-{b}": round(float(bn[(Ns >= a) & (Ns < b)].mean()), 4) for a, b in BINS})
    print("mean A_mix/(NSf) by range:", {f"{a}-{b}": round(float(an[(Ns >= a) & (Ns < b)].mean()), 4) for a, b in BINS})
    for p in primes:
        mask = (Ns % p == 0)
        row = []
        for a, b in BINS:
            m2 = mask & (Ns >= a) & (Ns < b)
            row.append(round(dip(d[(Ns >= a) & (Ns < b)], mask[(Ns >= a) & (Ns < b)]), 4))
        dall = dip(d, mask)
        # where does the dip live: B or A? (full range)
        print(f"p={p}: dip full {dall:+.4f} | by range {row} | "
              f"dip in B {dip(bn, mask):+.4f}, dip in A {dip(an, mask):+.4f} | "
              f"dip*(p-1)/log p = {dall * (p - 1) / math.log(p):.4f}, dip*(p-2) = {dall * (p - 2):.4f}")
    # detrended scaling correlation: remove bin means
    dres = d.copy()
    for a, b in BINS:
        m = (Ns >= a) & (Ns < b); dres[m] -= d[m].mean()
    pos = {int(n): i for i, n in enumerate(Ns)}
    pairs = [(dres[pos[int(n)]], dres[pos[int(2 * n)]]) for n in Ns if int(2 * n) in pos]
    pa = np.array(pairs)
    print(f"detrended corr(d(N), d(2N)) = {np.corrcoef(pa[:,0], pa[:,1])[0,1]:+.4f} over {len(pa)} pairs")
    # multiplicative check: d / prod_{p|N, p>z} (1 - dip_p/mean_{p not}) -- crude:
    # instead: regression of d on indicators per range bin, report R^2 per bin
    for a, b in BINS:
        m = (Ns >= a) & (Ns < b)
        cols = [np.ones(m.sum())] + [(Ns[m] % p == 0).astype(float) for p in primes]
        A_ = np.column_stack(cols)
        coef, *_ = np.linalg.lstsq(A_, d[m], rcond=None)
        r = d[m] - A_ @ coef
        r2 = 1 - np.sum(r**2) / np.sum((d[m] - d[m].mean())**2)
        print(f"  bin {a}-{b}: indicator-model R^2 = {r2:.3f}, resid std {r.std():.4f} vs d std {d[m].std():.4f}")
print("\nDONE")
