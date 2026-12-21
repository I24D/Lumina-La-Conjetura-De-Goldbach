"""Doc 224, medicion corregida: el modelo de tamano se estima DENTRO de la
poblacion a la que se aplica.
Por bloque D y celda (z,p):
  Pase 1: apariciones -> g_app(bin) (como en measure224).
  Pase 2: pares alineados: conteos por etapa A/B/C (cnt, WL-izq, WL-WL) y
          predA = suma sobre pares A de g_app(n') g_app(m');
          ademas conteos etapa-C por (bin, WL-izq) del bloque -> g_C(bin).
  Pase 3: pares alineados: predC = suma sobre pares C de g_C(n') g_C(m').
Mismo instrumento/diseno que g222/g223. Generados = chequeados.
"""
import sys, time, csv, os
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import build_T, J_range, _init_global, sfrak

_init_global(200000)
NMIN, NMAX = 2000, 50000
NPMAX = NMAX // 7 + 2
OUT = '/home/hatch/workspace/goldbach/g224'
CELLS = {(5, 7), (5, 13), (11, 13)}
BW = 0.3
ALPHA = 200.0
NBIN = int(np.log(NPMAX) / BW) + 2

def rho_array(z):
    rho = np.ones(NPMAX + 1, dtype=bool); rho[0] = False
    for q in core.primes_upto(z): rho[int(q)::int(q)] = False
    return rho

def cell_of(x3, n1, logn1):
    c = np.full(x3.shape, 2, dtype=np.int64)
    c[np.abs(x3) < 1e-12] = 0
    c[(np.abs(x3) >= 1e-12) & (np.abs(x3 - logn1[n1]) < 1e-6)] = 1
    return c

logn1 = np.zeros(NPMAX + 1); logn1[1:] = np.log(np.arange(1, NPMAX + 1))
binof = np.zeros(NPMAX + 1, dtype=np.int64)
binof[1:] = (logn1[1:] / BW).astype(np.int64)

pair_rows = []
gC_rows = []
t0 = time.time()
for z in (5, 11):
    plist = [p for (zz, p) in CELLS if zz == z]
    rho = rho_array(z)
    D = int(NMIN ** 0.5) // 2
    while 4 * D * D <= NMAX:
        lo_N = max(NMIN, 4 * D * D); hi_N = min(NMAX, 4 * (D + 1) * (D + 1) - 1)
        Ns = [N for N in range(lo_N if lo_N % 2 == 0 else lo_N + 1, hi_N + 1, 2)
              if int(N ** 0.5) // 2 == D]
        T, Tcl, cl = build_T(z, D, hi_N)
        Ucache = {p: build_T(1, D // p, NPMAX)[0] for p in plist}
        # pase 1: g_app
        g_app = {}
        for p in plist:
            Up = Ucache[p]
            cnt_bin = np.zeros(NBIN); wl_bin = np.zeros(NBIN); tot = 0; wl_tot = 0
            for N in Ns:
                lo, hi = J_range(N)
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                if idx.size == 0: continue
                n1 = idx // p
                c = cell_of(-(rho[n1] * Up[n1]), n1, logn1)
                np.add.at(cnt_bin, binof[n1], 1)
                np.add.at(wl_bin, binof[n1], (c == 1).astype(float))
                tot += idx.size; wl_tot += int((c == 1).sum())
            Pm = wl_tot / tot if tot else 0.0
            g_app[p] = (wl_bin + ALPHA * Pm) / (cnt_bin + ALPHA)
        # pase 2: conteos por (N,p) + conteos C por bin del bloque
        block = {}   # (N,p) -> dict
        cntC_bin = {p: np.zeros(NBIN) for p in plist}
        wlC_bin = {p: np.zeros(NBIN) for p in plist}
        for N in Ns:
            lo, hi = J_range(N)
            for p in plist:
                if N % p != 0: continue
                Up = Ucache[p]
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                if idx.size == 0: continue
                n1 = idx // p; m = N - idx; m1 = m // p
                cL = cell_of(-(rho[n1] * Up[n1]), n1, logn1)
                cR = cell_of(-(rho[m1] * Up[m1]), m1, logn1)
                wlL = (cL == 1); wlwl = wlL & (cR == 1)
                gen = (idx % (p * p) != 0) & (m % (p * p) != 0)
                mixed = ~(cl[idx] & cl[m])
                mC = gen & mixed
                ga = g_app[p]
                d = dict(cntA=int(idx.size), wlL_A=int(wlL.sum()), wlwl_A=int(wlwl.sum()),
                         cntB=int(gen.sum()), wlL_B=int((wlL & gen).sum()), wlwl_B=int((wlwl & gen).sum()),
                         cntC=int(mC.sum()), wlL_C=int((wlL & mC).sum()), wlwl_C=int((wlwl & mC).sum()),
                         predA=float((ga[binof[n1]] * ga[binof[m1]]).sum()))
                block[(N, p)] = d
                np.add.at(cntC_bin[p], binof[n1[mC]], 1)
                np.add.at(wlC_bin[p], binof[n1[mC]], wlL[mC].astype(float))
        # g_C del bloque
        g_C = {}
        for p in plist:
            tot = cntC_bin[p].sum(); wl = wlC_bin[p].sum()
            Pm = wl / tot if tot else 0.0
            g_C[p] = (wlC_bin[p] + ALPHA * Pm) / (cntC_bin[p] + ALPHA)
            for bi in range(NBIN):
                if cntC_bin[p][bi] > 0:
                    gC_rows.append((z, p, D, bi, int(cntC_bin[p][bi]), int(wlC_bin[p][bi]), float(g_C[p][bi])))
        # pase 3: predC con g_C
        for N in Ns:
            lo, hi = J_range(N)
            for p in plist:
                if (N, p) not in block: continue
                Up = Ucache[p]
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                n1 = idx // p; m = N - idx; m1 = m // p
                gen = (idx % (p * p) != 0) & (m % (p * p) != 0)
                mixed = ~(cl[idx] & cl[m])
                mC = gen & mixed
                gc = g_C[p]
                d = block[(N, p)]
                d['predC'] = float((gc[binof[n1[mC]]] * gc[binof[m1[mC]]]).sum()) if mC.any() else 0.0
                pair_rows.append([z, N, p, D, N // p, repr(sfrak(N)),
                                  d['cntA'], d['wlL_A'], d['wlwl_A'], d['cntB'], d['wlL_B'], d['wlwl_B'],
                                  d['cntC'], d['wlL_C'], d['wlwl_C'], repr(d['predA']), repr(d['predC'])])
        D += 1
    print(f"z={z} ok ({time.time()-t0:.1f}s)")

with open(f'{OUT}/224_pairs2.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['z', 'N', 'p', 'D', 'S', 'Sfrak', 'cntA', 'wlL_A', 'wlwl_A',
                'cntB', 'wlL_B', 'wlwl_B', 'cntC', 'wlL_C', 'wlwl_C', 'predA', 'predC'])
    for r in pair_rows: w.writerow(r)
with open(f'{OUT}/224_ghatC.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'p', 'D', 'bin', 'cntC', 'cntWL_C', 'gC'])
    for r in gC_rows: w.writerow(r)
print(f"filas pares: {len(pair_rows)}")
