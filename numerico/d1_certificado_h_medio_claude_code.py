# -*- coding: utf-8 -*-
"""
Certificado de la media semidimensional H_½ (D1), según la revisión de LUMINA del 2026-12-18.
Agente: Claude Code (claude-opus-5-5), 2026-12-18. Proyecto Goldbach — LUMINA (investigación privada).

No usa datos de primos de ningún N: solo aritmética exacta (Fraction, enteros), integrales del modelo con envolventes
rigurosas y mpmath.iv (intervalos con redondeo dirigido). No relanza Rédei ni E₂.

Partes:
  E  EXACTA (Fraction/enteros): tipos racionales, 32 tests, 𝒬 (17 pares), enumeración de TODOS los vectores v con
     Σ v·lo ≤ 1 (también v = 0 y los de Σ v·hi < 1), cobertura de las 1759 clases, desigualdad puntual en enteros
     4·(1 + Σ_𝒬 m_P(v)) ≤ 2^{Ω(v)}·(1 + 1_primo(v)), conjunto excepcional, primer contraejemplo, δ₀ y ν_fail.
  F  F(40/9) = (9e^γ/20)·(1 + log²(31/9)/2 + Li₂(9/31) − π²/12), en mpmath.iv; Li₂ por serie con cola racional.
  M  términos principales del modelo, Sh_m^g = Σ_v g(v)·2^{−Ω}·m(v) y Th_m^g = Σ_v g(v)·(−½)^{Ω}·m(v), por funciones
     generadoras (exponencial de convolución) con envolventes escalonadas superiores e inferiores; las sumas en coma
     flotante llevan la cota a priori de Higham (datos ≥ 0) y un margen relativo REL ≥ 10·γ_M.
  U  umbral s′* encerrado y constantes A, B de G/XV ≥ A − B·s′ − o(1), con redondeo dirigido.
  N  normas: escala absoluta en XV y amplitud c de paridad en la familia ν_c = g(1 + cλ).
  Q  Q2.1: término central exacto en m = k², comprobación entera en m ≤ 200 000 con los tres cortes.
Uso: uv run --system-certs --no-project --with numpy --with mpmath python -I -u d1_certificado_h_medio_claude_code.py [salida.txt]
"""
import sys, math, time
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
import mpmath
from mpmath import iv

OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time()
iv.dps = 50

# =====================================================================================================================
say("== (E) Parte exacta: tipos, tests, 𝒬, clases, desigualdad puntual en enteros")
AL, ETA = Fr(9, 80), Fr(221, 600)
C2 = 1 - 2 * ETA
CUTS_A = [Fr(13, 100), Fr(3, 20), Fr(17, 100), Fr(19, 100), Fr(21, 100), Fr(47, 200), C2, Fr(3, 10), Fr(67, 200)]
CUTS_B = [Fr(19, 50), Fr(39, 100)]
TOP = Fr(2, 5)
TY = []
pts = [AL] + CUTS_A + [ETA]
for i in range(len(pts) - 1): TY.append((pts[i], pts[i + 1], f"A{i}"))
pts = [ETA] + CUTS_B + [TOP]
for i in range(len(pts) - 1): TY.append((pts[i], pts[i + 1], f"B{i}"))
TY.append((TOP, Fr(1), "S"))
NT = len(TY); NB = NT - 1
assert C2 == Fr(79, 300)
assert all(TY[i][1] == TY[i + 1][0] for i in range(NT - 1)) and TY[0][0] == AL and TY[-1][1] == 1, "tipos no contiguos"
assert all(lo < hi for lo, hi, _ in TY)
# los literales en coma flotante del LP (d1_lp_media_semidimensional) son los redondeos de estos racionales
LP_A = [0.13, 0.15, 0.17, 0.19, 0.21, 0.235, 1 - 2 * (221 / 600), 0.30, 0.335]
assert [float(c) for c in CUTS_A[:6] + CUTS_A[7:]] == LP_A[:6] + LP_A[7:] and abs(float(C2) - LP_A[6]) < 1e-15
say("  tipos (semiabiertos [lo, hi) en ν = log q / log N):")
for lo, hi, nm in TY: say(f"    {nm:3s} = [{lo}, {hi})")

def build_tests(Ty, top, tol):
    mons = [(t,) for t in range(NB)]
    mons += [(s, t) for s in range(NB) for t in range(s, NB) if Ty[s][1] + Ty[t][1] <= top + tol]
    mons += [(s, t, u) for s in range(NB) for t in range(s, NB) for u in range(t, NB)
             if Ty[s][1] + Ty[t][1] + Ty[u][1] <= top + tol]
    return [()] + mons
