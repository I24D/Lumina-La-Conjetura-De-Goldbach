# -*- coding: utf-8 -*-
"""
Verificador de investigacion-paridad-clases-k-claude-code.md
Agente: Claude Code (claude-opus-5-5), 2026-12-13.

Partes:
  (A) Auditoría exacta del cúbico de LUMINA (47fb7bf) con Fraction.
  (B) Masas de la franja 𝒯₁ por corte del primo pequeño p₁ (medida modelo g).
  (C) Capas z-ásperas con el peso de Chen W₀ = 1 − ½ρ₁: recursión por convolución,
      tres rejillas y extrapolación de Richardson.
  (D) Testigos exactos: ν_H (clase k=0 exacta), ν_st (escalonado), ν₂ (giro en k₂).
  (E) Programas lineales sobre la familia de testigos por perfil (cúbico en k + lineal en k₂)
      bajo cada desigualdad cruzada; balance original y balance localizado.

Todo lo que se afirma se comprueba con assert. No hay experimento empírico sobre primos:
son identidades exactas, desigualdades racionales e integrales del modelo g.
Uso: uv run --system-certs --no-project --with numpy --with scipy python -I -u paridad_clases_k_claude_code.py [salida.txt]
"""
import sys, math
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    if OUT: OUT.write(s + "\n")

EG = math.exp(0.5772156649015329)
al, eta, T, t1 = F(9, 80), F(221, 600), F(5089, 20000), F(177, 800)
A, ETA, TT, T1 = float(al), float(eta), float(T), float(t1)
M_BOX = 0.14983           # 𝔐 de los pesos por cajas (cota inferior certificada, 0dc3e97 B.4)
KAP0 = 7.63e-10           # |κ₀′|
TARGET = 0.002079         # meta del balance original (R_c)
TARGET_LOC = 0.00265      # margen conservador de 0fe600d (Σw − c₃^𝒫 ≥ 0,0026817)

# ---------------------------------------------------------------- (A)
say("== (A) Auditoría exacta del cúbico ν_loc")
h = lambda k: F((1 - k) * (6 - k) * (11 - k), 66)
assert [66 * h(k) for k in range(12)] == [66, 0, -36, -48, -42, -24, 0, 24, 42, 48, 36, 0]
assert all(abs(h(k)) <= 1 for k in range(12)) and h(0) == 1 and h(1) == 0
assert max(h(k) for k in range(1, 12)) <= 1          # h ≤ 1 ⇒ βh ≥ β donde β ≤ 0
# k ≤ 11: doce primos ≥ N^{1/12} tienen producto ≥ N
assert 12 * F(1, 12) == 1
# base binomial: h(k) = Σ_j c_j C(k, j), grado 3
c = [h(0), h(1) - h(0), h(2) - 2 * h(1) + h(0), h(3) - 3 * h(2) + 3 * h(1) - h(0)]
assert all(sum(c[j] * math.comb(k, j) for j in range(4)) == h(k) for k in range(12))
say("  coeficientes binomiales de h:", [str(x) for x in c])
# grado mínimo: ninguna cuadrática con h(0)=1, h(1)=0, |h|≤1 en 0..11.
# h(k) = (1−k)(1−ak): k=11 da a ≤ 1/10; k=6 da a ≥ 2/15. Contradicción.
lo11, hi11 = F(9, 110), F(1, 10)       # |10(11a−1)| ≤ 1
lo6, hi6 = F(2, 15), F(1, 5)           # |5(6a−1)| ≤ 1
assert hi11 < lo6
# niveles de tipo I
assert 1 - 3 * al == F(53, 80) and F(153, 256) + 3 * al == F(1197, 1280) < 1
assert 1 - eta == F(379, 600) and F(153, 256) < F(379, 600) < F(53, 80)
# franja mejorada dentro de k = 1
assert (F(57, 64) - F(5, 2) * T) / 3 - F(1, 12) == F(3, 2000)
# banda de BV: (1/2 − t)/3 < 1/12 ⇔ t > 1/4, y T > 1/4: toda fibra de BV tiene p₁ por debajo de N^{1/12}
assert T > F(1, 4) and (F(1, 2) - T) / 3 < F(1, 12)
say("  (1/2−T)/3 =", float((F(1, 2) - T) / 3), " (1/2−η)/3 =", float((F(1, 2) - eta) / 3), " 1/12 =", 1 / 12)
# corrección de LUMINA: ℓ < y obliga a n < z·y² = N^{1019/1200}
assert al + 2 * eta == F(1019, 1200) < 1
say("  OK: valores, |h|≤1, grado mínimo 3, niveles 53/80 y 379/600, 509/6000 − 1/12 = 3/2000, T > 1/4")

