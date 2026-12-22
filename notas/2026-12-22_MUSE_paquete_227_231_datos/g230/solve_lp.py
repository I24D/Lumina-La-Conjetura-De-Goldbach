#!/usr/bin/env python3
"""Doc 230, etapa 1 — LPs sobre el sistema reconstruido del doc 212.

Sistema C (contramodelo, condiciones del certificado reforzado de 212):
  x, y >= 0 sobre los 1759 tipos; masas 1; las 74 filas por vector;
  L·x = L·y = 0; x_primo = 0; y_primo = 0.400741338842 (salvo en el LP de
  masa prima máxima); 64 momentos compartidos (hi <= 1/2); h·y = 0;
  y la condición de contramodelo h·x >= 0.021153289 (umbral de T1').

Capas nuevas:
  (a) masa de la celda (b) del doc 228:  Mb = (x_A·y_B + x_B·y_A)/2 <= beta,
      probada con ramas suficientes (dos masas de clase <= beta) y con cota
      inferior rigurosa vía envolventes de McCormick;
  (b) soporte floor(42s) del doc 205: vacuo en la enumeración (Omega <= 8);
  (c) clasificaciones de signo (docs 199/200/218/228): producto tau del par
      (tau·x)(tau·y) — mínimo alcanzable sobre C por barrido paramétrico
      (cota superior alcanzable) y McCormick (cota inferior rigurosa);
      el bloque S_0 es >= 0 automáticamente (tau_0 <= 0 punto a punto).

Resultados: g230/resultados.json; mejores puntos en CSV formato 212.
"""
import json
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
tau_mid, tau_wc, tauC, tauU, tau0 = (S['tau_mid'], S['tau_wc'], S['tauC'],
                                     S['tauU'], S['tau0'])
A_mask, B_mask = S['A_mask'].astype(bool), S['B_mask'].astype(bool)
prime_idx = int(S['prime_idx'])
PY0 = 0.400741338842
THR = 0.021153289

# ---------- matrices base
def row_block():
    """Filas por vector como A_ub sobre un vector de tipos."""
    mats, rhs = [], []
    for ti, kind, bound in zip(row_test, row_kind, row_bound):
        if kind == 'U':
            mats.append(V[ti]); rhs.append(bound)
        else:
            mats.append(-V[ti]); rhs.append(-bound)
    mats.append(-chen); rhs.append(-chen_bound)
    return np.array(mats), np.array(rhs)

RB, RBb = row_block()
Z = np.zeros_like(RB)
A_ub_base = sparse.csr_matrix(np.block([[RB, Z], [Z, RB]]))
b_ub_base = np.concatenate([RBb, RBb])

def eq_matrix(fix_prime_y=True):
    rows, rhs = [], []
    def add(cx, cy, b):
        rows.append(np.concatenate([cx, cy])); rhs.append(b)
    add(np.ones(n), np.zeros(n), 1.0)            # masa x
    add(np.zeros(n), np.ones(n), 1.0)            # masa y
    add(Lv, np.zeros(n), 0.0)                    # L·x = 0
    add(np.zeros(n), Lv, 0.0)                    # L·y = 0
    e = np.zeros(n); e[prime_idx] = 1.0
    add(e, np.zeros(n), 0.0)                     # x_primo = 0
    if fix_prime_y:
        add(np.zeros(n), e, PY0)                 # y_primo fijo
    for t in shared:                             # momentos compartidos
        add(V[t], -V[t], 0.0)
    add(np.zeros(n), h, 0.0)                     # h·y = 0
    return sparse.csr_matrix(np.array(rows)), np.array(rhs)

A_eq_fix, b_eq_fix = eq_matrix(True)
A_eq_free, b_eq_free = eq_matrix(False)

def lin_form(cx, cy):
    return np.concatenate([cx, cy])

