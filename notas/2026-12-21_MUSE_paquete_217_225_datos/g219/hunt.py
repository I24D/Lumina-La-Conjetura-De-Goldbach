#!/usr/bin/env python3
"""Doc 219 - structure hunt on the mixed-channel defect d(N) = D(N)/(N*Sfrak(N)),
D(N) = B_mix - A_mix = S_0 - S_J  (doc 218 finite regime, D=floor(sqrt(N)/2))."""
import numpy as np, math, json, time

G = "/home/hatch/workspace/goldbach/g219/"
data = np.load(G + "series.npz")
sfrak_cache = {int(k): v for k, v in json.load(open(G + "sfrak_cache.json")).items()}
X = 200000

# arithmetic functions up to X via spf
spf = np.zeros(X + 1, dtype=np.int64)
for i in range(2, X + 1):
    if spf[i] == 0:
        spf[i] = i
        if i * i <= X:
            for j in range(i * i, X + 1, i):
                if spf[j] == 0: spf[j] = i
spf[1] = 1
mu = np.ones(X + 1, dtype=np.int64); mu[0] = 0
Omega = np.zeros(X + 1, dtype=np.int64); omega = np.zeros(X + 1, dtype=np.int64)
sqf = np.ones(X + 1, dtype=bool)
for n in range(2, X + 1):
    p = int(spf[n]); m = n // p; c = 1
    while m % p == 0: m //= p; c += 1
    Omega[n] = Omega[m] + c; omega[n] = omega[m] + 1
    if c >= 2: sqf[n] = False
    mu[n] = mu[m] * (0 if c >= 2 else -1)
lam = np.where(Omega % 2 == 0, 1, -1)

def divisors_from_spf(n):
    fac = {}
    while n > 1:
        p = int(spf[n]); c = 0
        while n % p == 0: n //= p; c += 1
        fac[p] = c
    divs = [1]
    for p, c in fac.items():
        divs = [d * p**k for d in divs for k in range(c + 1)]
    return divs

# r_2(N) = 4 * sum_{d|N} chi4(d), chi4(d)=0 even d, (-1)^((d-1)/2) odd d
chi = np.zeros(X + 1)
for d in range(1, X + 1, 2):
    chi[d] = 1 if d % 4 == 1 else -1
r2sum = np.zeros(X + 1)
for d in range(1, X + 1):
    if chi[d] != 0: r2sum[d::d] += chi[d]
r2 = 4 * r2sum

def h_minus4N(N):
    """Class number of discriminant -4N via reduced forms (a, 2b, c), ac = N + b^2."""
    cnt = 0
    b = 0
    while 3 * b * b <= N:
        M = N + b * b
        for a in divisors_from_spf(M):
            if a * a > M or a < 2 * b: continue
            c = M // a
            if c < a: continue
            if b == 0 or 2 * b == a or a == c: cnt += 1
            else: cnt += 2
        b += 1
    return cnt

