# -*- coding: utf-8 -*-
"""
D1, implicación con el presupuesto del proyecto: LP de clases de T2 reconstruido, con la media semidimensional
H_½ (2^{−Ω}) o la media del 4-rango U₄ en lugar de H_λ.
Agente: Claude Code (claude-opus-5-5), 2026-12-18.

El script original del LP de T2 (paridad_kappa_minorante_claude_code.py) no está en esta copia. Esta es una
RECONSTRUCCIÓN a partir de §1.1 y §3.2 de investigacion-paridad-kappa-minorante-claude-code.md y de las funciones
masses/build de paridad_lambda_estrella_claude_code.py. Antes de usarla se valida contra los números de T2.

Partes:
  R  reconstrucción y validación: 1759 clases, 32 tests, min G(s = 0) y s* en ϑ = 1/2, 153/256, 3/4.
  H  H_½(s′): Σμ·2^{−Ω}·m ≥ (1 − s′)·Σg·2^{−Ω}·m (unilateral), con la constante o con los 32 tests; variante con W₀.
  U  U₄(s₄): Σμ·(2 − 2^{1−Ω})·m ≤ (1 + s₄)·modelo (cota superior del 4-rango con el término de Jacobi en su modelo, 0).
  P  diagnóstico de paridad: cuánto viola ν₀ = g(1 + λ) cada media; mínimo de Σμ2^{−Ω} sobre medidas sin primos.
  C  certificado dual en un punto: minorante puntual Σ z_r A_r(v) ≤ 1_primo(v) en todas las clases.
Uso: uv run --system-certs --no-project --with numpy --with scipy python -I -u d1_lp_media_semidimensional_claude_code.py [salida.txt]
"""
import sys, math, time
from collections import Counter
import numpy as np
from scipy.signal import fftconvolve
from scipy.optimize import linprog

OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time()
EG = math.exp(0.5772156649015329)
A, ETA = 9 / 80, 221 / 600
C2 = 1 - 2 * ETA
TOP = 0.4
M0 = 0.0026817
HOLG = 1e-3

# ---------------------------------------------------------------- funciones de la criba lineal
H = 1e-4; SG = np.arange(0, 12 + H / 2, H)
Fs = np.zeros_like(SG); fs = np.zeros_like(SG)
for k, s in enumerate(SG):
    if s <= 0: Fs[k] = np.inf; continue
    if s <= 3: Fs[k] = 2 * EG / s
    if 2 < s <= 4: fs[k] = 2 * EG * math.log(s - 1) / s
i3, i4, i1 = int(round(3 / H)), int(round(4 / H)), int(round(1 / H))
acc = 3 * Fs[i3]; accf = 4 * fs[i4]
for k in range(i3 + 1, len(SG)):      # un solo bucle: F(s) usa f(s − 1) y f(s) usa F(s − 1), ya calculados
    acc += 0.5 * H * (fs[k - 1 - i1] + fs[k - i1]); Fs[k] = acc / SG[k]
    if k > i4:
        accf += 0.5 * H * (Fs[k - 1 - i1] + Fs[k - i1]); fs[k] = accf / SG[k]
def Fl(s): return float(np.interp(s, SG[1:], Fs[1:])) if s > 0 else math.inf
def fl(s): return float(np.interp(s, SG, fs)) if s > 0 else 0.0
assert abs(Fl(2.5) - 2 * EG / 2.5) < 1e-9 and abs(fl(3) - 2 * EG * math.log(2) / 3) < 1e-9
assert 0.999 < fl(6.6) < 1 < Fl(6.6) < 1.001

# ---------------------------------------------------------------- clases y masas (de paridad_lambda_estrella)
def build(cuts_A, cuts_B):
    Ty = []
    pts = [A] + cuts_A + [ETA]
    for i in range(len(pts) - 1): Ty.append((pts[i], pts[i + 1], 1))
    pts = [ETA] + cuts_B + [TOP]
    for i in range(len(pts) - 1): Ty.append((pts[i], pts[i + 1], 0))
    Ty.append((TOP, 1.0, 0))
    NB = len(Ty) - 1
    mons = [(t,) for t in range(NB)]
    mons += [(s, t) for s in range(NB) for t in range(s, NB) if Ty[s][1] + Ty[t][1] <= TOP + 1e-12]
    mons += [(s, t, u) for s in range(NB) for t in range(s, NB) for u in range(t, NB)
             if Ty[s][1] + Ty[t][1] + Ty[u][1] <= TOP + 1e-12]
    return Ty, mons