def solve(obj=None, extra_ub=(), extra_eq=(), fix_prime_y=True,
          sense_obj=None):
    """Minimiza obj·z (o lo dado) sujeto a C + extras.
    extra_ub: lista de (forma, cota) con forma·z <= cota.
    extra_eq: lista de (forma, valor)."""
    A_ub = [A_ub_base] + [sparse.csr_matrix([f]) for f, _ in extra_ub]
    b_ub = np.concatenate([b_ub_base] + [[c] for _, c in extra_ub]) \
        if extra_ub else b_ub_base
    A_eq = A_eq_fix if fix_prime_y else A_eq_free
    b_eq = b_eq_fix if fix_prime_y else b_eq_free
    if extra_eq:
        A_eq = sparse.vstack([A_eq] + [sparse.csr_matrix([f]) for f, _ in extra_eq])
        b_eq = np.concatenate([b_eq] + [[c] for _, c in extra_eq])
    c = np.zeros(2 * n) if obj is None else obj
    r = linprog(c, A_ub=sparse.vstack(A_ub) if len(A_ub) > 1 else A_ub[0],
                b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                bounds=(0, None), method='highs')
    return r

def margins(z):
    x, y = z[:n], z[n:]
    mg = []
    for ti, kind, bound in zip(row_test, row_kind, row_bound):
        for r in (x, y):
            val = V[ti] @ r
            mg.append(bound - val if kind == 'U' else val - bound)
    mg.append(float(chen @ x) - chen_bound)
    mg.append(float(chen @ y) - chen_bound)
    return float(min(mg))

def diagnostics(z):
    x, y = z[:n], z[n:]
    a1, a2 = float(x[A_mask].sum()), float(x[B_mask].sum())
    b1, b2 = float(y[A_mask].sum()), float(y[B_mask].sum())
    tcx, tcy = float(tauC @ x), float(tauC @ y)
    tux, tuy = float(tauU @ x), float(tauU @ y)
    tmx, tmy = float(tau_mid @ x), float(tau_mid @ y)
    twx, twy = float(tau_wc @ x), float(tau_wc @ y)
    return dict(hx=float(h @ x), hy=float(h @ y), Py=float(Pv @ y),
                prime_marginal=float(Pv @ y) / 2, min_margin=margins(z),
                xA=a1, xB=a2, yA=b1, yB=b2, Mb=(a1 * b2 + a2 * b1) / 2,
                tauCx=tcx, tauCy=tcy, tauUx=tux, tauUy=tuy,
                tauC_prod=tcx * tcy, tau_prod=tmx * tmy,
                tau_wc_prod=twx * twy,
                tau0x=float(tau0 @ x), tau0y=float(tau0 @ y),
                M5x=float(x[omega >= 5].sum()), M5y=float(y[omega >= 5].sum()),
                supp=int((x > 1e-9).sum() + (y > 1e-9).sum()))

F_hx = lin_form(h, np.zeros(n))          # h·x
F_hx_neg = -F_hx
CTR = [(F_hx_neg, -THR)]                 # h·x >= THR

def class_form(mask, side):
    f = np.zeros(n); f[mask] = 1.0
    return lin_form(f, np.zeros(n)) if side == 'x' else lin_form(np.zeros(n), f)

FAx, FBx = class_form(A_mask, 'x'), class_form(B_mask, 'x')
FAy, FBy = class_form(A_mask, 'y'), class_form(B_mask, 'y')

res = {}
print("Psi rango:", float(S['Psi'].min()), float(S['Psi'].max()),
      "| h rango:", float(h.min()), float(h.max()))

# ================= BASE =================
r = solve(obj=-F_hx, extra_ub=CTR)
assert r.status == 0, r.message
res['base_max_hx'] = diagnostics(r.x)
print("BASE max h·x:", res['base_max_hx']['hx'],
      "margen:", res['base_max_hx']['min_margin'],
      "Mb:", res['base_max_hx']['Mb'])
np.save(HERE / 'punto_base_maxhx.npy', r.x)