def pearson(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    return float(np.corrcoef(a, b)[0, 1])

report = []
def out(s=""):
    report.append(s); print(s, flush=True)

for z in [5, 11]:
    arr = data[f"z{z}"]
    Ns = arr[:, 0].astype(int); S = arr[:, 1]; S0 = arr[:, 2]; Am = arr[:, 3]; Bm = arr[:, 4]
    sel = Ns >= 2000
    Ns, S, S0, Am, Bm = Ns[sel], S[sel], S0[sel], Am[sel], Bm[sel]
    Sf = np.array([sfrak_cache[int(n)] for n in Ns])
    Ddef = Bm - Am
    d = Ddef / (Ns * Sf)
    out(f"\n================ z = {z} : N even in [2000, 200000], {len(Ns)} values =================")
    out(f"d(N) = D(N)/(N*Sfrak): mean {d.mean():+.5f}  median {np.median(d):+.5f}  "
        f"min {d.min():+.5f} (N={Ns[np.argmin(d)]})  max {d.max():+.5f} (N={Ns[np.argmax(d)]})  std {d.std():.5f}")
    out(f"D(N) < 0 in {(Ddef < -1e-9).sum()} cases; |D(N)| ~ 0 (<1e-9) in {(np.abs(Ddef) < 1e-9).sum()}; D(N) > 0 in {(Ddef > 1e-9).sum()}")
    out(f"B_mix/(N Sf): mean {np.mean(Bm/(Ns*Sf)):.5f};  A_mix/(N Sf): mean {np.mean(Am/(Ns*Sf)):.5f}")

    # --- elementary groupings ---
    def group_test(name, keys, labels=None):
        keys = np.asarray(keys)
        gm = []
        for k in sorted(set(keys.tolist())):
            v = d[keys == k]
            if len(v) >= 30: gm.append((k, len(v), v.mean(), v.std()))
        spread = max(g[2] for g in gm) - min(g[2] for g in gm) if gm else 0
        out(f"[{name}] group means (n, mean, std): " +
            "; ".join(f"{k}: ({n_}, {m_:+.4f}, {s_:.4f})" for k, n_, m_, s_ in gm[:14]) +
            f" | spread of means {spread:.4f} vs overall std {d.std():.4f}")
        return gm

    group_test("lambda(N)", lam[Ns])
    group_test("mu(N)", mu[Ns])
    group_test("Omega(N)", Omega[Ns])
    group_test("v2(N)", [int(round(math.log2(n & -n))) for n in Ns])
    for m in [3, 5, 7, 8, 11, 13, 16, 25, 32]:
        group_test(f"N mod {m}", Ns % m)
    # Legendre (N/p)
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        leg = np.array([pow(int(n), (p - 1) // 2, p) for n in Ns])
        leg = np.where(leg == p - 1, -1, leg)
        group_test(f"Legendre (N/{p})", leg)
    # Sfrak dependence
    out(f"[Sfrak] Pearson corr(d, Sfrak) = {pearson(d, Sf):+.4f}; corr(d, log Sfrak) = {pearson(d, np.log(Sf)):+.4f}")
    # r_2
    out(f"[r_2] Pearson corr(d, r_2(N)) = {pearson(d, r2[Ns]):+.4f}; mean d | r_2=0: "
        f"{d[r2[Ns] == 0].mean():+.4f} (n={(r2[Ns]==0).sum()}); r_2>0: {d[r2[Ns] > 0].mean():+.4f}")

    # --- local-factor linear model: d ~ a + sum_{p<=50} b_p 1_{p|N} (+lambda, Omega) ---
    primes_le50 = [p for p in range(3, 51) if spf[p] == p]
    def design(Ns_):
        cols = [np.ones(len(Ns_))]
        for p in primes_le50:
            cols.append((Ns_ % p == 0).astype(float))
        cols.append(lam[Ns_].astype(float)); cols.append(Omega[Ns_].astype(float))
        return np.column_stack(cols)
    A_ = design(Ns)
    coef, *_ = np.linalg.lstsq(A_, d, rcond=None)
    pred = A_ @ coef
    resid = d - pred
    ss = 1 - float(np.sum(resid**2) / np.sum((d - d.mean())**2))
    out(f"[local linear model, p<=50 indicators + lambda + Omega] R^2 = {ss:.4f}; "
        f"resid mean|.| {np.abs(resid).mean():.4f}, max {np.abs(resid).max():.4f} (d std {d.std():.4f})")
    top = sorted(zip([f"p={p}" for p in primes_le50] + ["lambda", "Omega"], coef[1:]),
                 key=lambda t: -abs(t[1]))[:6]
    out("   largest coefs: " + "; ".join(f"{k}: {v:+.4f}" for k, v in top) + f"; intercept {coef[0]:+.4f}")
    # out-of-sample: fit on [2000, 1e5], test on [1e5, 2e5]
    tr = Ns < 100000; te = ~tr
    coef_tr, *_ = np.linalg.lstsq(design(Ns[tr]), d[tr], rcond=None)
    resid_te = d[te] - design(Ns[te]) @ coef_tr
    ss_te = 1 - float(np.sum(resid_te**2) / np.sum((d[te] - d[te].mean())**2))
    out(f"   out-of-sample (fit <1e5, test >=1e5): R^2 = {ss_te:.4f}")

    # --- radical-class test: does d depend only on rad(N)? ---
    rad = np.ones(len(Ns), dtype=np.int64)
    for i, n in enumerate(Ns):
        m = int(n); r = 1
        while m > 1:
            p = int(spf[m]); r *= p
            while m % p == 0: m //= p
        rad[i] = r
    from collections import defaultdict
    groups = defaultdict(list)
    for i, r in enumerate(rad): groups[int(r)].append(i)
    big = [idxs for idxs in groups.values() if len(idxs) >= 5]
    within = np.mean([np.var(d[idxs]) for idxs in big])
    out(f"[radical test] {len(big)} rad-classes with >=5 members covering "
        f"{sum(len(g) for g in big)} N; mean within-class var {within:.6f} vs total var {np.var(d):.6f} "
        f"(ratio {within/np.var(d):.3f}; ~1 => no radical structure)")
    # scaling pairs d(N) vs d(2N)
    pos = {int(n): i for i, n in enumerate(Ns)}
    pairs = [(d[pos[int(n)]], d[pos[int(2*n)]]) for n in Ns if int(2*n) in pos]
    if pairs:
        pa = np.array(pairs)
        out(f"[scaling] corr(d(N), d(2N)) over {len(pa)} pairs = {pearson(pa[:,0], pa[:,1]):+.4f}")

    # --- h(-4N) on subsample (z=5 only, for cost) ---
    if z == 5:
        sub = [int(n) for n in Ns if n <= 40000 and n % 40 == 2000 % 40]
        hs = np.array([h_minus4N(n) for n in sub])
        ds = np.array([d[pos[n]] for n in sub])
        out(f"[h(-4N)] subsample {len(sub)} N in [2000,40000] step 40: "
            f"corr(d, h) = {pearson(ds, hs):+.4f}; corr(d, h/sqrt(N)) = {pearson(ds, hs/np.sqrt(sub)):+.4f}; "
            f"corr(d, log h) = {pearson(ds, np.log(hs)):+.4f}")

with open(G + "hunt_report.txt", "w") as f:
    f.write("\n".join(report))
print("\nDONE")
