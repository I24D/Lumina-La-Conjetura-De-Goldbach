"""Experimento principal doc 221: descomposicion del dip por los terminos de la
identidad del kernel (doc 220 sec.2).

Para z en {5,11}, N par en [2000, 5e4], p en {7,...,37}, p>z:
  - p | N (alineado): pares de J con p|n (=> p|N-n). Descomposicion de ambos
    lados por la identidad: x1 = rho*log p*M_D(n'), x2 = rho*U_D(n'),
    x3 = -rho*U_{D/p}(n'); T(n) = x1+x2+x3 si p no | n' (estrato generico).
    Masas de subconjuntos v(S) (mismo S en ambos lados) sobre pares mixtos
    genericos -> Shapley y LOTO por termino; sumas con signo S_ij; estrato
    residual (p|n' o p|m') aparte; masas con flip de clasificacion aparte.
  - p no | N (no alineado): sub-masa sobre pares con p|n, descomposicion solo
    del lado n (la identidad no depende de N), companero con T pleno.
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
NPMAX = NMAX // 7 + 2  # cota para n' = n/p
INC = np.array([[(s >> i) & 1 for i in range(3)] for s in range(8)], dtype=float)
W_SHAP = {0: 1/3, 1: 1/6, 2: 1/3}

def shapley(v):
    """v: array 8 (v[0]=0). Devuelve phi (3,) y loto (3,)."""
    phi = np.zeros(3)
    for i in range(3):
        acc = 0.0
        for s in range(8):
            if s >> i & 1:
                continue
            k = bin(s).count('1')
            acc += W_SHAP[k] * (v[s | (1 << i)] - v[s])
        phi[i] = acc
    loto = np.array([v[7] - v[7 & ~(1 << i)] for i in range(3)])
    return phi, loto

# sfrak precalculado (independiente de z)
SFRAK = {N: core.sfrak(N) for N in range(NMIN, NMAX + 1, 2)}

def rho_array(z):
    rho = np.ones(NPMAX + 1, dtype=bool)
    rho[0] = False
    for q in core.primes_upto(z):
        rho[int(q)::int(q)] = False
    return rho

def MD_array(D):
    """M_D(n') = sum_{d|n', d>D} mu(d) por criba, n' <= NPMAX."""
    M = np.zeros(NPMAX + 1)
    mu = core._mu
    for d in range(D + 1, NPMAX + 1):
        if mu[d] != 0:
            M[d::d] += mu[d]
    return M

def classified_prime(D):
    """Clasificacion al nivel n': sf y m_D(n') <= D, n' <= NPMAX."""
    mD = np.ones(NPMAX + 1)
    for q in core.primes_upto(D):
        q = int(q)
        idx = np.arange(q, NPMAX + 1, q)
        mD[idx] = np.minimum(mD[idx] * q, D + 1)
    return core._sf[:NPMAX + 1] & (mD <= D), mD

def side_terms(n1, rho, MDa, U0, Up, logp):
    r = rho[n1]
    return np.stack([r * logp * MDa[n1], r * U0[n1], -(r * Up[n1])])

rows_al = []
rows_un = []
ident_max_err = 0.0
ident_viol = 0

