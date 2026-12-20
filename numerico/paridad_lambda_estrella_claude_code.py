# -*- coding: utf-8 -*-
"""
Verificador de investigacion-paridad-lambda-estrella-claude-code.md
Agente: Claude Code (claude-opus-5-5), 2026-12-13.

Partes:
  (A) Auditoría exacta de Λ_* (LUMINA, 43319928): exponentes, signos por clase (Ω, ρ₁),
      desigualdad puntual, identidad Λ_* = Σ r_z W₀ − c₃^𝒫 − 2G_w y forma cerrada con ε.
  (B) Masas del modelo g por clase (Ω, ρ₁): convolución tipada, tres rejillas y Richardson;
      contraste con formas cerradas y con las capas de 323036d.
  (C) Testigos que sobreviven a Λ_*: Λ_c, ν₀ / ν_loc / ν_st, ν_H, ν₂.
  (D) Programas lineales sobre 𝒲 (323036d) con el objetivo Λ_*.
  (E) Familia 𝒲'' de tests cortos (módulo < N^{2/5}): barreras, umbrales de D₁ y de Y, curva de Y.
  (F) Números de e3706da con racionales.

Todo se comprueba con assert. No hay experimento empírico sobre primos: identidades exactas,
desigualdades racionales, integrales del modelo g y factibilidad de programas lineales.
Uso: uv run --system-certs --no-project --with numpy --with scipy python -I -u paridad_lambda_estrella_claude_code.py [salida.txt]
"""
import sys, math, itertools
from collections import Counter
from fractions import Fraction as F
import numpy as np
from scipy.signal import fftconvolve
from scipy.optimize import linprog
from scipy.integrate import quad

OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    if OUT: OUT.write(s + "\n")

EG = math.exp(0.5772156649015329)
al, eta = F(9, 80), F(221, 600)
A, ETA = float(al), float(eta)
C2 = float(1 - 2 * eta)          # 79/300: cota del primo pequeño de una terna de Chen
TOP = 0.4                         # tests cortos de módulo < N^{2/5} (tipo I hasta θ < 3/5)
THR = 0.00265                     # margen prudente de la cadena (0fe600d; LUMINA 43319928)
M0 = 0.0026817                    # margen de 0fe600d para Σw_N − c₃^𝒫

# ---------------------------------------------------------------- (A)
say("== (A) Auditoría exacta de Λ_*")
assert 3 * eta > 1                                   # Ω=3: al menos un primo < y
assert 3 * al + 2 * eta == F(1289, 1200) > 1         # Ω=5: a lo sumo un primo ≥ y
assert 6 * al + eta == F(313, 300) > 1               # Ω=7: todos < y
assert 4 * al + 2 * eta > 1 and 7 * al + eta > 1     # Ω=6: a lo sumo uno ≥ y; Ω=8: todos < y
assert 8 * al < 1 < 9 * al and 2 * al + 2 * eta < 1
assert 1 - 2 * eta == F(79, 300)
assert 2 * eta < 1 - al          # semiprimos con ambos factores en [z,y): n < N^{2η}, O(N/z)
classes = []
for j in range(9):
    for i in range(3):
        if j + i >= 1 and j * al + i * eta < 1:
            classes.append((j + i, j))
pos = []
for Om, j in classes:
    lam = (-1) ** Om
    W0 = 1 - F(j, 2)
    rho2 = 1 if (Om == 3 and j == 1) else 0          # 𝒫: q₁ ∈ [z,y), y ≤ q₂ ≤ q₃
    W = W0 - F(rho2, 2)
    prime = 1 if Om == 1 else 0
    oddc = 1 if (Om >= 3 and Om % 2 == 1) else 0
    assert (1 - lam) * W <= 2 * prime                # D.1
    if oddc: assert W <= 0                           # S_odd ≥ 0 término a término
    lhs = (1 - lam) * W + (-2 * W) * oddc            # desigualdad puntual de 43319928
    assert lhs <= 2 * prime and lhs == 2 * W * prime  # de hecho es igualdad: 2W·1_primo
    phi = lam * W0 - (-2 * W) * oddc                 # peso de Λ_* = Λ^(z) − S_odd
    eps = lam if j <= 1 else 1
    assert phi == eps * W0                           # forma cerrada
    assert phi == W0 - rho2 - 2 * W0 * prime         # identidad Λ_* = Σ W₀ − c₃^𝒫 − 2G_w
    if oddc: assert phi == W0 - rho2                 # «pasa de −W₀ a W₀ − ρ₂»
    if phi > 0: pos.append((Om, j))