def mcount(mon, v):
    r = 1
    for t, k in Counter(mon).items(): r *= math.comb(v[t], k)
    return r
def masses(Ty, hs):
    n = int(round(1 / hs)); r = np.arange(n + 1) * hs
    K = []
    for lo, hi, isA in Ty:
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

say("== (R) Reconstrucción del LP de T2 (configuración 9+3 de paridad_lambda_estrella)")
Ty, mons = build([0.13, 0.15, 0.17, 0.19, 0.21, 0.235, C2, 0.30, 0.335], [0.38, 0.39])
ma, mb = masses(Ty, 1 / 8000), masses(Ty, 1 / 16000)
M = {v: 2 * mb[v] - ma[v] for v in mb}
# TODAS las clases alcanzables (Σ lo ≤ 1 ≤ Σ hi), también las de masa de modelo nula: el adversario del LP puede usarlas.
# (Primera ejecución con solo las clases de masa > 10⁻¹¹: 1600 clases, C₀ = 0,0620; no validaba. Corregido aquí.)
V = []
def _enum(t, v, lo, hi):
    if t == len(Ty):
        if sum(v) > 0 and hi >= 1 - 1e-12: V.append(tuple(v))
        return
    c = 0
    while lo + c * Ty[t][0] <= 1 + 1e-12:
        _enum(t + 1, v + [c], lo + c * Ty[t][0], hi + c * Ty[t][1]); c += 1
_enum(0, [], 0.0, 0.0)
assert all(v in set(V) for v in M if abs(M[v]) > 1e-11)
g = np.array([M[v] if (v in M and abs(M[v]) > 1e-11) else 0.0 for v in V])
nC = len(V); tests = [()] + mons
say(f"  tipos {len(Ty)}, tests (constante + monomios) {len(tests)}, clases con masa {nC}; Σg = {g.sum():.6f}")
Om = np.array([sum(v) for v in V]); rho = np.array([sum(v[t] for t in range(len(Ty)) if Ty[t][2]) for v in V])
lam = (-1.0) ** Om; W0 = 1 - rho / 2; Pc = ((Om == 3) & (rho == 1)).astype(float); prime = (Om == 1).astype(float)
half = 0.5 ** Om
Mt = np.array([[mcount(mon, v) if mon else 1 for v in V] for mon in tests], float)   # tests × clases
theta = np.array([sum(Ty[t][1] for t in mon) for mon in tests])
Gg = float(g @ prime)
lay = [float(g[Om == k].sum()) for k in range(1, 8)]
say(f"  G^g = {Gg:.6f}; capas Ω = 1..7: {[round(x, 6) for x in lay]}")
assert abs(Gg - 0.2004) < 3e-4

def lp(theta_lvl, extra=(), use_hl=None, obj=prime, sense=1.0, want_dual=False):
    """min sense·Σμ·obj sujeto a H_I(ϑ), Chen y las filas extra (lista de (fila, cota) con fila·μ ≤ cota)."""
    rows, rhs = [], []
    S = Mt @ g
    for k in range(len(tests)):
        s = (theta_lvl - theta[k]) / A
        up = Fl(s) * S[k] * (1 + HOLG); lo = fl(s) * S[k] * (1 - HOLG)
        if math.isfinite(up): rows.append(Mt[k]); rhs.append(up)
        if lo > 0: rows.append(-Mt[k]); rhs.append(-lo)
    rows.append(-(W0 - Pc)); rhs.append(-M0)
    if use_hl is not None:
        T = (Mt * lam) @ g
        for k in range(len(tests)):
            rows.append(Mt[k] * lam); rhs.append(T[k] + use_hl * S[k])
            rows.append(-Mt[k] * lam); rhs.append(-T[k] + use_hl * S[k])
    for r_, b_ in extra: rows.append(r_); rhs.append(b_)
    Aub = np.array(rows); bub = np.array(rhs)
    res = linprog(sense * obj, A_ub=Aub, b_ub=bub, bounds=[(0, None)] * nC, method="highs")
    if res.status != 0: return None
    x = res.x
    assert np.all(Aub @ x <= bub + 1e-8)
    if want_dual: return float(obj @ x), x, res, Aub, bub
    return float(obj @ x)

