# -*- coding: utf-8 -*-
"""
Puente IV-c, CORRECCIÓN POST HOC (no pre-registrada): θ_max con el término principal separado.
Agente: Claude Code (claude-opus-5-5), 2026-12-21. Proyecto Goldbach — LUMINA.

Por qué existe. La fórmula pre-registrada, T_Ψ + L₂(θ)(M − T_Ψ) < K*, trata el término principal T_Ψ·XV como exacto.
No lo es: g♮ = r_z·⟨λΨ⟩ lleva la máscara, y Σ_p r_z(N − p) solo se conoce entre f(40/9)·XV y F(40/9)·XV (Puente IV-b).
La versión correcta descompone g = g♮ + g°, con g° = r_z·(λΨ − T_Ψ), y aplica el descarte de Harman solo a g°:
  (a) S ≤ [T_Ψ·f(40/9) + L₂(θ)·M°]·XV + o(XV)     (usa T_Ψ < 0, valor [N] del modelo);
  (b) S ≤ [|T_Ψ|·F(40/9) + L₂(θ)·M°]·XV + o(XV)    (robusta: no usa el signo de T_Ψ).
Masas de |g°| por unidad: M°_Ψ = Σ g|λΨ − T_Ψ| [N], M°_LP (LP de criba, coma flotante) [N],
M°_cr = B°·F(40/9), con B° = máx_v |λ_vΨ_v − T_Ψ| ≤ B_Ψ + |T_Ψ| [T salvo T-lit de criba, y T_Ψ del modelo].
Expectativa escrita ANTES de correr: θ_max(M°_cr, T1′) en (a) ∈ [0,3426; 0,3428]; los cambios frente a lo
pre-registrado, en el cuarto decimal o menos.
Entradas, solo lectura con hash: d1 (9faf60e1…), Ψ (0becd541…), y el script principal de IV-c (f6343283…), del que se
toma la tabla de L₂ solo para comprobar que la forma cerrada de aquí es la misma.
Uso: uv run --system-certs --no-project --with numpy --with scipy --with mpmath python -I -u puente_IVc_correccion_posthoc_claude_code.py [salida]
"""
import sys, os, math, hashlib, time, json
from fractions import Fraction as Fr
AQUI = os.path.dirname(os.path.abspath(__file__))
DEP = os.path.join(AQUI, "d1_blanco_paridad_minimo_claude_code.py")
SHA_DEP = "9faf60e15f943ef18d3c727ae7c4cc5a3fd06950f5ef192eff3370f147987ffa"
JSN = os.path.join(AQUI, "resultados", "20261220_certificado_T1prima_multiplicadores.json")
SHA_JSN = "0becd5410034a630d515b500b4251dd377d60e3b4ea25b2ef1f4a94db5a2c470"
PRINC = os.path.join(AQUI, "puente_IVc_A0_harman_claude_code.py")
SHA_PRINC = "f6343283a0bb520e071ed61a3418f1cd64b82dabebd8c4cb5a74bbe4fafe331d"
src = open(DEP, "rb").read(); assert hashlib.sha256(src).hexdigest() == SHA_DEP, "la dependencia cambió"
jb = open(JSN, "rb").read(); assert hashlib.sha256(jb).hexdigest() == SHA_JSN, "el JSON de Ψ cambió"
assert hashlib.sha256(open(PRINC, "rb").read()).hexdigest() == SHA_PRINC, "el script principal cambió"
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
say("Puente IV-c, corrección POST HOC (Claude Code, 2026-12-21): θ_max con el término principal separado (no pre-registrada)")
say(f"entradas: d1 {SHA_DEP[:8]}…, Ψ {SHA_JSN[:8]}…, script principal {SHA_PRINC[:8]}…")

# ------------------------------------------------------------------ Ψ, como en el script principal
cert = json.loads(jb.decode("utf-8"))
TS = TestSet(monomials(Ty, 0.6, 8, True))
names = [tdesc(m) for m in TS.tests]
assert len(TS.tests) == 134 and names == cert["tests"]
cq = [Fr(cert["Psi"].get(nm, "0")) for nm in names]
assert cq[0] == 1 and sum(1 for c in cq if c) == 125
cf = np.array([float(c) for c in cq]); Psi = cf @ TS.Mt
Psi_ex = [sum((cq[k] * (mcount(m, v) if m else 1) for k, m in enumerate(TS.tests) if cq[k]), Fr(0)) for v in V]
assert max(abs(float(a) - b) for a, b in zip(Psi_ex, Psi)) < 1e-9
lam_i = [int(round(x)) for x in lam]; assert all(x in (-1, 1) for x in lam_i)
B_ex = max(abs(x) for x in Psi_ex)
TPsi = float(g @ (lam * Psi)); assert abs(TPsi - (-1.366285e-3)) < 1e-9