assert sorted(pos) == [(2, 0), (2, 1)]               # solo semiprimos con ρ₁ ≤ 1
tab3 = {j: (1 - F(j, 2)) - (1 if j == 1 else 0) for j in (1, 2, 3)}
assert tab3 == {1: F(-1, 2), 2: 0, 3: F(-1, 2)}
assert all(1 - F(j, 2) <= -1 for Om, j in classes if Om == 5)
assert all(1 - F(j, 2) == F(-5, 2) for Om, j in classes if Om == 7)
assert all(1 - F(j, 2) <= 0 for Om, j in classes if Om % 2 == 0 and Om >= 4)
say("  clases (Ω, ρ₁) alcanzables:", len(classes), "; positivas:", pos)
say("  OK: D.1; desigualdad puntual = 2W·1_primo (igualdad); Λ_* = Σ W₀ε con ε = λ si ρ₁ ≤ 1 y ε = 1 si ρ₁ ≥ 2;")
say("      Λ_* = Σ r_zW₀ − c₃^𝒫 − 2G_w + O(N/z); signos de Ω = 3, 5, 7 y pares ≥ 4 como en 43319928")

# ---------------------------------------------------------------- (B)
say("== (B) Masas del modelo g por clase (Ω, ρ₁), unidades de XV")
def typed(hs):
    n = int(round(1 / hs)); r = np.arange(n + 1) * hs
    ia, ie = int(round(A / hs)), int(round(ETA / hs))
    KA = np.zeros(n + 1); KA[ia:ie] = 1 / r[ia:ie]
    KB = np.zeros(n + 1); KB[ie:] = 1 / r[ie:]
    cv = lambda f, g: fftconvolve(f, g)[: n + 1] * hs
    PA = {1: KA}; PB = {1: KB}
    for j in range(2, 9): PA[j] = cv(PA[j - 1], KA)
    PB[2] = cv(KB, KB)
    m = {}
    for Om in range(1, 9):
        for j in range(0, Om + 1):
            i = Om - j
            if i > 2: continue
            if j == 0: val = PB[i][n]
            elif i == 0: val = PA[j][n]
            else: val = hs * float(np.dot(PA[j], PB[i][::-1]))
            m[(Om, j)] = A * EG * val / (math.factorial(j) * math.factorial(i))
    return m
GR = [1 / 8000, 1 / 16000, 1 / 32000]
mm = [typed(h) for h in GR]
MG = {k: 2 * mm[2][k] - mm[1][k] for k in mm[2]}
ERR = {k: abs(MG[k] - (2 * mm[1][k] - mm[0][k])) for k in mm[2]}
MG = {k: v for k, v in MG.items() if abs(v) > 1e-10}
say("  (Ω, ρ₁): masa ± error de Richardson")
for k in sorted(MG): say(f"   {k}: {MG[k]:.6f} ± {ERR[k]:.1e}")
lay = [sum(v for (O, j), v in MG.items() if O == Om) for Om in range(1, 9)]
layW = [sum(v * (1 - j / 2) for (O, j), v in MG.items() if O == Om) for Om in range(1, 9)]
say("  capas Ω=1..7, masa g:   ", [round(x, 6) for x in lay[:7]])
say("  capas Ω=1..7, masa W₀g: ", [round(x, 6) for x in layW[:7]])
ref_lay = [0.200371, 0.413919, 0.288977, 0.085736, 0.010787, 0.000484, 0.000005]
ref_layW = [0.200371, 0.261019, 0.018303, -0.056548, -0.015139, -0.000967, -0.000012]
assert all(abs(a - b) < 3e-4 for a, b in zip(lay, ref_lay))
assert all(abs(a - b) < 3e-4 for a, b in zip(layW, ref_layW))
G = A * EG
P20x = -G * math.log(ETA / (1 - ETA))
P21x = G * (math.log(ETA / (1 - ETA)) - math.log(A / (1 - A)))       # sin el ½
c3x = G * quad(lambda t: math.log((1 - t - ETA) / ETA) / (t * (1 - t)), A, C2, limit=200)[0]
say(f"  formas cerradas: G^g = {G:.6f}; P20 = {P20x:.6f}; P21 (sin ½) = {P21x:.6f}; c₃^𝒫,g = {c3x:.6f}")
assert abs(MG[(2, 0)] - P20x) < 3e-4 and abs(MG[(2, 1)] - P21x) < 3e-4 and abs(MG[(3, 1)] - c3x) < 3e-4
MZ = sum(layW)
KZ = sum(((-1) ** O) * v * (1 - j / 2) for (O, j), v in MG.items())
S1 = sum(v * (1 - j / 2) * j for (O, j), v in MG.items())
assert abs(MZ - 0.4071) < 4e-4 and abs(KZ) < 1e-4 and abs(S1 + 0.1102) < 5e-4
say(f"  contraste con 323036d: 𝔐^(z) = {MZ:.5f}, κ^(z) = {KZ:.1e}, S₁ = {S1:.5f}")