def thr(f, lo=0.0, hi=1.0, eps=1e-6):
    """mayor s con min G > eps (bisección; f(s) = min G)"""
    if (f(lo) or 0) <= eps: return 0.0
    for _ in range(30):
        mid = (lo + hi) / 2; v = f(mid)
        if v is not None and v > eps: lo = mid
        else: hi = mid
    return lo

LV = [("1/2", 0.5), ("153/256", 153 / 256), ("3/4", 0.75), ("1", 1.0)]
say("  validación con H_λ(s) en los 32 tests:")
REF = {}
for name, th in LV:
    g0 = lp(th, use_hl=0.0); ss = thr(lambda s: lp(th, use_hl=s), 0.0, 0.2)
    REF[name] = (g0, ss)
    say(f"    ϑ = {name:8s}: min G(s = 0) = {g0:.6f} = {g0 / Gg:.4f}·G^g;  s* = {ss:.5f}")
g34, s34 = REF["3/4"]
okR = abs(g34 - 0.058025) < 1.5e-3 and abs(s34 - 0.0564) < 3e-3 and abs(REF["1/2"][1] - 0.0017) < 3e-4 \
      and abs(REF["1/2"][0] / Gg - 0.0067) < 6e-4
say(f"  referencia T2: ϑ = 3/4 → C₀ = 0,058025, s* = 0,0564; ϑ = 1/2 → 0,0067·G^g, s* = 0,0017.  Reconstrucción {'VALIDADA' if okR else 'NO VALIDADA'}")
noin = {name: lp(th) for name, th in LV}
say("  sin hipótesis de paridad: min G =", {k: round(v, 8) for k, v in noin.items()})

# ---------------------------------------------------------------- H
say("== (H) Media semidimensional H_½(s′) en lugar de H_λ")
Sh = (Mt * half) @ g
Swh = (Mt * half * W0) @ g
def Hrows(sp, which):
    rr = []
    ks = [0] if which == "const" else range(len(tests))
    for k in ks:
        rr.append((-(Mt[k] * half), -(1 - sp) * Sh[k]))
    return rr
def HWrows(sp):
    return [(-(half * W0), -(1 - sp) * Swh[0])] if Swh[0] > 0 else []
def Hrows2(sp):
    rr = []
    for k in range(len(tests)):
        rr.append((Mt[k] * half, (1 + sp) * Sh[k])); rr.append((-(Mt[k] * half), -(1 - sp) * Sh[k]))
    return rr
say(f"  modelo: Σg·2^(−Ω) = {Sh[0]:.6f};  Σg·W₀·2^(−Ω) = {Swh[0]:.6f};  puntual 4·2^(−Ω) − 1 ≤ 1_primo da {4 * Sh[0] - g.sum():+.5f}")
TAB = {}
for name, th in LV:
    r = {}
    r["c0"] = lp(th, extra=Hrows(0.0, "const")); r["c*"] = thr(lambda s: lp(th, extra=Hrows(s, "const")))
    r["a0"] = lp(th, extra=Hrows(0.0, "all")); r["a*"] = thr(lambda s: lp(th, extra=Hrows(s, "all")))
    r["b0"] = lp(th, extra=Hrows2(0.0)); r["b*"] = thr(lambda s: lp(th, extra=Hrows2(s)))
    r["w0"] = lp(th, extra=HWrows(0.0)); r["w*"] = thr(lambda s: lp(th, extra=HWrows(s)))
    TAB[name] = r
    say(f"    ϑ = {name:8s}: constante: G₀ = {r['c0']:.6f}, s′* = {r['c*']:.5f} | 32 tests unilateral: G₀ = {r['a0']:.6f}, s′* = {r['a*']:.5f}"
        f" | 32 bilateral: G₀ = {r['b0']:.6f}, s′* = {r['b*']:.5f} | con W₀ (constante): G₀ = {r['w0']:.6f}, s′* = {r['w*']:.5f}")

