# -*- coding: utf-8 -*-
"""
D1, normas: tipo de cambio entre H_λ(s) (T2) y H_½^𝒯(s′) (D1) en el LP de clases de T2 en ϑ = 1/2.
Agente: Claude Code (claude-opus-5-5), 2026-12-18. Proyecto Goldbach — LUMINA (investigación privada).

[N] Coma flotante (scipy/HiGHS), con las filas H_I de T2 (holgura 10⁻³) y la cadena de Chen B ≥ m₀. No es certificado:
sirve para no comparar 0,0423 con 0,0017 como «mejora» sin medir ambas hipótesis en la misma escala.
Maquinaria copiada de d1_lp_media_semidimensional_claude_code.py (validada allí contra T2).

  (a) bajo H_I + Chen + H_λ(s): mínimo de Σμ·w_𝒯 → la s′ que H_λ(s) implica;
  (b) bajo H_I + Chen + H_½^𝒯(s′): máximo de |Σμλm − T_m|/S_m en los 32 tests → la s que H_½^𝒯(s′) implica;
  (c) sin hipótesis de paridad: lo que la criba sola da en cada norma;
  (d) comprobación: una fila agregada H_½^𝒯 da el mismo umbral que las 18 filas separadas.
Uso: uv run --system-certs --no-project --with numpy --with scipy python -I -u d1_normas_h_medio_h_lambda_claude_code.py [salida.txt]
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

Ty, mons = build([0.13, 0.15, 0.17, 0.19, 0.21, 0.235, C2, 0.30, 0.335], [0.38, 0.39])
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
nC = len(V); tests = [()] + mons
Om = np.array([sum(v) for v in V]); rho = np.array([sum(v[t] for t in range(len(Ty)) if Ty[t][2]) for v in V])
lam = (-1.0) ** Om; W0 = 1 - rho / 2; Pc = ((Om == 3) & (rho == 1)).astype(float); prime = (Om == 1).astype(float)
half = 0.5 ** Om
Mt = np.array([[mcount(mon, v) if mon else 1 for v in V] for mon in tests], float)
theta = np.array([sum(Ty[t][1] for t in mon) for mon in tests])
Qk = [k for k, mon in enumerate(tests) if len(mon) == 2]
assert nC == 1759 and len(tests) == 32 and len(Qk) == 17
wT = half * (1 + Mt[Qk].sum(axis=0))
ShT = float(g @ wT); S = Mt @ g; T = (Mt * lam) @ g
say(f"== modelo: Sh_𝒯^g = {ShT:.6f}, Th_𝒯^g = {float(g @ (lam * wT)):+.6f}; 4·(1 − s′)·Sh_𝒯 frente a F·S₁·(1+10⁻³)")
TH = 0.5

def base_rows(theta_lvl, chen=True):
    rows, rhs = [], []
    for k in range(len(tests)):
        s = (theta_lvl - theta[k]) / A
        upb = Fl(s) * S[k] * (1 + HOLG); lob = fl(s) * S[k] * (1 - HOLG)
        if math.isfinite(upb): rows.append(Mt[k]); rhs.append(upb)
        if lob > 0: rows.append(-Mt[k]); rhs.append(-lob)
    if chen: rows.append(-(W0 - Pc)); rhs.append(-M0)
    return rows, rhs
def hl_rows(s):
    rr, bb = [], []
    for k in range(len(tests)):
        rr.append(Mt[k] * lam); bb.append(T[k] + s * S[k])
        rr.append(-Mt[k] * lam); bb.append(-T[k] + s * S[k])
    return rr, bb
def hhalf_rows(sp, separate=False):
    if not separate: return [-wT], [-(1 - sp) * ShT]
    rr, bb = [], []
    for k in [0] + Qk:
        rr.append(-(Mt[k] * half)); bb.append(-(1 - sp) * float((Mt[k] * half) @ g))
    return rr, bb
def solve(obj, extra_rows=([], []), chen=True, sense=1.0):
    rows, rhs = base_rows(TH, chen)
    rows += list(extra_rows[0]); rhs += list(extra_rows[1])
    res = linprog(sense * obj, A_ub=np.array(rows), b_ub=np.array(rhs), bounds=[(0, None)] * nC, method="highs")
    if res.status != 0: return None
    return sense * float(res.fun)
def thr(f, lo=0.0, hi=1.0, eps=1e-7):
    if (f(lo) or 0) <= eps: return 0.0
    for _ in range(32):
        mid = (lo + hi) / 2; v = f(mid)
        if v is not None and v > eps: lo = mid
        else: hi = mid
    return lo

# (d) umbrales con H_λ, con 18 filas H_½ y con la fila agregada
s_star = thr(lambda s: solve(prime, hl_rows(s)), 0, 0.2)
sp18 = thr(lambda s: solve(prime, hhalf_rows(s, True)))
spT = thr(lambda s: solve(prime, hhalf_rows(s)))
say(f"(d) ϑ = 1/2: s* (H_λ, 32 tests) = {s_star:.5f};  s′* (H_½, 18 filas) = {sp18:.5f};  s′* (H_½^𝒯, 1 fila agregada) = {spT:.5f}")

# (c) la criba sola (con Chen)
mnw = solve(wT); mnw0 = solve(wT, extra_rows=([prime], [0.0]))
say(f"(c) sin paridad: mín Σμ·w_𝒯 = {mnw:.6f} = {mnw / ShT:.4f}·Sh_𝒯 → s′ demostrable en el modelo = {1 - mnw / ShT:.4f};"
    f" sin primos: {mnw0 / ShT:.4f}·Sh_𝒯")
def worst_hl(extra=([], [])):
    best = 0.0; arg = None
    for k in range(len(tests)):
        if S[k] <= 1e-12: continue
        for sg in (1.0, -1.0):
            v = solve(Mt[k] * lam, extra, sense=-sg)   # máx de sg·Σμλm  (sense = −1 maximiza)
            if v is None: continue
            dev = (sg * v - sg * T[k]) / S[k]
            if dev > best: best, arg = dev, (k, sg)
    return best, arg
w0, a0 = worst_hl()
say(f"(c) sin paridad: máx_m |Σμλm − T_m|/S_m = {w0:.4f} (test {a0}) → s demostrable en el modelo = {w0:.4f}")

# (a) H_λ(s) ⇒ H_½^𝒯(s′(s))
say("(a) s′ implicada por H_λ(s) (mín Σμ·w_𝒯 bajo H_I + Chen + H_λ(s)):")
for s in [0.0, s_star, 0.005, 0.01, 0.02, 0.05, 0.1]:
    v = solve(wT, hl_rows(s))
    say(f"     s = {s:.5f}: mín Σμ·w_𝒯/Sh_𝒯 = {v / ShT:.5f} → s′ = {1 - v / ShT:.5f}  ({'≤' if 1 - v / ShT <= spT else '>'} s′* = {spT:.5f})")
# (b) H_½^𝒯(s′) ⇒ H_λ(s(s′))
say("(b) s implicada por H_½^𝒯(s′) (máx |Σμλm − T_m|/S_m bajo H_I + Chen + H_½^𝒯(s′)):")
for sp in [0.0, spT / 2, spT]:
    w, a = worst_hl(hhalf_rows(sp))
    say(f"     s′ = {sp:.5f}: s implicada = {w:.5f} (test {tests[a[0]] if a else None}, signo {a[1] if a else None})"
        f"  ({'≤' if w <= s_star else '>'} s* = {s_star:.5f})")
# (e) ¿con más nivel la ambigüedad se reduce a la dirección ν_c? (ν₀ da Σν₀·w_𝒯 = (1 + Th_𝒯/Sh_𝒯)·Sh_𝒯)
say(f"(e) por nivel: mín Σμ·w_𝒯/Sh_𝒯 sin paridad y con H_λ(0); referencia ν₀ = g(1 + λ): {1 + float(g @ (lam * wT)) / ShT:.4f}")
for name, th in (("1/2", 0.5), ("3/4", 0.75), ("1", 1.0)):
    TH = th
    a_ = solve(wT); b_ = solve(wT, hl_rows(0.0))
    say(f"     ϑ = {name:4s}: sin paridad {a_ / ShT:.4f};  con H_λ(0) {b_ / ShT:.4f}")
TH = 0.5
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