# ---------------------------------------------------------------- (C)
say("== (C) Λ_* en el modelo y testigos que sobreviven")
def phi_cls(O, j):
    lam = (-1) ** O; W0 = 1 - j / 2
    return (lam if j <= 1 else 1) * W0
LSg = sum(v * phi_cls(O, j) for (O, j), v in MG.items())
LSg2 = 0.40710 - c3x - 2 * G                       # 𝔐^(z) de 323036d, c₃ por cuadratura: independiente
Psi0 = sum(v * phi_cls(O, j) * (-1) ** O for (O, j), v in MG.items())
Psi1 = sum(v * phi_cls(O, j) * (-1) ** O * j for (O, j), v in MG.items())
Rg = sum(v * (j / 2 - 1) for (O, j), v in MG.items() if j >= 3)
Rev = sum(v * (j / 2 - 1) for (O, j), v in MG.items() if j >= 3 and O % 2 == 0)
Semi = MG[(2, 0)] + 0.5 * MG[(2, 1)]
c3 = MG[(3, 1)]
E0 = sum(v * (1 - j / 2) for (O, j), v in MG.items() if O % 2 == 0)
say(f"  Λ_*^g = {LSg:.6f} (independiente: 𝔐^(z) − c₃ − 2G = {LSg2:.6f});  Ψ₀ = {Psi0:.6f};  Ψ₁ = {Psi1:.6f}")
say(f"  𝒫₂^β = {Semi:.6f}; G = {G:.6f}; ½c₃ = {c3 / 2:.6f}; R_≥3 = {Rg:.6f} (parte par {Rev:.6f})")
assert abs(LSg - LSg2) < 6e-4 and abs(LSg - (Semi - G - c3 / 2 - Rg)) < 1e-9
assert LSg < -0.034 and Psi1 > 0.05
L0 = MG[(2, 0)] - G; L1 = 0.5 * (MG[(2, 1)] - c3)
say(f"  rebanadas: ρ₁=0: P20 − G = {L0:.6f};  ρ₁=1: ½(P21 − c₃) = {L1:.6f};  ρ₁≥3: −R = {-Rg:.6f}")
lone = 0.5 * G * (math.log((1 - C2) / C2) - math.log((1 - ETA) / ETA))
say(f"  semiprimos con q₁ ∈ [N^(79/300), y) (sin terna de Chen como pareja), peso ½: {lone:.6f}")
assert abs(lone - 0.0490) < 1e-4
c0s = (THR - LSg) / Psi0
say(f"  Λ_c = g(1 + cλ) en los z-ásperos: Λ_* = Λ_*^g + cΨ₀; sobrevive si c > c₀* = {c0s:.5f} (con Λ^(z): 0,00647)")
assert 0.084 < c0s < 0.087
v1 = LSg + Psi0
say(f"  ν₀ = g(1+λ), ν_loc, ν_st (h₀ = 1, d = 0): Λ_* = {v1:.6f} = 2·Σ_par W₀g = {2 * E0:.6f}  → sobreviven")
assert abs(v1 - 2 * E0) < 1e-9 and v1 > 0.406
say(f"  ν_H (clase k = 0 igual a g): Λ_* = Λ_*^g = {LSg:.6f}  → muere (antes κ^(z) ≈ 0, también muere)")
v2 = LSg - Psi1 / 8
say(f"  ν₂ = g(1 − λρ₁/8): Λ_* = Λ_*^g − Ψ₁/8 = {v2:.6f}  → muere (con Λ^(z): +0,0137)")
assert v2 < -0.04
say(f"  Prop. S: Λ_*[ν] = B[ν] − 2G_w[ν] ≥ m₀ − 2G_w[ν]; sobrevive todo ν admisible con G_w[ν] < (m₀ − 0,00265)/2 = {(M0 - THR) / 2:.2e}")

