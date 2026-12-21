#!/usr/bin/env python3
"""Doc 219 - rebuild of doc 218 finite-regime computation + defect series.

Kernel (doc 218 / docs 197-200):
  T(n) = rho_z(n) * U_D(n),  U_D(n) = sum_{d|n, d>D} mu(d) log(n/d)
       = Lambda(n) - sum_{d|n, d<=D} mu(d) log(n/d)
  D = floor(sqrt(N)/2), J = (N/3, 2N/3), S_J(N) = sum_{n in J} T(n) T(N-n)
  Sfrak(N) = 2 * prod_{p>2} (1 - 1/(p-1)^2) * prod_{p|N, p>2} (p-1)/(p-2)

Decomposition (doc 218 sec. 4.1): a side is "classified" if squarefree with
m(n) = prod_{p|n, p<=D} p <= D.  S_0 = sum over pairs with both sides
classified-or-T=0.  Mixed pairs = the rest.
  A_mix = positive mass over mixed pairs, B_mix = -negative mass over mixed.
  Defect D(N) = B_mix - A_mix = S_0(N) - S_J(N).
"""
import numpy as np, math, sys, time, json

X = 200000
t0 = time.time()

# ---------- sieves up to X ----------
spf = np.zeros(X + 1, dtype=np.int64)
for i in range(2, X + 1):
    if spf[i] == 0:
        spf[i] = i
        if i * i <= X:
            for j in range(i * i, X + 1, i):
                if spf[j] == 0:
                    spf[j] = i
spf[1] = 1
is_prime = (spf == np.arange(X + 1)); is_prime[0] = False; is_prime[1] = False
mu = np.ones(X + 1, dtype=np.int64); mu[0] = 0
sqf = np.ones(X + 1, dtype=bool)
Omega = np.zeros(X + 1, dtype=np.int64)
Lam = np.zeros(X + 1)
nn = np.arange(X + 1)
# multiplicity via spf walk
for n in range(2, X + 1):
    p = spf[n]; m = n // p; c = 1
    while m % p == 0:
        m //= p; c += 1
    Omega[n] = Omega[m] + c
    if c >= 2: sqf[n] = False
    mu[n] = mu[m] * (0 if c >= 2 else -1)
    Lam[n] = math.log(p) if m == 1 else 0.0
logn = np.zeros(X + 1); logn[1:] = np.log(nn[1:])

