# -*- coding: utf-8 -*-
"""
Verificador de investigacion-paridad-kappa-minorante-claude-code.md
Agente: Claude Code (claude-opus-5-5), 2026-12-13.

Pregunta: ¿cuánta cancelación de paridad hace falta, y con qué tipo I, para forzar G(N) > 0?
Herramienta: programa lineal de minorante sobre medidas μ ≥ 0 por clase (vector de conteos de factores
primos por tipos de tamaño, Ω), con
  · H_I(ϑ):  cotas de criba lineal (Jurkat–Richert) f(s_m)·S_m^g ≤ Σ μ·m ≤ F(s_m)·S_m^g, s_m = (ϑ − θ_m)/α,
             para cada test corto m (monomio de grado ≤ 3 en conteos por tipo, producto < N^{2/5});
  · Chen:    B[μ] = Σ μ·(W₀ − 1_𝒫) ≥ m₀ (cadena de 0fe600d);
  · H_λ(s):  |Σ μ·λ·m − Σ g·λ·m| ≤ s·Σ g·m (Chowla en N − p torcida por tests cortos, sesgo s).
Objetivo: min G[μ] (masa de primos). Por dualidad, todo valor óptimo positivo viene de un minorante puntual
  1_primo(v) ≥ Σ_r z_r·A_r(v), válido en cada clase y por tanto en cada entero; se comprueba clase a clase.
Partes:
  (A) funciones f, F de la criba lineal; (B) clases y masas del modelo g; (C) tipo I ideal: familias de tests λ;
  (D) régimen demostrado (ϑ ≤ 153/256): s₁ en forma cerrada y optimalidad; (E) frontera s*(ϑ);
  (F) certificado del Teorema T2 (ϑ = 3/4) verificado punto por punto; (H) el mismo certificado en aritmética
  exacta (lado izquierdo); (G) robustez por refinamiento;
  (I) [2026-12-14] conmutación de Chen: el LP no reproduce m₀ con los niveles reales; canje entre el nivel c de las
      fibras grandes q ∈ [N^T, y) y la tolerancia de paridad s₁(c); frontera s*(ϑ) coherente con m₀(ϑ).
No hay experimento empírico sobre primos: integrales del modelo y programas lineales.
Uso: uv run --system-certs --no-project --with numpy --with scipy python -I -u paridad_kappa_minorante_claude_code.py [salida.txt]
"""
import sys, math
from collections import Counter
import numpy as np
from scipy.signal import fftconvolve
from scipy.optimize import linprog

OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    if OUT: OUT.write(s + "\n")

EG = math.exp(0.5772156649015329)
A, ETA = 9 / 80, 221 / 600
C2 = 1 - 2 * ETA
TOP = 0.4
THR = 0.00265
M0 = 0.0026817
OMEGA_SLACK = 1e-3        # holgura para e^γ·ω(u) − 1 con u ≥ (1 − 2/5)/α > 5,3 y errores del modelo

# ---------------------------------------------------------------- (A)
say("== (A) Criba lineal: sF(s) = 2e^γ (0 < s ≤ 3), sf(s) = 0 (s ≤ 2), (sF)' = f(s−1), (sf)' = F(s−1)")
h = 1e-4
sg = np.arange(0, 12.0 + h / 2, h)
Fv = np.zeros_like(sg); fv = np.zeros_like(sg)
i3, i2, i1 = int(round(3 / h)), int(round(2 / h)), int(round(1 / h))
Fv[1:i3 + 1] = 2 * EG / sg[1:i3 + 1]; Fv[0] = np.inf
sf_, sF_ = 0.0, 2 * EG
for i in range(i2 + 1, len(sg)):
    sf_ += 0.5 * h * (Fv[i - i1 - 1] + Fv[i - i1]) if i - i1 - 1 >= 1 else h * Fv[i - i1]
    fv[i] = sf_ / sg[i]
    if i > i3:
        sF_ += 0.5 * h * (fv[i - i1 - 1] + fv[i - i1]); Fv[i] = sF_ / sg[i]
def fF(s):
    if s <= 0: return 0.0, np.inf
    i = min(int(round(s / h)), len(sg) - 1)
    return fv[i], Fv[i]