# ---------------------------------------------------------------- (D)
say("== (D) Programas lineales sobre 𝒲 (323036d) con objetivo Λ_* = Λ_*^g + cΨ₀ + dΨ₁")
T, t1 = F(5089, 20000), F(177, 800)
TT, T1 = float(T), float(t1)
def Kexp(t): return (57 / 64 - 2.5 * t) if t < TT else (0.5 - t)
def W1(a, lo=T1, hi=ETA, n=40000):
    def part(lo_t, hi_t):
        if hi_t <= lo_t: return 0.0
        t = lo_t + (np.arange(n) + 0.5) * (hi_t - lo_t) / n
        low = np.maximum(np.array([Kexp(x) / 3 for x in t]), a)
        aa = 1 - t
        inner = np.where(low < A, (np.log(A / (aa - A)) - np.log(low / (aa - low))) / aa, 0.0)
        return 0.5 * EG * A * float(np.sum(inner / t)) * (hi_t - lo_t) / n
    return part(max(lo, T1), min(hi, TT)) + part(max(lo, TT), min(hi, ETA))
W_I0 = W1(1 / 12)
P = 0.260966; P21 = 0.152891
gridA = [1 / 9.5, 0.1, 1 / 10.5, 1 / 11, 1 / 12, 1 / 13, 1 / 14, 1 / 15, 1 / 16, 1 / 18]
W1cache = {}
def solveW(a, cons, k4):
    Km = math.ceil(1 / a) - 1
    if a not in W1cache: W1cache[a] = W1(max(a, 1 / 12))
    TI1 = W1cache[a]; TI0 = W_I0 - TI1
    hv = lambda k, k2: np.array([1, k, k * k, k ** 3, k2], float)
    rows, rhs = [], []
    for k in range(Km + 1):
        for k2 in range(9):
            if k * a + k2 * A < 1 + 1e-9:
                v = hv(k, k2); rows += [v, -v]; rhs += [1, 1]
    if k4:
        for k in range(1, Km + 1): rows.append(hv(k, 0) - hv(0, 0)); rhs.append(0)
        rows.append(-hv(0, 0)); rhs.append(0)
        rows.append(np.array([0, 0, 0, 0, 1.0])); rhs.append(0)
    ctx = dict(c=hv(0, 0), e=hv(1, 0), d=np.array([0, 0, 0, 0, 1.0]), TI1=TI1, TI0=TI0)
    for f in cons:
        for rr, bb in f(ctx): rows.append(rr); rhs.append(bb)
    cobj = -(Psi0 * ctx["c"] + Psi1 * ctx["d"])
    res = linprog(cobj, A_ub=np.array(rows), b_ub=np.array(rhs), bounds=[(None, None)] * 5, method="highs")
    if res.status != 0: return None
    x = res.x
    assert np.all(np.array(rows) @ x <= np.array(rhs) + 1e-9)
    return LSg - res.fun, float(x @ ctx["c"]), float(x @ ctx["e"]), float(x[4])
def D1(et): return lambda x: [(P * x["c"] + P21 * x["d"] + (1 + et) * P * x["c"], (1 + et) * P - P)]
def Xmix(et):
    def f(x):
        k = (1 + et) * P / (G + W_I0)
        row = P * x["c"] + P21 * x["d"] + k * G * x["c"] + k * x["TI1"] * (x["e"] + x["d"]) + k * x["TI0"] * (x["c"] + x["d"])
        return [(row, -P + k * (G + x["TI1"] + x["TI0"]))]
    return f
