"""Doc 222, medicion 3 (escala del diseno [2000,5e4], solo alineado):
medias sobre el estrato generico mixto alineado de x1, x2, x3 (por simetria
n<->N-n, media de y_j = media de x_j) para los factores gamma_3j, y
sigma(x3) no alineado (sum x3^2 sobre gm) para el coeficiente de correlacion.
"""
import sys, time, csv
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import build_T, J_range, _init_global

_init_global(200000)
PRIMES = [7, 11, 13, 17, 19, 23, 29, 31, 37]
NMIN, NMAX = 2000, 50000
NPMAX = NMAX // 7 + 2

def rho_array(z):
    rho = np.ones(NPMAX + 1, dtype=bool)
    rho[0] = False
    for q in core.primes_upto(z):
        rho[int(q)::int(q)] = False
    return rho

def MD_array(D):
    M = np.zeros(NPMAX + 1)
    mu = core._mu
    for d in range(D + 1, NPMAX + 1):
        if mu[d] != 0:
            M[d::d] += mu[d]
    return M

rows_al = {}
rows_un = {}
t0 = time.time()
for z in (5, 11):
    plist = [p for p in PRIMES if p > z]
    rho = rho_array(z)
    D = int(NMIN ** 0.5) // 2
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D)
        hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        T, Tcl, cl = build_T(z, D, hi_N)
        U0 = build_T(1, D, NPMAX)[0]
        MDa = MD_array(D)
        Ucache = {p: build_T(1, D // p, NPMAX)[0] for p in plist}
        for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2):
            if int(N ** 0.5) // 2 != D:
                continue
            lo, hi = J_range(N)
            for p in plist:
                Up = Ucache[p]
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                if idx.size == 0:
                    continue
                n1 = idx // p
                m = N - idx
                r = rho[n1]
                x1 = r * np.log(p) * MDa[n1]
                x2 = r * U0[n1]
                x3 = -(r * Up[n1])
                mixed = ~(cl[idx] & cl[m])
                if N % p == 0:
                    gen_mask = (idx % (p * p) != 0) & (m % (p * p) != 0)
                    gm = gen_mask & mixed
                    rows_al[(z, N, p)] = dict(cnt=int(gm.sum()), Sx1=float(x1[gm].sum()),
                                              Sx2=float(x2[gm].sum()), Sx3=float(x3[gm].sum()))
                else:
                    gen_mask = (idx % (p * p) != 0)
                    gm = gen_mask & mixed
                    rows_un[(z, N, p)] = dict(cnt=int(gm.sum()), Sx3=float(x3[gm].sum()),
                                              Sx32=float((x3[gm] ** 2).sum()))
        D += 1
    print(f"z={z} ok ({time.time()-t0:.1f}s)")

with open('/home/hatch/workspace/goldbach/g222/222_gmmeans.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['z', 'N', 'p', 'cnt_gm', 'Sx1', 'Sx2', 'Sx3'])
    for (z, N, p), r in sorted(rows_al.items()):
        w.writerow([z, N, p, r['cnt'], r['Sx1'], r['Sx2'], r['Sx3']])
with open('/home/hatch/workspace/goldbach/g222/222_unx32.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['z', 'N', 'p', 'cnt_gm', 'Sx3', 'Sx32'])
    for (z, N, p), r in sorted(rows_un.items()):
        w.writerow([z, N, p, r['cnt'], r['Sx3'], r['Sx32']])
print(f"alineados {len(rows_al)}, no alineados {len(rows_un)}")