obj_prime = np.zeros(2 * n); obj_prime[n + prime_idx] = -1.0
r = solve(obj=obj_prime, extra_ub=CTR, fix_prime_y=False)
assert r.status == 0, r.message
res['base_max_prime'] = diagnostics(r.x)
print("BASE max masa prima marginal:", res['base_max_prime']['prime_marginal'],
      "con h·x:", res['base_max_prime']['hx'])
np.save(HERE / 'punto_base_maxprime.npy', r.x)

# rangos de las masas de clase sobre C (para McCormick de Mb)
ranges = {}
for name, f in (('xA', FAx), ('xB', FBx), ('yA', FAy), ('yB', FBy)):
    lo = solve(obj=f, extra_ub=CTR); hi = solve(obj=-f, extra_ub=CTR)
    ranges[name] = (float(lo.fun), float(-hi.fun))
res['class_ranges'] = ranges
print("rangos de clase:", ranges)

# McCormick: cota inferior rigurosa de min Mb sobre C
def mccormick_min(products, ranges_):
    """products: lista de (fx, fy, clave_x, clave_y). Devuelve LP con
    variables p_i y objetivo sum p_i (cota inferior del min de la suma)."""
    # se construye como LP aparte con variables z + p
    m = len(products)
    N = 2 * n + m
    A_ub = [sparse.hstack([A_ub_base, sparse.csr_matrix((A_ub_base.shape[0], m))])]
    b_ub = [b_ub_base]
    A_ub.append(sparse.hstack([sparse.csr_matrix(-F_hx.reshape(1, -1)),
                               sparse.csr_matrix((1, m))]))
    b_ub.append(np.array([-THR]))
    for i, (fx, fy, kx, ky) in enumerate(products):
        xlo, xhi = ranges_[kx]; ylo, yhi = ranges_[ky]
        ep = np.zeros(N); ep[2 * n + i] = -1.0
        # p >= xlo*fy + ylo*fx - xlo*ylo   ->  -p + xlo*fy + ylo*fx <= xlo*ylo
        row1 = np.zeros(N); row1[:2 * n] = xlo * fy + ylo * fx; row1[2 * n + i] = -1
        # p >= xhi*fy + yhi*fx - xhi*yhi
        row2 = np.zeros(N); row2[:2 * n] = xhi * fy + yhi * fx; row2[2 * n + i] = -1
        A_ub.append(sparse.csr_matrix([row1, row2]))
        b_ub.append(np.array([xlo * ylo, xhi * yhi]))
    A_eq = sparse.hstack([A_eq_fix, sparse.csr_matrix((A_eq_fix.shape[0], m))])
    obj = np.zeros(N); obj[2 * n:] = 1.0
    r = linprog(obj, A_ub=sparse.vstack(A_ub), b_ub=np.concatenate(b_ub),
                A_eq=A_eq, b_eq=b_eq_fix, bounds=(0, None), method='highs')
    return r

r_mc = mccormick_min([(FAx, FBy, 'xA', 'yB'), (FBx, FAy, 'xB', 'yA')], ranges)
res['Mb_mccormick_lower'] = float(r_mc.fun) / 2 if r_mc.status == 0 else None
print("McCormick cota inferior de min Mb:", res['Mb_mccormick_lower'])

# ================= CAPA (a): Mb <= beta por ramas =================
BRANCHES = [('xA,xB', [(FAx, 0), (FBx, 0)]), ('yA,yB', [(FAy, 0), (FBy, 0)]),
            ('xA,yA', [(FAx, 0), (FAy, 0)]), ('xB,yB', [(FBx, 0), (FBy, 0)])]
def branch_ub(beta):
    out = {}
    for name, caps in BRANCHES:
        out[name] = [(f, beta) for f, _ in caps]
    return out