def Xminus(et):
    def f(x):
        k = (1 + et) * P / W_I0
        row = P * x["c"] + P21 * x["d"] + k * x["TI1"] * (x["e"] + x["d"]) + k * x["TI0"] * (x["c"] + x["d"])
        return [(row, -P + k * (x["TI1"] + x["TI0"]))]
    return f
def Xplus(et):
    def f(x):
        k = G / W_I0 / (1 + et)
        row = G * x["c"] - k * x["TI1"] * (x["e"] + x["d"]) - k * x["TI0"] * (x["c"] + x["d"])
        return [(row, G - k * (x["TI1"] + x["TI0"]))]
    return f
def exact0(): return lambda x: [(x["c"], 0.0), (-x["c"], 0.0), (x["d"], 0.0), (-x["d"], 0.0)]
def bestW(cons, k4):
    out = None
    for a in gridA:
        r = solveW(a, cons, k4)
        if r and (out is None or r[0] > out[0]): out = (r[0], a) + r[1:]
    return out
casesW = [("ninguna", []), ("X⁺ exacta", [Xplus(0)]), ("X⁻ exacta", [Xminus(0)]), ("X^mix exacta", [Xmix(0)]),
          ("D₁ exacta", [D1(0)]), ("clase k=0 exacta", [exact0()]), ("D₁+X⁺+X^mix 1 %", [D1(0.01), Xplus(0.01), Xmix(0.01)])]
TABW = {}
say(f"  {'entradas':20s} | {'𝒲 (d≤0, K4)':>12s} | {'𝒲± (libre)':>11s} | testigo óptimo en 𝒲± (1/a, c, h(1), d)")
for name, cons in casesW:
    o1 = bestW(cons, True); o2 = bestW(cons, False)
    TABW[name] = (o1[0], o2[0])
    say(f"  {name:20s} | {o1[0]:12.6f} | {o2[0]:11.6f} | ({1 / o2[1]:.1f}, {o2[2]:.4f}, {o2[3]:.4f}, {o2[4]:.4f})")
assert TABW["ninguna"][0] > 0.406 and TABW["ninguna"][1] > 0.406
assert TABW["D₁ exacta"][1] < 0 and TABW["clase k=0 exacta"][1] < 0
assert TABW["X⁺ exacta"][1] > THR and TABW["X⁻ exacta"][1] > THR

# ---------------------------------------------------------------- (E)
say("== (E) Familia 𝒲'': ν = g(1 + λb), b = c₀ + tests cortos (lineales, cuadráticos y cúbicos) en primos de [z, N^{2/5})")
def build(cuts_A, cuts_B, nonlin=True):
    Ty = []
    pts = [A] + cuts_A + [ETA]
    for i in range(len(pts) - 1): Ty.append((pts[i], pts[i + 1], 1))
    pts = [ETA] + cuts_B + [TOP]
    for i in range(len(pts) - 1): Ty.append((pts[i], pts[i + 1], 0))
    Ty.append((TOP, 1.0, 0))
    NB = len(Ty) - 1
    mons = [(t,) for t in range(NB)]
    if nonlin:
        mons += [(s, t) for s in range(NB) for t in range(s, NB) if Ty[s][1] + Ty[t][1] <= TOP + 1e-12]
        mons += [(s, t, u) for s in range(NB) for t in range(s, NB) for u in range(t, NB)
                 if Ty[s][1] + Ty[t][1] + Ty[u][1] <= TOP + 1e-12]
    return Ty, NB, mons
def mcount(mon, v):
    r = 1
    for t, k in Counter(mon).items(): r *= math.comb(v[t], k)
    return r