t0 = time.time()
for z in (5, 11):
    plist = [p for p in PRIMES if p > z]
    rho = rho_array(z)
    gen_al = chk_al = gen_un = chk_un = 0
    D = int(NMIN ** 0.5) // 2
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D)
        hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        T, Tcl, cl = build_T(z, D, hi_N)
        U0 = build_T(1, D, NPMAX)[0]
        MDa = MD_array(D)
        clp, _ = classified_prime(D)
        Ucache = {}
        for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2):
            if int(N ** 0.5) // 2 != D:
                continue
            lo, hi = J_range(N)
            cntJ = hi - lo
            sf = SFRAK[N]
            for p in plist:
                logp = np.log(p)
                if p not in Ucache:
                    Ucache[p] = build_T(1, D // p, NPMAX)[0]
                Up = Ucache[p]
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                if idx.size == 0:
                    continue
                n1 = idx // p
                m = N - idx
                mixed = ~(cl[idx] & cl[m])
                prod_full = T[idx] * T[m]
                if N % p == 0:
                    gen_al += 1
                    m1 = m // p
                    gen_mask = (idx % (p * p) != 0) & (m % (p * p) != 0)
                    x = side_terms(n1, rho, MDa, U0, Up, logp)
                    y = side_terms(m1, rho, MDa, U0, Up, logp)
                    # chequeo interno de la identidad sobre el estrato generico
                    err = np.abs(x.sum(0) + 0.0 - T[idx])[gen_mask]
                    err2 = np.abs(y.sum(0) - T[m])[gen_mask]
                    ee = max(err.max() if err.size else 0.0, err2.max() if err2.size else 0.0)
                    ident_max_err = max(ident_max_err, ee)
                    if ee > 1e-8:
                        ident_viol += 1
                    SX = INC @ x
                    SY = INC @ y
                    PROD = SX * SY
                    gm = gen_mask & mixed
                    vA = np.zeros(8); vB = np.zeros(8)
                    if gm.any():
                        P = PROD[:, gm]
                        vA = np.clip(P, 0, None).sum(axis=1)
                        vB = np.clip(-P, 0, None).sum(axis=1)
                    phiA, lotoA = shapley(vA)
                    phiB, lotoB = shapley(vB)
                    Sij = (x[:, gm] @ y[:, gm].T) if gm.any() else np.zeros((3, 3))
                    mm = mixed
                    A_p = float(np.clip(prod_full[mm], 0, None).sum())
                    B_p = float(np.clip(-prod_full[mm], 0, None).sum())
                    A_gen = float(vA[7]); B_gen = float(vB[7])
                    rm = (~gen_mask) & mixed
                    A_res = float(np.clip(prod_full[rm], 0, None).sum())
                    B_res = float(np.clip(-prod_full[rm], 0, None).sum())
                    flip = (clp[n1] & ~cl[idx]) | (clp[m1] & ~cl[m])
                    fm = gm & flip
                    A_flip = float(np.clip(prod_full[fm], 0, None).sum())
                    B_flip = float(np.clip(-prod_full[fm], 0, None).sum())
                    row = {'z': z, 'N': N, 'p': p, 'D': D, 'Sfrak': sf, 'cntJ': cntJ,
                           'cnt_al': int(idx.size), 'cnt_gen': int(gen_mask.sum()),
                           'cnt_res': int((~gen_mask).sum()), 'cnt_mixgen': int(gm.sum()),
                           'cnt_bothcl': int((cl[idx] & cl[m]).sum()),
                           'A_p': A_p, 'B_p': B_p, 'A_gen': A_gen, 'B_gen': B_gen,
                           'A_res': A_res, 'B_res': B_res, 'A_flip': A_flip, 'B_flip': B_flip}
                    for s in range(8):
                        row[f'vA_{s}'] = float(vA[s]); row[f'vB_{s}'] = float(vB[s])
                    for i in range(3):
                        row[f'phiA_{i+1}'] = float(phiA[i]); row[f'phiB_{i+1}'] = float(phiB[i])
                        row[f'lotoA_{i+1}'] = float(lotoA[i]); row[f'lotoB_{i+1}'] = float(lotoB[i])
                    for i in range(3):
                        for j in range(3):
                            row[f'S_{i+1}{j+1}'] = float(Sij[i, j])
                    rows_al.append(row)
                    chk_al += 1
                else:
                    gen_un += 1
                    gen_mask = (idx % (p * p) != 0)
                    x = side_terms(n1, rho, MDa, U0, Up, logp)
                    err = np.abs(x.sum(0) - T[idx])[gen_mask]
                    ee = err.max() if err.size else 0.0
                    ident_max_err = max(ident_max_err, ee)
                    if ee > 1e-8:
                        ident_viol += 1
                    SX = INC @ x
                    PROD = SX * T[m]
                    gm = gen_mask & mixed
                    vA = np.zeros(8); vB = np.zeros(8)
                    if gm.any():
                        P = PROD[:, gm]
                        vA = np.clip(P, 0, None).sum(axis=1)
                        vB = np.clip(-P, 0, None).sum(axis=1)
                    phiA, lotoA = shapley(vA)
                    phiB, lotoB = shapley(vB)
                    A_sub = float(np.clip(prod_full[mixed], 0, None).sum())
                    B_sub = float(np.clip(-prod_full[mixed], 0, None).sum())
                    rm = (~gen_mask) & mixed
                    A_res = float(np.clip(prod_full[rm], 0, None).sum())
                    B_res = float(np.clip(-prod_full[rm], 0, None).sum())
                    row = {'z': z, 'N': N, 'p': p, 'D': D, 'Sfrak': sf, 'cntJ': cntJ,
                           'cnt_sub': int(idx.size), 'cnt_gen': int(gen_mask.sum()),
                           'cnt_res': int((~gen_mask).sum()),
                           'A_sub': A_sub, 'B_sub': B_sub,
                           'A_gen': float(vA[7]), 'B_gen': float(vB[7]),
                           'A_res': A_res, 'B_res': B_res}
                    for s in range(8):
                        row[f'vA_{s}'] = float(vA[s]); row[f'vB_{s}'] = float(vB[s])
                    for i in range(3):
                        row[f'phiA_{i+1}'] = float(phiA[i]); row[f'phiB_{i+1}'] = float(phiB[i])
                        row[f'lotoA_{i+1}'] = float(lotoA[i]); row[f'lotoB_{i+1}'] = float(lotoB[i])
                    rows_un.append(row)
                    chk_un += 1
        D += 1
    print(f"z={z}: alineados gen={gen_al} chk={chk_al}; no alineados gen={gen_un} chk={chk_un}  ({time.time()-t0:.1f}s)")

print(f"Identidad (chequeo interno, estrato generico): peor err = {ident_max_err:.2e}, violaciones = {ident_viol}")

with open('/home/hatch/workspace/goldbach/g221/221_datos.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows_al[0].keys()))
    w.writeheader(); w.writerows(rows_al)
with open('/home/hatch/workspace/goldbach/g221/221_unalineado.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows_un[0].keys()))
    w.writeheader(); w.writerows(rows_un)
print(f"Alineados: {len(rows_al)} filas; no alineados: {len(rows_un)} filas")