# ---------------------------------------------------------------- U
say("== (U) Cota superior del 4-rango U₄(s₄) con el término de Jacobi en su modelo (Ψ = 0)")
q4 = 2 - 2 * half
S4 = (Mt * q4) @ g
def Urows(sp, which):
    ks = [0] if which == "const" else range(len(tests))
    return [(Mt[k] * q4, (1 + sp) * S4[k]) for k in ks]
for name, th in LV:
    u0 = lp(th, extra=Urows(0.0, "const")); us = thr(lambda s: lp(th, extra=Urows(s, "const")))
    v0 = lp(th, extra=Urows(0.0, "all")); vs = thr(lambda s: lp(th, extra=Urows(s, "all")))
    TAB[name].update(u0=u0, us=us, v0=v0, vs=vs)
    say(f"    ϑ = {name:8s}: constante: G₀ = {u0:.6f}, s₄* = {us:.5f} | 32 tests: G₀ = {v0:.6f}, s₄* = {vs:.5f}")

# ---------------------------------------------------------------- P
say("== (P) Paridad: ν₀ = g(1 + λ) y medidas sin primos")
nu0 = g * (1 + lam)
say(f"  ν₀: Σν₀·2^(−Ω)/modelo = {nu0 @ half / Sh[0]:.4f} (déficit {1 - nu0 @ half / Sh[0]:.4f});"
    f"  Σν₀(2 − 2^(1−Ω))/modelo = {nu0 @ q4 / S4[0]:.4f};  Σg·λ·2^(−Ω) = {float(g @ (lam * half)):+.6f}")
for name, th in LV:
    zero = [(prime, 0.0)]
    mn = lp(th, extra=zero, obj=half)
    mnW = lp(th, extra=zero, obj=half * W0) if Swh[0] > 0 else None
    say(f"    ϑ = {name:8s}: mínimo de Σμ·2^(−Ω) sin primos = {mn:.6f} = {mn / Sh[0]:.4f}·modelo"
        + (f";  de Σμ·W₀·2^(−Ω) = {mnW:.6f} = {mnW / Swh[0]:.4f}·modelo" if mnW is not None else ""))

# ---------------------------------------------------------------- P2: ν_c y sin Chen
nuc = lambda c: g * (1 + c * lam)
dfc = max(float(1 - (Mt[k] * half) @ nu0 / Sh[k]) for k in range(len(tests)) if Sh[k] > 1e-9)
say(f"  ν₀ en los 32 tests torcidos por 2^(−Ω): déficit máximo {dfc:.4f}")
def lp_noChen(theta_lvl, extra):
    rows, rhs = [], []
    S = Mt @ g
    for k in range(len(tests)):
        s = (theta_lvl - theta[k]) / A
        up = Fl(s) * S[k] * (1 + HOLG); lo = fl(s) * S[k] * (1 - HOLG)
        if math.isfinite(up): rows.append(Mt[k]); rhs.append(up)
        if lo > 0: rows.append(-Mt[k]); rhs.append(-lo)
    for r_, b_ in extra: rows.append(r_); rhs.append(b_)
    res = linprog(prime, A_ub=np.array(rows), b_ub=np.array(rhs), bounds=[(0, None)] * nC, method="highs")
    return float(prime @ res.x) if res.status == 0 else None
for name, th in LV:
    say(f"    ϑ = {name:8s}: sin la cadena de Chen, H_½ unilateral 32 tests: G₀ = {lp_noChen(th, Hrows(0.0, 'all')):.6f},"
        f" s′* = {thr(lambda s: lp_noChen(th, Hrows(s, 'all'))):.5f}")

# ---------------------------------------------------------------- C
def tdesc(k):
    mon = tests[k]
    if not mon: return "1"
    return "·".join(f"[{Ty[t][0]:.3f},{Ty[t][1]:.3f})" for t in mon)
