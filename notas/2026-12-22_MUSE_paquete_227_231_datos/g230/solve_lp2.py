#!/usr/bin/env python3
"""Doc 230, etapa 1 — segunda pasada:
  * McCormick corregido (variable de producto libre) para cotas inferiores
    rigurosas del mínimo de (tau·x)(tau·y) sobre C;
  * barrido fino (81 puntos) para tau_mid;
  * sensibilidad del producto tau a las convenciones de exponente
    (lo / hi) y al corte gamma = 0.4 (tau_mid04), barrido de 21 puntos;
  * masa de celda (b) con clases gamma=0.4 en los puntos guardados y test
    de rama beta=0 para esas clases;
  * aritmética de vacuidad del soporte floor(42s) (doc 205);
  * exportación de los puntos exhibidos en formato CSV del doc 212.
"""
import csv, json, math
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy import sparse

HERE = Path(__file__).resolve().parent
S = np.load(HERE / 'system.npz')
types = S['types']
n = len(types)
V = S['V']
row_test, row_kind, row_bound = S['row_test'], S['row_kind'], S['row_bound']
chen, chen_bound = S['chen'], float(S['chen_bound'])
h, Lv, Pv, omega = S['h'], S['Lv'], S['Pv'], S['omega']
shared = S['shared_half']
A_mask, B_mask = S['A_mask'].astype(bool), S['B_mask'].astype(bool)
B04_mask = S['B_mask04'].astype(bool)
prime_idx = int(S['prime_idx'])
PY0 = 0.400741338842
THR = 0.021153289
names = ['A' + str(i) for i in range(10)] + ['B0', 'B1', 'B2', 'S']

def row_block():
    mats, rhs = [], []
    for ti, kind, bound in zip(row_test, row_kind, row_bound):
        mats.append(V[ti] if kind == 'U' else -V[ti])
        rhs.append(bound if kind == 'U' else -bound)
    mats.append(-chen); rhs.append(-chen_bound)
    return np.array(mats), np.array(rhs)

RB, RBb = row_block()
Z = np.zeros_like(RB)
A_ub_base = sparse.csr_matrix(np.block([[RB, Z], [Z, RB]]))
b_ub_base = np.concatenate([RBb, RBb])

rows, rhs = [], []
def _add(cx, cy, b):
    rows.append(np.concatenate([cx, cy])); rhs.append(b)
_add(np.ones(n), np.zeros(n), 1.0); _add(np.zeros(n), np.ones(n), 1.0)
_add(Lv, np.zeros(n), 0.0); _add(np.zeros(n), Lv, 0.0)
e = np.zeros(n); e[prime_idx] = 1.0
_add(e, np.zeros(n), 0.0); _add(np.zeros(n), e, PY0)
for t in shared:
    _add(V[t], -V[t], 0.0)
_add(np.zeros(n), h, 0.0)
A_eq_fix = sparse.csr_matrix(np.array(rows)); b_eq_fix = np.array(rhs)

F_hx = np.concatenate([h, np.zeros(n)])
CTR = [( -F_hx, -THR)]

def solve(obj=None, extra_ub=(), extra_eq=()):
    A_ub = [A_ub_base] + [sparse.csr_matrix([f]) for f, _ in extra_ub]
    b_ub = np.concatenate([b_ub_base] + [[c] for _, c in extra_ub]) if extra_ub else b_ub_base
    A_eq, b_eq = A_eq_fix, b_eq_fix
    if extra_eq:
        A_eq = sparse.vstack([A_eq] + [sparse.csr_matrix([f]) for f, _ in extra_eq])
        b_eq = np.concatenate([b_eq] + [[c] for _, c in extra_eq])
    c = np.zeros(2 * n) if obj is None else obj
    return linprog(c, A_ub=sparse.vstack(A_ub) if len(A_ub) > 1 else A_ub[0],
                   b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None),
                   method='highs')