TESTS = build_tests(TY, TOP, 0)
TYf = [(float(lo), float(hi), 0) for lo, hi, _ in TY]
TESTSf = build_tests(TYf, 0.4, 1e-12)
assert TESTS == TESTSf and len(TESTS) == 32, "los 32 tests exactos no coinciden con los del LP"
Q = [m for m in TESTS if len(m) == 2]
assert len(Q) == 17
# los 17 pares que listó el LP (parte C de d1_lp_media_semidimensional), por índices de tipo
Q_LP = [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 2), (2, 3), (2, 4), (3, 3), (3, 4)]
assert sorted(Q) == sorted(Q_LP), "𝒬 no coincide con el dual del LP"
say(f"  tests: 1 constante + {sum(len(m) == 1 for m in TESTS)} de grado 1 + {len(Q)} pares + "
    f"{sum(len(m) == 3 for m in TESTS)} de grado 3 = {len(TESTS)}")
say("  𝒬 = TODOS los tests de pares = {(s, t): s ≤ t, hi_s + hi_t ≤ 2/5}:")
say("    " + "; ".join(f"{TY[s][2]}·{TY[t][2]} (hi {TY[s][1] + TY[t][1]})" for s, t in Q))
say(f"  pares con hi_s + hi_t > 2/5 que NO están (p. ej. A1·A6: {TY[1][1] + TY[6][1]} ; A2·A5: {TY[2][1] + TY[5][1]};"
    f" A4·A4: {2 * TY[4][1]})")

def mcount(mon, v):
    r = 1
    for t, k in Counter(mon).items(): r *= math.comb(v[t], k)
    return r

ALLV = []
def _rec(t, v, lo):
    if t == NT:
        ALLV.append(tuple(v)); return
    c = 0
    while lo + c * TY[t][0] <= 1:
        _rec(t + 1, v + [c], lo + c * TY[t][0]); c += 1
_rec(0, [], Fr(0))
def lo_sum(v): return sum(c * TY[t][0] for t, c in enumerate(v))
def hi_sum(v): return sum(c * TY[t][1] for t, c in enumerate(v))
INV = [v for v in ALLV if sum(v) > 0 and hi_sum(v) >= 1]
# réplica de la enumeración en coma flotante del LP (tolerancias 1e-12)
Vf = []
def _encf(t, v, lo, hi):
    if t == NT:
        if sum(v) > 0 and hi >= 1 - 1e-12: Vf.append(tuple(v))
        return
    c = 0
    while lo + c * TYf[t][0] <= 1 + 1e-12:
        _encf(t + 1, v + [c], lo + c * TYf[t][0], hi + c * TYf[t][1]); c += 1
_encf(0, [], 0.0, 0.0)
assert len(INV) == 1759 and set(INV) == set(Vf), "las clases exactas no coinciden con las 1759 del LP"
say(f"  vectores v con Σ v·lo ≤ 1 (exacto, incluido v = 0): {len(ALLV)};  clases 𝒱 = {{v ≠ 0 : Σ v·hi ≥ 1}}: {len(INV)}"
    f" (= las 1759 del LP en coma flotante: conjunto idéntico)")
assert max(sum(v) for v in ALLV) == 8

def Dint(v):
    """4·(1 + Σ_𝒬 m_P(v)) − 2^Ω·(1 + 1_primo): la desigualdad puntual es D ≤ 0 (enteros exactos)."""
    Om = sum(v)
    return 4 * (1 + sum(mcount(P, v) for P in Q)) - 2 ** Om * (1 + (1 if Om == 1 else 0))
Dv = {v: Dint(v) for v in ALLV}
setV = set(INV)
bad_in = [v for v in INV if Dv[v] > 0]
assert not bad_in, f"CONTRAEJEMPLO en las clases: {bad_in[:3]}"
say("  desigualdad puntual 4·(1 + Σ_𝒬 m_P) ≤ 2^Ω·(1 + 1_primo) en las 1759 clases: SE CUMPLE (enteros exactos)")
say("    por capas Ω: [#clases, máx Σ_𝒬 m_P, cota permitida 2^(Ω−2)(1+1_primo) − 1, #igualdades]")
for Om in range(1, 9):
    cl = [v for v in INV if sum(v) == Om]
    if not cl: continue
    mx = max(sum(mcount(P, v) for P in Q) for v in cl)
    allowed = Fr(2 ** Om * (1 + (Om == 1)), 4) - 1
    say(f"      Ω = {Om}: {len(cl):4d}, {mx:2d}, {allowed}, {sum(Dv[v] == 0 for v in cl)}")
