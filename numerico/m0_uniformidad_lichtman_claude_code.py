# -*- coding: utf-8 -*-
"""
Reproducción independiente de m₀ (cadena de Chen de 0fe600d) y contabilidad exacta de la uniformidad de Lichtman en
a = N para las filas (ii) de T1′.
Agente: Claude Code (claude-opus-5-5), 2026-12-21. Proyecto Goldbach — LUMINA (investigación privada).
Pre-registro: notas/PREREG_20261221_m0_y_uniformidad_lichtman_claude_code.md (escrito antes de ejecutar).

Partes:
  U  uniformidad, en fracciones exactas: U1 (puntos de la envolvente), U2 (la rama media de (6.2) no es activa),
     U3 (exponentes de la Prop. 5.2 al llevar (6.3) de la Prop. 6.1, como en 0fe600d), U4 (niveles de T1′ en A0–A5),
     U5 (nivel de la Prop. 3.1 en α = 1).
  N  valores de alta precisión (mpmath, 30 dígitos) de LM₀, Q₀, αe^γc₃, Δ, pérdidas y m₀ [N].
  T  encierres rigurosos con mpmath.iv: formas cerradas (K, Li₂) y sumas de extremos con factores monótonos [T].
  M  ensamblado de m₀ (receta de 0fe600d), variante con el Δ real, variante sin Lichtman en Chen (m₀^BV) y
     sensibilidad de T1′ (C es lineal en m₀ con pendiente y_Chen).
Uso: uv run --system-certs --no-project --with mpmath python -I -u m0_uniformidad_lichtman_claude_code.py [salida] [n]
"""
import sys, os, time, json, math
from fractions import Fraction as Fr
import mpmath
from mpmath import mp, iv

AQUI = os.path.dirname(os.path.abspath(__file__))
OUTPATH = sys.argv[1] if len(sys.argv) > 1 else None
NPAN = int(sys.argv[2]) if len(sys.argv) > 2 else 2 ** 14
OUT = open(OUTPATH, "w", encoding="utf-8", newline="\n") if OUTPATH else None
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time()

# ================================================================== U. uniformidad (fracciones exactas)
TH = Fr(7, 32)                      # Kim–Sarnak, θ ≤ 7/32 (Lichtman, nota 4: vale también en el sentido de Ramanujan–Petersson)
AL = Fr(9, 80); ETA = Fr(221, 600); A0 = Fr(1, 500)
def th_lich(t, al=1):               # Lichtman (6.2), con parámetro geométrico al (|a| < x^al)
    return min((1 + t) / 2, (1 - (Fr(3, 2) - 2 * TH) * t) / (1 + TH), 1 - (al * TH + 3 * t) / 2)
def L1(t):                          # envolvente de dos ramas de 0fe600d
    return min((1 + t) / 2, 1 - (TH + 3 * t) / 2)
say("== (U) Uniformidad en a = N: contabilidad exacta")
MU1 = (1 - TH) / 4; TSTAR = (2 - TH) / 7; TT = Fr(5089, 20000)
assert MU1 == Fr(25, 128) and th_lich(MU1) == Fr(153, 256) == L1(MU1)
assert TSTAR == Fr(57, 224) and L1(TSTAR) == 2 * TSTAR
assert TT == TSTAR - Fr(1, 70000) and L1(TT) - 2 * TT == Fr(1, 20000)
say(f"  U1  μ₁ = {MU1}, ϑ₁(μ₁) = {th_lich(MU1)} ≈ {float(th_lich(MU1)):.6f}; t* = {TSTAR}; T = {TT} = t* − 1/70000; "
    f"L₁(T) − 2T = {L1(TT) - 2 * TT} = 5·10⁻⁵   [OK]")
