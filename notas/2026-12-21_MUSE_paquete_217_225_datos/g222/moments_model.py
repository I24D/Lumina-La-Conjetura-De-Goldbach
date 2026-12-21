"""Doc 222, paso 5: momentos desde las definiciones (intercambio de divisores).
[T] E[rho(n') 1{d|n'}] = delta_z / d para d rugoso libre de cuadrados
    (la rugosidad solo mira primos <= z, coprimos con d).
=> E[rho M_D]  = delta_z * sum_{d>D, rugoso} mu(d)/d
   E[rho U_D'] = delta_z * sum_{d>D'} mu(d)/d * E[log t],  t ~ I/d,
   con I = intervalo de n' del bloque (N ~ 4D^2): I_p = (4D^2/(3p), 8D^2/(3p)),
   E[log t] = media de log sobre multiplos: aprox log(geometrica) del intervalo/d.
Se compara con los momentos medidos por (z,p,D) de 222_momentos.csv.
"""
import numpy as np
import pandas as pd
from math import log

G = '/home/hatch/workspace/goldbach'
import sys
sys.path.insert(0, f'{G}/g220')
import core
core._init_global(200000)
mu = core._mu
primes = core.primes_upto(200000)

def rough_mask(z, nmax=200000):
    r = np.ones(nmax + 1, dtype=bool)
    r[0] = False
    for q in primes[primes <= z]:
        r[int(q)::int(q)] = False
    return r

mom = pd.read_csv(f'{G}/g222/222_momentos.csv')
for z in (5, 11):
    delta = float(np.prod([1 - 1 / q for q in primes[primes <= z]]))
    r = rough_mask(z)
    dvals = np.arange(0, 200001)
    term = np.where(r & (mu != 0) & (dvals > 0), mu / np.maximum(dvals, 1), 0.0)  # mu(d)/d solo rugosos sqfree
    suffix = np.cumsum(term[::-1])[::-1]  # suffix[D] = sum_{d>D} ...
    print(f"\nz={z} delta_z={delta:.4f}  (E[rho M_D] medido vs modelo delta_z*sum_{{d>D}} mu(d)/d)")
    for D in [22, 40, 55, 80, 111]:
        g = mom[(mom.z == z) & (mom.D == D)] if 'D' in mom.columns else None
        meas = (g.S_rhoMD.sum() / g.cnt.sum()) if g is not None and len(g) else np.nan
        print(f"  D={D:4d}: medido={meas:+.4f}  modelo={delta * suffix[D]:+.4f}")
    # E[rho U_{D/p}] por (p, D): modelo con E[log t] sobre el intervalo
    print(f"  E[rho U_{{D/p}}]: medido vs modelo (por p, D representativo)")
    for p in [7, 13, 37]:
        if p <= z:
            continue
        for D in [40, 80, 111]:
            g = mom[(mom.z == z) & (mom.p == p) & (mom.D == D)]
            if not len(g):
                continue
            meas = g.S_rhoUdp.sum() / g.cnt.sum()
            Dp = D // p
            a, b = 4 * D * D / (3 * p), 8 * D * D / (3 * p)
            # E[log t]: t en (a/d, b/d): media de log uniforme = (b log b - a log a)/(b-a) - 1 por unidad... usar media exacta de log sobre el intervalo
            def meanlog(A, B):
                return (B * np.log(B) - A * np.log(A)) / (B - A) - 1
            ds = dvals[(dvals > Dp) & (dvals <= 200000)]
            tt = term[(dvals > Dp) & (dvals <= 200000)]
            elog = meanlog(a / ds, b / ds)
            model = delta * float((tt * elog).sum())
            print(f"    p={p:2d} D={D:4d} (D/p={Dp:2d}): medido={meas:+.4f}  modelo={model:+.4f}")