out = [v for v in ALLV if v not in setV]
fail = [v for v in out if Dv[v] > 0]
say(f"  fuera de las clases (Σ v·hi < 1 o v = 0): {len(out)} vectores; la desigualdad FALLA en {len(fail)}")
deficit = {v: Fr(Dv[v], 2 ** sum(v)) for v in fail}          # = 4·2^{−Ω}(1+Σm) − 1 − 1_primo > 0
nu_fail = max(hi_sum(v) for v in fail)
vmax = max(fail, key=lambda v: (hi_sum(v), -sum(v)))
def vdesc(v): return "·".join(f"{TY[t][2]}^{c}" if c > 1 else TY[t][2] for t, c in enumerate(v) if c) or "∅ (n = 1)"
say(f"  primer contraejemplo: v = 0, es decir n = 1 (p = N − 1 primo): 4·1 = 4 > 1, déficit {deficit[tuple([0] * NT)]}")
fail_nz = [v for v in fail if sum(v) > 0]
vmin = min(fail_nz, key=lambda v: (hi_sum(v), sum(v)))
say(f"  contraejemplo con Ω ≥ 1 de menor Σhi: {vdesc(vmin)} (Σhi = {hi_sum(vmin)}): n = q₁q₂ < N^{hi_sum(vmin)}")
say(f"  por capas (contraejemplos): " + ", ".join(f"Ω={k}: {sum(sum(v) == k for v in fail)}" for k in range(0, 9)
                                                if any(sum(v) == k for v in fail)))
say(f"  déficit máximo con Ω ≥ 1: {max(deficit[v] for v in fail_nz)};  con v = 0: 3")
say(f"  ν_fail = máx Σhi de los contraejemplos = {nu_fail} = {float(nu_fail):.6f} (en {vdesc(vmax)})")
his_lt1 = [hi_sum(v) for v in ALLV if hi_sum(v) < 1]
delta0 = 1 - max(his_lt1)
say(f"  δ₀ = 1 − máx{{Σ v·hi < 1}} = {delta0} = {float(delta0):.6f}; todas las Σ v·hi están en (1/1200)ℤ:"
    f" {all((hi_sum(v) * 1200).denominator == 1 for v in ALLV)}")
assert nu_fail <= 1 - delta0
# cortes de la forma 1/b: los únicos que un primo q = N^c podría alcanzar exactamente
cuts = sorted({lo for lo, _, _ in TY} | {hi for _, hi, _ in TY})
say(f"  cortes con numerador 1 (únicos alcanzables por q = N^c): {[c for c in cuts if c.numerator == 1]}")

# =====================================================================================================================
say("== (F) F(40/9) en forma cerrada con redondeo dirigido")
s0 = Fr(1, 2) / AL
assert s0 == Fr(40, 9)
EG = iv.exp(iv.euler)
L31 = iv.log(iv.mpf(31) / 9)
r = iv.mpf(9) / 31
li2 = iv.mpf(0); rk = iv.mpf(1)
K = 120
for k in range(1, K + 1):
    rk = rk * r; li2 = li2 + rk / (k * k)
tail_hi = (iv.mpf(9) / 31) ** (K + 1) / ((K + 1) ** 2 * (1 - iv.mpf(9) / 31))
li2 = li2 + iv.mpf([0, tail_hi.b])
I31 = L31 ** 2 / 2 + li2 - iv.pi ** 2 / 12
Fs0 = (9 * EG / 20) * (1 + I31)
with mpmath.workdps(40):
    chk = mpmath.mpf(9) * mpmath.exp(mpmath.euler) / 20 * (1 + mpmath.quad(lambda t: mpmath.log(t - 1) / t, [2, mpmath.mpf(31) / 9]))
    chk2 = mpmath.polylog(2, mpmath.mpf(9) / 31)
assert abs(chk - Fs0.mid) < mpmath.mpf(10) ** -30 and abs(chk2 - li2.mid) < mpmath.mpf(10) ** -30
def endpoints(x):
    """extremos exactos (Fraction) de un intervalo mpmath.iv"""
    res = []
    for raw in x._mpi_:
        sgn, man, ex, _ = raw
        v = Fr(int(man)) * (Fr(2) ** ex if ex >= 0 else Fr(1, 2 ** (-ex)))
        res.append(-v if sgn else v)
    return res