# U2: en [α, μ₁] la rama ascendente es la mínima; en [μ₁, 1/2] la tercera; la media queda por encima (diferencias lineales:
# basta comprobar los extremos de cada tramo).
mid = lambda t: (1 - (Fr(3, 2) - 2 * TH) * t) / (1 + TH)
asc = lambda t: (1 + t) / 2
thr = lambda t: 1 - (TH + 3 * t) / 2
for a, b, lo_f in ((AL, MU1, asc), (MU1, Fr(1, 2), thr)):
    for t in (a, b):
        assert mid(t) >= lo_f(t) and lo_f(t) == min(asc(t), thr(t)), t
assert all(th_lich(t) == L1(t) for t in (AL, MU1, TSTAR, TT, Fr(1, 2)))
say("  U2  la rama media (1 − (3/2 − 2θ)t)/(1 + θ) no es activa en [α, 1/2]: ϑ₁ = L₁ (envolvente de 0fe600d)   [OK]")
# U3: exponentes (constante, coeficiente de δ) al llevar (6.3) a la Prop. 5.2, con ε₅.₂ = δ/100, N₅.₂ = M₁ ≤ A·x^δ,
# Q₁ ≤ a, Q₂ ≤ b, Q₃ ≤ c·x^{δ/100} (auxiliar), |a_res|^θ ≤ x^θ·x^{δ/10} (pues N/x ≤ (log N)^{O(1)}).
E63 = {"A2bc2": (Fr(1), Fr(-3)), "xthAab5c2": (Fr(2), Fr(-3)), "Acb2th_Aab5c2": (Fr(2), Fr(-2))}
eps = Fr(1, 100)                    # ε₅.₂ en unidades de δ
C2 = (E63["A2bc2"][0], E63["A2bc2"][1] + 2 + 2 * Fr(1, 100))                                   # N²Q₂Q₃²
C3 = (E63["xthAab5c2"][0], E63["xthAab5c2"][1] + Fr(1, 10) + 1 + 2 * Fr(1, 100))             # a^θ N Q₁Q₂⁵Q₃²
C4 = (E63["Acb2th_Aab5c2"][0], E63["Acb2th_Aab5c2"][1] + 2 * TH * (1 + Fr(1, 100)) + 1 + 2 * Fr(1, 100))  # (NQ₃/Q₂)^{2θ}N Q₁Q₂⁵Q₃²
REQ = {"C2": (Fr(1), -8 * eps), "C3": (Fr(2), -15 * eps), "C4": (Fr(2), -15 * eps)}
for nm, (cst, cd) in (("C2", C2), ("C3", C3), ("C4", C4)):
    rc, rd = REQ[nm]; assert cst == rc and cd < rd, nm
assert 5 - 2 * TH > 0               # la potencia de Q₂ en C4 es positiva: se acota con Q₂ ≤ b
assert Fr(-1) < -eps                # C1: Q₁ ≤ a ≤ A = N₅.₂·x^{−δ} < N₅.₂·x^{−ε}
assert Fr(1, 3) - Fr(3, 4) * 0 >= 0 and -Fr(3, 4) <= -Fr(1, 2)   # A = M₁x^{−δ} ∈ [x^δ, x^{1/3 − 3δ/4}] ⊂ [x^δ, x^{1/3 − δ/2}]
say(f"  U3  Prop. 5.2 desde (6.3) [α = 1]: N²Q₂Q₃² ≤ x^(1{float(C2[1]):+.6f}δ) < x^(1−0,08δ); "
    f"a^θNQ₁Q₂⁵Q₃² ≤ x^(2{float(C3[1]):+.6f}δ) < x^(2−0,15δ); (NQ₃/Q₂)^2θ·NQ₁Q₂⁵Q₃² ≤ x^(2{float(C4[1]):+.6f}δ) < x^(2−0,15δ)   [OK]")