# ---------------------------------------------------------------- (B)
say("== (B) Masas de 𝒯₁ en g (unidades de XV)")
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
W_all = W1(0.0); W_I0 = W1(1 / 12)
W_imp = W1(0.0, T1, TT); W_imp_I0 = W1(1 / 12, T1, TT)
W_bv = W1(0.0, TT, ETA); W_bv_I0 = W1(1 / 12, TT, ETA)
say(f"  𝒯₁^g = {W_all:.6f}  (mejorada {W_imp:.6f}, BV {W_bv:.6f})")
say(f"  con p₁ ≥ N^(1/12): {W_I0:.6f}  (mejorada {W_imp_I0:.6f}, BV {W_bv_I0:.6f}); fracción {W_I0 / W_all:.4f}")
say(f"  BV con p₁ < N^(1/12) (clase k=0, ν_loc = 0 allí): {W_bv - W_bv_I0:.6f}")
assert abs(W_all - 0.038743) < 2e-6 and abs(W_imp - W_imp_I0) < 1e-9   # la mejorada entera está en k = 1
R_loc = M_BOX + W_I0 - KAP0
say(f"  R_c[ν_loc] ≥ 𝔐 + 𝒯₁^(I₀) − |κ₀′| = {R_loc:.6f}")
assert R_loc > 0.1713

# ---------------------------------------------------------------- (C)
say("== (C) Capas z-ásperas con W₀ = 1 − ½ρ₁ (ρ₁ = #{q | n : z ≤ q < y})")
def layers(hstep):
    n = int(round(1 / hstep)); r = np.arange(n + 1) * hstep
    ia = int(round(A / hstep)); ie = int(round(ETA / hstep))
    Kfull = np.zeros(n + 1); Kfull[ia:] = 1 / r[ia:]
    KA = np.zeros(n + 1); KA[ia:ie] = 1 / r[ia:ie]
    Q = {1: np.where(r >= A - 1e-12, 1 / np.maximum(r, 1e-300), 0.0)}
    for k in range(2, 10):
        Q[k] = np.convolve(Kfull, Q[k - 1])[: n + 1] * hstep
    res = []
    for k in range(1, 10):
        I = Q[k][n] / math.factorial(k)
        IA = 0.0 if k == 1 else float(np.sum(KA[ia:ie] * Q[k - 1][n - np.arange(ia, ie)]) * hstep) / math.factorial(k)
        if k >= 3:
            Rk = np.convolve(KA, Q[k - 2])[: n + 1] * hstep
            IAA = float(np.sum(KA[ia:ie] * Rk[n - np.arange(ia, ie)]) * hstep) / math.factorial(k)
        else:
            IAA = 0.0
        res.append((I, IA, IAA))
    s = A * EG
    tot = s * sum(x[0] for x in res)
    lay = [s * x[0] for x in res]
    layW = [s * (x[0] - 0.5 * k * x[1]) for k, x in enumerate(res, 1)]
    MZ = sum(layW)
    KZ = sum(((-1) ** k) * layW[k - 1] for k in range(1, 10))
    S1 = s * sum(0.5 * k * x[1] - 0.5 * k * (k - 1) * x[2] for k, x in enumerate(res, 1))
    return dict(tot=tot, lay=lay, layW=layW, MZ=MZ, KZ=KZ, S1=S1)