assert abs(fF(3.0)[0] - 2 * EG * math.log(2) / 3) < 1e-3 and abs(fF(3.0)[1] - 2 * EG / 3) < 1e-9
assert abs(fF(4.0)[0] - 2 * EG * math.log(3) / 4) < 1e-3
for s_ in [2.0, 3.0, 4.0, 4.444, 5.333]:
    a, b = fF(s_); say(f"  s = {s_}: f = {a:.5f}, F = {b:.5f}")

# ---------------------------------------------------------------- (B)
def build(cuts_A, cuts_B, deg=3):
    Ty = []
    pts = [A] + cuts_A + [ETA]
    for i in range(len(pts) - 1): Ty.append((pts[i], pts[i + 1], 1))
    pts = [ETA] + cuts_B + [TOP]
    for i in range(len(pts) - 1): Ty.append((pts[i], pts[i + 1], 0))
    Ty.append((TOP, 1.0, 0))
    NB = len(Ty) - 1
    mons = [(t,) for t in range(NB)]
    if deg >= 2: mons += [(s, t) for s in range(NB) for t in range(s, NB) if Ty[s][1] + Ty[t][1] <= TOP + 1e-12]
    if deg >= 3: mons += [(s, t, u) for s in range(NB) for t in range(s, NB) for u in range(t, NB)
                          if Ty[s][1] + Ty[t][1] + Ty[u][1] <= TOP + 1e-12]
    return Ty, NB, mons
def mcount(mon, v):
    r = 1
    for t, k in Counter(mon).items(): r *= math.comb(v[t], k)
    return r
def masses(Ty, hs):
    n = int(round(1 / hs)); r = np.arange(n + 1) * hs
    K = []
    for lo, hi, _ in Ty:
        i0 = int(round(lo / hs)); i1_ = n + 1 if hi >= 1 else int(round(hi / hs))
        k = np.zeros(n + 1); k[i0:i1_] = 1 / r[i0:i1_]; K.append(k)
    cv = lambda f, g: fftconvolve(f, g)[: n + 1] * hs
    maxc = [min(int(1 / lo + 1e-9), 8) for lo, _, _ in Ty]
    pw = [{1: K[t]} for t in range(len(Ty))]
    for t in range(len(Ty)):
        for c in range(2, maxc[t] + 1): pw[t][c] = cv(pw[t][c - 1], K[t])
    out = {}
    def rec(t, v, lo, hi):
        if t == len(Ty):
            if sum(v) == 0 or hi < 1 - 1e-12: return
            arrs = [pw[s][v[s]] / math.factorial(v[s]) for s in range(len(Ty)) if v[s] > 0]
            f = arrs[0]
            for g in arrs[1:-1]: f = cv(f, g)
            val = f[n] if len(arrs) == 1 else hs * float(np.dot(f, arrs[-1][::-1]))
            out[tuple(v)] = A * EG * val; return
        for c in range(0, maxc[t] + 1):
            nlo = lo + c * Ty[t][0]
            if nlo > 1 + 1e-12 or sum(v) + c > 8: break
            rec(t + 1, v + [c], nlo, hi + c * Ty[t][1])
    rec(0, [], 0.0, 0.0)
    return out
def setup(cuts_A, cuts_B, deg=3):
    Ty, NB, mons = build(cuts_A, cuts_B, deg)
    ma, mb = masses(Ty, 1 / 8000), masses(Ty, 1 / 16000)
    V = sorted(mb)                                     # todas las clases alcanzables por n ∈ (N^{1−ε}, N]
    g = np.array([max(2 * mb[v] - ma[v], 0.0) for v in V])
    Om = np.array([sum(v) for v in V]); lam = (-1.0) ** Om
    rho = np.array([sum(v[t] for t in range(len(Ty)) if Ty[t][2]) for v in V])
    W0 = 1 - rho / 2
    Mon = np.array([[1.0] + [mcount(m, v) for m in mons] for v in V])
    th = np.array([0.0] + [sum(Ty[t][1] for t in m) for m in mons])     # θ_m: tamaño máximo del módulo
    dg = np.array([0] + [len(m) for m in mons])
    isP = ((Om == 3) & (rho == 1)).astype(float)
    return dict(Ty=Ty, NB=NB, mons=mons, V=V, g=g, Om=Om, lam=lam, rho=rho, W0=W0, Mon=Mon, th=th, dg=dg,
                Bv=W0 - isP, Gc=(Om == 1).astype(float))