def tau_analysis(tau, tag, grid=81, do_mccormick=True):
    Fu = np.concatenate([tau, np.zeros(n)]); Fw = np.concatenate([np.zeros(n), tau])
    ulo = solve(obj=Fu, extra_ub=CTR); uhi = solve(obj=-Fu, extra_ub=CTR)
    wlo = solve(obj=Fw, extra_ub=CTR); whi = solve(obj=-Fw, extra_ub=CTR)
    ur = (float(ulo.fun), float(-uhi.fun)); wr = (float(wlo.fun), float(-whi.fun))
    mc = None
    if do_mccormick:
        N = 2 * n + 1
        A_ub = [sparse.hstack([A_ub_base, sparse.csr_matrix((A_ub_base.shape[0], 1))]),
                sparse.hstack([sparse.csr_matrix(-F_hx.reshape(1, -1)), sparse.csr_matrix((1, 1))])]
        b_ub = [b_ub_base, np.array([-THR])]
        for a_, b_ in [(ur[0], wr[0]), (ur[1], wr[1])]:
            row = np.zeros(N); row[:2 * n] = a_ * Fw + b_ * Fu; row[-1] = -1
            A_ub.append(sparse.csr_matrix([row])); b_ub.append(np.array([a_ * b_]))
        A_eq = sparse.hstack([A_eq_fix, sparse.csr_matrix((A_eq_fix.shape[0], 1))])
        obj = np.zeros(N); obj[-1] = 1.0
        bnds = [(0, None)] * (2 * n) + [(None, None)]
        rmc = linprog(obj, A_ub=sparse.vstack(A_ub), b_ub=np.concatenate(b_ub),
                      A_eq=A_eq, b_eq=b_eq_fix, bounds=bnds, method='highs')
        mc = float(rmc.fun) if rmc.status == 0 else None
    best = None
    for t in np.linspace(wr[0], wr[1], grid):
        for sgn in (1, -1):
            rr = solve(obj=sgn * Fu, extra_ub=CTR, extra_eq=[(Fw, float(t))])
            if rr.status == 0:
                z = rr.x
                prod = float(Fu @ z) * float(Fw @ z)
                if best is None or prod < best[0]:
                    best = (prod, z.copy())
    print(f"{tag}: u={ur} w={wr} McCormick>={mc} barrido_min={best[0]}")
    return dict(u_range=ur, w_range=wr, mccormick_lower=mc,
                sweep_min=best[0]), best[1]

out = {}
out['tau_mid_fino'], zmin = tau_analysis(S['tau_mid'], 'tau_mid fino', 81)
np.save(HERE / 'punto_taumin_mid_fino.npy', zmin)
out['tau_wc'], _ = tau_analysis(S['tau_wc'], 'tau_wc', 41)
out['tauC'], _ = tau_analysis(S['tauC'], 'tauC', 41)
out['tau_lo'], _ = tau_analysis(S['tau_lo'], 'tau_lo (exp. inferiores)', 21)
out['tau_hi'], _ = tau_analysis(S['tau_hi'], 'tau_hi (exp. superiores)', 21)
out['tau_mid04'], _ = tau_analysis(S['tau_mid04'], 'tau_mid gamma=0.4', 21)

# ---- celda (b) con clases gamma=0.4 en los puntos guardados
def Mb(z, Bm):
    x, y = z[:n], z[n:]
    return float((x[A_mask].sum() * y[Bm].sum() + x[Bm].sum() * y[A_mask].sum()) / 2)
pts = {}
for f in sorted(HERE.glob('punto_*.npy')):
    z = np.load(f)
    pts[f.name] = dict(Mb_gamma05=Mb(z, B_mask), Mb_gamma04=Mb(z, B04_mask))
    print(f.name, pts[f.name])
out['Mb_en_puntos'] = pts

# rama beta=0 con clases gamma=0.4: x sin masa en A ni en B04
FB04x = np.concatenate([B04_mask.astype(float), np.zeros(n)])
FAx = np.concatenate([A_mask.astype(float), np.zeros(n)])
r = solve(obj=-F_hx, extra_ub=CTR + [(FAx, 0.0), (FB04x, 0.0)])
out['rama_beta0_gamma04'] = dict(status=int(r.status),
                                 max_hx=float(-r.fun) if r.status == 0 else None)
print("rama beta=0 (gamma 0.4):", out['rama_beta0_gamma04'])

# ---- vacuidad del soporte floor(42s)
def s_of_N(N):
    return math.log(math.log(math.log(N)))
for N in (29, 76, 10 ** 6, 10 ** 100):
    print(f"N={N}: 42s={42 * s_of_N(N):.3f} (máx Omega del par en la "
          f"enumeración: 16; máx por lado: 8)")
out['soporte'] = dict(nota="42s >= 16 <=> s >= 8/21 <=> N >= 76 "
                           "(log log N >= e^{8/21}); la enumeración tiene "
                           "Omega <= 8 por lado y <= 16 por par: la capa "
                           "(b) del doc 205 es vacua en este modelo para "
                           "todo N >= 76.")

# ---- exportación de puntos exhibidos (formato CSV del doc 212)
def export_csv(z, fname):
    x, y = z[:n], z[n:]
    with open(HERE / fname, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(names + ['x', 'y'])
        for i, v in enumerate(types):
            if x[i] > 1e-12 or y[i] > 1e-12:
                w.writerow(list(v) + [f"{x[i]:.12f}", f"{y[i]:.12f}"])
    print("exportado", fname)
export_csv(np.load(HERE / 'punto_ampliado_beta0.npy'), 'contraejemplo_230.csv')
export_csv(zmin, 'contraejemplo_230_tau.csv')

(HERE / 'resultados2.json').write_text(json.dumps(out, indent=1, default=str))
print("OK -> resultados2.json")