say("      (0fe600d escribe 0,98δ, 1,88δ y 0,53δ; el tercero exacto es 0,538125δ)")
# U4: niveles de T1′ en las filas superiores de un primo (copiados de certificado_T1prima_claude_code.py)
CA = [Fr(13, 100), Fr(3, 20), Fr(17, 100), Fr(19, 100), Fr(21, 100), Fr(47, 200), 1 - 2 * ETA, Fr(3, 10), Fr(67, 200)]
pts = [AL] + CA + [ETA]; TYA = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
NIV_T1P = {0: Fr(556249, 10 ** 6), 1: Fr(564999, 10 ** 6), 2: Fr(574999, 10 ** 6), 3: Fr(584999, 10 ** 6),
           4: Fr(71953, 125000), 5: Fr(134531, 250000)}
for k, (lo, hi) in enumerate(TYA):
    v = min(th_lich(lo), th_lich(hi)) - Fr(1, 10 ** 6)
    ok = v > Fr(1, 2) and 2 * hi < v
    if k in NIV_T1P:
        assert ok and v == NIV_T1P[k] and v <= min(L1(lo), L1(hi)) - Fr(1, 10 ** 7) and hi <= TT and lo >= AL
    else:
        assert not ok
say("  U4  T1′: niveles A0–A5 = mín(ϑ₁(lo), ϑ₁(hi)) − 10⁻⁶ ≤ mín L₁ − ξ (ξ = 10⁻⁷ de 0fe600d), 2·hi < nivel y hi ≤ 0,235 < T; "
    "A6 = [47/200, 79/300] no cumple 2·hi < ϑ₁ y queda en BV   [OK]")
P31 = min((5 - 4 * TH) / (8 - 6 * TH), (5 - TH) / 8)
assert (5 - 4 * TH) / (8 - 6 * TH) == Fr(66, 107) and P31 == Fr(153, 256)
say(f"  U5  Prop. 3.1 / Teor. 1.7 (1.7) con |a| < x^(1+ε): nivel mín(66/107, 153/256) = {P31} ≈ {float(P31):.6f}   [OK]")

# ================================================================== N. alta precisión
mp.dps = 30
EGm = mp.exp(mp.euler)
alm, etam = mp.mpf(9) / 80, mp.mpf(221) / 600
def Iint_m(y): return mp.log(y) ** 2 / 2 + mp.polylog(2, 1 / y) - mp.pi ** 2 / 12   # ∫_2^y log(v−1)/v dv
def F_m(s):
    return 2 * EGm / s if s <= 3 else 2 * EGm / s * (1 + Iint_m(s - 1))
def h_m(u): return mp.log(u - 2) / (u - 1)
def f_m(s):
    if s <= 2: return mp.mpf(0)
    if s <= 4: return 2 * EGm * mp.log(s - 1) / s
    S = s - 1
    return 2 * EGm / s * (mp.log(S) + mp.quad(lambda u: h_m(u) * mp.log(S / u), [3, S]))
def LM_m(c):
    s = c / alm + mp.mpf(1) / 2
    return alm / c * (s * f_m(s) - mp.mpf(1) / 2)
PIEZAS = [(AL, MU1, Fr(1, 2), Fr(1, 2)), (MU1, TSTAR, 1 - TH / 2, Fr(5, 2)), (TSTAR, ETA, Fr(1, 2), Fr(1))]
def Q_m(piezas):
    tot = mp.mpf(0)
    for a, b, c, d in piezas:
        a_, b_, c_, d_ = (mp.mpf(x.numerator) / x.denominator for x in (a, b, c, d))
        cut = (c_ - 3 * alm) / d_                       # s = 3
        nodes = [a_] + ([cut] if a_ < cut < b_ else []) + [b_]
        tot += mp.quad(lambda t: F_m((c_ - d_ * t) / alm) / t, nodes) / 2
    return tot