grids = [1 / 4000, 1 / 8000, 1 / 16000]
L = [layers(hs) for hs in grids]
def rich(key):      # extrapolación de Richardson con error O(h)
    a, b, cc = (L[i][key] for i in range(3))
    return 2 * cc - b, abs((2 * cc - b) - (2 * b - a))
MZ, eMZ = rich("MZ"); S1, eS1 = rich("S1"); TOT, eTOT = rich("tot"); KZ, eKZ = rich("KZ")
say("  rejillas h =", grids)
for key in ["tot", "MZ", "S1", "KZ"]:
    say(f"   {key}: " + "  ".join(f"{L[i][key]:.6f}" for i in range(3)))
say(f"  Richardson: total z-áspero = {TOT:.5f} (±{eTOT:.1e}); 𝔐^(z) = {MZ:.5f} (±{eMZ:.1e}); "
    f"S₁ = {S1:.5f} (±{eS1:.1e}); κ^(z) = {KZ:.2e} (±{eKZ:.1e})")
say("  capas Ω=1..7, masa g:     ", [round(x, 6) for x in L[2]["lay"][:7]])
say("  capas Ω=1..7, masa W₀·g:  ", [round(x, 6) for x in L[2]["layW"][:7]])
G = A * EG
P21 = 0.5 * G * (math.log(ETA / (1 - ETA)) - math.log(A / (1 - A)))
P20 = -G * math.log(ETA / (1 - ETA))
P = P21 + P20
say(f"  G^g = {G:.6f}; 𝒫₂^β = {P:.6f} (q₁ ∈ [z,y): {P21:.6f}; q₁ ≥ y: {P20:.6f})")
assert abs(TOT - 1) < 2e-3 and abs(P - 0.260966) < 2e-6 and abs(L[2]["layW"][1] - P) < 2e-4
assert abs(KZ) < 1e-4 and 0.405 < MZ < 0.409 and -0.112 < S1 < -0.109
S1c = S1 + eS1; MZc = MZ - eMZ          # extremos conservadores para las cotas inferiores
c0_loc = (TARGET_LOC - abs(KZ) - eKZ) / MZc
say(f"  balance localizado: Λ_c da c·𝔐^(z); bloquea para c > c₀^(z) = {c0_loc:.5f} (original: 0,013876)")

# ---------------------------------------------------------------- (D)
say("== (D) Testigos exactos")
# ν_H: I = [N^{1/15}, z), K = 14, H(k) = −k(k−10)(k−11)/168; clase k = 0 exactamente g
Hh = lambda k: F(-k * (k - 10) * (k - 11), 168)
assert all(-1 <= Hh(k) <= 0 for k in range(15)) and Hh(0) == 0 and Hh(1) == F(-15, 28)
assert 15 * F(1, 15) == 1
cH = [Hh(0), Hh(1) - Hh(0), Hh(2) - 2 * Hh(1) + Hh(0), Hh(3) - 3 * Hh(2) + 3 * Hh(1) - Hh(0)]
assert all(sum(cH[j] * math.comb(k, j) for j in range(4)) == Hh(k) for k in range(15))
W15 = W1(1 / 15)
R_H = float(F(15, 28)) * W15 - KAP0
say(f"  ν_H: H = −k(k−10)(k−11)/168, base binomial {[str(x) for x in cH]}; 𝒯₁ con p₁ ≥ N^(1/15) = {W15:.6f}")
say(f"       R_c[ν_H] ≥ (15/28)·{W15:.6f} = {R_H:.6f} = {R_H / TARGET:.2f} × meta;  Λ^(z)[ν_H] = κ^(z) ≈ 0")
assert R_H > 0.0172 and R_H / TARGET > 8.2
# ν_st: h(0)=1 y h(1) mínimo
st11 = lambda k: F(165 - 272 * k + 66 * k * k - 4 * k ** 3, 165)
st14 = lambda k: F(84 - 110 * k + 21 * k * k - k ** 3, 84)
assert all(abs(st11(k)) <= 1 for k in range(12)) and st11(0) == 1 and st11(1) == F(-3, 11)
assert all(abs(st14(k)) <= 1 for k in range(15)) and st14(0) == 1 and st14(1) == F(-1, 14)
R_st11 = M_BOX + float(1 - st11(1)) * W_I0 - KAP0
R_st14 = M_BOX + float(1 - st14(1)) * W15 - KAP0
say(f"  ν_st (K=11): h(1) = −3/11, R_c ≥ {R_st11:.6f};  ν_st (K=14): h(1) = −1/14, R_c ≥ {R_st14:.6f}")
# ν₂ = g(1 − λ k₂/8): k₂ ≤ 8 porque z⁹ > N
assert 9 * al > 1 and 8 * al < 1
R_2 = -S1c / 8
say(f"  ν₂ = g(1 − λρ₁/8): Λ^(z) ≥ −S₁/8 = {R_2:.6f};  R_c ≥ −S₁/8 − |κ₀′| = {R_2 - KAP0:.6f}")
assert R_2 > 0.0136