def rows_for(S, s, cols, theta, use_B, ideal_tau=None, m0=None):
    g, Mon, lam = S["g"], S["Mon"], S["lam"]
    P = Mon.T; Pg = P @ g
    L = (Mon[:, cols] * lam[:, None]).T; Lg = L @ g; sc = Mon[:, cols].T @ g
    R = [L, -L]; b = [Lg + s * sc, -Lg + s * sc]; kinds = [("λ+", sc), ("λ−", sc)]
    if ideal_tau is not None:
        lo = np.full(len(Pg), 1 - ideal_tau); hi = np.full(len(Pg), 1 + ideal_tau)
    else:
        sm = (theta - S["th"]) / A
        lo = np.array([fF(x)[0] for x in sm]) * (1 - OMEGA_SLACK)
        hi = np.array([fF(x)[1] for x in sm]) * (1 + OMEGA_SLACK)
    fin = np.isfinite(hi)
    R += [-P, P[fin]]; b += [-lo * Pg, hi[fin] * Pg[fin]]; kinds += [("I−", None), ("I+", None)]
    if use_B: R.append(-S["Bv"][None, :]); b.append(np.array([-(M0 if m0 is None else m0)])); kinds.append(("B", None))
    return R, b, kinds
def minG(S, s, cols, theta=1.0, use_B=True, ideal_tau=None, want_res=False, m0=None):
    R, b, _ = rows_for(S, s, cols, theta, use_B, ideal_tau, m0)
    res = linprog(S["Gc"], A_ub=np.vstack(R), b_ub=np.concatenate(b), bounds=[(0, None)] * len(S["g"]), method="highs")
    if res.status != 0: return (None, res) if want_res else None
    return (float(res.fun), res) if want_res else float(res.fun)
def sstar(S, cols, theta=1.0, use_B=True, ideal_tau=None, hi_s=1.0, it=28, m0=None):
    lo_s = 0.0
    v0 = minG(S, 0.0, cols, theta, use_B, ideal_tau, m0=m0)
    if v0 is None or v0 <= 1e-9: return 0.0
    for _ in range(it):
        mid = (lo_s + hi_s) / 2; w = minG(S, mid, cols, theta, use_B, ideal_tau, m0=m0)
        if w is not None and w > 1e-9: lo_s = mid
        else: hi_s = mid
    return lo_s

say("== (B) Clases y masas del modelo g (configuración 9+3 tipos, grado ≤ 3)")
CA = [0.13, 0.15, 0.17, 0.19, 0.21, 0.235, C2, 0.30, 0.335]; CB = [0.38, 0.39]
S = setup(CA, CB, 3)
g, Om, lam, rho = S["g"], S["Om"], S["lam"], S["rho"]
Gg = float(g[Om == 1].sum()); nm = S["Mon"].shape[1]; ALL = list(range(nm))
say(f"  clases alcanzables = {len(g)}; tests cortos (con la constante) = {nm}; masa total = {g.sum():.6f}; G^g = {Gg:.6f}")
say(f"  B^g = {S['Bv'] @ g:.6f}; Σλg = {lam @ g:.2e}; Λ^(z),g = {(lam * S['W0']) @ g:.2e}")
assert abs(g.sum() - 1) < 1e-4 and abs(Gg - 0.200371) < 3e-4 and abs(S["Bv"] @ g - 0.3655) < 1e-3

# ---------------------------------------------------------------- (C)
say("== (C) Tipo I ideal (τ = 0): ¿qué tests λ hacen falta?")
fam = {"λ·1": [0], "λ·(1 + lineales)": [i for i in range(nm) if S["dg"][i] <= 1],
       "λ·(grado ≤ 2)": [i for i in range(nm) if S["dg"][i] <= 2], "λ·todos": ALL}
RC = {}
for name, cols in fam.items():
    v0 = minG(S, 0.0, cols, ideal_tau=0.0); st = sstar(S, cols, ideal_tau=0.0)
    RC[name] = (v0 / Gg, st)
    say(f"  {name:18s}: min G(s = 0) = {v0 / Gg:.4f}·G^g;  s* = {st:.4f}  (κ* = 1 − s* = {1 - st:.4f})")