res['capa_a'] = {}
for beta in (1e-2, 1e-3, 1e-4, 0.0):
    entry = dict(beta=beta, feasible=False)
    best_hx, best_prime, best_branch = None, None, None
    for bname, caps in branch_ub(beta).items():
        rr = solve(obj=None, extra_ub=CTR + caps)
        if rr.status != 0:
            continue
        entry['feasible'] = True
        r2 = solve(obj=-F_hx, extra_ub=CTR + caps)
        hx = float(-r2.fun)
        r3 = solve(obj=obj_prime, extra_ub=CTR + caps, fix_prime_y=False)
        pm = float(-r3.fun) / 2
        if best_hx is None or hx > best_hx:
            best_hx, best_prime, best_branch = hx, pm, bname
            np.save(HERE / f'punto_ampliado_beta{beta:g}.npy', r2.x)
    entry.update(max_hx=best_hx, max_prime_marginal=best_prime,
                 branch=best_branch)
    res['capa_a'][str(beta)] = entry
    print(f"CAPA (a) beta={beta:g}: viable={entry['feasible']} "
          f"max h·x={best_hx} max marginal={best_prime} rama={best_branch}")

# ================= CAPA (c): producto tau =================
def tau_product_analysis(tau, tag):
    Fu = lin_form(tau, np.zeros(n)); Fw = lin_form(np.zeros(n), tau)
    ulo = solve(obj=Fu, extra_ub=CTR); uhi = solve(obj=-Fu, extra_ub=CTR)
    wlo = solve(obj=Fw, extra_ub=CTR); whi = solve(obj=-Fw, extra_ub=CTR)
    ur = (float(ulo.fun), float(-uhi.fun)); wr = (float(wlo.fun), float(-whi.fun))
    # McCormick inferior para min u*w
    N = 2 * n + 1
    A_ub = [sparse.hstack([A_ub_base, sparse.csr_matrix((A_ub_base.shape[0], 1))]),
            sparse.hstack([sparse.csr_matrix(-F_hx.reshape(1, -1)),
                            sparse.csr_matrix((1, 1))])]
    b_ub = [b_ub_base, np.array([-THR])]
    for (xlo_, xhi_, ylo_, yhi_) in [(ur[0], ur[1], wr[0], wr[1])]:
        for (a_, b_) in [(xlo_, ylo_), (xhi_, yhi_)]:
            row = np.zeros(N); row[:2 * n] = a_ * Fw + b_ * Fu; row[-1] = -1
            A_ub.append(sparse.csr_matrix([row])); b_ub.append(np.array([a_ * b_]))
    A_eq = sparse.hstack([A_eq_fix, sparse.csr_matrix((A_eq_fix.shape[0], 1))])
    obj = np.zeros(N); obj[-1] = 1.0
    rmc = linprog(obj, A_ub=sparse.vstack(A_ub), b_ub=np.concatenate(b_ub),
                  A_eq=A_eq, b_eq=b_eq_fix, bounds=(0, None), method='highs')
    mc = float(rmc.fun) if rmc.status == 0 else None
    # barrido paramétrico: productos alcanzables
    best = None
    T = 41
    for t in np.linspace(wr[0], wr[1], T):
        for sgn in (1, -1):
            rr = solve(obj=sgn * Fu, extra_ub=CTR, extra_eq=[(Fw, float(t))])
            if rr.status == 0:
                z = rr.x
                prod = float(Fu @ z) * float(Fw @ z)
                if best is None or prod < best[0]:
                    best = (prod, z.copy())
    out = dict(u_range=ur, w_range=wr, mccormick_lower=mc,
               sweep_min_product=best[0] if best else None)
    if best:
        out['at_sweep_min'] = diagnostics(best[1])
        np.save(HERE / f'punto_taumin_{tag}.npy', best[1])
    print(f"TAU {tag}: u en {ur}, w en {wr}, McCormick>={mc}, "
          f"barrido min producto={out['sweep_min_product']}")
    return out

res['tau_mid'] = tau_product_analysis(tau_mid, 'mid')
res['tau_wc'] = tau_product_analysis(tau_wc, 'wc')
res['tauC'] = tau_product_analysis(tauC, 'C')

(HERE / 'resultados.json').write_text(json.dumps(res, indent=1, default=str))
print("OK -> resultados.json")