for name, th in (("1/2", 0.5), ("3/4", 0.75)):
    say(f"== (C) Certificado dual en ϑ = {name} con H_½ unilateral en los 32 tests, s′ = s′*/2")
    sp = TAB[name]["a*"] / 2
    val, x, res, Aub, bub = lp(th, extra=Hrows(sp, "all"), want_dual=True)
    zz = res.ineqlin.marginals            # ≤ 0 para filas ≤ en un mínimo
    lhs = zz @ Aub                         # Σ_r z_r A_r(v)
    viol = float(np.max(lhs - prime))
    bound = float(zz @ bub)
    say(f"  s′ = {sp:.5f}: min G = {val:.6f}; cota dual Σ z_r b_r = {bound:.6f}; filas activas {int(np.sum(np.abs(zz) > 1e-12))};"
        f" máx_v [Σ z_r A_r(v) − 1_primo(v)] = {viol:.2e}")
    assert viol < 1e-8 and abs(bound - val) < 1e-7
    nH = len(tests); act = [(i, z_) for i, z_ in enumerate(zz) if abs(z_) > 1e-9]
    hrow0 = len(zz) - nH
    big = sorted([(z_ * bub[i], i, z_) for i, z_ in act], key=lambda u: u[0], reverse=True)
    say("  aportes z_r·b_r a la cota (mayores en valor absoluto):")
    for contrib, i, z_ in sorted(big, key=lambda u: -abs(u[0]))[:8]:
        kind = f"H_½ test {tdesc(i - hrow0)}" if i >= hrow0 else ("Chen" if bub[i] == -M0 else f"H_I fila {i}")
        say(f"     {kind:60s} z = {z_:+.4f}  z·b = {contrib:+.6f}")
    if name == "1/2":
        Hact = [(i - hrow0, z_) for i, z_ in act if i >= hrow0]
        Iact = [(i, z_) for i, z_ in act if i < hrow0]
        say(f"  filas activas: H_½ {len(Hact)} (multiplicadores {sorted(set(round(z_, 6) for _, z_ in Hact))}),"
            f" resto {[(i, round(z_, 6)) for i, z_ in Iact]}")
        Q = [k for k, z_ in Hact if k != 0]
        assert all(abs(z_ + 4) < 1e-6 for _, z_ in Hact) and (0, ) and any(k == 0 for k, _ in Hact)
        assert len(Iact) == 1 and Iact[0][0] == 0 and abs(Iact[0][1] + 1) < 1e-6
        # minorante exacto en enteros: 4·(1 + Σ_{P∈𝒬} m_P(v)) ≤ 2^{Ω(v)}·(1 + 1_primo(v)) en las 1759 clases
        worst = None
        for j, v in enumerate(V):
            lhs_i = 4 * (1 + sum(mcount(tests[k], v) for k in Q)); rhs_i = 2 ** int(Om[j]) * (1 + int(prime[j]))
            assert lhs_i <= rhs_i
            slack = rhs_i - lhs_i
            worst = slack if worst is None else min(worst, slack)
        ShQ = float(Sh[0] + sum(Sh[k] for k in Q)); Fup = Fl(0.5 / A) * float(Mt[0] @ g) * (1 + HOLG)
        say(f"  MINORANTE EXACTO (enteros, {nC} clases, holgura mínima {worst}): 1_primo ≥ 4·2^(−Ω)·(1 + Σ_(P∈𝒬) m_P) − 1, |𝒬| = {len(Q)}:")
        say("     𝒬 = {" + "; ".join(tdesc(k) for k in Q) + "}")
        say(f"  forma cerrada: G ≥ 4(1 − s′)·Σ_(m∈{{1}}∪𝒬) Sh_m − F(ϑ/α)(1 + 10⁻³)·S₁ = {4 * ShQ:.6f}·(1 − s′) − {Fup:.6f}"
            f" → G₀ = {4 * ShQ - Fup:.6f}, s′* = {1 - Fup / (4 * ShQ):.5f}; F(4,444) = {Fl(0.5 / A):.6f}")
        assert abs((4 * ShQ - Fup) - TAB["1/2"]["a0"]) < 1e-6
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
