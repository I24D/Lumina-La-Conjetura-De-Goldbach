"""Doc 225: descomposicion de WL en rugosidad extendida x compuestidad.
Mismo instrumento/diseno que g224 (core.py sin modificar, N par en
[2000,5e4], D=floor(sqrt(N)/2) por bloques, poblacion alineada etapa A).

Definiciones por codivisor t (B = max(z, D/p), umbral real):
  A(t)  : rugosidad extendida: t=1 o spf(t) > B  (ningun primo <= B divide a t;
          incluye primos y potencias de primo con base > B).
  C(t)  : compuestidad limpia: Lambda(t)=0, t no primo, t>1 (compuesto y no
          potencia de primo).  noC(t) = no C(t).
  WLlimpio(t) = A(t) y C(t).  Se contrasta contra la celda WL de x3.
Por fila (z,N,p), etapa A: conteos crudos de pares (n', m'=S-n'):
  cntA, wlL_A, wlwl_A (celdas x3, para contraste con el doc 224),
  aL (A izq), aa (A,A), ancL (A y noC izq, sin condicionar al socio),
  aa_ncL (A,A y noC izq), aa_ncB (A,A y noC,noC), aa_wlL (A,A y C izq),
  clL (WLlimpio izq), clcl (WLlimpio,WLlimpio),
  y dentro de (A,A,C,C): ss (Om=2,Om=2), s23 (2,>=3), s32 (>=3,2), tt (>=3,>=3);
  marginales izquierdas dentro de (A,A): aa_c2L (C con Om=2), aa_c3L (C con Om>=3).
Generados = chequeados, sin submuestreo.
"""
import sys, time, csv, os
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import build_T, J_range, _init_global, sfrak

_init_global(200000)
NMIN, NMAX = 2000, 50000
NPMAX = NMAX // 7 + 2
OUT = '/home/hatch/workspace/goldbach/g225'
os.makedirs(OUT, exist_ok=True)
CELLS = {(5, 7), (5, 13), (11, 13)}

# ---- aritmetica elemental hasta NPMAX: spf, omega, Lambda>0, es_primo
spf = np.zeros(NPMAX + 1, dtype=np.int64)
omega = np.zeros(NPMAX + 1, dtype=np.int64)
for q in range(2, NPMAX + 1):
    if spf[q] == 0:
        spf[q] = q
        if q * q <= NPMAX:
            for m in range(q * q, NPMAX + 1, q):
                if spf[m] == 0:
                    spf[m] = q
for t in range(2, NPMAX + 1):
    omega[t] = omega[t // spf[t]] + 1
lam_pos = np.zeros(NPMAX + 1, dtype=bool)   # Lambda(t) > 0  (t potencia de primo)
for q in range(2, NPMAX + 1):
    if spf[q] == q:
        pk = q
        while pk <= NPMAX:
            lam_pos[pk] = True
            if pk > NPMAX // q: break
            pk *= q
is_prime = (spf == np.arange(NPMAX + 1)) & (np.arange(NPMAX + 1) >= 2)
# C(t): compuesto no potencia de primo
Carr = (~lam_pos) & (~is_prime) & (np.arange(NPMAX + 1) > 1)
ncarr = ~Carr

def rho_array(z):
    rho = np.ones(NPMAX + 1, dtype=bool); rho[0] = False
    for q in core.primes_upto(z): rho[int(q)::int(q)] = False
    return rho

logn1 = np.zeros(NPMAX + 1); logn1[1:] = np.log(np.arange(1, NPMAX + 1))

def cell_of(x3, n1):
    c = np.full(x3.shape, 2, dtype=np.int64)
    c[np.abs(x3) < 1e-12] = 0
    c[(np.abs(x3) >= 1e-12) & (np.abs(x3 - logn1[n1]) < 1e-6)] = 1
    return c

rows = []
t0 = time.time()
for z in (5, 11):
    plist = [p for (zz, p) in CELLS if zz == z]
    rho = rho_array(z)
    D = int(NMIN ** 0.5) // 2
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D); hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        Ns = [N for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2)
              if int(N ** 0.5) // 2 == D]
        Ucache = {p: build_T(1, D // p, NPMAX)[0] for p in plist}
        for N in Ns:
            lo, hi = J_range(N)
            for p in plist:
                if N % p != 0: continue
                Up = Ucache[p]
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                if idx.size == 0: continue
                n1 = idx // p; m1 = (N - idx) // p
                B = max(z, D / p)
                Aarr = (spf > B); Aarr[0] = False; Aarr[1] = True
                A1 = Aarr[n1]; A2 = Aarr[m1]
                C1 = Carr[n1]; C2 = Carr[m1]
                nc1 = ncarr[n1]; nc2 = ncarr[m1]
                x3 = -(rho[n1] * Up[n1]); y3 = -(rho[m1] * Up[m1])
                cL = cell_of(x3, n1); cR = cell_of(y3, m1)
                wlL = (cL == 1); wlwl = wlL & (cR == 1)
                AA = A1 & A2
                cl1 = A1 & C1; cl2 = A2 & C2
                bothC = AA & C1 & C2
                om1 = omega[n1]; om2 = omega[m1]
                row = [z, N, p, D, N // p, repr(sfrak(N)), float(B),
                       int(idx.size), int(wlL.sum()), int(wlwl.sum()),
                       int(A1.sum()), int(AA.sum()),
                       int((A1 & nc1).sum()),
                       int((AA & nc1).sum()), int((AA & nc1 & nc2).sum()),
                       int((AA & C1).sum()),
                       int(cl1.sum()), int((cl1 & cl2).sum()),
                       int((bothC & (om1 == 2) & (om2 == 2)).sum()),
                       int((bothC & (om1 == 2) & (om2 >= 3)).sum()),
                       int((bothC & (om1 >= 3) & (om2 == 2)).sum()),
                       int((bothC & (om1 >= 3) & (om2 >= 3)).sum()),
                       int((AA & C1 & (om1 == 2)).sum()),
                       int((AA & C1 & (om1 >= 3)).sum()),
                       int((AA & is_prime[n1]).sum()),
                       int((AA & lam_pos[n1] & (~is_prime[n1])).sum())]
                rows.append(row)
        D += 1
    print(f"z={z} ok ({time.time()-t0:.1f}s)")

hdr = ['z', 'N', 'p', 'D', 'S', 'Sfrak', 'B', 'cntA', 'wlL_A', 'wlwl_A',
       'aL', 'aa', 'ancL', 'aa_ncL', 'aa_ncB', 'aa_wlL', 'clL', 'clcl',
       'ss', 's23', 's32', 'tt', 'aa_c2L', 'aa_c3L', 'aa_prL', 'aa_ppL']
with open(f'{OUT}/225_pairs.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(hdr)
    for r in rows: w.writerow(r)
print(f"filas: {len(rows)}")
