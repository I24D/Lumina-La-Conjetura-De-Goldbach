"""Doc 223, medicion fina de los residuos dentro de clase:
(a) Alineado gm: descomposicion por CELDAS DE VENTANA de n' y m':
    W0: x3 = 0 ;  WL: x3 = log n' (celda del lema de signo, U_{D/p}(n')=-log n');
    WO: resto (incluye x3<0 de celdas frontera). Por (z,N,p,clase-par,celdaL,celdaR):
    cnt, Sx3y3, Sx3, Sy3.
(b) Unilateral gm: socios clase M3 (no clasificado, omega=3) subdivididos por
    (rho(socio), libre de cuadrados): cnt, Sx3, ST, Sx3T por (z,N,p,sub).
Mismo instrumento/diseno que measure_decomp.py. Generados = chequeados.
"""
import sys, time, csv, os
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import build_T, J_range, _init_global

_init_global(200000)
PRIMES = [7, 11, 13, 17, 19, 23, 29, 31, 37]
NMIN, NMAX = 2000, 50000
NPMAX = NMAX // 7 + 2
OUT = '/home/hatch/workspace/goldbach/g223'
CP = ['CC', 'CM', 'MC', 'MM']
CELL = ['W0', 'WL', 'WO']

def rho_array(z):
    rho = np.ones(NPMAX + 1, dtype=bool); rho[0] = False
    for q in core.primes_upto(z): rho[int(q)::int(q)] = False
    return rho

def rho_full(z, nmax):
    rho = np.ones(nmax + 1, dtype=bool); rho[0] = False
    for q in core.primes_upto(z): rho[int(q)::int(q)] = False
    return rho

def aux_arrays(D, nmax):
    omega = np.zeros(nmax + 1, dtype=np.int64)
    for p in core.primes_upto(nmax):
        omega[int(p)::int(p)] += 1
    return omega

al_cell = {}  # (z,N,p,cp,cl,cr) -> [cnt,Sxy,Sx,Sy]
un_m3 = {}    # (z,N,p,sub) -> [cnt,Sx3,ST,Sx3T]; sub = rho(0/1) x sf(0/1) -> 'r{rho}s{sf}'
app_cell = {}  # (z,p,cell) -> [cnt,Sx3,Sx32] sobre TODAS las apariciones n' (como momentos g222)
t0 = time.time()
for z in (5, 11):
    plist = [p for p in PRIMES if p > z]
    rho = rho_array(z)
    D = int(NMIN ** 0.5) // 2
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D); hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        T, Tcl, cl = build_T(z, D, hi_N)
        omega = aux_arrays(D, hi_N)
        rhoF = rho_full(z, hi_N)
        sf = core._sf[:hi_N + 1]
        Ucache = {p: build_T(1, D // p, NPMAX)[0] for p in plist}
        logn1 = np.zeros(NPMAX + 1); logn1[1:] = np.log(np.arange(1, NPMAX + 1))
        for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2):
            if int(N ** 0.5) // 2 != D: continue
            lo, hi = J_range(N)
            for p in plist:
                Up = Ucache[p]
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                if idx.size == 0: continue
                n1 = idx // p
                m = N - idx
                x3 = -(rho[n1] * Up[n1])
                # apariciones: celda de ventana de cada n' (todas, como en momentos)
                cap = np.full(idx.shape, 2, dtype=np.int64)
                cap[np.abs(x3) < 1e-12] = 0
                cap[(np.abs(x3) >= 1e-12) & (np.abs(x3 - logn1[n1]) < 1e-6)] = 1
                for a in range(3):
                    sel = cap == a
                    if sel.any():
                        e = app_cell.setdefault((z, p, CELL[a]), [0, 0.0, 0.0])
                        e[0] += int(sel.sum()); e[1] += float(x3[sel].sum())
                        e[2] += float((x3[sel] ** 2).sum())
                mixed = ~(cl[idx] & cl[m])
                if N % p == 0:
                    m1 = m // p
                    gen_mask = (idx % (p * p) != 0) & (m % (p * p) != 0)
                    gm = gen_mask & mixed
                    if not gm.any(): continue
                    y3 = -(rho[m1] * Up[m1])
                    xx = x3[gm]; yy = y3[gm]; ii = idx[gm]; mm_ = m[gm]
                    n1g = n1[gm]; m1g = m1[gm]
                    cp_code = np.where(cl[ii], 0, 1) * 2 + np.where(cl[mm_], 0, 1)
                    def cell(x, nn):
                        c = np.full(x.shape, 2, dtype=np.int64)       # WO
                        c[np.abs(x) < 1e-12] = 0                        # W0
                        c[(np.abs(x) >= 1e-12) & (np.abs(x - logn1[nn]) < 1e-6)] = 1  # WL
                        return c
                    cL = cell(xx, n1g); cR = cell(yy, m1g)
                    pr = xx * yy
                    key0 = (z, N, p)
                    for cpi, cpn in enumerate(CP):
                        for a in range(3):
                            for b in range(3):
                                sel = (cp_code == cpi) & (cL == a) & (cR == b)
                                if sel.any():
                                    e = al_cell.setdefault((z, N, p, cpn, CELL[a], CELL[b]), [0, 0.0, 0.0, 0.0])
                                    e[0] += int(sel.sum()); e[1] += float(pr[sel].sum())
                                    e[2] += float(xx[sel].sum()); e[3] += float(yy[sel].sum())
                else:
                    gen_mask = (idx % (p * p) != 0)
                    gm = gen_mask & mixed
                    if not gm.any(): continue
                    mm_ = m[gm]; xx = x3[gm]; Tm = T[mm_]
                    sel3 = (~cl[mm_]) & (omega[mm_] == 3)
                    if sel3.any():
                        aa = mm_[sel3]; xxx = xx[sel3]; TT = Tm[sel3]
                        for r in (0, 1):
                            for s in (0, 1):
                                sel = (rhoF[aa] == bool(r)) & (sf[aa] == bool(s))
                                if sel.any():
                                    e = un_m3.setdefault((z, N, p, f'r{r}s{s}'), [0, 0.0, 0.0, 0.0])
                                    e[0] += int(sel.sum()); e[1] += float(xxx[sel].sum())
                                    e[2] += float(TT[sel].sum()); e[3] += float((xxx * TT)[sel].sum())
        D += 1
    print(f"z={z} ok ({time.time()-t0:.1f}s)")

with open(f'{OUT}/223_al_cell.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'N', 'p', 'cp', 'cellL', 'cellR', 'cnt', 'Sx3y3', 'Sx3', 'Sy3'])
    for (z, N, p, cp, a, b), e in sorted(al_cell.items()):
        w.writerow([z, N, p, cp, a, b, e[0], repr(e[1]), repr(e[2]), repr(e[3])])
with open(f'{OUT}/223_un_m3.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'N', 'p', 'sub', 'cnt', 'Sx3', 'ST', 'Sx3T'])
    for (z, N, p, s), e in sorted(un_m3.items()):
        w.writerow([z, N, p, s, e[0], repr(e[1]), repr(e[2]), repr(e[3])])
with open(f'{OUT}/223_app_cell.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'p', 'cell', 'cnt', 'Sx3', 'Sx32'])
    for (z, p, c), e in sorted(app_cell.items()):
        w.writerow([z, p, c, e[0], repr(e[1]), repr(e[2])])
print(f"al_cell filas: {len(al_cell)}; un_m3 filas: {len(un_m3)}; app_cell filas: {len(app_cell)}")