def c3_closed_m():
    a, b = alm, 1 - 2 * etam; A = 1 - etam
    I1 = (mp.log(A) * mp.log(b) - mp.polylog(2, b / A)) - (mp.log(A) * mp.log(a) - mp.polylog(2, a / A))
    w1, w2 = 1 - b, 1 - a
    I2 = (mp.log(w2) ** 2 / 2 + mp.polylog(2, etam / w2)) - (mp.log(w1) ** 2 / 2 + mp.polylog(2, etam / w1))
    I3 = -mp.log(etam) * (mp.log(b / (1 - b)) - mp.log(a / (1 - a)))
    return I1 + I2 + I3
def g_m(s): return mp.mpf(0) if s <= 2 else mp.log(s - 1) / s
say("\n== (N) Alta precisión [N] (mpmath, 30 dígitos)")
LM0n = LM_m(mp.mpf(1) / 2)
Q0n = Q_m(PIEZAS)
c3n = c3_closed_m()
c3q = mp.quad(lambda t: mp.log((1 - t - etam) / etam) / (t * (1 - t)), [alm, 1 - 2 * etam])
assert abs(c3n - c3q) < mp.mpf(10) ** -20
aec3n = alm * EGm * c3n
Dn = 4 * mp.quad(lambda u: g_m(u - mp.mpf(1) / 2) - g_m(u - 1), [mp.mpf(25) / 9, 3, mp.mpf(9) / 2])
XI = mp.mpf(10) ** -7
loss1 = LM0n - LM_m(mp.mpf(1) / 2 - XI)
loss2 = XI * mp.log((mp.mpf(5089) / 20000) / alm) / (2 * alm)
loss3 = mp.mpf(4) / 100 * (mp.mpf(57) / 224 - mp.mpf(5089) / 20000) / (mp.mpf(5089) / 20000)
say(f"  LM₀ = {mp.nstr(LM0n, 15)}    (0fe600d: (0,99773305; 0,99773393))  {'[dentro]' if 0.99773305 < LM0n < 0.99773393 else '[FUERA]'}")
say(f"  Q₀  = {mp.nstr(Q0n, 15)}    (0fe600d: (0,84789507; 0,84789674))  {'[dentro]' if 0.84789507 < Q0n < 0.84789674 else '[FUERA]'}")
say(f"  αe^γc₃ = {mp.nstr(aec3n, 15)}  (0fe600d: < 0,04152958; [N] previo 0,041529374)  {'[OK]' if aec3n < 0.04152958 else '[FALLA]'}"
    f"   c₃ = {mp.nstr(c3n, 15)} (forma cerrada con Li₂ = cuadratura a 10⁻²⁰)")
say(f"  Δ   = {mp.nstr(Dn, 12)}    (LOC_Eprima_banda_cola: (0,46; 0,49))  {'[dentro]' if 0.46 < Dn < 0.49 else '[FUERA]'}")
say(f"  pérdidas: Buchstab LM(1/2) − LM(1/2 − ξ) = {mp.nstr(loss1, 6)} (≤ 4·10⁻⁷: {loss1 <= 4e-7}); "
    f"switching ξ·log(T/α)/(2α) = {mp.nstr(loss2, 6)} (≤ 3,7·10⁻⁷: {loss2 <= 3.7e-7}); "
    f"BV en [T, t*] 0,04(t*−T)/T = {mp.nstr(loss3, 6)} (≤ 2,25·10⁻⁶: {loss3 <= 2.25e-6})")
LMQn = LM0n - Q0n
say(f"  LM₀ − Q₀ = {mp.nstr(LMQn, 12)};  − 3,04·10⁻⁶ = {mp.nstr(LMQn - mp.mpf('3.04e-6'), 12)}  (0fe600d usa 0,14983325)")
m0n_rec = mp.mpf("0.14983325") - mp.mpf("3.543294") * aec3n
say(f"  m₀ (receta de 0fe600d) = 0,14983325 − 3,543294·αe^γc₃ = {mp.nstr(m0n_rec, 12)}  (≥ 0,0026817: {m0n_rec >= mp.mpf('0.0026817')})")

