"""Doc 224: medicion para la descomposicion del enriquecimiento (WL,WL).
Mismo instrumento/diseno que g222/g223 (core.py sin modificar, diseno
[2000,5e4], D=floor(sqrt(N)/2) por bloques). Celdas: (5,7),(5,13),(11,13).

Por bloque D y celda (z,p):
  Pase 1 (apariciones): conteos por (bin de log n', celda de ventana) sobre
    TODAS las apariciones n' del bloque -> g^(bin) = fraccion WL en el bin
    (con encogimiento alfa=200 hacia la marginal del bloque).
  Pase 2 (alineado, p|N): por (z,N,p) y etapas A (todos), B (+gen: p^2 no|n,m),
    C (+gm: no ambos lados clasificados): cnt, WL-izq, WL-WL (conteos crudos);
    y en la etapa C: predC = suma de g^(n')*g^(m') sobre los pares (modelo de
    independencia condicionada por tamano), sumgC = suma de g^(n').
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
OUT = '/home/hatch/workspace/goldbach/g224'
os.makedirs(OUT, exist_ok=True)
CELLS = {(5, 7), (5, 13), (11, 13)}
BW = 0.3          # anchura del bin en log n'
ALPHA = 200.0     # encogimiento de g^ hacia la marginal del bloque
NBIN = int(np.log(NPMAX) / BW) + 2

def rho_array(z):
    rho = np.ones(NPMAX + 1, dtype=bool); rho[0] = False
    for q in core.primes_upto(z): rho[int(q)::int(q)] = False
    return rho

def cell_of(x3, n1, logn1):
    c = np.full(x3.shape, 2, dtype=np.int64)                    # WO
    c[np.abs(x3) < 1e-12] = 0                                   # W0
    c[(np.abs(x3) >= 1e-12) & (np.abs(x3 - logn1[n1]) < 1e-6)] = 1  # WL
    return c

logn1 = np.zeros(NPMAX + 1); logn1[1:] = np.log(np.arange(1, NPMAX + 1))
binof = np.zeros(NPMAX + 1, dtype=np.int64)
binof[1:] = (logn1[1:] / BW).astype(np.int64)

app_rows = []   # (z,p,D,bin,cell,cnt)
g_rows = []     # (z,p,D,bin,cnt,cntWL,g)
pair_rows = []  # por (z,N,p)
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
        # ---- pase 1: apariciones del bloque -> g^ por (p,bin)
        ghat = {}
        for p in plist:
            Up = Ucache[p]
            cnt_bin = np.zeros(NBIN); wl_bin = np.zeros(NBIN)
            tot = 0; wl_tot = 0
            for N in Ns:
                lo, hi = J_range(N)
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                if idx.size == 0: continue
                n1 = idx // p
                x3 = -(rho[n1] * Up[n1])
                c = cell_of(x3, n1, logn1)
                b = binof[n1]
                np.add.at(cnt_bin, b, 1)
                np.add.at(wl_bin, b, (c == 1).astype(float))
                tot += idx.size; wl_tot += int((c == 1).sum())
                for cell in range(3):
                    sel = c == cell
                    if sel.any():
                        bb, cc = np.unique(b[sel], return_counts=True)
                        for bi, ci in zip(bb, cc):
                            app_rows.append((z, p, D, int(bi), cell, int(ci)))
            Pmarg = wl_tot / tot if tot else 0.0
            g = (wl_bin + ALPHA * Pmarg) / (cnt_bin + ALPHA)
            ghat[p] = g
            for bi in range(NBIN):
                if cnt_bin[bi] > 0:
                    g_rows.append((z, p, D, bi, int(cnt_bin[bi]), int(wl_bin[bi]), float(g[bi])))
        # ---- pase 2: pares alineados del bloque
        for N in Ns:
            lo, hi = J_range(N)
            mixed_all = None
            for p in plist:
                if N % p != 0: continue
                Up = Ucache[p]
                start = ((lo + p - 1) // p) * p
                idx = np.arange(start, hi, p)
                if idx.size == 0: continue
                n1 = idx // p; m = N - idx; m1 = m // p
                x3 = -(rho[n1] * Up[n1]); y3 = -(rho[m1] * Up[m1])
                cL = cell_of(x3, n1, logn1); cR = cell_of(y3, m1, logn1)
                wlL = (cL == 1); wlwl = wlL & (cR == 1)
                gen = (idx % (p * p) != 0) & (m % (p * p) != 0)
                mixed = ~(cl[idx] & cl[m])
                g = ghat[p]
                gg = g[binof[n1]] * g[binof[m1]]
                sg = g[binof[n1]]
                row = [z, N, p, D, N // p, repr(sfrak(N))]
                for stage, mask in (('A', np.ones(idx.shape, bool)), ('B', gen), ('C', gen & mixed)):
                    row += [int(mask.sum()), int((wlL & mask).sum()), int((wlwl & mask).sum())]
                mC = gen & mixed
                row += [repr(float(gg[mC].sum())), repr(float(sg[mC].sum())),
                        repr(float(gg.sum())), int(idx.size)]
                pair_rows.append(row)
        D += 1
    print(f"z={z} ok ({time.time()-t0:.1f}s)")

with open(f'{OUT}/224_app_bin.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'p', 'D', 'bin', 'cell', 'cnt'])
    for r in app_rows: w.writerow(r)
with open(f'{OUT}/224_ghat.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['z', 'p', 'D', 'bin', 'cnt', 'cntWL', 'g'])
    for r in g_rows: w.writerow(r)
with open(f'{OUT}/224_pairs.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['z', 'N', 'p', 'D', 'S', 'Sfrak',
                'cntA', 'wlL_A', 'wlwl_A', 'cntB', 'wlL_B', 'wlwl_B',
                'cntC', 'wlL_C', 'wlwl_C', 'predC', 'sumgC', 'predA', 'cntIdx'])
    for r in pair_rows: w.writerow(r)
print(f"filas pares: {len(pair_rows)}; apariciones-bin: {len(app_rows)}; ghat: {len(g_rows)}")