v_sin = minG(S, 0.0, [], ideal_tau=0.0)
say(f"  sin hipótesis de paridad: min G = {v_sin:.2e} (ν₀ = g(1 + λ) es admisible)")
assert v_sin < 1e-9 and RC["λ·1"][0] < 1e-9
assert 0.12 < RC["λ·(1 + lineales)"][0] < 0.14 and 0.026 < RC["λ·(1 + lineales)"][1] < 0.029
assert 0.34 < RC["λ·todos"][0] < 0.36 and 0.066 < RC["λ·todos"][1] < 0.070
for tau in [1e-3, 1e-2, 3e-2, 0.1]:
    v = minG(S, 0.0, ALL, ideal_tau=tau); st = sstar(S, ALL, ideal_tau=tau)
    say(f"  tipo I con error relativo τ = {tau:g}: min G(s = 0) = {(v or 0) / Gg:.4f}·G^g; s* = {st:.4f}")
    if tau == 0.1: assert (v or 0) / Gg < 0.03 and st < 0.01

# ---------------------------------------------------------------- (D)
say("== (D) Régimen demostrado (ϑ = 1/2 y 153/256, con B ≥ m₀ de 0fe600d)")
Sr = float(rho @ g); Lz = float((lam * S["W0"]) @ g)
s1 = (M0 - Lz) / (1 + 0.5 * Sr)
say(f"  Σgρ₁ = {Sr:.6f}; s₁ = (m₀ − Λ^(z),g)/(1 + ½Σgρ₁) = {s1:.6f}")
iA = [0] + [1 + i for i, m in enumerate(S["mons"]) if len(m) == 1 and S["Ty"][m[0]][2] == 1]
for th in [0.5, 153 / 256]:
    for name, cols in [("λ·1", [0]), ("λ·{1, ρ₁ por tipos}", iA), ("λ·todos", ALL)]:
        v0 = minG(S, 0.0, cols, theta=th); st = sstar(S, cols, theta=th, hi_s=0.05)
        say(f"  ϑ = {th:.4f}, {name:20s}: min G(s = 0) = {(v0 or 0) / Gg:.4f}·G^g; s* = {st:.6f}")
        if name != "λ·1": assert abs(st - s1) < 2e-5 and abs(v0 - (M0 - Lz) / 2) < 2e-5
        else: assert (v0 or 0) < 1e-9
    v_noB = minG(S, 0.0, ALL, theta=th, use_B=False)
    say(f"  ϑ = {th:.4f}, sin B ≥ m₀ (sin conmutación de Chen), λ·todos exacta: min G = {(v_noB or 0):.2e}")
    assert (v_noB or 0) < 1e-9

# ---------------------------------------------------------------- (E)
say("== (E) Frontera s*(ϑ): tolerancia de paridad según el nivel del tipo I (λ·todos, con B ≥ m₀)")
FR = {}
for th in [0.60, 0.62, 0.64, 0.66, 0.68, 0.70, 0.75, 0.80, 1.0]:
    v0 = minG(S, 0.0, ALL, theta=th); st = sstar(S, ALL, theta=th, hi_s=0.2, it=24); FR[th] = (v0 / Gg, st)
    say(f"  ϑ = {th:.2f}: min G(s = 0) = {v0 / Gg:.4f}·G^g;  s* = {st:.5f};  κ* = {1 - st:.4f}")
assert abs(FR[0.60][1] - s1) < 1e-4 and FR[0.75][1] > 0.055 and FR[1.0][1] > 0.066
assert all(FR[a][1] <= FR[b][1] + 1e-6 for a, b in zip(sorted(FR)[:-1], sorted(FR)[1:]))