def dn(x, d=12):
    lo, _ = endpoints(x); return Fr(math.floor(lo * 10 ** d), 10 ** d)
def up(x, d=12):
    _, hi = endpoints(x); return Fr(math.ceil(hi * 10 ** d), 10 ** d)
def fmt(fr, d=12): return f"{float(fr):.{d}f}" if abs(fr) < 1e6 else str(fr)
say(f"  F(40/9) = (9e^γ/20)(1 + log²(31/9)/2 + Li₂(9/31) − π²/12) ∈ [{fmt(dn(Fs0))}, {fmt(up(Fs0))}]"
    f"  (cuadratura de control {mpmath.nstr(chk, 15)})")
say(f"  Li₂(9/31) por serie hasta k = {K} con cola ≤ {float(endpoints(tail_hi)[1]):.2e}: [{fmt(dn(li2), 15)}, {fmt(up(li2), 15)}]")

# =====================================================================================================================
R = int(sys.argv[2]) if len(sys.argv) > 2 else 40
n = 1200 * R
say(f"== (M) Términos principales del modelo: envolventes escalonadas en la malla h = 1/{n}")
assert all((lo * n).denominator == 1 and (hi * n).denominator == 1 for lo, hi, _ in TY), "malla no alineada"
jA = int(AL * n)
UNIT = 2.0 ** -53
def cells(lo, hi):
    j0, j1 = int(lo * n), int(hi * n)
    j = np.arange(j0, j1, dtype=np.float64)
    mlo = 1.0 / (j + 0.5)                       # punto medio: ∫ du/u ≥ h/(punto medio) (1/u convexa)
    mhi = (1.0 / j + 1.0 / (j + 1.0)) * 0.5     # trapecio: ∫ du/u ≤ h·(1/a + 1/b)/2
    return j0, mlo, mhi
jj = np.array([jA, 5000, n - 1], dtype=np.float64)
assert np.all(1 / (jj + 0.5) <= np.log1p(1 / jj)) and np.all(np.log1p(1 / jj) <= (1 / jj + 1 / (jj + 1)) / 2)
mt = [cells(lo, hi) for lo, hi, _ in TY]
mK_lo = (jA, np.concatenate([m[1] for m in mt])); mK_hi = (jA, np.concatenate([m[2] for m in mt]))
assert len(mK_lo[1]) == n - jA
def cv(A_, B_):
    oa, a = A_; ob, b = B_
    o = oa + ob; L = n - o + 1
    if L <= 0: return (o, np.zeros(0))
    return (o, np.convolve(a[:L], b[:L])[:L])        # np.convolve: suma directa (sin FFT)
def ev(Cm, k, upper):
    """cota de la densidad en 1 de (k−1 factores en celdas)·K(último): sup/ínf de K en (1 − (J+k−1)h, 1 − Jh]."""
    o, c = Cm
    if len(c) == 0: return 0.0
    J = o + np.arange(len(c), dtype=np.float64)
    a = n - J - (k - 1); b = n - J
    if upper: S = np.where(b >= jA, n / np.maximum(a, jA), 0.0)
    else: S = np.where(a >= jA, n / np.maximum(b, 1.0), 0.0)
    return float(np.dot(c, S))
ONE = (0, np.array([1.0]))
Clo, Chi = [ONE], [ONE]
for i in range(1, 8):
    Clo.append(cv(Clo[-1], mK_lo)); Chi.append(cv(Chi[-1], mK_hi))
Kk = {1: (1.0, 1.0)}                                # K^{*1}(1) = K(1) = 1 exacto
for k in range(2, 9):
    Kk[k] = (ev(Clo[k - 1], k, False), ev(Chi[k - 1], k, True))
pair_vals = {}
for (s, t) in Q:
    Plo = cv((mt[s][0], mt[s][1]), (mt[t][0], mt[t][1])); Phi = cv((mt[s][0], mt[s][2]), (mt[t][0], mt[t][2]))
    for j in range(1, 7):
        pair_vals[(s, t, j)] = (ev(cv(Plo, Clo[j - 1]), j + 2, False), ev(cv(Phi, Chi[j - 1]), j + 2, True))