def masses(Ty, hs):
    n = int(round(1 / hs)); r = np.arange(n + 1) * hs
    K = []
    for lo, hi, isA in Ty:
        i0 = int(round(lo / hs)); i1 = n + 1 if hi >= 1 else int(round(hi / hs))
        k = np.zeros(n + 1); k[i0:i1] = 1 / r[i0:i1]; K.append(k)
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
def setup(cuts_A, cuts_B, nonlin=True):
    Ty, NB, mons = build(cuts_A, cuts_B, nonlin)
    ma, mb = masses(Ty, 1 / 8000), masses(Ty, 1 / 16000)
    M = {v: 2 * mb[v] - ma[v] for v in mb}
    M = {v: x for v, x in M.items() if abs(x) > 1e-11}
    nv = 1 + len(mons)
    def bvec(v):
        x = np.zeros(nv); x[0] = 1
        for i, mon in enumerate(mons): x[1 + i] = mcount(mon, v)
        return x
    def cls(v):
        Om = sum(v); rho = sum(v[t] for t in range(len(Ty)) if Ty[t][2]); lam = (-1) ** Om
        W0 = 1 - rho / 2
        return Om, rho, lam, W0, (lam if rho <= 1 else 1) * W0
    def fn(sel, weight):
        c0 = 0.0; co = np.zeros(nv)
        for v, mv in M.items():
            Om, rho, lam, W0, phi = cls(v)
            if not sel(Om, rho, v): continue
            w = weight(Om, rho, W0, phi); c0 += mv * w; co += mv * w * lam * bvec(v)
        return c0, co
    big = lambda v: all(v[t] == 0 for t in range(NB))      # sin primos en [z, N^{2/5})
    Fn = dict(
        LS=fn(lambda O, r, v: True, lambda O, r, W, p: p),
        SEMI=fn(lambda O, r, v: O == 2, lambda O, r, W, p: W),
        G=fn(lambda O, r, v: O == 1, lambda O, r, W, p: 1.0),
        C3=fn(lambda O, r, v: O == 3 and r == 1, lambda O, r, W, p: 1.0),
        R=fn(lambda O, r, v: r >= 3, lambda O, r, W, p: r / 2 - 1),
        PBIG=fn(lambda O, r, v: O == 2 and big(v), lambda O, r, W, p: 1.0),
    )
    rows = []
    def rec(t, v, lo):
        if t == NB:
            b = bvec(v + [0]); rows.append(b); rows.append(-b); return
        c = 0
        while lo + c * Ty[t][0] < 1 - 1e-12 and c <= 8:
            rec(t + 1, v + [c], lo + c * Ty[t][0]); c += 1
    rec(0, [], 0.0)
    # rigidez: en primos y en semiprimos con ambos factores ≥ N^{2/5}, b = c₀ (solo el término constante)
    for v in M:
        if big(v): assert np.all(bvec(v)[1:] == 0)
    return dict(Ty=Ty, mons=mons, M=M, Fn=Fn, rows=np.array(rows), nv=nv)
def lpE(S, extra, sense=-1, obj=None):
    rows = list(S["rows"]); rhs = [1.0] * len(rows)
    for r_, b_ in extra: rows.append(r_); rhs.append(b_)
    Fo = obj or S["Fn"]["LS"]
    res = linprog(sense * Fo[1], A_ub=np.array(rows), b_ub=np.array(rhs), bounds=[(None, None)] * S["nv"], method="highs")
    if res.status != 0: return None, None
    x = res.x
    assert np.all(np.array(rows) @ x <= np.array(rhs) + 1e-8)
    return Fo[0] + Fo[1] @ x, x
def le(Fa, Fb, k): return (Fa[1] - k * Fb[1], k * Fb[0] - Fa[0])
def cle(Fa, v): return (Fa[1], v - Fa[0])
def cge(Fa, v): return (-Fa[1], Fa[0] - v)
def comb(ws, Fs): return (sum(w * f[0] for w, f in zip(ws, Fs)), sum(w * f[1] for w, f in zip(ws, Fs)))
def thr(S, make, lo, hi):
    for _ in range(40):
        mid = (lo + hi) / 2; v, _ = lpE(S, make(mid))
        if v is not None and v <= THR: lo = mid
        else: hi = mid
    return lo
RES = {}
configs = [("lineal, 5+1 tipos", [0.16, 0.21, C2, 0.316], [], False),
           ("lineal+cuadr.+cúbico, 9+3 tipos", [0.13, 0.15, 0.17, 0.19, 0.21, 0.235, C2, 0.30, 0.335], [0.38, 0.39], True)]
