"""Validacion del dip de 13|N en D(N)/N (doc 219 sec.4): serie z=5, N pares [2000, 2e5].
Objetivo: media D(N)/N con 13∤N = 0.1258; con 13|N = 0.0982 (dip -22%)."""
import sys, time
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
from core import build_T, J_range

t0 = time.time()
NMIN, NMAX = 2000, 200000
vals = {}  # N -> D_def(N)/N
D = int(NMIN ** 0.5) // 2
while True:
    lo_N = max(NMIN, 4 * D * D)
    hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
    if lo_N > NMAX:
        break
    T, Tcl, cl = build_T(5, D, hi_N)
    for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2):
        if int(N ** 0.5) // 2 != D:
            continue
        lo, hi = J_range(N)
        a = T[lo:hi]; b = T[N - hi + 1:N - lo + 1][::-1]
        SJ = float((a * b).sum())
        acl = Tcl[lo:hi]; bcl = Tcl[N - hi + 1:N - lo + 1][::-1]
        S0 = float((acl * bcl).sum())
        vals[N] = (S0 - SJ) / N
    D += 1
    if 4 * D * D > NMAX:
        break

arr_no = np.array([v for n, v in vals.items() if n % 13 != 0])
arr_si = np.array([v for n, v in vals.items() if n % 13 == 0])
print(f"N pares calculados: {len(vals)}  ({time.time()-t0:.1f}s)")
print(f"media D(N)/N, 13∤N: {arr_no.mean():.4f}  (doc 219: 0.1258)  n={len(arr_no)}")
print(f"media D(N)/N, 13|N: {arr_si.mean():.4f}  (doc 219: 0.0982)  n={len(arr_si)}")
dip = (arr_si.mean() - arr_no.mean()) / arr_no.mean()
print(f"dip relativo: {dip*100:.1f}%  (doc 219: -22%)")
ok = abs(arr_no.mean() - 0.1258) < 0.002 and abs(arr_si.mean() - 0.0982) < 0.002
print("VALIDACION DIP:", "OK" if ok else "FALLO")