# cota a priori del error de coma flotante (Higham 2002, §3.1: |fl(xᵀy) − xᵀy| ≤ γ_m·xᵀy con datos ≥ 0, en
# cualquier orden de suma, también con FMA). Profundidad: 3 redondeos por masa de celda, ≤ (n + 2) por convolución
# (8 niveles como mucho), 1 por S y ≤ (n + 2) en el producto escalar final.
M_ops = 8 * (3 + n + 2) + 1 + (n + 2)
gam = M_ops * UNIT / (1 - M_ops * UNIT)
REL = 1e-9
assert 10 * gam <= REL
say(f"  M = {M_ops} redondeos encadenados como mucho; γ_M = {gam:.2e}; margen relativo usado REL = {REL:.0e}")
RELi = iv.mpf("1e-9")
def I(lo_f, hi_f):
    """intervalo riguroso a partir de las envolventes calculadas en coma flotante (inferior, superior)."""
    assert 0 <= lo_f <= hi_f
    a = (iv.mpf(lo_f) * (1 - RELi)).a; b = (iv.mpf(hi_f) * (1 + RELi)).b
    return iv.mpf([a, b])
def ivfr(fr): return iv.mpf(fr.numerator) / fr.denominator
AEG = iv.mpf(9) / 80 * EG
KK = {k: I(*Kk[k]) for k in Kk}
exact2 = 2 * iv.log(iv.mpf(71) / 9)
assert exact2.a >= KK[2].a and exact2.b <= KK[2].b, "K*K(1) = 2 log(71/9) fuera del encierre"
say(f"  control: K*K(1) = 2·log(71/9) ∈ [{fmt(dn(exact2, 10), 10)}, {fmt(up(exact2, 10), 10)}] ⊂ encierre"
    f" [{fmt(dn(KK[2], 10), 10)}, {fmt(up(KK[2], 10), 10)}]")
def gen(x):   # x racional: Σ_k x^k/k!·K^{*k}(1)
    return sum((ivfr(x ** k / math.factorial(k)) * KK[k] for k in range(1, 9)), iv.mpf(0))
def genP(x, s, t):   # Σ_j x^j/j!·(K_s*K_t*K^{*j})(1), con el factor x²·c_P
    cP = Fr(1) if s != t else Fr(1, 2)
    return ivfr(x * x * cP) * sum((ivfr(x ** j / math.factorial(j)) * I(*pair_vals[(s, t, j)]) for j in range(1, 7)), iv.mpf(0))
S1 = AEG * gen(Fr(1))
lay = [AEG * ivfr(Fr(1, math.factorial(k))) * KK[k] for k in range(1, 9)]
Sh1 = AEG * gen(Fr(1, 2)); Th1 = AEG * gen(Fr(-1, 2))
ShP = {P: AEG * genP(Fr(1, 2), *P) for P in Q}; ThP = {P: AEG * genP(Fr(-1, 2), *P) for P in Q}
ShT = Sh1 + sum(ShP.values(), iv.mpf(0)); ThT = Th1 + sum(ThP.values(), iv.mpf(0))
def show(x, d=9): return f"[{fmt(dn(x, d), d)}, {fmt(up(x, d), d)}]"
say(f"  G^g = αe^γ ∈ {show(AEG)};  S₁^g = Σg = e^γ·ω(80/9) ∈ {show(S1)}")
say("  capas Σ_{Ω=k} g (k = 1..8): " + "; ".join(show(x, 6) for x in lay))
say(f"  Sh₁^g = Σ g·2^(−Ω) ∈ {show(Sh1)}   (LP en coma flotante: 0.245454)")
for P in Q:
    say(f"    Sh^g[{TY[P[0]][2]}·{TY[P[1]][2]}] ∈ {show(ShP[P], 10)}   Th^g ∈ {show(ThP[P], 10)}")
say(f"  Σ_𝒬 Sh_P^g ∈ {show(sum(ShP.values(), iv.mpf(0)))};  Σ_𝒬 Th_P^g ∈ {show(sum(ThP.values(), iv.mpf(0)))}")
say(f"  Sh_𝒯^g = Sh₁ + Σ_𝒬 Sh_P ∈ {show(ShT)}   (LP: 1.051935/4 = 0.26298375)")
say(f"  Th₁^g = Σ g·λ·2^(−Ω) ∈ {show(Th1)} (LP: −0.027803);  Th_𝒯^g ∈ {show(ThT)}")
wid = endpoints(ShT); say(f"  anchura relativa del encierre de Sh_𝒯: {float((wid[1] - wid[0]) / wid[0]):.2e}")