for name, ca, cb, nl in configs:
    S = setup(ca, cb, nl)
    Fn = S["Fn"]; LS, SEMI, GG, C3, RR, PB = Fn["LS"], Fn["SEMI"], Fn["G"], Fn["C3"], Fn["R"], Fn["PBIG"]
    BR = comb([1, .5, 1], [GG, C3, RR]); kY = SEMI[0] / BR[0]
    L01 = comb([1, -1, -.5], [SEMI, GG, C3])
    say(f"  [{name}] monomios = {len(S['mons'])}, vectores con masa = {len(S['M'])}, restricciones |b| ≤ 1 = {len(S['rows']) // 2}")
    say(f"     Λ_*^g = {LS[0]:.6f}; 𝒫₂^β = {SEMI[0]:.6f}; G = {GG[0]:.6f}; c₃ = {C3[0]:.6f}; R = {RR[0]:.6f}; κ_Y = {kY:.5f}")
    r = {}
    def run(lbl, ex):
        v, x = lpE(S, ex); r[lbl] = v
        say(f"     {lbl:52s} {v:+.6f}")
    run("ninguna", [])
    run("D₁ exacta (𝒫₂^β ≤ (𝒫₂^g/G^g)·G)", [le(SEMI, GG, SEMI[0] / GG[0])])
    run("Y exacta (𝒫₂^β ≤ κ_Y·[G + ½c₃ + R])", [le(SEMI, BR, kY)])
    run("U₂: 𝒫₂^β ≤ 1,05·modelo", [cle(SEMI, 1.05 * SEMI[0])])
    run("L: c₃ ≥ modelo y R ≥ modelo", [cge(C3, C3[0]), cge(RR, RR[0])])
    run("U₂ = 1 y L = 1 (sin G; rigidez)", [cle(SEMI, SEMI[0]), cge(C3, C3[0]), cge(RR, RR[0])])
    run("rebanadas ρ₁ ≤ 1 en el modelo (R libre)", [cle(SEMI, SEMI[0]), cge(GG, GG[0]), cge(C3, C3[0])])
    vmin, _ = lpE(S, [], sense=+1, obj=BR); r["minBR"] = vmin
    say(f"     mínimo de [G + ½c₃ + R] sin entradas: {vmin:.6f} (modelo {BR[0]:.6f})")
    rmin, _ = lpE(S, [], sense=+1, obj=RR); r["minR"] = rmin
    lmax, _ = lpE(S, [], sense=-1, obj=L01); r["maxL01"] = lmax
    say(f"     L₀₁ = (P20 − G) + ½(P21 − c₃): modelo {L01[0]:.6f}, máximo {lmax:.6f};  R_≥3: modelo {RR[0]:.6f}, mínimo {rmin:.6f}")
    tD = thr(S, lambda e: [le(SEMI, GG, (1 + e) * SEMI[0] / GG[0])], 0.0, 2.0)
    tY = thr(S, lambda e: [le(SEMI, BR, (1 + e) * kY)], 0.0, 2.0)
    tL = thr(S, lambda t: [cle(L01, L01[0] + t)], 0.0, 0.2)
    say(f"     umbrales: D₁ cierra hasta η = {tD:.4f}; Y hasta η = {tY:.4f} (suficiencia exacta: η ≤ 1/κ_Y − 1 = {1 / kY - 1:.4f});"
        f" (P20 − G) + ½(P21 − c₃) ≤ modelo + τ hasta τ = {tL:.4f}")
    r.update(tD=tD, tY=tY, tL=tL, kY=kY, BR=BR, SEMI=SEMI, S=S, L01=L01, RR=RR)
    RES[name] = r
full = RES["lineal+cuadr.+cúbico, 9+3 tipos"]
lin = RES["lineal, 5+1 tipos"]
assert full["ninguna"] > 0.406 and full["D₁ exacta (𝒫₂^β ≤ (𝒫₂^g/G^g)·G)"] < 0
assert full["U₂: 𝒫₂^β ≤ 1,05·modelo"] > THR and full["L: c₃ ≥ modelo y R ≥ modelo"] > THR
assert full["Y exacta (𝒫₂^β ≤ κ_Y·[G + ½c₃ + R])"] < 0
assert 0.14 < full["tY"] < 0.15 and 0.05 < full["tD"] < 0.07 and full["tL"] < 0.012
assert abs(full["tY"] - lin["tY"]) < 0.005 and full["tD"] <= lin["tD"] + 1e-9
eta0 = 1 / full["kY"] - 1
assert full["tY"] > eta0
Kthr = (1 + full["tY"]) * full["kY"]
say(f"  razón K = (1+η)κ_Y en el umbral de 𝒲'': {Kthr:.4f}")
assert 1.008 < Kthr < 1.009
# reparto Λ_* = L₀₁ − R: suficiencia algebraica con L₀₁ ≤ L₀₁^g + τ y R ≥ L₀₁^g + τ − 0,00265
L01g = full["L01"][0]; Rneed = L01g - THR
say(f"  reparto Λ_* = L₀₁ − R_≥3: con L₀₁ ≤ L₀₁^g + τ hace falta R_≥3 ≥ {Rneed:.6f} + τ = {Rneed / full['RR'][0]:.1%} del modelo + τ;"
    f" en 𝒲'' R_≥3 baja hasta {full['minR']:.6f} ({full['minR'] / full['RR'][0]:.1%})")