# ---------------------------------------------------------------- (F)
say("== (F) Teorema T2: certificado dual en ϑ = 3/4 (sin B), comprobado clase a clase")
TH2, S0 = 0.75, 0.03
v, res = minG(S, S0, ALL, theta=TH2, use_B=False, want_res=True)
R, b, kinds = rows_for(S, S0, ALL, TH2, False)
z = res.ineqlin.marginals.copy()                          # z ≤ 0, Aᵀz ≤ 1_primo
Amat = np.vstack(R); bvec = np.concatenate(b)
assert np.all(z <= 1e-12)
z = np.minimum(z, 0.0)
lhs = Amat.T @ z
viol = float(np.max(lhs - S["Gc"]))
# corrección: bajar el multiplicador de la cota superior de la constante (fila de tipo «I+», monomio 0)
nL = len(ALL); idx_up_const = 2 * nL + nm
assert abs(Amat[idx_up_const] - 1.0).max() == 0.0
z[idx_up_const] -= max(viol, 0.0) + 1e-12
lhs = Amat.T @ z
assert np.all(lhs <= S["Gc"] + 1e-14)
# cota afín en s: las filas λ± tienen b = Lg ± s·sc
lam_rows = slice(0, 2 * nL)
sc = np.concatenate([S["Mon"][:, ALL].T @ g] * 2)
C0 = float(bvec @ z - S0 * (z[lam_rows] @ sc))           # valor en s = 0 del mismo certificado
Cb = float(-(z[lam_rows] @ sc))
say(f"  LP en s = {S0}: min G = {v:.6f}; violación máxima del dual antes de corregir: {viol:.1e}")
say(f"  certificado: G ≥ C₀ − C_β·s con C₀ = {C0:.6f} ({C0 / Gg:.4f}·G^g), C_β = {Cb:.4f}; G > 0 si s < {C0 / Cb:.4f}")
say(f"  comprobado en las {len(g)} clases alcanzables: Σ_r z_r·A_r(v) ≤ 1_primo(v); multiplicadores no nulos: {int(np.sum(np.abs(z) > 1e-10))}")
assert C0 > 0.055 and C0 / Cb > 0.05
assert abs((C0 - S0 * Cb) - v) < 1e-6

# ---------------------------------------------------------------- (H)
say("== (H) Certificado de T2 en aritmética exacta (sugerencia de LUMINA, b75309e)")
# La matriz es entera (monomios binomiales y signos). z se redondea hacia −∞ a enteros/D, se comprueba
# Σ_r z_r·A_r(v) ≤ 1_primo(v) con enteros de Python en las 1759 clases y la peor violación exacta se
# absorbe en la fila superior del test constante (entrada 1 en toda clase).
import json, os
D = 10 ** 15
Aint = np.rint(Amat).astype(np.int64)
assert np.array_equal(Aint.astype(float), Amat)
zi = [int(math.floor(x * D)) for x in z]
assert all(x <= 0 for x in zi)
cols_nz = [r for r in range(len(zi)) if zi[r] != 0]
worst = None
for v in range(Aint.shape[1]):
    lhs_ex = sum(zi[r] * int(Aint[r, v]) for r in cols_nz)
    viol_ex = lhs_ex - D * int(S["Gc"][v])
    worst = viol_ex if worst is None else max(worst, viol_ex)
if worst > 0:
    zi[idx_up_const] -= worst
for v in range(Aint.shape[1]):
    lhs_ex = sum(zi[r] * int(Aint[r, v]) for r in range(len(zi)) if zi[r] != 0)
    assert lhs_ex <= D * int(S["Gc"][v])