# ================================================================== T. encierres rigurosos
iv.dps = 25
EG = iv.exp(iv.euler)
def q(fr): return iv.mpf(fr.numerator) / fr.denominator
def lo(x): return iv.mpf(x.a)
def hi(x): return iv.mpf(x.b)
def A_(x): return mp.make_mpf(x._mpi_[0])     # extremo inferior como mpf
def B_(x): return mp.make_mpf(x._mpi_[1])     # extremo superior como mpf
def li2(x, K=90):                    # 0 < x ≤ 1/2
    s = iv.mpf(0); xk = iv.mpf(1)
    for k in range(1, K + 1):
        xk = xk * x; s = s + xk / (k * k)
    tail = x ** (K + 1) / ((K + 1) ** 2 * (1 - x))
    return s + iv.mpf([0, tail.b])
def h_iv(u): return iv.log(u - 2) / (u - 1)
def J_iv(S, n):
    """∫_3^S h(u)·log(S/u) du con h ≥ 0 creciente y log(S/u) ≥ 0 decreciente en [3, S] ⊂ [3, 4]."""
    assert Fr(3) < S <= 4
    us = [Fr(3) + (S - 3) * i / n for i in range(n + 1)]
    H = [h_iv(q(u)) for u in us]; Kf = [iv.log(q(S) / q(u)) for u in us]
    dl = q((S - 3) / n); lo_s = iv.mpf(0); up_s = iv.mpf(0)
    for i in range(n):
        lo_s += H[i] * Kf[i + 1]; up_s += H[i + 1] * Kf[i]
    return iv.mpf([(lo_s * dl).a, (up_s * dl).b])
def sf_iv(s, n):                     # s·f(s) para 4 < s ≤ 5
    return 2 * EG * (iv.log(q(s - 1)) + J_iv(s - 1, n))
def K_iv(t, c, d): return iv.log(q(t) / q(c - d * t)) / q(c)
def Qpiece_iv(a, b, c, d, n):
    """½∫_a^b F((c − dt)/α) dt/t = αe^γ[K(b) − K(a)] + αe^γ∫_3^{U} h(u)[K(mín(b, (c − αu)/d)) − K(a)] du (F con s ≤ 5)."""
    base = q(AL) * EG * (K_iv(b, c, d) - K_iv(a, c, d))
    U = (c - d * a) / AL
    assert U <= 5
    if U <= 3: return base
    us = [Fr(3) + (U - 3) * i / n for i in range(n + 1)]
    Ka = K_iv(a, c, d)
    H = [h_iv(q(u)) for u in us]
    B = [K_iv(min(b, (c - AL * u) / d), c, d) - Ka for u in us]     # ≥ 0, no creciente en u
    dl = q((U - 3) / n); lo_s = iv.mpf(0); up_s = iv.mpf(0)
    for i in range(n):
        lo_s += H[i] * B[i + 1]; up_s += H[i + 1] * B[i]
    ext = q(AL) * EG * iv.mpf([(lo_s * dl).a, (up_s * dl).b])
    return base + ext
def c3_iv():
    a, b = q(AL), 1 - 2 * q(ETA); A = 1 - q(ETA); et = q(ETA)
    I1 = (iv.log(A) * iv.log(b) - li2(b / A)) - (iv.log(A) * iv.log(a) - li2(a / A))
    w1, w2 = 1 - b, 1 - a
    I2 = (iv.log(w2) ** 2 / 2 + li2(et / w2)) - (iv.log(w1) ** 2 / 2 + li2(et / w1))
    I3 = -iv.log(et) * (iv.log(b / (1 - b)) - iv.log(a / (1 - a)))
    return I1 + I2 + I3
def g_iv(s):                         # s exacto (Fraction); g creciente en [2, 4]
    return iv.mpf(0) if s <= 2 else iv.log(q(s - 1)) / q(s)
