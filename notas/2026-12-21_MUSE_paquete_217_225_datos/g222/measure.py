"""Doc 222, medicion complementaria sobre el diseno [2000, 5e4] (mismo
instrumento que g221/main.py, core.py sin modificar):
- Alineado (p|N), estrato generico mixto: a33, b33 (masas A/B puras del
  producto x3*y3; a33-b33 debe reproducir S_33 del CSV de g221).
- No alineado (p no|N), estrato generico mixto con p|n: conteos y sumas para
  el test de factorizacion de U~_3: cnt, Sx3, ST, Sx3T (=U~_3, contraste),
  ST2.
- Momentos sobre n' (cada aparicion n'=n/p en J, alineado y no alineado),
  por (z,p,D): cnt, S_rhoUdp, S_rhoUdp2, S_rhoAbsUdp, S_rhoMD, S_rhoUD,
  S_rhoW2 con W = U_D - U_{D/p}; y momentos del socio T en J: por (z,D):
  cntJtot, S_T_J, S_T2_J (sobre n en J, todos los N del bloque).
Generados = chequeados, sin submuestreo.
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

mom = {}    # (z,p,D) -> dict de acumulados sobre n'
pal = {}    # (z,N,p) -> fila alineada (a33,b33)
pun = {}    # (z,N,p) -> fila no alineada (factorizacion)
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
                # momentos sobre n' (todas las apariciones)
                r = rho[n1]
                u = Up[n1]
                key = (z, p, D)
                mm = mom.setdefault(key, dict(cnt=0, S1=0.0, S2=0.0, SA=0.0, SM=0.0, SU=0.0, SW=0.0))
                mm['cnt'] += int(idx.size)
                mm['S1'] += float((r * u).sum())
                mm['S2'] += float((r * u * u).sum())
                mm['SA'] += float((r * np.abs(u)).sum())
                mm['SM'] += float((r * MDa[n1]).sum())
                mm['SU'] += float((r * U0[n1]).sum())
                mm['SW'] += float((r * (U0[n1] - u) ** 2).sum())
                x3 = -(r * u)
                mixed = ~(cl[idx] & cl[m])
                if N % p == 0:
                    m1 = m // p
                    gen_mask = (idx % (p * p) != 0) & (m % (p * p) != 0)
                    gm = gen_mask & mixed
                    y3 = -(rho[m1] * Up[m1])
                    pr = x3[gm] * y3[gm]
                    pal[(z, N, p)] = dict(a33=float(np.clip(pr, 0, None).sum()),
                                          b33=float(np.clip(-pr, 0, None).sum()),
                                          cnt_gm=int(gm.sum()))
                else:
                    gen_mask = (idx % (p * p) != 0)
                    gm = gen_mask & mixed
                    Tm = T[m]
                    pun[(z, N, p)] = dict(cnt_gm=int(gm.sum()),
                                          Sx3=float(x3[gm].sum()),
                                          ST=float(Tm[gm].sum()),
                                          Sx3T=float((x3[gm] * Tm[gm]).sum()),
                                          ST2=float((Tm[gm] ** 2).sum()))
        D += 1
    print(f"z={z} ok ({time.time()-t0:.1f}s)")

with open('/home/hatch/workspace/goldbach/g222/222_momentos.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['z', 'p', 'D', 'cnt', 'S_rhoUdp', 'S_rhoUdp2', 'S_rhoAbsUdp', 'S_rhoMD', 'S_rhoUD', 'S_rhoW2'])
    for (z, p, D), mm in sorted(mom.items()):
        w.writerow([z, p, D, mm['cnt'], mm['S1'], mm['S2'], mm['SA'], mm['SM'], mm['SU'], mm['SW']])
with open('/home/hatch/workspace/goldbach/g222/222_a33.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['z', 'N', 'p', 'a33', 'b33', 'cnt_gm'])
    for (z, N, p), r in sorted(pal.items()):
        w.writerow([z, N, p, r['a33'], r['b33'], r['cnt_gm']])
with open('/home/hatch/workspace/goldbach/g222/222_unfact.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['z', 'N', 'p', 'cnt_gm', 'Sx3', 'ST', 'Sx3T', 'ST2'])
    for (z, N, p), r in sorted(pun.items()):
        w.writerow([z, N, p, r['cnt_gm'], r['Sx3'], r['ST'], r['Sx3T'], r['ST2']])
print(f"Alineados: {len(pal)}; no alineados: {len(pun)}; momentos: {len(mom)} claves")
