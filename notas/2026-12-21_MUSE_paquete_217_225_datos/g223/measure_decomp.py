"""Doc 223: descomposicion de rho_xT y gamma_33 por clase del socio / de ambos lados.
Mismo instrumento que g222/measure.py (core.py sin modificar, diseno [2000,5e4]).

Unilateral (p no| N), estrato gm: por (z,N,p,clase del socio a=N-n):
  cnt, Sx3, ST, Sx3T  (+ totales para validar contra 222_unfact/222_unx32).
Clases del socio:
  A  : clasificado, m_D(a) primo          -> T(a) = -log m_D(a)   [cat. C doc 218]
  B  : clasificado, m_D(a)=1, a compuesto -> T(a) = -log a        [cat. B doc 218]
  C0 : clasificado, resto                 -> T(a) = 0
  M1..M5, M6 : no clasificado, por omega(a) (primos distintos): 1,2,3,4,5,>=6
Chequeo interno: en socios clasificados del estrato, T(a) debe igualar el valor
predicho por la tabla del doc 218 (0 / -log a / -log m_D); se cuentan violaciones.
Ademas: split por estado del lado n (cl[n]) x grupo de clase {AB, C0, M}.

Alineado (p|N), estrato gm: por (z,N,p,clase de ambos lados) con clase de un
lado = C si el lado completo es clasificado, M si no: cnt, Sx3y3, Sx3, Sy3.
(CC debe ser 0 por la condicion mixta.)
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
OUT = '/home/hatch/workspace/goldbach/g223'
import os
os.makedirs(OUT, exist_ok=True)

CLS = ['A', 'B', 'C0', 'M1', 'M2', 'M3', 'M4', 'M5', 'M6']
GRP = ['AB', 'C0', 'M']
CP = ['CC', 'CM', 'MC', 'MM']

def rho_array(z):
    rho = np.ones(NPMAX + 1, dtype=bool)
    rho[0] = False
    for q in core.primes_upto(z):
        rho[int(q)::int(q)] = False
    return rho

def aux_arrays(D, nmax):
    """m_D (capado en D+1, como core), omega (primos distintos), is_p."""
    mD = np.ones(nmax + 1)
    omega = np.zeros(nmax + 1, dtype=np.int64)
    is_p = np.zeros(nmax + 1, dtype=bool)
    is_p[core.primes_upto(nmax)] = True
    for p in core.primes_upto(nmax):
        p = int(p)
        omega[p::p] += 1
        if p <= D:
            idx = np.arange(p, nmax + 1, p)
            mD[idx] = np.minimum(mD[idx] * p, D + 1)
    return mD, omega, is_p

def rho_full(z, nmax):
    rho = np.ones(nmax + 1, dtype=bool)
    rho[0] = False
    for q in core.primes_upto(z):
        rho[int(q)::int(q)] = False
    return rho

def partner_class(a, cl, mD, omega, is_p, rho):
    """Vector de codigos de clase para el array de socios a.
    Las clases A/B son las de la tabla del doc 218 para T(a)=rho(a)*U(a):
    si rho(a)=0 entonces T(a)=0 y el socio cae en C0 aunque m_D sea primo."""
    code = np.full(a.shape, -1, dtype=np.int64)
    cla = cl[a]
    md = mD[a]
    om = omega[a]
    isp = is_p[a]
    rhoa = rho[a]
    # m_D <= D < len(is_p); m_D primo si is_p[mD]. Ojo: socio primo q<=D tiene
    # m_D=q pero T=0 (tabla doc 218): la clase A exige socio compuesto.
    md_is_prime = is_p[md.astype(np.int64)]
    code[cla & (md == 1) & (~isp)] = 1                        # B (rho=1 automatico)
    code[cla & rhoa & (md > 1) & md_is_prime & (~isp)] = 0    # A
    code[cla & (code == -1)] = 2                # C0 (primo o m_D compuesto)
    mx = ~cla
    code[mx & (om == 1)] = 3
    code[mx & (om == 2)] = 4
    code[mx & (om == 3)] = 5
    code[mx & (om == 4)] = 6
    code[mx & (om == 5)] = 7
    code[mx & (om >= 6)] = 8
    return code

un_cls = {}   # (z,N,p,ci) -> [cnt,Sx3,ST,Sx3T]
un_tot = {}   # (z,N,p) -> [cnt,Sx3,ST,Sx3T,Sx32]
un_ns = {}    # (z,N,p,ncl,gi) -> [cnt,Sx3]
al_cp = {}    # (z,N,p,cp) -> [cnt,Sxy,Sx,Sy]
al_tot = {}   # (z,N,p) -> [cnt,Sxy]
viol = {'n': 0, 'tot': 0}
t0 = time.time()
for z in (5, 11):
    plist = [p for p in PRIMES if p > z]
    rho = rho_array(z)
    D = int(NMIN ** 0.5) // 2
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D)
        hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        T, Tcl, cl = build_T(z, D, hi_N)
        mD, omega, is_p = aux_arrays(D, hi_N)
        rhoF = rho_full(z, hi_N)
        Ucache = {p: build_T(1, D // p, NPMAX)[0] for p in plist}
        logarr = np.log(np.arange(1, hi_N + 1))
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
                x3 = -(rho[n1] * Up[n1])
                mixed = ~(cl[idx] & cl[m])
                if N % p == 0:
                    m1 = m // p
                    gen_mask = (idx % (p * p) != 0) & (m % (p * p) != 0)
                    gm = gen_mask & mixed
                    if not gm.any():
                        al_tot[(z, N, p)] = [0, 0.0]
                        continue
                    y3 = -(rho[m1] * Up[m1])
                    xx = x3[gm]; yy = y3[gm]
                    ii = idx[gm]; mm_ = m[gm]
                    cp_code = np.where(cl[ii], 0, 1) * 2 + np.where(cl[mm_], 0, 1)
                    # 0=CC,1=CM,2=MC,3=MM con C=0,M=1 por lado (izq,der)
                    pr = xx * yy
                    al_tot[(z, N, p)] = [int(gm.sum()), float(pr.sum())]
                    for c in range(4):
                        sel = cp_code == c
                        if sel.any():
                            e = al_cp.setdefault((z, N, p, CP[c]), [0, 0.0, 0.0, 0.0])
                            e[0] += int(sel.sum()); e[1] += float(pr[sel].sum())
                            e[2] += float(xx[sel].sum()); e[3] += float(yy[sel].sum())
                else:
                    gen_mask = (idx % (p * p) != 0)
                    gm = gen_mask & mixed
                    if not gm.any():
                        un_tot[(z, N, p)] = [0, 0.0, 0.0, 0.0, 0.0]
                        continue
                    ii = idx[gm]; mm_ = m[gm]
                    xx = x3[gm]; Tm = T[mm_]
                    code = partner_class(mm_, cl, mD, omega, is_p, rhoF)
                    # chequeo tabla doc 218 en socios clasificados (T = rho * tabla)
                    cla = cl[mm_]
                    if cla.any():
                        mdv = mD[mm_[cla]]
                        pred = np.where(is_p[mm_[cla]] | (~rhoF[mm_[cla]]), 0.0,
                                        np.where(mdv == 1, -logarr[mm_[cla]],
                                                 np.where(is_p[mdv.astype(np.int64)], -np.log(mdv), 0.0)))
                        viol['tot'] += int(cla.sum())
                        viol['n'] += int((np.abs(T[mm_[cla]] - pred) > 1e-9).sum())
                    pr = xx * Tm
                    un_tot[(z, N, p)] = [int(gm.sum()), float(xx.sum()), float(Tm.sum()),
                                         float(pr.sum()), float((xx * xx).sum())]
                    for ci, cname in enumerate(CLS):
                        sel = code == ci
                        if sel.any():
                            e = un_cls.setdefault((z, N, p, cname), [0, 0.0, 0.0, 0.0])
                            e[0] += int(sel.sum()); e[1] += float(xx[sel].sum())
                            e[2] += float(Tm[sel].sum()); e[3] += float(pr[sel].sum())
                    # split por estado del lado n
                    cln = cl[ii]
                    grp = np.where((code == 0) | (code == 1), 0,
                                   np.where(code == 2, 1, 2))
                    for ncl in (0, 1):
                        for gi, gname in enumerate(GRP):
                            sel = (cln == bool(ncl)) & (grp == gi)
                            if sel.any():
                                e = un_ns.setdefault((z, N, p, ncl, gname), [0, 0.0])
                                e[0] += int(sel.sum()); e[1] += float(xx[sel].sum())
        D += 1
    print(f"z={z} ok ({time.time()-t0:.1f}s) violaciones tabla 218: {viol['n']}/{viol['tot']}")

with open(f'{OUT}/223_un_class.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'N', 'p', 'cls', 'cnt', 'Sx3', 'ST', 'Sx3T'])
    for (z, N, p, c), e in sorted(un_cls.items()):
        w.writerow([z, N, p, c, e[0], repr(e[1]), repr(e[2]), repr(e[3])])
with open(f'{OUT}/223_un_tot.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'N', 'p', 'cnt_gm', 'Sx3', 'ST', 'Sx3T', 'Sx32'])
    for (z, N, p), e in sorted(un_tot.items()):
        w.writerow([z, N, p, e[0], repr(e[1]), repr(e[2]), repr(e[3]), repr(e[4])])
with open(f'{OUT}/223_un_nstate.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'N', 'p', 'n_clasificado', 'grp', 'cnt', 'Sx3'])
    for (z, N, p, ncl, g), e in sorted(un_ns.items()):
        w.writerow([z, N, p, ncl, g, e[0], repr(e[1])])
with open(f'{OUT}/223_al_class.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'N', 'p', 'cp', 'cnt', 'Sx3y3', 'Sx3', 'Sy3'])
    for (z, N, p, c), e in sorted(al_cp.items()):
        w.writerow([z, N, p, c, e[0], repr(e[1]), repr(e[2]), repr(e[3])])
with open(f'{OUT}/223_al_tot.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'N', 'p', 'cnt_gm', 'Sx3y3'])
    for (z, N, p), e in sorted(al_tot.items()):
        w.writerow([z, N, p, e[0], repr(e[1])])
print(f"un_cls filas: {len(un_cls)}; un_tot: {len(un_tot)}; al_cp: {len(al_cp)}; al_tot: {len(al_tot)}")
print(f"TOTAL violaciones tabla doc 218 en socios clasificados del estrato gm: {viol['n']} de {viol['tot']}")