assert full["minR"] < Rneed and full["maxL01"] > 0.5
say(f"  sin c₃ (L₀₁ + ½c₃ ≤ ...): R_≥3 ≥ {(full['SEMI'][0] - G - THR) / full['RR'][0]:.1%} del modelo;"
    f" sin R: el modelo ya viola (L₀₁^g = {L01g:.4f} > 0,00265)")
# curva de Y(η) en 𝒲''
S = full["S"]; Fn = S["Fn"]; BR = full["BR"]; SEMI = full["SEMI"]; kY = full["kY"]
etaN0 = 2 * Semi / (kY * 2 * Rev) - 1         # ν₀ = g(1+λ): 𝒫₂^β = 2·modelo, [G + ½c₃ + R] = 2·(parte par de R)
say(f"  ν₀ viola Y(η) para η < {etaN0:.2f} (y cumple todas las entradas conocidas: K1–K2)")
assert 4.0 < etaN0 < 4.3
say("  curva de la barrera de 𝒲'' bajo Y(η):")
curve = {}
for et in [0.0, eta0, full["tY"], 0.25, 0.5, 1.0, 2.0, 4.0]:
    v, _ = lpE(S, [le(SEMI, BR, (1 + et) * kY)]); curve[et] = v
    say(f"     η = {et:.4f}: max Λ_* = {v:+.6f}  ({v / THR:+.1f} × 0,00265)")
assert curve[0.25] > THR and curve[4.0] > 0.3

# ---------------------------------------------------------------- (F)
say("== (F) e3706da: números con racionales")
EGU = F(891, 500)
assert EG < float(EGU)
for delta, cap in [(F(1, 10000), F(321, 10 ** 6)), (F(6, 10000), F(1925, 10 ** 6))]:
    assert 4 * al * EGU * delta / (F(1, 4) - delta * delta) < cap
    Jd = math.log((0.5 + float(delta)) / (0.5 - float(delta)))
    assert Jd <= float(delta / (F(1, 4) - delta * delta))
    say(f"  δ = {float(delta)}: coste ≤ {float(4 * al * EGU * delta / (F(1, 4) - delta * delta)):.7f} < {float(cap)};"
        f" masa del modelo de la banda = {G * Jd:.2e} (máximo en 𝒲: {2 * G * Jd:.2e})")
full_layer = 2 * A * EG * (math.log((1 - A) / A) + math.log((1 - ETA) / ETA))
say(f"  capa completa: 2αe^γ(J(α) + J(η)) = {full_layer:.6f} = 4·(P20 + ½P21) en forma cerrada")
assert abs(full_layer - 1.043865) < 1e-5 and abs(full_layer - 4 * (P20x + 0.5 * P21x)) < 1e-12
# opción intermedia de 43319928: restar solo Ω ∈ {5, 7}
mid = 2 * (abs(layW[4]) + abs(layW[6]))
say(f"  43319928, opción intermedia (Ω ∈ {{5, 7}}): {mid:.6f} (LUMINA: 0,030302)")
assert abs(mid - 0.030302) < 1e-4
fracG = 0.5 * (0.40710 - c3x - THR) / G
say(f"  lectura de la identidad: si B = Σr_zW₀ − c₃^𝒫 está en su valor de modelo, Λ_* ≤ 0,00265 pide G_w ≥ {fracG:.3f}·G^g")
assert 0.90 < fracG < 0.91
say("FIN: todas las comprobaciones pasaron.")
if OUT: OUT.close()
