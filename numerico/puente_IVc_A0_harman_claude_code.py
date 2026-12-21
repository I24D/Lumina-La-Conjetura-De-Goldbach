# -*- coding: utf-8 -*-
"""
Puente IV-c: A₀ explícito en la Prop. IV.1 y variante de Harman. Constantes del término principal (T_Ψ), de la masa |Ψ|
y de la pérdida por descarte L₂(θ) cuando la hipótesis de tipo II solo se tiene en [N^θ, N^{1/2}].
Agente: Claude Code (claude-opus-5-5), 2026-12-21. Proyecto Goldbach — LUMINA.
Pre-registro: notas/PREREG_20261221_puente_IVc_A0_y_variante_Harman_claude_code.md (sha256 cefaced7…), sellado a las
11:20 EST, antes de escribir esto.

[N] coma flotante, salvo B_Ψ (fracciones exactas) y F(40/9), L₂ (mpmath, 30 dígitos). Sin datos de primos; no depende de N.
Entradas, solo lectura y con hash comprobado:
  d1_blanco_paridad_minimo_claude_code.py (clases, medida modelo g, tests), cargado como en el certificado de T1′;
  resultados/20261220_certificado_T1prima_multiplicadores.json (coeficientes racionales de Ψ).
Partes:
  1  término principal: Σg, T_Ψ = Σ g λΨ, S_Ψ, T_1 = Σ g λ; tamaño de Σ_{k<N} h(k) en unidades N/log N.
  2  masa |Ψ| por unidad de masa prima: M_Ψ (modelo), M_LP (LP de criba a nivel BV), M_cr = B_Ψ·F(40/9).
  3  L₂(θ): forma cerrada (mpmath) contra la integral doble por punto medio.
  4  θ_max(M, K*) y resumen de las predicciones P1–P5.
Uso: uv run --system-certs --no-project --with numpy --with scipy --with mpmath python -I -u puente_IVc_A0_harman_claude_code.py [salida]
"""
import sys, os, math, hashlib, time, json
from fractions import Fraction as Fr
AQUI = os.path.dirname(os.path.abspath(__file__))
DEP = os.path.join(AQUI, "d1_blanco_paridad_minimo_claude_code.py")
SHA_DEP = "9faf60e15f943ef18d3c727ae7c4cc5a3fd06950f5ef192eff3370f147987ffa"
JSN = os.path.join(AQUI, "resultados", "20261220_certificado_T1prima_multiplicadores.json")
SHA_JSN = "0becd5410034a630d515b500b4251dd377d60e3b4ea25b2ef1f4a94db5a2c470"
src = open(DEP, "rb").read()
assert hashlib.sha256(src).hexdigest() == SHA_DEP, "la dependencia cambió"
jb = open(JSN, "rb").read()
assert hashlib.sha256(jb).hexdigest() == SHA_JSN, "el JSON de Ψ cambió"
OUTPATH = sys.argv[1] if len(sys.argv) > 1 else None
texto = src.decode("utf-8").replace("\r\n", "\n"); MARCA = 'LVL = 0.5\nsay("== (A)'
assert texto.count(MARCA) == 1
sys.argv = [sys.argv[0]]
exec(compile(texto.split(MARCA)[0], DEP, "exec"))
import numpy as np
from scipy.optimize import linprog
import mpmath
from mpmath import mp, mpf
OUT = open(OUTPATH, "w", encoding="utf-8") if OUTPATH else None
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time(); mp.dps = 30
say("Puente IV-c (Claude Code, 2026-12-21): A₀ y variante de Harman. Pre-registro sha256 cefaced7…")
say(f"entradas: d1 {SHA_DEP[:8]}…, Ψ {SHA_JSN[:8]}…")

# ================================================================== Ψ exacta y en coma flotante
cert = json.loads(jb.decode("utf-8"))
TS = TestSet(monomials(Ty, 0.6, 8, True)); NTT = len(TS.tests)
names = [tdesc(m) for m in TS.tests]
assert NTT == 134 and names == cert["tests"]
cq = [Fr(cert["Psi"].get(nm, "0")) for nm in names]
assert cq[0] == 1 and sum(1 for c in cq if c) == 125
cf = np.array([float(c) for c in cq])
Psi = cf @ TS.Mt
Psi_ex = []
for v in V:
    Psi_ex.append(sum((cq[k] * (mcount(m, v) if m else 1) for k, m in enumerate(TS.tests) if cq[k]), Fr(0)))
assert max(abs(float(a) - b) for a, b in zip(Psi_ex, Psi)) < 1e-9
B_ex = max(abs(x) for x in Psi_ex)
iB = max(range(nC), key=lambda i: abs(Psi_ex[i]))