def Delta_iv(n):
    a, b = Fr(25, 9), Fr(9, 2); us = [a + (b - a) * i / n for i in range(n + 1)]
    G1 = [g_iv(u - Fr(1, 2)) for u in us]; G2 = [g_iv(u - 1) for u in us]
    dl = q((b - a) / n); lo_s = iv.mpf(0); up_s = iv.mpf(0)
    for i in range(n):
        lo_s += G1[i] - G2[i + 1]; up_s += G1[i + 1] - G2[i]
    return 4 * iv.mpf([(lo_s * dl).a, (up_s * dl).b])
say(f"\n== (T) Encierres rigurosos (mpmath.iv; sumas de extremos con {NPAN} paneles; formas cerradas con Li₂)")
s0 = Fr(1, 2) / AL + Fr(1, 2)                                # 89/18
LM0 = q(AL / Fr(1, 2)) * (sf_iv(s0, NPAN) - q(Fr(1, 2)))
Q0 = sum((Qpiece_iv(a, b, c, d, NPAN) for a, b, c, d in PIEZAS), iv.mpf(0))
AEC3 = q(AL) * EG * c3_iv()
DL = Delta_iv(NPAN)
fmt = lambda x: f"[{mpmath.nstr(A_(x), 12)}; {mpmath.nstr(B_(x), 12)}]"
say(f"  LM₀ ∈ {fmt(LM0)}  (anchura {float(LM0.delta):.2e}; contiene el valor [N]: {LM0.a <= LM0n <= LM0.b})")
say(f"  Q₀  ∈ {fmt(Q0)}  (anchura {float(Q0.delta):.2e}; contiene el valor [N]: {Q0.a <= Q0n <= Q0.b})")
say(f"  αe^γc₃ ∈ {fmt(AEC3)}  (anchura {float(AEC3.delta):.2e}; forma cerrada)")
say(f"  Δ ∈ {fmt(DL)}  (Δ > 0,46: {DL.a > 0.46})")
assert LM0.a <= LM0n <= LM0.b and Q0.a <= Q0n <= Q0.b and AEC3.a <= aec3n <= AEC3.b and DL.a <= Dn <= DL.b

# ================================================================== M. ensamblado
say("\n== (M) m₀: ensamblado, variantes y sensibilidad de T1′")
LOSS = iv.mpf("3.04e-6")                                     # tabla de 0fe600d; filas 1–3 comprobadas arriba, fila 4 [L-LUMINA]
U3c = iv.mpf("3.543294")
assert DL.a > 0.46
LMQ_lo = A_(LM0 - Q0 - LOSS)
m0_rig = A_(iv.mpf(LMQ_lo) - U3c * hi(AEC3))
m0_U4 = A_(iv.mpf(LMQ_lo) - 4 * hi(AEC3))
def _q(x): return Fr(mpmath.nstr(x, 25, min_fixed=-40, max_fixed=40))
def abajo(x, d):    # redondeo hacia abajo a d decimales (cotas inferiores); corregido el 21-12
    return f"{float(Fr(math.floor(_q(x) * 10 ** d), 10 ** d)):.{d}f}"
def arriba(x, d):   # redondeo hacia arriba a d decimales (cotas superiores)
    return f"{float(Fr(math.ceil(_q(x) * 10 ** d), 10 ** d)):.{d}f}"

say(f"  [T] parte sin λ: LM₀ − Q₀ − 3,04·10⁻⁶ ≥ {abajo(LMQ_lo, 10)}  (0fe600d: 0,14983325)")
say(f"  [T] m₀ ≥ {abajo(m0_rig, 10)} con U₃ < 3,543294 (Δ > 0,46)   — 0fe600d: 0,0026817; diferencia por anchura de encierres")
XIB = iv.mpf("1e-4")
U3_real = (4 - lo(DL) + 31 * XIB + 31 / (9 * EG) * XIB)
m0_real = A_(iv.mpf(LMQ_lo) - hi(U3_real) * hi(AEC3))
say(f"  [T] con el Δ real (Δ ≥ {abajo(A_(DL), 8)}): U₃ < {arriba(B_(U3_real), 8)} y m₀ ≥ {abajo(m0_real, 10)}  "
    f"(misma cadena; 0fe600d usó el extremo 0,46)")
