"""Doc 222, medicion 2: extension de escala N en [1e5, 2e5], p en {7,13}
(z=5) y p=13 (z=11). Replica la contabilidad de g221/main.py (Shapley A/B,
S_ij, residual) en ese rango + a33/b33 + medias gm + momentos sobre n'.
Sirve para ensamblar kappa_d teorico a la escala donde kappa_d medido es
0.0847 (z=5, p=13) y 0.0547 (z=11, p=13) en el rango completo.
"""
import sys, time, csv
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import build_T, J_range, _init_global

_init_global(200000)
CASES = [(5, 7), (5, 13), (11, 13)]
NMIN, NMAX = 100000, 200000
NPMAX = NMAX // 7 + 2
INC = np.array([[(s >> i) & 1 for i in range(3)] for s in range(8)], dtype=float)
W_SHAP = {0: 1/3, 1: 1/6, 2: 1/3}

def shapley(v):
    phi = np.zeros(3)
    for i in range(3):
        acc = 0.0
        for s in range(8):
            if s >> i & 1:
                continue
            k = bin(s).count('1')
            acc += W_SHAP[k] * (v[s | (1 << i)] - v[s])
        phi[i] = acc
    return phi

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

SFRAK = {N: core.sfrak(N) for N in range(NMIN, NMAX + 1, 2)}
rows_al, rows_un, mom = [], [], {}
t0 = time.time()
for z in sorted(set(c[0] for c in CASES)):
    plist = sorted(set(c[1] for c in CASES if c[0] == z))
    rho = rho_array(z)
    D = int(NMIN ** 0.5) // 2
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D)
        hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        if hi_N >= NMIN:
            T, Tcl, cl = build_T(z, D, hi_N)
            U0 = build_T(1, D, NPMAX)[0]
            MDa = MD_array(D)
            Ucache = {p: build_T(1, D // p, NPMAX)[0] for p in plist}
            for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2):
                if int(N ** 0.5) // 2 != D:
                    continue
                lo, hi = J_range(N)
                sf = SFRAK[N]
                for p in plist:
                    Up = Ucache[p]
                    logp = np.log(p)
                    start = ((lo + p - 1) // p) * p
                    idx = np.arange(start, hi, p)
                    if idx.size == 0:
                        continue
                    n1 = idx // p
                    m = N - idx
                    r = rho[n1]
                    key = (z, p, D)
                    mm = mom.setdefault(key, dict(cnt=0, S1=0.0, S2=0.0, SA=0.0, SM=0.0, SU=0.0))
                    u = Up[n1]
                    mm['cnt'] += int(idx.size); mm['S1'] += float((r * u).sum())
                    mm['S2'] += float((r * u * u).sum()); mm['SA'] += float((r * np.abs(u)).sum())
                    mm['SM'] += float((r * MDa[n1]).sum()); mm['SU'] += float((r * U0[n1]).sum())
                    x = np.stack([r * logp * MDa[n1], r * U0[n1], -(r * u)])
                    mixed = ~(cl[idx] & cl[m])
                    prod_full = T[idx] * T[m]
                    if N % p == 0:
                        m1 = m // p
                        gen_mask = (idx % (p * p) != 0) & (m % (p * p) != 0)
                        y = np.stack([rho[m1] * logp * MDa[m1], rho[m1] * U0[m1], -(rho[m1] * Up[m1])])
                        SX = INC @ x; SY = INC @ y; PROD = SX * SY
                        gm = gen_mask & mixed
                        vA = np.clip(PROD[:, gm], 0, None).sum(axis=1) if gm.any() else np.zeros(8)
                        vB = np.clip(-PROD[:, gm], 0, None).sum(axis=1) if gm.any() else np.zeros(8)
                        phiA = shapley(vA); phiB = shapley(vB)
                        Sij = (x[:, gm] @ y[:, gm].T) if gm.any() else np.zeros((3, 3))
                        pr33 = (x[2][gm] * y[2][gm]) if gm.any() else np.array([])
                        rm = (~gen_mask) & mixed
                        row = dict(z=z, N=N, p=p, D=D, Sfrak=sf, cnt_gm=int(gm.sum()),
                                   A_gen=float(vA[7]), B_gen=float(vB[7]),
                                   A_res=float(np.clip(prod_full[rm], 0, None).sum()),
                                   B_res=float(np.clip(-prod_full[rm], 0, None).sum()),
                                   A_p=float(np.clip(prod_full[mixed], 0, None).sum()),
                                   B_p=float(np.clip(-prod_full[mixed], 0, None).sum()),
                                   a33=float(np.clip(pr33, 0, None).sum()) if pr33.size else 0.0,
                                   b33=float(np.clip(-pr33, 0, None).sum()) if pr33.size else 0.0,
                                   Sx1=float(x[0][gm].sum()), Sx2=float(x[1][gm].sum()), Sx3=float(x[2][gm].sum()))
                        for i in range(3):
                            row[f'phiA_{i+1}'] = float(phiA[i]); row[f'phiB_{i+1}'] = float(phiB[i])
                            for j in range(3):
                                row[f'S_{i+1}{j+1}'] = float(Sij[i, j])
                        for s in range(8):
                            row[f'vA_{s}'] = float(vA[s]); row[f'vB_{s}'] = float(vB[s])
                        rows_al.append(row)
                    else:
                        gen_mask = (idx % (p * p) != 0)
                        SX = INC @ x
                        PROD = SX * T[m]
                        gm = gen_mask & mixed
                        vA = np.clip(PROD[:, gm], 0, None).sum(axis=1) if gm.any() else np.zeros(8)
                        vB = np.clip(-PROD[:, gm], 0, None).sum(axis=1) if gm.any() else np.zeros(8)
                        phiA = shapley(vA); phiB = shapley(vB)
                        rm = (~gen_mask) & mixed
                        row = dict(z=z, N=N, p=p, D=D, Sfrak=sf, cnt_gm=int(gm.sum()),
                                   A_gen=float(vA[7]), B_gen=float(vB[7]),
                                   A_res=float(np.clip(prod_full[rm], 0, None).sum()),
                                   B_res=float(np.clip(-prod_full[rm], 0, None).sum()),
                                   A_sub=float(np.clip(prod_full[mixed], 0, None).sum()),
                                   B_sub=float(np.clip(-prod_full[mixed], 0, None).sum()),
                                   Sx3=float(x[2][gm].sum()), ST=float(T[m][gm].sum()),
                                   Sx3T=float((x[2][gm] * T[m][gm]).sum()))
                        for i in range(3):
                            row[f'phiA_{i+1}'] = float(phiA[i]); row[f'phiB_{i+1}'] = float(phiB[i])
                        for s in range(8):
                            row[f'vA_{s}'] = float(vA[s]); row[f'vB_{s}'] = float(vB[s])
                        rows_un.append(row)
        D += 1
    print(f"z={z} ok ({time.time()-t0:.1f}s)")

with open('/home/hatch/workspace/goldbach/g222/222_big_al.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows_al[0].keys())); w.writeheader(); w.writerows(rows_al)
with open('/home/hatch/workspace/goldbach/g222/222_big_un.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows_un[0].keys())); w.writeheader(); w.writerows(rows_un)
with open('/home/hatch/workspace/goldbach/g222/222_big_mom.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['z', 'p', 'D', 'cnt', 'S_rhoUdp', 'S_rhoUdp2', 'S_rhoAbsUdp', 'S_rhoMD', 'S_rhoUD'])
    for (z, p, D), mm in sorted(mom.items()):
        w.writerow([z, p, D, mm['cnt'], mm['S1'], mm['S2'], mm['SA'], mm['SM'], mm['SU']])
print(f"alineados {len(rows_al)}, no alineados {len(rows_un)}")