# ---------------------------------------------------------------- (E)
say("== (E) Programas lineales sobre la familia 𝒲 (cúbico en k + lineal en k₂)")
gridA = [1 / 9.5, 0.1, 1 / 10.5, 1 / 11, 1 / 12, 1 / 13, 1 / 14, 1 / 15, 1 / 16, 1 / 18]
def solve(a, cons, obj, use_d):
    Km = math.ceil(1 / a) - 1
    Wa = W1(a); TI1 = W1(max(a, 1 / 12)); TI0 = W_I0 - TI1
    def hv(k, k2): return np.array([1, k, k * k, k ** 3, k2 if use_d else 0], float)
    rows, rhs = [], []
    for k in range(Km + 1):
        for k2 in range(9):
            if k * a + k2 * A < 1 + 1e-9:
                v = hv(k, k2); rows += [v, -v]; rhs += [1, 1]
    for k in range(1, Km + 1):
        rows.append(hv(k, 0) - hv(0, 0)); rhs.append(0)          # h(k) ≤ c
    rows.append(-hv(0, 0)); rhs.append(0)                        # c ≥ 0
    if use_d: rows.append(np.array([0, 0, 0, 0, 1.0])); rhs.append(0)   # d ≤ 0
    ctx = dict(c=hv(0, 0), e=hv(1, 0), d=np.array([0, 0, 0, 0, 1.0]), TI1=TI1, TI0=TI0)
    for f in cons:
        rr, bb = f(ctx); rows.append(rr); rhs.append(bb)
    # extremos conservadores: |S₁| y 𝔐^(z) por abajo
    if obj == "orig": cobj = -(M_BOX * ctx["c"] + Wa * (ctx["c"] - ctx["e"]) + S1c * ctx["d"])
    else: cobj = -(MZc * ctx["c"] + S1c * ctx["d"])
    bnds = [(None, None)] * 4 + [(None, None) if use_d else (0, 0)]
    res = linprog(cobj, A_ub=np.array(rows), b_ub=np.array(rhs), bounds=bnds, method="highs")
    if res.status != 0: return None
    x = res.x
    # comprobación independiente de factibilidad
    assert np.all(np.array(rows) @ x <= np.array(rhs) + 1e-9)
    val = -res.fun - (KAP0 if obj == "orig" else abs(KZ) + eKZ)
    return val, float(x @ ctx["c"]), float(x @ ctx["e"]), float(x[4])
# factores: G (1−c); 𝒫₂^β (1+c)P + d·P21; 𝒯₁^(I₀): (1−e−d)·TI1 + (1−c−d)·TI0  (𝒯₁ tiene ρ₁ = 1)
def D1(et):
    return lambda x: (P * x["c"] + P21 * x["d"] + (1 + et) * P * x["c"], (1 + et) * P - P)
def Xmix(et):
    def f(x):
        k = (1 + et) * P / (G + W_I0)
        row = P * x["c"] + P21 * x["d"] + k * G * x["c"] + k * x["TI1"] * (x["e"] + x["d"]) + k * x["TI0"] * (x["c"] + x["d"])
        return row, -P + k * (G + x["TI1"] + x["TI0"])
    return f