# ------------------------------------------------------------------ f(40/9) y F(40/9) con mpmath
s = mpf(40) / 9; EGm = mpmath.exp(mpmath.euler)
def Iint(y): return mpmath.log(y) ** 2 / 2 + mpmath.polylog(2, 1 / y) - mpmath.pi ** 2 / 12   # ∫_2^y log(u−1)/u du
assert abs(Iint(mpf(3)) - mpmath.quad(lambda u: mpmath.log(u - 1) / u, [2, 3])) < mpf(10) ** -25
F40 = 2 * EGm / s * (1 + Iint(s - 1))                                                  # 3 ≤ s ≤ 5
f40 = 2 * EGm / s * (mpmath.log(s - 1) + mpmath.quad(lambda t: Iint(t - 1) / t, [3, s - 1]))   # 4 ≤ s ≤ 6
F_up = float(F40) + 1e-15; f_lo = float(f40) - 1e-15
assert abs(F_up - Fl(40 / 9)) < 1e-3 and abs(f_lo - fl(40 / 9)) < 1e-3
say("== (A) Criba lineal en s = 40/9")
say(f"  F(40/9) = {mpmath.nstr(F40, 15)} (interpolado {Fl(40/9):.6f});  f(40/9) = {mpmath.nstr(f40, 15)} (interpolado {fl(40/9):.6f})")
say(f"  F − f = {float(F40 - f40):.6f}   (Puente IV-b: 0,0148 en μ = 1/2)")

# ------------------------------------------------------------------ masas de |g°|
TPf = Fr(TPsi)                                              # valor binario exacto del flotante
Bc_ex = max(abs(l * p - TPf) for l, p in zip(lam_i, Psi_ex))
Bc_up = float(Bc_ex) + 1e-12
assert Bc_ex <= B_ex + abs(TPf)
c0 = np.abs(lam * Psi - TPsi)
M0_Psi = float(g @ c0)
rows, rhs = [], []
for k, mon in enumerate(TS.tests):
    sk = (0.5 - TS.theta[k]) / A
    lamk = 1.0
    for t, a in Counter(mon).items():
        lo, hi, _ = Ty[t]; lamk *= math.log(hi / lo) ** a / math.factorial(a)
    if sk > 0:
        rows.append(TS.Mt[k]); rhs.append(Fl(sk) * lamk)
    if sk > 0 and fl(sk) > 0:
        rows.append(-TS.Mt[k]); rhs.append(-fl(sk) * lamk)
Ab = np.array(rows); bb = np.array(rhs); sc = np.maximum(np.abs(Ab).max(axis=1), 1e-30)
def lpmax(obj):
    r = linprog(-obj, A_ub=Ab / sc[:, None], b_ub=bb / sc, bounds=[(0, None)] * nC, method="highs")
    assert r.status == 0, r.message
    return -float(r.fun)
M0_LP = lpmax(c0)
M0_cr = Bc_up * F_up
say("== (B) Masa de |g°| = r_z·|λΨ − T_Ψ| por unidad de masa prima")
say(f"  T_Ψ = {TPsi:.6e} [N, modelo];  B° = máx_v |λ_vΨ_v − T_Ψ| = {float(Bc_ex):.9f} (≤ B_Ψ + |T_Ψ| = {float(B_ex) + abs(TPsi):.9f})")
say(f"  M°_Ψ = {M0_Psi:.6f} [N];  M°_LP = {M0_LP:.6f} [N, coma flotante];  M°_cr = B°·F(40/9) = {M0_cr:.6f}")

# ------------------------------------------------------------------ L₂ (misma forma cerrada que el script principal)
def L2c(th):
    th = mpf(th)
    if th <= mpf(1) / 3: return mpf(0)
    b0, b1, b2 = 1 - 2 * th, (1 - th) / 2, mpf(1) / 3
    I1 = mpmath.quad(lambda b: mpmath.log(th / (1 - th - b)) / (b * (1 - b)), [b0, b1])
    I2 = mpmath.quad(lambda b: mpmath.log((1 - 2 * b) / b) / (b * (1 - b)), [b1, b2])
    return 2 * (I1 + I2)
for th, ref in ((0.35, 0.011271440987), (0.37, 0.054966581707), (0.3999, 0.185434534004)):   # tabla de la salida principal
    assert abs(float(L2c(th)) - ref) < 1e-11

# ------------------------------------------------------------------ θ_max
def tmax(fun):
    if fun(0.3999999) < 0: return None
    lo, hi = 1 / 3, 0.3999999
    assert fun(lo) < 0
    for _ in range(60):
        mid_ = (lo + hi) / 2
        if fun(mid_) < 0: lo = mid_
        else: hi = mid_
    thr_ = math.floor(lo * 1e4) / 1e4
    assert fun(thr_) < 0
    return thr_
say("== (C) θ_max, redondeado hacia abajo")
say("  masa    K*        pre-registrada   (a) con T_Ψ·f   (b) robusta |T_Ψ|·F")
KS = (("T1′", 0.021153289), ("mínima", 0.015318205))
MS = (("Ψ", 0.463452, M0_Psi), ("LP", 1.003110, M0_LP), ("cr", 6.191596, M0_cr))   # M pre-registradas: salida principal
RES = {}
for Mn, Mpre, M0 in MS:
    for Kn, K in KS:
        t_pre = tmax(lambda th: TPsi + float(L2c(th)) * (Mpre - TPsi) - K)
        t_a = tmax(lambda th: TPsi * f_lo + float(L2c(th)) * M0 - K)
        t_b = tmax(lambda th: abs(TPsi) * F_up + float(L2c(th)) * M0 - K)
        RES[(Mn, Kn)] = (t_pre, t_a, t_b)
        say(f"  M°_{Mn:3s} {Kn:7s}   {t_pre}           {t_a}           {t_b}")
ta = RES[("cr", "T1′")][1]
say(f"  expectativa (a) M°_cr/T1′ ∈ [0,3426; 0,3428]: {'se cumple' if ta is not None and 0.3426 <= ta <= 0.3428 else 'NO se cumple'} ({ta})")
say(f"tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