# =====================================================================================================================
say("== (U) Umbral y constantes del certificado, con redondeo dirigido")
FOURSH = 4 * ShT
Aiv = 4 * iv.mpf(ShT.a) - Fs0          # usa el extremo inferior de Sh_𝒯 (válido para 0 ≤ s′ ≤ 1)
Bdn, Bup = dn(4 * iv.mpf(ShT.a), 16), up(4 * iv.mpf(ShT.a), 16)
Adn = dn(Aiv, 16)
s_cert = Fr(math.floor(Adn / Bup * 10 ** 6), 10 ** 6)
star = 1 - Fs0 / FOURSH
say(f"  G(N)/XV ≥ A − B·s′ − o(1) con A = {fmt(Adn, 16)} (redondeado hacia abajo), B = {fmt(Bup, 16)} (hacia arriba)")
say(f"  umbral certificado: toda s′ < {fmt(s_cert, 6)} basta;  umbral exacto s′* = 1 − F(40/9)/(4·Sh_𝒯^g) ∈ {show(star, 7)}")
say(f"  G₀ = 4·Sh_𝒯^g − F(40/9) ∈ {show(4 * ShT - Fs0, 7)};  LP en coma flotante (con S₁^g·(1+10⁻³)): G₀ = 0.043476, s′* = 0.04133")

# =====================================================================================================================
say("== (N) Normas: qué tolera cada hipótesis en la dirección de paridad ν_c = g(1 + cλ) y en unidades XV")
rat1 = Th1 / Sh1; ratT = ThT / ShT
say(f"  Th₁/Sh₁ ∈ {show(rat1, 5)} (déficit de ν₀ = g(1+λ) en la media constante);  Th_𝒯/Sh_𝒯 ∈ {show(ratT, 5)}")
cstar = (ShT - Fs0 / 4) / (-ThT)
say(f"  H_½^𝒯(s′*) excluye exactamente c > c* = s′*·Sh_𝒯/|Th_𝒯| ∈ {show(cstar, 4)};  H_λ(s) excluye c > s (c* de T2 en ϑ = 1/2: 0,0017, coma flotante)")
say(f"  holgura absoluta permitida: H_½^𝒯 ≤ s′*·Sh_𝒯 ∈ {show(ShT - Fs0 / 4, 6)} XV en UN funcional;"
    f" H_λ(0,0017): ≤ 0,0017·S_m^g XV en cada uno de 32 tests (S₁^g ≈ 1)")

# =====================================================================================================================
say("== (Q) Q2.1: término central exacto, comprobación entera")
MQ = 200000
lam = np.ones(MQ + 1, dtype=np.int64); spf = list(range(MQ + 1))
for p in range(2, int(MQ ** 0.5) + 1):
    if spf[p] == p:
        for m in range(p * p, MQ + 1, p):
            if spf[m] == m: spf[m] = p
Om = [0] * (MQ + 1)
for m in range(2, MQ + 1): Om[m] = Om[m // spf[m]] + 1
lamL = [(-1) ** Om[m] for m in range(MQ + 1)]
As = [0] * (MQ + 1); Tot = [0] * (MQ + 1)
for e in range(1, MQ + 1):
    le = lamL[e]
    for m in range(e, MQ + 1, e):
        Tot[m] += le
        if e * e < m: As[m] += le
bad = 0
for m in range(1, MQ + 1):
    k = math.isqrt(m); sq = (k * k == m)
    cen = lamL[k] if sq else 0                      # término central C(m) = 1_□(m)·λ(√m)
    ok = (Tot[m] == (1 if sq else 0)) and (Tot[m] == (1 + lamL[m]) * As[m] + cen) \
        and ((1 + lamL[m]) * As[m] == (1 - lamL[k] if sq else 0)) \
        and ((1 + lamL[m]) * (As[m] + cen) == (1 + lamL[k] if sq else 0)) \
        and (Fr(1 + lamL[m]) * (As[m] + Fr(cen, 2)) == (1 if sq else 0))
    bad += not ok
say(f"  m ≤ {MQ}: Σ_(d|m) λ(d) = (1+λ(m))·A(m) + 1_□(m)·λ(√m); corte estricto → 1_□(1 − λ(√m)); no estricto → 1_□(1 + λ(√m));"
    f" simétrico → 1_□.  Fallos: {bad}")
assert bad == 0
say(f"  ejemplos: m = 4: (1+λ)A = {(1 + lamL[4]) * As[4]}; m = 9: {(1 + lamL[9]) * As[9]}; m = 16: {(1 + lamL[16]) * As[16]}; m = 36: {(1 + lamL[36]) * As[36]}")
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
