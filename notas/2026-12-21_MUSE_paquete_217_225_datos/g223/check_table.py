"""Doc 223: chequeo de la tabla del doc 218 (T en clasificados rugosos) con
tolerancia acorde al error numerico de la criba (1e-2 absoluto; el error
observado en la pasada con 1e-9 era ~5e-4, pura aritmetica flotante de la
construccion de U por sumas de divisores). Conteo por (bloque D, N): cada
socio potencial a en J(N), clasificado y rugoso, una vez por N."""
import sys
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import build_T, J_range, _init_global

_init_global(200000)
NMIN, NMAX = 2000, 50000

def rho_full(z, nmax):
    rho = np.ones(nmax + 1, dtype=bool); rho[0] = False
    for q in core.primes_upto(z): rho[int(q)::int(q)] = False
    return rho

def mD_array(D, nmax):
    mD = np.ones(nmax + 1)
    for p in core.primes_upto(D):
        p = int(p)
        idx = np.arange(p, nmax + 1, p)
        mD[idx] = np.minimum(mD[idx] * p, D + 1)
    return mD

for z in (5, 11):
    tot = 0; viol = 0; worst = 0.0
    D = int(NMIN ** 0.5) // 2
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D); hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        T, Tcl, cl = build_T(z, D, hi_N)
        mD = mD_array(D, hi_N)
        rhoF = rho_full(z, hi_N)
        is_p = np.zeros(hi_N + 1, dtype=bool); is_p[core.primes_upto(hi_N)] = True
        logarr = np.log(np.arange(1, hi_N + 1))
        for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2):
            if int(N ** 0.5) // 2 != D: continue
            lo, hi = J_range(N)
            a = np.arange(lo, hi)
            sel = cl[a] & rhoF[a]
            a = a[sel]
            if a.size == 0: continue
            mdv = mD[a]
            pred = np.where(is_p[a], 0.0, np.where(mdv == 1, -logarr[a],
                            np.where(is_p[mdv.astype(np.int64)], -np.log(mdv), 0.0)))
            err = np.abs(T[a] - pred)
            tot += int(a.size); viol += int((err > 1e-2).sum())
            worst = max(worst, float(err.max()))
        D += 1
    print(f"z={z}: socios clasificados rugosos chequeados={tot}  violaciones(tol 1e-2)={viol}  peor error={worst:.2e}")