# Variante sin Lichtman en la cadena de Chen: BV en todo (Buchstab da f(40/9); fibras de Chen a nivel 1/2; U₃ = 4)
sBV = Fr(1, 2) / AL
fBV = sf_iv(sBV, NPAN) / q(sBV)
QBV = Qpiece_iv(AL, ETA, Fr(1, 2), Fr(1), NPAN)
m0_BV = fBV - QBV - 4 * AEC3
fBVn = f_m(mp.mpf(40) / 9); QBVn = Q_m([(AL, ETA, Fr(1, 2), Fr(1))]); m0_BVn = fBVn - QBVn - 4 * aec3n
say(f"  [T] Lichtman solo en la parte de primos (0fe600d), cola triple clásica U₃ = 4 (sin ccf349c): m₀ ≥ {abajo(m0_U4, 12)}")
say(f"  [T] sin Lichtman en Chen (BV + Chen clásico, U₃ = 4): f(40/9) ∈ {fmt(fBV)}, Q^BV ∈ {fmt(QBV)}, "
    f"m₀^BV ∈ {fmt(m0_BV)}  ([N] {mp.nstr(m0_BVn, 10)})")
# Sensibilidad de T1′
cert = json.load(open(os.path.join(AQUI, "resultados", "20261220_certificado_T1prima_multiplicadores.json"), encoding="utf-8"))
yChen = [Fr(r["y"]) for r in cert["filas_activas"] if r["fila"][0] == "Chen"][0]
ypar = Fr(cert["y_par"]); Ccert = Fr(cert["C_cota_inferior"]); M0cert = Fr(26817, 10 ** 7)
assert yChen == Fr(7809961, 39062500)
C0 = Ccert - yChen * M0cert
TPSI, SPSI = -1.366e-3, 0.31644                              # lectura del modelo [N] de T1′ (ESTADO 47)
say(f"  T1′: C(m₀) = C₀ + y_Chen·m₀ con y_Chen = {yChen} ≈ {float(yChen):.6f}, C₀ = {float(C0):.10f}; y_par = {float(ypar):.6f}")
say("     m₀ usado                               C(m₀)          K*(m₀)       tolerancia c en ν_c [N]")
def frl(x): return Fr(mpmath.nstr(x, 15, min_fixed=-30, max_fixed=30)) - Fr(1, 10 ** 13)   # redondeo hacia abajo
casos = [("0,0026817 (0fe600d, certificado T1′)", M0cert), ("cota rigurosa propia", frl(m0_rig)),
         ("0,00265 (margen conservador LUMINA)", Fr(265, 10 ** 5)), ("con el Δ real", frl(m0_real)),
         ("0", Fr(0)), ("sin la cola triple de Lichtman (U₃ = 4)", frl(m0_U4)),
         ("m₀^BV (sin Lichtman en Chen), cota inf.", frl(A_(m0_BV)))]
for nm, m in casos:
    C = C0 + yChen * m; Ks = C / ypar
    say(f"     {nm:<40} {math.floor(float(C) * 10**10) / 10**10:+.10f}   {math.floor(float(Ks) * 10**9) / 10**9:+.9f}   {((float(Ks) - TPSI) / SPSI):+.4f}" + ("   (C < 0: el certificado no da nada)" if C <= 0 else ""))
say(f"     umbral: C(m₀) > 0  ⇔  m₀ > −C₀/y_Chen = {float(-C0 / yChen):.6f}")
say(f"\n  tiempo {time.time() - T0:.0f} s")
say("FIN")