zr = np.array(zi, dtype=float) / D
C0x = float(bvec @ zr - S0 * (zr[lam_rows] @ sc)); Cbx = float(-(zr[lam_rows] @ sc))
say(f"  denominador D = 10^15; peor violación exacta antes de corregir = {worst}/D; multiplicadores no nulos = {sum(1 for x in zi if x)}")
say(f"  desigualdad puntual exacta en las {Aint.shape[1]} clases: OK.  Con los segundos miembros numéricos: C₀ = {C0x:.6f}, C_β = {Cbx:.4f}, umbral s < {C0x / Cbx:.4f}")
assert abs(C0x - C0) < 1e-9 and abs(Cbx - Cb) < 1e-9
if len(sys.argv) > 1:
    outj = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "certificado_T2_exacto_claude_code.json")
    tipos = []
    for (kd, _), Rk in zip(kinds, R):
        tipos += [kd] * Rk.shape[0]
    json.dump({"denominador": D, "theta": TH2, "configuracion": {"cortes_A": CA, "cortes_B": CB, "grado": 3},
               "monomios": [list(m) for m in S["mons"]],
               "filas": [{"fila": r, "tipo": tipos[r], "numerador": zi[r]} for r in range(len(zi)) if zi[r] != 0],
               "nota": "Filas: λ+ (0..31), λ− (32..63), I− (64..95), I+ (96.. sobre los tests con F finita). z_r = numerador/D ≤ 0. "
                       "Comprobado: Σ_r z_r·A_r(v) ≤ 1_primo(v) en aritmética exacta en las 1759 clases. Los segundos miembros "
                       "(f, F, S_m^g, T_m^g) siguen siendo numéricos [N]."},
              open(outj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- (G)
say("== (G) Robustez por refinamiento de tipos (tipo I ideal, λ·todos)")
for name, ca, cb, deg in [("5+1, grado 1", [0.16, 0.21, C2, 0.316], [], 1),
                          ("12+4, grado 3", [0.125, 0.14, 0.155, 0.17, 0.185, 0.20, 0.215, 0.235, 0.25, C2, 0.30, 0.335],
                           [0.38, 0.385, 0.39, 0.395], 3)]:
    S2 = setup(ca, cb, deg); cols = list(range(S2["Mon"].shape[1]))
    G2 = float(S2["g"][S2["Om"] == 1].sum())
    v0 = minG(S2, 0.0, cols, ideal_tau=0.0); st = sstar(S2, cols, ideal_tau=0.0, hi_s=0.2, it=22)
    v6 = minG(S2, 0.0, cols, theta=153 / 256)
    say(f"  {name}: clases = {len(S2['g'])}, tests = {len(cols)}; ideal: min G = {v0 / G2:.4f}·G^g, s* = {st:.4f};"
        f" ϑ = 153/256: min G = {v6 / G2:.4f}·G^g")
    assert abs(v6 - (M0 - Lz) / 2) < 5e-5
# ---------------------------------------------------------------- (I)
say("== (I) Conmutación de Chen y canje nivel–paridad en las fibras grandes de Chen (2026-12-14)")
KAP, MU1, TST, TCUT = 7 / 32, 25 / 128, 57 / 224, 5089 / 20000
def L1(t): return (1 + t) / 2 if t <= MU1 else 1 - (KAP + 3 * t) / 2
Ty_, mons_, Mon_, th_ = S["Ty"], S["mons"], S["Mon"], S["th"]
isP = ((Om == 3) & (rho == 1)).astype(float)               # clases p1·p2·p3 de Chen (un primo en [z, y))
def lev_test(i, modo):                                     # nivel total usado para el test i (0 = constante)
    if i == 0: return 0.5
    m = mons_[i - 1]
    if len(m) > 1: return 0.5
    if modo == "uniforme 153/256": return 153 / 256
    lo_, hi_ = Ty_[m[0]][0], Ty_[m[0]][1]
    if modo == "BV" or hi_ > TCUT + 1e-12: return 0.5
    return max(0.5, min(L1(lo_), L1(hi_)))
def lp_conm(obj, modo, U, extra=([], [])):
    P = Mon_.T; Pg = P @ g
    levs = [lev_test(i, modo) for i in range(nm)]
    lo = np.array([fF((levs[i] - th_[i]) / A)[0] for i in range(nm)]) * (1 - OMEGA_SLACK)
    hi = np.array([fF((levs[i] - th_[i]) / A)[1] for i in range(nm)]) * (1 + OMEGA_SLACK)
    fin = np.isfinite(hi)
    R = [-P, P[fin], isP[None, :]] + extra[0]; b = [-lo * Pg, hi[fin] * Pg[fin], np.array([U * (isP @ g)])] + extra[1]
    r = linprog(obj, A_ub=np.vstack(R), b_ub=np.concatenate(b), bounds=[(0, None)] * len(g), method="highs")
    return float(r.fun) if r.status == 0 else None
Lx = (Mon_[:, iA] * lam[:, None]).T; par_exacta = ([Lx, -Lx], [Lx @ g, -(Lx @ g)])
say("  (I.1) Cota inferior de B = Σμ(W₀ − 1_𝒫) que da la criba lineal del propio LP, con tope de conmutación Σμ1_𝒫 ≤ U₃·Σg1_𝒫:")
BM = {}
for modo in ["uniforme 153/256", "Lichtman real", "BV"]:
    for U in [4.0, 3.44]:
        BM[modo, U] = lp_conm(S["Bv"], modo, U)
        say(f"    niveles {modo:17s}, U₃ = {U}: B_min = {BM[modo, U]:+.5f}")
vpar = lp_conm(S["Gc"], "Lichtman real", 3.44, par_exacta)
say(f"    niveles reales, U₃ = 3,44, paridad exacta en λ·1 y λ·ρ₁ por tipos, sin B ≥ m₀: min G = {vpar:.2e}")
assert BM["uniforme 153/256", 3.44] > 0.1 and BM["Lichtman real", 3.44] < -0.05 and BM["BV", 4.0] < -0.1 and vpar < 1e-9
Fup = lambda s_: fF(s_)[1]
def integ(fun, a, b_, n):
    t = a + (np.arange(n) + 0.5) * (b_ - a) / n
    return float(np.sum([fun(x) for x in t])) * (b_ - a) / n
Q0 = integ(lambda t: 0.5 * Fup(((L1(t) if t < TST else 0.5) - t) / A) / t, A, ETA, 400000)
say(f"  (I.2) Reproducción del conmutador de 0fe600d (corte ideal en t* = 57/224): Q₀ = {Q0:.7f}  [0fe600d: 0,84789507 < Q₀ < 0,84789674]")
assert 0.84789507 - 1e-6 < Q0 < 0.84789674 + 1e-6
QBV = lambda c: integ(lambda t: 0.5 * Fup((c - t) / A) / t, TCUT, ETA, 100000)
q05 = QBV(0.5); cf = 2 * A * EG * (math.log(ETA / (0.5 - ETA)) - math.log(TCUT / (0.5 - TCUT)))
say(f"    fibras BV q ∈ [N^T, y): Q_BV(1/2) = {q05:.6f} (forma cerrada {cf:.6f}); m₀ = {M0} es el {100 * M0 / q05:.2f} % de ese coste")
assert abs(q05 - cf) < 2e-6
t3 = (1 - KAP) / 3
hol = integ(lambda t: 0.5 * (Fup((0.5 - t) / A) - Fup((L1(t) - t) / A)) / t, TCUT, t3, 40000)
say(f"    holgura de la envolvente de Lichtman: L₁ > 1/2 solo hasta (1 − κ)/3 = {t3:.5f}; usarla en [T, (1−κ)/3] sin L₁ ≥ 2t daría Δm₀ = {hol:.2e}")
assert 0 < hol < 5e-4
say("  (I.3) Canje: con nivel c en las fibras q ∈ [N^T, y) [hipótesis HL(c)], m₀(c) = m₀ + Q_BV(1/2) − Q_BV(c); s₁(c) = (m₀(c) − Λ^(z),g)/(1 + ½Σgρ₁)")
M0c = {}
for c in [0.5, 0.505, 0.51, 0.52, 0.53, 0.55, 4 / 7, 153 / 256]:
    M0c[c] = M0 + q05 - QBV(c)
    say(f"    c = {c:.4f}: m₀(c) = {M0c[c]:.5f} ({M0c[c] / M0:5.1f}·m₀); s₁(c) = {(M0c[c] - Lz) / (1 + 0.5 * Sr):.5f}")
for c in [0.51, 0.55, 153 / 256]:
    st = sstar(S, ALL, theta=0.5, hi_s=0.3, it=26, m0=M0c[c]); v0 = minG(S, 0.0, ALL, theta=0.5, m0=M0c[c])
    s1c = (M0c[c] - Lz) / (1 + 0.5 * Sr)
    say(f"    LP de clases, tipo I a ϑ = 1/2 (BV), λ·todos, B ≥ m₀({c:.4f}): s* = {st:.5f} = s₁(c); min G(s = 0) = {v0 / Gg:.4f}·G^g")
    assert abs(st - s1c) < 2e-5 and abs(v0 - (M0c[c] - Lz) / 2) < 2e-5
say("  (I.4) Frontera s*(ϑ) coherente: EH(ϑ) con residuo N da también HL(ϑ), así que B ≥ m₀(ϑ) en lugar de m₀ fijo")
for th2 in [0.60, 0.66, 0.70, 0.75, 1.0]:
    m0t = M0 + q05 - QBV(th2)
    st = sstar(S, ALL, theta=th2, hi_s=0.3, it=24, m0=m0t); v0 = minG(S, 0.0, ALL, theta=th2, m0=m0t)
    say(f"    ϑ = {th2:.2f}: m₀(ϑ) = {m0t:.4f}; min G(s = 0) = {v0 / Gg:.4f}·G^g; s* = {st:.5f} (con m₀ fijo: {FR.get(th2, (0, float('nan')))[1]:.5f})")
    assert st > FR[th2][1] + 0.05 and abs(st - (m0t - Lz) / (1 + 0.5 * Sr)) < 5e-5   # el criterio T1 sigue siendo óptimo
say("FIN: todas las comprobaciones pasaron.")
if OUT: OUT.close()