# ---------- 2*C2 ----------
LIM = 10**6
sv = bytearray(b"\x01") * (LIM + 1); sv[0] = sv[1] = 0
for i in range(2, int(LIM**0.5) + 1):
    if sv[i]: sv[i*i::i] = b"\x00" * ((LIM - i*i)//i + 1)
logC = 0.0
for p in range(3, LIM + 1):
    if sv[p]: logC += math.log1p(-1.0 / (p - 1) ** 2)
C2x2 = 2.0 * math.exp(logC)
print(f"2C2 = {C2x2:.13f}  (theory 1.3203236316937392)", flush=True)

def sfrak(N):
    # distinct odd prime divisors of N
    v = C2x2; m = N
    while m > 1:
        p = int(spf[m])
        while m % p == 0: m //= p
        if p > 2: v *= (p - 1) / (p - 2)
    return v

s30030 = sfrak(30030)
print(f"Sfrak(30030) = {s30030:.5f}  (doc 218: 5.12126)", flush=True)
assert abs(s30030 - 5.12126) < 2e-5, "Sfrak validation FAILED"

# ---------- brute-force T for validation ----------
def brute_T(n, D, z):
    if n == 1: return 0.0
    # rho
    m = n
    while m > 1:
        p = int(spf[m])
        if p <= z: return 0.0
        while m % p == 0: m //= p
    # divisors via factorization
    fac = {}
    m = n
    while m > 1:
        p = int(spf[m]); c = 0
        while m % p == 0: m //= p; c += 1
        fac[p] = c
    divs = [1]
    for p, c in fac.items():
        divs = [d * p**k for d in divs for k in range(c + 1)]
    s = 0.0
    for d in divs:
        if d > D and mu[d] != 0:
            s += mu[d] * math.log(n / d)
    return s

rng = np.random.default_rng(218)
bad = 0
for _ in range(2000):
    n = int(rng.integers(2, X + 1)); D = int(rng.integers(2, 224)); z = int(rng.choice([5, 11]))
    # sieve U for this (n, D): direct formula Lambda - sum_{d|n, d<=D}
    m = n; fac = {}
    while m > 1:
        p = int(spf[m]); c = 0
        while m % p == 0: m //= p; c += 1
        fac[p] = c
    divs = [1]
    for p, c in fac.items():
        divs = [d * p**k for d in divs for k in range(c + 1)]
    s_le = sum(mu[d] * math.log(n / d) for d in divs if d <= D)
    U = Lam[n] - s_le
    rho = 0.0 if any(p <= z for p in fac) else 1.0
    if abs(rho * U - brute_T(n, D, z)) > 1e-9: bad += 1
print(f"brute vs formula T: 2000 samples, {bad} discrepancies", flush=True)
assert bad == 0

def brute_SJ(N, z):
    D = int(math.isqrt(N) // 2)
    lo = N // 3 + 1; hi = (2 * N - 1) // 3
    return sum(brute_T(n, D, z) * brute_T(N - n, D, z) for n in range(lo, hi + 1)), D

b3000, D3000 = brute_SJ(3000, 5)
print(f"brute S_J(3000, z=5) = {b3000:.6f} (doc 218: 199.302215), D={D3000}", flush=True)
assert abs(b3000 - 199.302215) < 1e-3, "brute S_J(3000) FAILED"

# ---------- main sweep ----------
ZS = [5, 11]
rho = {z: np.where((nn == 1) | (spf > z), 1.0, 0.0) for z in ZS}
res = {z: {} for z in ZS}   # N -> (S, S0, Amix, Bmix)

Dmax = int(math.isqrt(X) // 2)
for D in range(2, Dmax + 1):
    Nlo = max(30, 4 * D * D); Nhi = min(X, 4 * (D + 1) * (D + 1) - 1)
    if Nlo > Nhi: continue
    Xb = Nhi
    M = np.zeros(Xb + 1); W = np.zeros(Xb + 1)
    for d in range(1, D + 1):
        md = mu[d]
        if md != 0:
            M[d::d] += md
            if d > 1: W[d::d] += md * logn[d]
    U = Lam[:Xb + 1] - logn[:Xb + 1] * M + W
    U[0] = 0.0
    # classification (z-independent)
    mfac = np.ones(Xb + 1, dtype=np.int64)
    for p in range(2, D + 1):
        if is_prime[p]: mfac[p::p] *= p
    classified = sqf[:Xb + 1] & (mfac <= D)
    Tz = {}; Tclz = {}; czz = {}
    for z in ZS:
        T = rho[z][:Xb + 1] * U
        Tz[z] = T
        Tclz[z] = np.where(classified, T, 0.0)
        czz[z] = classified | (rho[z][:Xb + 1] == 0) | (np.abs(T) < 1e-9)
    for N in range(Nlo + (Nlo & 1), Nhi + 1, 2):
        lo = N // 3 + 1; hi = (2 * N - 1) // 3
        idx = slice(lo, hi + 1); ridx = slice(N - hi, N - lo + 1)
        for z in ZS:
            T = Tz[z]
            t1 = T[idx]; t2 = T[ridx][::-1]
            prod = t1 * t2
            S = float(prod.sum())
            S0 = float((Tclz[z][idx] * Tclz[z][ridx][::-1]).sum())
            mixed = ~(czz[z][idx] & czz[z][ridx][::-1])
            pm = prod[mixed]
            Amix = float(pm[pm > 0].sum()); Bmix = float(-pm[pm < 0].sum())
            res[z][N] = (S, S0, Amix, Bmix)
    if D % 50 == 0: print(f"  D={D} done, t={time.time()-t0:.0f}s", flush=True)

print(f"sweep done, t={time.time()-t0:.0f}s", flush=True)

# ---------- validations against doc 218 ----------
def quot(z, N):
    S = res[z][N][0]; return S / (N * sfrak(N))

for z in ZS:
    qs = {N: quot(z, N) for N in res[z]}
    worst = min(qs, key=qs.get)
    print(f"z={z}: worst quotient {qs[worst]:.6f} at N={worst}; negatives: "
          f"{sum(1 for v in qs.values() if v < 0)}", flush=True)
    if z == 5:
        assert worst == 12484 and abs(qs[worst] + 0.049366) < 5e-4, "z=5 worst FAILED"
    if z == 11:
        negs = [N for N, v in qs.items() if v < -1e-12]
        assert negs == [155224] and abs(qs[155224] + 0.000732) < 5e-4, f"z=11 FAILED {negs}"

N = 12484; Sf = sfrak(N); S, S0, Amix, Bmix = res[5][N]
print(f"N=12484 z=5: S/(NS)={S/(N*Sf):.4f} (doc -0.0494), S0/(NS)={S0/(N*Sf):.4f} (doc +0.0467), "
      f"A_tot/(NS)={(S0+Amix)/(N*Sf):.4f} (doc 0.0502), B/(NS)={Bmix/(N*Sf):.4f} (doc 0.0995), "
      f"D/(NS)={(Bmix-Amix)/(N*Sf):.4f}", flush=True)
assert abs(S / (N * Sf) + 0.0494) < 2e-3 and abs(S0 / (N * Sf) - 0.0467) < 2e-3
assert abs((S0 + Amix) / (N * Sf) - 0.0502) < 2e-3 and abs(Bmix / (N * Sf) - 0.0995) < 2e-3
# sieve S_J(3000) cross-check
assert abs(res[5][3000][0] - b3000) < 1e-6 * max(1, abs(b3000)), "sieve vs brute S_J(3000) FAILED"
print("ALL VALIDATIONS PASSED", flush=True)

# ---------- save ----------
np.savez_compressed("/home/hatch/workspace/goldbach/g219/series.npz",
                    **{f"z{z}": np.array([[N, *res[z][N]] for N in sorted(res[z])]) for z in ZS})
with open("/home/hatch/workspace/goldbach/g219/sfrak_cache.json", "w") as f:
    json.dump({str(N): sfrak(N) for z in ZS for N in res[z]}, f)
print("saved series.npz", flush=True)