# ================================================================== 1. término principal
say("== (1) Término principal de h = λ·r_z·Ψ en el modelo de clases [N]")
sg = float(g.sum()); TPsi = float(g @ (lam * Psi)); SPsi = float(g @ Psi); T1 = float(g @ lam)
TPsi_c = float(cf @ TS.T)
MPsi = float(g @ np.abs(Psi))
neg = Psi < 0
say(f"  Σ g = {sg:.6f}   (masa modelo de Σ_p r_z(N−p), en unidades XV)")
say(f"  T_Ψ = Σ g λΨ = {TPsi:.6e}  (por tests: {TPsi_c:.6e});  S_Ψ = Σ g Ψ = {SPsi:.6f};  T_1 = Σ g λ = {T1:.3e}")
say(f"  masa g con Ψ < 0: {float(g[neg].sum()):.6f};  Σ g Ψ en esas clases: {float(g[neg] @ Psi[neg]):.6f}")
fac = TPsi / (math.exp(0.5772156649015329) * A)
say(f"  Σ_(k<N) h(k) ≈ (N/log N)·T_Ψ/(e^γ α) = {fac:.5f}·N/log N   ⇒ la forma con α = β = 1 vale ≍ N/log N, no O(N·L^(−A))")

# ================================================================== 2. masa |Ψ|
say("== (2) Masa |Ψ| por unidad de masa prima")
s40 = mpf(40) / 9
def Iint_mp(y): return mpmath.log(y) ** 2 / 2 + mpmath.polylog(2, 1 / y) - mpmath.pi ** 2 / 12
F40 = 2 * mpmath.exp(mpmath.euler) / s40 * (1 + Iint_mp(s40 - 1))
F40_up = float(F40) + 1e-15
assert abs(F40_up - Fl(40 / 9)) < 1e-3
M_cr = float(B_ex) * F40_up
say(f"  B_Ψ = máx |Ψ(v)| en las 1759 clases = {B_ex} ≈ {float(B_ex):.6f} (fracciones exactas), en v = {V[iB]}")
say(f"  rango de Ψ: [{float(min(Psi_ex)):.6f}, {float(max(Psi_ex)):.6f}];  F(40/9) = {mpmath.nstr(F40, 15)} (mpmath; interpolado {Fl(40/9):.6f})")
say(f"  M_Ψ  = Σ g|Ψ| = {MPsi:.6f}   [N, modelo]")
say(f"  M_cr = B_Ψ·F(40/9) = {M_cr:.6f}   [T salvo T-lit de criba]")
# LP de criba a nivel BV para la sucesión {N − n : n ∈ D}
rows, rhs, tags = [], [], []
for k, mon in enumerate(TS.tests):
    sk = (0.5 - TS.theta[k]) / A
    lamk = 1.0
    for t, a in Counter(mon).items():
        lo, hi, _ = Ty[t]; lamk *= math.log(hi / lo) ** a / math.factorial(a)
    if sk > 0:
        rows.append(TS.Mt[k]); rhs.append(Fl(sk) * lamk); tags.append(("F", k))
    if sk > 0 and fl(sk) > 0:
        rows.append(-TS.Mt[k]); rhs.append(-fl(sk) * lamk); tags.append(("f", k))
Ab = np.array(rows); bb = np.array(rhs); sc = np.maximum(np.abs(Ab).max(axis=1), 1e-30)
viol = float(np.max(Ab @ g - bb))
say(f"  filas de criba (nivel 1/2): {sum(1 for t in tags if t[0]=='F')} superiores, {sum(1 for t in tags if t[0]=='f')} inferiores;"
    f" violación máxima de g: {viol:.2e} (≤ 0: g es factible)")
def lpmax(obj):
    r = linprog(-obj, A_ub=Ab / sc[:, None], b_ub=bb / sc, bounds=[(0, None)] * nC, method="highs")
    assert r.status == 0, r.message
    return -float(r.fun)
M_LP = lpmax(np.abs(Psi))
say(f"  M_LP = máx Σ w|Ψ| con esas filas = {M_LP:.6f}   [N, coma flotante]   (control: máx Σ w = {lpmax(np.ones(nC)):.6f})")

# ================================================================== 3. L₂(θ)
say("== (3) L₂(θ): masa relativa (con multiplicidad) de las piezas n = pqr descartadas")
def L2_cerrada(th):
    th = mpf(th)
    if th <= mpf(1) / 3: return mpf(0)
    b0, b1, b2 = 1 - 2 * th, (1 - th) / 2, mpf(1) / 3
    I1 = mpmath.quad(lambda b: mpmath.log(th / (1 - th - b)) / (b * (1 - b)), [b0, b1])
    I2 = mpmath.quad(lambda b: mpmath.log((1 - 2 * b) / b) / (b * (1 - b)), [b1, b2])
    return 2 * (I1 + I2)
