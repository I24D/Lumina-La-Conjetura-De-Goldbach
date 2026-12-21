"""Experimento principal doc 220: auto-similitud del canal mixto.
Para N par en [2000, 5e4], p en {7,...,37} con p|N, p>z, z en {5,11}:
  A^(p)(N), B^(p)(N): sub-masas mixtas sobre pares con p|n.
  Comparaciones a nivel M=N/p con umbrales D1=floor(sqrt(M)/2) (ingenuo),
  D2=floor(D(N)/p) (guiado por la derivacion), D3=D(N) (congelado).
Ademas: chequeo numerico de la identidad del kernel U_D(p n')."""
import sys, time, csv, random
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import build_T, mixed_masses, _init_global

_init_global(200000)

# ---------- chequeo de la identidad del kernel ----------
# U_D(p n') = log p * M_D(n') + U_D(n') - U_{floor(D/p)}(n'),  p>z, p no | n'
# U_D se obtiene de build_T con z=1 (rho == 1).
def U_of(D, nmax):
    T, _, _ = build_T(1, D, nmax)
    return T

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

random.seed(220)
maxn = 200000
tests = 0; fails = 0; worst = 0.0
cacheU = {}
for _ in range(300):
    p = random.choice([7, 11, 13, 17, 19, 23, 29, 31, 37])
    n1 = random.randint(50, 3000)
    if n1 % p == 0:
        continue
    D = random.choice([22, 40, 55, 80, 111])
    pn = p * n1
    if pn > maxn:
        continue
    for DD in {D, D // p}:
        if DD not in cacheU:
            cacheU[DD] = U_of(DD, maxn)
    UDpn = cacheU[D][pn]
    UD = cacheU[D][n1]
    UDp = cacheU[D // p][n1]
    MD = sum(int(core._mu[d]) for d in divisors(n1) if d > D)
    rhs = np.log(p) * MD + UD - UDp
    err = abs(UDpn - rhs)
    worst = max(worst, err)
    tests += 1
    if err > 1e-8:
        fails += 1
print(f"Identidad kernel: {tests} tests, {fails} fallos, peor |err| = {worst:.2e}")

# ---------- experimento principal ----------
PRIMES = [7, 11, 13, 17, 19, 23, 29, 31, 37]
NMIN, NMAX = 2000, 50000
rows = []
t0 = time.time()
for z in (5, 11):
    plist = [p for p in PRIMES if p > z]
    # arrays a nivel M (<= 50000/7 = 7142) cacheados por D*
    MMAX = NMAX // 7
    arr_cache = {}
    def arr_level(Dstar):
        if Dstar not in arr_cache:
            arr_cache[Dstar] = build_T(z, max(Dstar, 1), MMAX)
        return arr_cache[Dstar]
    D = int(NMIN ** 0.5) // 2
    gen = 0; chk = 0
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D)
        hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        T, Tcl, cl = build_T(z, D, hi_N)
        for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2):
            if int(N ** 0.5) // 2 != D:
                continue
            ps = [p for p in plist if N % p == 0]
            if not ps:
                continue
            A_tot, B_tot = mixed_masses(T, cl, N)
            for p in ps:
                gen += 1
                Ap, Bp = mixed_masses(T, cl, N, p_mult=p)
                M = N // p
                out = {'z': z, 'N': N, 'p': p, 'M': M, 'D_N': D,
                       'A_p': Ap, 'B_p': Bp, 'A_mixN': A_tot, 'B_mixN': B_tot}
                for tag, Dstar in (('1', int(M ** 0.5) // 2), ('2', D // p), ('3', D)):
                    Tl, _, cll = arr_level(Dstar)
                    Am, Bm = mixed_masses(Tl, cll, M)
                    out[f'A_M{tag}'] = Am
                    out[f'B_M{tag}'] = Bm
                    out[f'D{tag}'] = Dstar
                rows.append(out)
                chk += 1
        D += 1
    print(f"z={z}: pares (N,p) generados={gen} chequeados={chk}  ({time.time()-t0:.1f}s)")

with open('/home/hatch/workspace/goldbach/g220/220_datos.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print(f"Total filas: {len(rows)} -> g220/220_datos.csv")
