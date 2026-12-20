# -*- coding: utf-8 -*-
"""
Blanco de paridad mínimo en el LP de clases de T2: ¿qué filas de paridad usa el dual y basta UNA desigualdad
unilateral sobre un funcional de Liouville agregado? ¿Qué implica tener todos los monomios de tipo I?
Agente: Claude Code (claude-opus-5-5), 2026-12-20. Proyecto Goldbach — LUMINA (investigación privada).
Pre-registro: notas/PREREG_20261220_blanco_paridad_minimo_claude_code.md (sha256 dff2b2f2…), sellado antes de escribir esto.

[N] Coma flotante (scipy/HiGHS). Maquinaria copiada de d1_lp_media_semidimensional_claude_code.py (validada allí contra
T2: s* = 0,00169 en ϑ = 1/2). Sin datos de primos.

Partes:
  A  reproducción: G₀(s = 0) y s* con H_λ(s) bilateral en los 32 tests, ϑ = 1/2.
  B  dual en s = s*/2: filas de paridad activas (test, signo, multiplicador).
  C  subconjuntos: solo constante; constante + grado 1; solo filas activas; UNA fila agregada unilateral.
     Escalas comunes: amplitud c excluida en ν_c = g(1 + cλ) y holgura absoluta en XV.
  D  todos los monomios de tipo I con Σhi < ϑ: G₀, s*, fila agregada, y si H_λ(0) implica H_½ (Σμw_𝒯 ≥ 0,958·Sh).
  E  niveles ϑ = 3/4 y 1 con todos los monomios.
Uso: uv run --system-certs --no-project --with numpy --with scipy python -I -u d1_blanco_paridad_minimo_claude_code.py [salida.txt]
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
for k in range(i3 + 1, len(SG)):
    acc += 0.5 * H * (fs[k - 1 - i1] + fs[k - i1]); Fs[k] = acc / SG[k]
    if k > i4:
        accf += 0.5 * H * (Fs[k - 1 - i1] + Fs[k - i1]); fs[k] = accf / SG[k]
def Fl(s): return float(np.interp(s, SG[1:], Fs[1:])) if s > 0 else math.inf
def fl(s): return float(np.interp(s, SG, fs)) if s > 0 else 0.0
assert abs(Fl(2.5) - 2 * EG / 2.5) < 1e-9 and abs(fl(3) - 2 * EG * math.log(2) / 3) < 1e-9

# ---------------------------------------------------------------- clases y masas
def build(cuts_A, cuts_B):
    Ty = []
    pts = [A] + cuts_A + [ETA]
    for i in range(len(pts) - 1): Ty.append((pts[i], pts[i + 1], 1))
    pts = [ETA] + cuts_B + [TOP]
    for i in range(len(pts) - 1): Ty.append((pts[i], pts[i + 1], 0))
    Ty.append((TOP, 1.0, 0))
    return Ty
def monomials(Ty, top, maxdeg, strict):
    NB = len(Ty) - 1
    out = []
    def rec(start, mon, hs):
        if mon: out.append(tuple(mon))
        if len(mon) == maxdeg: return
        for t in range(start, NB):
            h2 = hs + Ty[t][1]
            ok = (h2 < top - 1e-12) if strict else (h2 <= top + 1e-12)
            if ok: rec(t, mon + [t], h2)
    rec(0, [], 0.0)
    return sorted(out, key=lambda m: (len(m), m))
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

Ty = build([0.13, 0.15, 0.17, 0.19, 0.21, 0.235, C2, 0.30, 0.335], [0.38, 0.39])
NAMES = [f"A{i}" for i in range(10)] + ["B0", "B1", "B2", "S"]
ma, mb = masses(Ty, 1 / 8000), masses(Ty, 1 / 16000)
M = {v: 2 * mb[v] - ma[v] for v in mb}
V = []
def _enum(t, v, lo, hi):
    if t == len(Ty):
        if sum(v) > 0 and hi >= 1 - 1e-12: V.append(tuple(v))
        return
    c = 0
    while lo + c * Ty[t][0] <= 1 + 1e-12:
        _enum(t + 1, v + [c], lo + c * Ty[t][0], hi + c * Ty[t][1]); c += 1
_enum(0, [], 0.0, 0.0)
g = np.array([M[v] if (v in M and abs(M[v]) > 1e-11) else 0.0 for v in V])
nC = len(V); assert nC == 1759
Om = np.array([sum(v) for v in V]); rho = np.array([sum(v[t] for t in range(len(Ty)) if Ty[t][2]) for v in V])
lam = (-1.0) ** Om; W0 = 1 - rho / 2; Pc = ((Om == 3) & (rho == 1)).astype(float); prime = (Om == 1).astype(float)
half = 0.5 ** Om
Gg = float(g @ prime)
def tdesc(mon): return "1" if not mon else "·".join(NAMES[t] for t in mon)

class TestSet:
    def __init__(self, mons):
        self.tests = [()] + list(mons)
        self.Mt = np.array([[mcount(mon, v) if mon else 1 for v in V] for mon in self.tests], float)
        self.theta = np.array([sum(Ty[t][1] for t in mon) for mon in self.tests])
        self.S = self.Mt @ g; self.T = (self.Mt * lam) @ g
T32 = TestSet(monomials(Ty, TOP, 3, False))
assert len(T32.tests) == 32
Q17 = [k for k, m in enumerate(T32.tests) if len(m) == 2]
wT = half * (1 + T32.Mt[Q17].sum(axis=0)); ShT = float(g @ wT)

def sieve_rows(TS, lvl):
    rows, rhs, tags = [], [], []
    for k in range(len(TS.tests)):
        s = (lvl - TS.theta[k]) / A
        up = Fl(s) * TS.S[k] * (1 + HOLG); lo = fl(s) * TS.S[k] * (1 - HOLG)
        if math.isfinite(up): rows.append(TS.Mt[k]); rhs.append(up); tags.append(("F", k))
        if lo > 0: rows.append(-TS.Mt[k]); rhs.append(-lo); tags.append(("f", k))
    rows.append(-(W0 - Pc)); rhs.append(-M0); tags.append(("Chen", -1))
    return rows, rhs, tags
def parity_rows(TS, s, which=None, sides=(1, -1)):
    rows, rhs, tags = [], [], []
    for k in range(len(TS.tests)):
        if TS.S[k] <= 1e-12: continue
        if which is not None and k not in which: continue
        for sg in sides:
            if which is not None and isinstance(which, dict) and sg not in which[k]: continue
            rows.append(sg * TS.Mt[k] * lam); rhs.append(sg * TS.T[k] + s * TS.S[k]); tags.append(("par", k, sg))
    return rows, rhs, tags
FALLOS = []
def solve(obj, TS, lvl, extra=([], [], []), sense=1.0, dual=False):
    r0, b0, t0 = sieve_rows(TS, lvl)
    rows = r0 + list(extra[0]); rhs = b0 + list(extra[1]); tags = t0 + list(extra[2])
    Ab = np.array(rows); bb = np.array(rhs)
    # escalado por filas: con muchos tests los coeficientes m_k(v) llegan a ~10³ y HiGHS falla sin él.
    # No cambia el poliedro: cada fila se divide por su propio máximo.
    sc = np.maximum(np.abs(Ab).max(axis=1), 1e-30)
    # Tope de tiempo por LP: una ejecución anterior se colgó dentro de la bisección (LP degenerado cerca de s*).
    # Si el símplex dual no termina, se reintenta con punto interior; si tampoco, se cuenta como fallo y se informa.
    res = linprog(sense * obj, A_ub=Ab / sc[:, None], b_ub=bb / sc, bounds=[(0, None)] * nC, method="highs",
                  options={"time_limit": 60.0})
    if res.status != 0:
        res = linprog(sense * obj, A_ub=Ab / sc[:, None], b_ub=bb / sc, bounds=[(0, None)] * nC, method="highs-ipm",
                      options={"time_limit": 120.0})
    if res.status != 0:
        FALLOS.append((lvl, len(TS.tests), res.status))
        return (None, None) if dual else None
    val = sense * float(res.fun)
    if dual: return val, (res, tags, Ab, bb, sc)
    return val
def thr(f, lo=0.0, hi=1.0, eps=1e-7, it=34):
    v0 = f(lo)
    if v0 is None or v0 <= eps: return 0.0
    for _ in range(it):
        mid = (lo + hi) / 2; v = f(mid)
        if v is not None and v > eps: lo = mid
        else: hi = mid
    return lo

# =====================================================================================================================
LVL = 0.5
say("== (A) Reproducción: H_λ(s) bilateral en los 32 tests, ϑ = 1/2")
G0 = solve(prime, T32, LVL, parity_rows(T32, 0.0))
sstar = thr(lambda s: solve(prime, T32, LVL, parity_rows(T32, s)), 0, 0.05)
say(f"  G₀(s = 0) = {G0:.6f} = {G0 / Gg:.4f}·G^g;  s* = {sstar:.5f}  (T2: 0,0067·G^g; 0,0017)")
say(f"  sin paridad: G₀ = {solve(prime, T32, LVL):.6f}")

say("== (B) Dual en s = s*/2: filas de paridad activas")
sB = sstar / 2
val, (res, tags, R, b, sc) = solve(prime, T32, LVL, parity_rows(T32, sB), dual=True)
y = -np.asarray(res.ineqlin.marginals) / sc            # multiplicadores de las filas SIN escalar
act = [(tags[i], y[i]) for i in range(len(tags)) if y[i] > 1e-9]
par = [(t, yy) for t, yy in act if t[0] == "par"]
oth = [(t, yy) for t, yy in act if t[0] != "par"]
say(f"  G(s*/2) = {val:.6f}; filas activas: {len(act)} ({len(par)} de paridad de {2 * sum(T32.S > 1e-12)} unilaterales)")
for (t, yy) in sorted(par, key=lambda z: -z[1]):
    k, sg = t[1], t[2]
    say(f"     paridad {'≤' if sg > 0 else '≥'} en test {tdesc(T32.tests[k]):10s}: y = {yy:.5f};  y·S_k = {yy * T32.S[k]:.5f}")
say("  otras activas: " + "; ".join(f"{t[0]}[{tdesc(T32.tests[t[1]]) if t[1] >= 0 else ''}] y={yy:.4f}" for t, yy in oth))
# coeficientes netos del funcional agregado: c_k = Σ_sg sg·y
cnet = np.zeros(len(T32.tests)); cabs = np.zeros(len(T32.tests))
for (t, yy) in par:
    cnet[t[1]] += t[2] * yy; cabs[t[1]] += yy

say("== (C) Subconjuntos y una sola fila agregada unilateral (ϑ = 1/2)")
def report_agg(TS, cnet, cabs, lvl, label):
    Psi = (cnet @ TS.Mt) * lam                       # fila: Σ_k c_k λ m_k
    TPsi = float(cnet @ TS.T); SPsi_abs = float(cabs @ TS.S); SPsi = float(cnet @ TS.S)
    f_ = lambda s: solve(prime, TS, lvl, ([Psi], [TPsi + s * SPsi_abs], [("agg",)]))
    G0a = f_(0.0); sa = thr(f_, 0, 0.5)
    slackXV = sa * SPsi_abs
    cst = slackXV / SPsi if SPsi > 1e-12 else math.inf
    say(f"  {label}: UNA fila Σμ·λ·Ψ ≤ T_Ψ + s·Σ|c|S, Ψ = Σ c_k m_k: G₀(s = 0) = {G0a:.6f}; s*_agg = {sa:.5f}"
        f" (norma Σ|c_k|S_k = {SPsi_abs:.5f}); holgura absoluta {slackXV:.6f} XV; en ν_c excluye c > {cst:.4f}"
        f" (Σc_kS_k = {SPsi:+.5f})")
    return sa, slackXV, cst
sets = {
    "solo la constante (bilateral)": {0: (1, -1)},
    "constante + grado 1 (bilateral)": {k: (1, -1) for k, m in enumerate(T32.tests) if len(m) <= 1},
    "solo las filas activas del dual": {},
}
for (t, yy) in par: sets["solo las filas activas del dual"].setdefault(t[1], ()); sets["solo las filas activas del dual"][t[1]] += (t[2],)
for name, wh in sets.items():
    f_ = lambda s, wh=wh: solve(prime, T32, LVL, parity_rows(T32, s, which=wh))
    say(f"  {name}: G₀(s = 0) = {f_(0.0)}; s* = {thr(f_, 0, 0.05):.5f}")
say("  funcional agregado (coeficientes netos c_k por test, solo los no nulos):")
for k in np.argsort(-np.abs(cnet)):
    if abs(cnet[k]) > 1e-9: say(f"     {tdesc(T32.tests[k]):10s}: c = {cnet[k]:+.5f};  c·S_k = {cnet[k] * T32.S[k]:+.6f};  T_k = {T32.T[k]:+.3e}")
report_agg(T32, cnet, cabs, LVL, "32 tests")
say(f"  referencia en la misma escala: H_λ(s*) bilateral en 32 tests excluye c > s* = {sstar:.4f};"
    f" H_½^𝒯 excluye c > 0,3588–0,3604 (ESTADO 41)")

# =====================================================================================================================
say("== (D) Todos los monomios de tipo I con Σhi < 1/2 (ϑ = 1/2)")
TA = TestSet(monomials(Ty, 0.5, 4, True))
say(f"  tests: {len(TA.tests)} (grados: {Counter(len(m) for m in TA.tests)})")
G0A = solve(prime, TA, LVL, parity_rows(TA, 0.0))
sA = thr(lambda s: solve(prime, TA, LVL, parity_rows(TA, s)), 0, 0.05)
say(f"  sin paridad: G₀ = {solve(prime, TA, LVL):.6f};  con H_λ(0) en todos: G₀ = {G0A:.6f} = {G0A / Gg:.4f}·G^g; s* = {sA:.5f}")
val, (res, tags, R, b, sc) = solve(prime, TA, LVL, parity_rows(TA, sA / 2), dual=True)
y = -np.asarray(res.ineqlin.marginals) / sc
parA = [(tags[i], y[i]) for i in range(len(tags)) if y[i] > 1e-9 and tags[i][0] == "par"]
cnA = np.zeros(len(TA.tests)); caA = np.zeros(len(TA.tests))
for (t, yy) in parA: cnA[t[1]] += t[2] * yy; caA[t[1]] += yy
say(f"  dual en s*/2: {len(parA)} filas de paridad activas; principales:")
for k in np.argsort(-np.abs(cnA))[:8]:
    if abs(cnA[k]) > 1e-9: say(f"     {tdesc(TA.tests[k]):14s}: c = {cnA[k]:+.5f}; c·S_k = {cnA[k] * TA.S[k]:+.6f}")
report_agg(TA, cnA, caA, LVL, "todos los monomios")
wTA = half * (1 + T32.Mt[Q17].sum(axis=0))
mnw = solve(wTA, TA, LVL, parity_rows(TA, 0.0))
mnw0 = solve(wTA, TA, LVL)
say(f"  ¿H_λ(0) en todos los monomios implica H_½? mín Σμ·w_𝒯 = {mnw / ShT:.4f}·Sh_𝒯 (hace falta 0,9577);"
    f" sin paridad: {mnw0 / ShT:.4f}·Sh_𝒯")

# =====================================================================================================================
say("== (E) Frontera nivel-paridad con TODOS los monomios de tipo I con Σhi < ϑ")
say("   [N, y para ϑ > 1/2 + 1/1000 condicional a un EH(ϑ) uniforme en a = N que no está probado]")
say("   ϑ | tests | G₀ sin paridad | G₀ con H_λ(0) | s* | mín Σμw_𝒯/Sh_𝒯 con H_λ(0) (H_½ pide 0,9577)")
for lvl in (0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.9, 1.0):
    t0_ = time.time()
    TE = TestSet(monomials(Ty, lvl, 8, True))
    g00 = solve(prime, TE, lvl)
    g0 = solve(prime, TE, lvl, parity_rows(TE, 0.0))
    se = thr(lambda s: solve(prime, TE, lvl, parity_rows(TE, s)), 0, 0.5, it=22) if (g0 or 0) > 1e-7 else 0.0
    mw = solve(wT, TE, lvl, parity_rows(TE, 0.0))
    fmt = lambda x: "—" if x is None else f"{x:.6f}"
    say(f"   {lvl:.2f} | {len(TE.tests):5d} | {fmt(g00):>14s} | {fmt(g0):>14s} | {se:.4f} |"
        f" {'—' if mw is None else f'{mw / ShT:.4f}'}   [{time.time() - t0_:.0f} s]")
say(f"   LP que no terminaron ni con símplex dual ni con punto interior: {len(FALLOS)} {FALLOS[:5]}"
    " (en la bisección cuentan como «G no positivo»: sesgan s* hacia abajo)")
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