def L2_doble(th, nb=1500, na=1500):
    """∫∫ da db/(a·b·(1−a−b)) sobre R₂ = {1−2θ ≤ b < a < θ, b ≤ 1−a−b < θ}, por punto medio (sin forma cerrada)."""
    if th <= 1 / 3: return 0.0
    tot = 0.0
    for lo, hi in ((1 - 2 * th, (1 - th) / 2), ((1 - th) / 2, 1 / 3)):
        hb = (hi - lo) / nb; b = lo + (np.arange(nb) + 0.5) * hb
        alo = np.maximum(b, 1 - th - b); ahi = np.minimum(th, 1 - 2 * b)
        w = np.clip(ahi - alo, 0, None)
        u = (np.arange(na) + 0.5) / na
        a = alo[:, None] + w[:, None] * u[None, :]
        f = 1 / (a * b[:, None] * (1 - a - b[:, None]))
        tot += float(np.sum(f.mean(axis=1) * w) * hb)
    return tot
grid = [1 / 3, 0.34, 0.345, 0.35, 0.355, 0.36, 0.365, 0.37, 0.375, 0.38, 0.39, 0.3999]
say("  θ        L₂ cerrada        L₂ doble          |dif|      coste/XV con M_Ψ  M_LP     M_cr")
L2tab = {}
for th in grid:
    c = float(L2_cerrada(th)); d = L2_doble(th); L2tab[th] = c
    say(f"  {th:.4f}  {c:.12f}  {d:.12f}  {abs(c - d):.1e}   " +
        "  ".join(f"{c * (M - TPsi):.5f}" for M in (MPsi, M_LP, M_cr)))
dmax = max(abs(float(L2_cerrada(th)) - L2_doble(th)) for th in grid)
# comprobación: en R₂ con θ < 2/5 el cofactor m = n/(pq) es primo (u = c/b < 2 ⇔ a + 3b > 1)
okprimo = True
for th in (0.34, 0.36, 0.38, 0.3999):
    for b in np.linspace(1 - 2 * th, 1 / 3, 400)[1:-1]:
        alo, ahi = max(b, 1 - th - b), min(th, 1 - 2 * b)
        if ahi > alo and not (alo + 3 * b > 1 - 1e-12): okprimo = False
say(f"  máx |cerrada − doble| = {dmax:.2e};  en R₂ el cofactor es primo (u < 2) para θ < 2/5: {okprimo}")

# ================================================================== 4. θ_max
say("== (4) θ_max(M, K*) = sup{θ : T_Ψ + L₂(θ)(M − T_Ψ) < K*}, redondeado hacia abajo")
KS = (("T1′", 0.021153289), ("mínima", 0.015318205))
TH = {}
for Mn, M in (("M_Ψ", MPsi), ("M_LP", M_LP), ("M_cr", M_cr)):
    for Kn, K in KS:
        f = lambda th: TPsi + float(L2_cerrada(th)) * (M - TPsi) - K
        if f(0.3999999) < 0:
            TH[(Mn, Kn)] = None; say(f"  {Mn:5s} {Kn:7s}: la condición se cumple en todo [1/3, 2/5) (tope del análisis)"); continue
        lo, hi = 1 / 3, 0.3999999
        for _ in range(60):
            mid_ = (lo + hi) / 2
            if f(mid_) < 0: lo = mid_
            else: hi = mid_
        thr_ = math.floor(lo * 1e4) / 1e4
        assert f(thr_) < 0
        TH[(Mn, Kn)] = thr_
        say(f"  {Mn:5s} (M = {M:.5f}) con K* {Kn:7s} = {K}: θ_max ≥ {thr_:.4f}   (L₂ admisible ≤ {(K - TPsi) / (M - TPsi):.6f})")

# ================================================================== resumen de predicciones
say("== Predicciones pre-registradas")
def P(nombre, ok, det): say(f"  {nombre}: {'PASA' if ok else 'FALLA'}  ({det})")
P("P1", 0.99 <= sg <= 1.01 and abs(TPsi - (-1.366e-3)) <= 2e-6 and abs(SPsi - 0.31644) <= 2e-5,
  f"Σg = {sg:.5f}, T_Ψ = {TPsi:.4e}, S_Ψ = {SPsi:.5f}")
P("P2", abs(T1) < 1e-3 and TPsi != 0, f"T_1 = {T1:.2e}, T_Ψ = {TPsi:.3e}")
P("P3", MPsi <= M_LP + 1e-9 and M_LP <= M_cr and 0.32 <= MPsi <= 0.8, f"M_Ψ = {MPsi:.4f} ≤ M_LP = {M_LP:.4f} ≤ M_cr = {M_cr:.4f}")
mono = all(L2tab[grid[i]] < L2tab[grid[i + 1]] for i in range(len(grid) - 1))
P("P4", L2tab[grid[0]] == 0 and mono and 0.008 <= L2tab[0.35] <= 0.015 and dmax <= 1e-6,
  f"L₂(1/3) = {L2tab[grid[0]]}, creciente: {mono}, L₂(0,35) = {L2tab[0.35]:.6f}, |dif| ≤ {dmax:.1e}")
a5, b5 = TH[("M_Ψ", "T1′")], TH[("M_cr", "T1′")]
P("P5", a5 is not None and 0.36 <= a5 <= 0.39 and b5 is not None and 1 / 3 < b5 <= 0.37,
  f"θ_max(M_Ψ) = {a5}, θ_max(M_cr) = {b5}")
say(f"tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