def Xminus(et):
    def f(x):
        k = (1 + et) * P / W_I0
        row = P * x["c"] + P21 * x["d"] + k * x["TI1"] * (x["e"] + x["d"]) + k * x["TI0"] * (x["c"] + x["d"])
        return row, -P + k * (x["TI1"] + x["TI0"])
    return f
def Xplus(et):
    def f(x):
        k = G / W_I0 / (1 + et)
        row = G * x["c"] - k * x["TI1"] * (x["e"] + x["d"]) - k * x["TI0"] * (x["c"] + x["d"])
        return row, G - k * (x["TI1"] + x["TI0"])
    return f
def exact0():
    return lambda x: (x["c"], 0.0)
def exact0d():
    return lambda x: (-x["d"], 0.0)
def best(cons, obj, use_d=True):
    out = None
    for a in gridA:
        r = solve(a, cons, obj, use_d)
        if r and (out is None or r[0] > out[0]): out = (r[0], a) + r[1:]
    return out
TAB = {}
cases = [("ninguna", []), ("X⁺ exacta", [Xplus(0)]), ("X⁻ exacta", [Xminus(0)]),
         ("X^mix exacta", [Xmix(0)]), ("X^mix 1 %", [Xmix(0.01)]), ("D₁ exacta", [D1(0)]),
         ("D₁ 1 %", [D1(0.01)]), ("k=0 exacta", [exact0(), exact0d()]),
         ("D₁+X⁺+X^mix exactas", [D1(0), Xplus(0), Xmix(0)]),
         ("D₁+X⁺+X^mix 1 %", [D1(0.01), Xplus(0.01), Xmix(0.01)])]
say(f"  {'desigualdad':24s} | {'solo cúbico: R_c':>17s} | {'𝒲: R_c':>9s} ×meta | {'𝒲: Λ^(z)':>9s} ×meta' | testigo óptimo en R_c (1/a, c, h(1), d)")
for name, cons in cases:
    o1 = best(cons, "orig", use_d=False); o2 = best(cons, "orig"); o3 = best(cons, "loc")
    TAB[name] = (o1[0], o2[0], o3[0])
    say(f"  {name:24s} | {o1[0]:17.6f} | {o2[0]:9.6f} {o2[0] / TARGET:5.1f} | {o3[0]:9.6f} {o3[0] / TARGET_LOC:6.1f} |"
        f" ({1 / o2[1]:.1f}, {o2[2]:.4f}, {o2[3]:.4f}, {o2[4]:.4f})")
# afirmaciones del texto
assert abs(TAB["X⁺ exacta"][1] - M_BOX) < 1e-6                  # X⁺ no baja de Teorema P
assert TAB["X^mix exacta"][1] > 0.024 and TAB["X^mix exacta"][2] > 0.033
assert TAB["D₁ exacta"][1] > 0.022 and TAB["D₁ exacta"][2] > 0.029
assert TAB["D₁ 1 %"][0] > 0.018                                    # sólo cúbico, balance original
assert TAB["k=0 exacta"][1] > 0.0172 and TAB["k=0 exacta"][2] <= 1e-9
assert TAB["ninguna"][1] > 0.185 and TAB["ninguna"][2] > 0.434
assert TAB["D₁+X⁺+X^mix 1 %"][1] > TARGET and TAB["D₁+X⁺+X^mix 1 %"][2] > TARGET_LOC
saving = TAB["ninguna"][1] - TAB["X^mix exacta"][1]
say(f"  ahorro de X^mix exacta en el balance original (familia 𝒲): {saving:.6f}·XV; resta {TAB['X^mix exacta'][1]:.6f}·XV")
# detección de ν_loc (c = 1, h(1) = 0, d = 0) por cada desigualdad, con precisión η
et_mix = 2 * (G + W_I0) / W_I0 - 1
say(f"  ν_loc viola X^mix para toda precisión η < {et_mix:.2f}; viola X⁻ para η < 1; viola X⁺ y D₁ para todo η")
assert et_mix > 19
say("FIN: todas las comprobaciones pasaron.")
if OUT: OUT.close()
