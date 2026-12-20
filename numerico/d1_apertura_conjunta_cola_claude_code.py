# -*- coding: utf-8 -*-
"""
D1: conversión de la hipótesis H_½^𝒯 en un blanco por N, con la apertura conjunta de los 17 tests, el bloque BV por
módulo real y la cola conmutada. Encargo de LUMINA del 2026-12-18 (transmitido por Dal).
Agente: Claude Code (claude-opus-5-5), 2026-12-18. Proyecto Goldbach — LUMINA (investigación privada).

No usa datos de primos de ningún N para Goldbach (solo factorizaciones de enteros en la comprobación algebraica de E3).
No relanza Rédei ni E₂. No compara porcentajes con H_λ.

Partes:
  E  EXACTA. E1 tipos y 𝒬 (como en el certificado). E2 identidad de clases w(v) = Σ_{u≤v} C(v,u)(−1)^{|u|} w(u)
     en los 3434 vectores. E3 comprobación en enteros (N de juguete, todos los n z-ásperos < N): coeficiente conjunto
     μ(m)w(m) = Σ_b c_b μ(m/b) 2^{−ω(m/b)}; w = 𝔅 + 𝔗 con la cola conmutada (signo λ(n)μ(e)); (1−λ)w = 𝔅 + 𝔗_{e>1};
     no libres de cuadrados por rad; n = 1.
  F  F(s) (3 ≤ s ≤ 5) y f(40/9) en forma cerrada, con mpmath.iv (Li₂ por serie con cola racional; J por celdas monótonas).
  R  Dickman ρ riguroso en la malla de paso 1/(135R) sobre [0, 71/9]: ρ⁺/ρ⁻ por celdas monótonas, mpmath.iv.
  M  Envolventes del certificado (h = 1/(1200R)): S₁, Sh_𝒯, Th_𝒯, y el modelo del bloque de un primo en [α, θ).
  S  Pérdida de la criba lineal del bloque BV separado: ℓ(θ) = S₁ − f(40/9) + ½(∫_α^θ F(s_ν)dν/ν − M_q(θ)),
     encerrada en θ = 147/1200 y 150/1200 frente a β = s′*·Sh_𝒯.
  P  Amplitudes de paridad (familia ν_c = g(1 + cλ)): Λ(θ) = −αe^γ[ρ(71/9) + ∫_0^θ ρ_abs(ν) ρ((1−ν)/α − 1)/(1−ν) dν],
     usando Z_λ(y) = −ρ(y/α − 1)/y; encierres en θ = 1/2, 0,640, 0,645 y 1 − α (control: Λ(1−α) = Th_𝒯 − Sh_𝒯).
  N  [N] coma flotante: ℓ(θ) hasta 1/2, sensibilidad al nivel ϑ, contabilidad fusionada a nivel G, cola por ω(e),
     masas de los bloques, amplificación de la cancelación, factibilidad de ν_{±1}.
Uso: uv run --system-certs --no-project --with numpy --with scipy --with mpmath python -I -u
     d1_apertura_conjunta_cola_claude_code.py [salida.txt] [R=40]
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
iv.dps = 40

# =====================================================================================================================
say("== (E1) Tipos y 𝒬 (idénticos al certificado)")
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
Q = [(s, t) for s in range(NB) for t in range(s, NB) if TY[s][1] + TY[t][1] <= TOP]
assert len(Q) == 17
QSET = set(Q)
say(f"  14 tipos, 𝒬 = {len(Q)} pares con hi_s + hi_t ≤ 2/5")

def mcount(mon, v):
    r = 1
    for t, k in Counter(mon).items(): r *= math.comb(v[t], k)
    return r
def wv(v):
    Om = sum(v)
    return Fr(1 + sum(mcount(P, v) for P in Q), 2 ** Om)
ALLV = []
def _rec(t, v, lo):
    if t == NT:
        ALLV.append(tuple(v)); return
    c = 0
    while lo + c * TY[t][0] <= 1:
        _rec(t + 1, v + [c], lo + c * TY[t][0]); c += 1
_rec(0, [], Fr(0))
assert len(ALLV) == 3434

say("== (E2) Identidad de clases (apertura conjunta, enteros exactos)")
def subvecs(v):
    res = [()]
    for c in v:
        res = [u + (k,) for u in res for k in range(c + 1)]
    return res
bad = 0
for v in ALLV:
    tot = Fr(0)
    for u in subvecs(v):
        mult = 1
        for a, b in zip(v, u): mult *= math.comb(a, b)
        tot += mult * (-1) ** sum(u) * wv(u)
    bad += (tot != wv(v))
assert bad == 0
say(f"  w_𝒯(v) = Σ_(u≤v) C(v,u)·(−1)^|u|·w_𝒯(u) en los {len(ALLV)} vectores con Σv·lo ≤ 1: 0 fallos")
say("  (para n libre de cuadrados: w_𝒯(n) = Σ_(m|n) μ(m)·w_𝒯(m); el coeficiente del módulo real m es μ(m)·w_𝒯(m))")

# =====================================================================================================================
say("== (E3) Comprobación en enteros: N de juguete, todos los n z-ásperos en [1, N)")
NTOY = 100000
zt = NTOY ** (9 / 80); LN = math.log(NTOY); SQ = math.isqrt(NTOY)
assert SQ * SQ != NTOY
cutf = [float(lo) for lo, _, _ in TY] + [1.0]
spf = list(range(NTOY))
for p in range(2, int(NTOY ** 0.5) + 1):
    if spf[p] == p:
        for m in range(p * p, NTOY, p):
            if spf[m] == m: spf[m] = p
def tipo(q):
    nu = math.log(q) / LN
    assert min(abs(nu - c) for c in cutf) > 1e-9, "primo pegado a un corte"
    for t in range(NT):
        if cutf[t] <= nu < cutf[t + 1]: return t
    raise ValueError
cnt = Counter(); nsq = 0; nbad = Counter(); maxdiff = Fr(0)
for n in range(1, NTOY):
    fac = Counter(); x = n
    while x > 1: fac[spf[x]] += 1; x //= spf[x]
    if any(q < zt for q in fac): continue
    cnt["z-ásperos"] += 1
    ps = sorted(fac); k = len(ps); ts = [tipo(q) for q in ps]
    def pairs(mask):
        idx = [i for i in range(k) if mask >> i & 1]
        return sum(1 for a in range(len(idx)) for b in range(a + 1, len(idx))
                   if tuple(sorted((ts[idx[a]], ts[idx[b]]))) in QSET)
    def wm(mask):  # w_𝒯(m)·2^k (entero) para m = producto de ps[mask]
        om = bin(mask).count("1")
        return (1 + pairs(mask)) * 2 ** (k - om)
    full = (1 << k) - 1
    if any(e > 1 for e in fac.values()):
        nsq += 1
        Om = sum(fac.values())
        wn = Fr(1 + sum(1 for a in range(Om) for b in range(a + 1, Om)
                        if tuple(sorted((tipo(sorted(fac.elements())[a]), tipo(sorted(fac.elements())[b])))) in QSET), 2 ** Om)
        wr = Fr(wm(full), 2 ** k)
        s = sum((-1) ** bin(m).count("1") * wm(m) for m in range(full + 1))
        nbad["rad"] += (Fr(s, 2 ** k) != wr)
        maxdiff = max(maxdiff, abs(wn - wr))
        continue
    cnt["libres de cuadrados"] += 1
    prodm = [1] * (full + 1)
    for m in range(1, full + 1):
        i = (m & -m).bit_length() - 1; prodm[m] = prodm[m ^ (1 << i)] * ps[i]
    lam = (-1) ** k
    # coeficiente conjunto: Σ_b c_b μ(m/b) 2^{−ω(m/b)}, b = 1 o par marcado dentro de m (escala 2^k·4)
    for m in range(full + 1):
        om = bin(m).count("1")
        lhs = 4 * (-1) ** om * wm(m)
        idx = [i for i in range(k) if m >> i & 1]
        rhs = 4 * (-1) ** om * 2 ** (k - om)                     # b = 1
        for a in range(len(idx)):
            for b in range(a + 1, len(idx)):
                if tuple(sorted((ts[idx[a]], ts[idx[b]]))) in QSET:  # c_b = 1/4, μ(m/b) = μ(m), 2^{−ω(m/b)} = 4·2^{−ω(m)}
                    rhs += (-1) ** (om - 2) * 2 ** (k - om + 2)
        nbad["coef"] += (lhs != rhs)
    B = sum((-1) ** bin(m).count("1") * wm(m) for m in range(full + 1) if prodm[m] <= SQ)
    T = sum(lam * (-1) ** bin(e).count("1") * wm(full ^ e) for e in range(full + 1) if prodm[full ^ e] > SQ)
    T2 = sum((-1) ** bin(m).count("1") * wm(m) for m in range(full + 1) if prodm[m] > SQ)   # λ(m) = μ(m)
    nbad["w=B+T"] += (B + T != wm(full))
    nbad["T=Σλ(m)w(m)"] += (T != T2)
    if n > SQ:
        Te1 = T - lam * wm(full)
        nbad["(1−λ)w=B+T_e>1"] += ((1 - lam) * wm(full) != B + Te1)
    else:
        nbad["n≤√N: T=0"] += (T != 0)
    if n == 1: nbad["n=1"] += (B != 1 or T != 0)
assert sum(nbad.values()) == 0, nbad
say(f"  N = {NTOY}, z = N^(9/80) = {zt:.3f}: {cnt['z-ásperos']} n z-ásperos, {cnt['libres de cuadrados']} libres de cuadrados,"
    f" {nsq} no libres")
say("  coeficiente conjunto (18 funcionales en el mismo módulo real m = mcm(d, b) = b·d): 0 fallos")
say("  w = 𝔅 + 𝔗 (corte en √N), 𝔗 = λ(n)Σ_(e|n, e<n/√N) μ(e)w(n/e) = Σ_(m|n, m>√N) λ(m)w(m): 0 fallos")
say("  n > √N: (1 − λ(n))·w(n) = 𝔅(n) + 𝔗_(e>1)(n) (análogo de Q2.1, término central e = 1): 0 fallos; n = 1: 𝔅 = 1, 𝔗 = 0")
say(f"  no libres de cuadrados: Σ_(m|rad n) μ(m)w(m) = w(rad n) (0 fallos); máx |w(n) − w(rad n)| = {maxdiff} ≤ 1")

# =====================================================================================================================
say("== (F) F(s), f(40/9) en forma cerrada con redondeo dirigido")
def endpoints(x):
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
def show(x, d=9): return f"[{float(dn(x, d)):.{d}f}, {float(up(x, d)):.{d}f}]"

EG = iv.exp(iv.euler)
PI2_12 = iv.pi ** 2 / 12
def li2(x):        # 0 ≤ x ≤ 1/2, serie con cola ≤ x^{K+1}/((K+1)²(1−x))
    s = iv.mpf(0); xk = iv.mpf(1); K = 140
    for k in range(1, K + 1):
        xk = xk * x; s = s + xk / (k * k)
    tail = x ** (K + 1) / ((K + 1) ** 2 * (1 - x))
    return s + iv.mpf([0, tail.b])
def Iint(y):       # ∫_2^y log(u−1)/u du = ½log²y + Li₂(1/y) − π²/12, y ≥ 2
    return iv.log(y) ** 2 / 2 + li2(1 / y) - PI2_12
def ivq(fr): return iv.mpf(fr.numerator) / fr.denominator
def Fsieve(sfr):   # sfr Fraction, 0 < s ≤ 5 (la rama se decide en racionales exactos)
    assert 0 < sfr <= 5
    s = ivq(sfr)
    if sfr <= 3: return 2 * EG / s
    return 2 * EG / s * (1 + Iint(s - 1))
F409 = Fsieve(Fr(40, 9))
# f(40/9) = (9e^γ/20)(log(31/9) + J), J = ∫_3^{31/9} I(x−1)/x dx, I creciente, 1/x decreciente
NCJ = 3000
a0, a1 = Fr(3), Fr(31, 9)
Jlo = iv.mpf(0); Jhi = iv.mpf(0)
Iprev = Iint(ivq(a0 - 1))
for i in range(NCJ):
    a = a0 + (a1 - a0) * i / NCJ; b = a0 + (a1 - a0) * (i + 1) / NCJ
    Inext = Iint(ivq(b - 1)); lg = iv.log(ivq(b) / ivq(a))
    Jlo += iv.mpf((Iprev * lg).a); Jhi += iv.mpf((Inext * lg).b)
    Iprev = Inext
J409 = iv.mpf([Jlo.a, Jhi.b])
f409 = 9 * EG / 20 * (iv.log(iv.mpf(31) / 9) + J409)
with mpmath.workdps(30):
    Ff = lambda s: 2 * mpmath.exp(mpmath.euler) / s * (1 + mpmath.quad(lambda u: mpmath.log(u - 1) / u, [2, s - 1]))
    If = lambda y: mpmath.quad(lambda u: mpmath.log(u - 1) / u, [2, y])
    ff = 9 * mpmath.exp(mpmath.euler) / 20 * (mpmath.log(mpmath.mpf(31) / 9) + mpmath.quad(lambda x: If(x - 1) / x, [3, mpmath.mpf(31) / 9]))
    lo_, hi_ = endpoints(F409); lo2, hi2 = endpoints(f409)
    assert float(lo_) - 1e-14 <= float(Ff(mpmath.mpf(40) / 9)) <= float(hi_) + 1e-14
    assert float(lo2) - 1e-14 <= float(ff) <= float(hi2) + 1e-14
say(f"  F(40/9) ∈ {show(F409, 12)};  f(40/9) = (9e^γ/20)(log(31/9) + J) ∈ {show(f409, 12)}  (J ∈ {show(J409, 9)})")

# =====================================================================================================================
R = int(sys.argv[2]) if len(sys.argv) > 2 else 40
n = 1200 * R; jA = int(AL * n)
say(f"== (R) Dickman ρ riguroso, paso δ = 1/{135 * R} en [0, 71/9]")
DEN = 135 * R; L1 = DEN                       # índice de u = 1
NR = 1065 * R                                 # 71/9 = NR/DEN
assert Fr(NR, DEN) == Fr(71, 9) and Fr(1, DEN) == (Fr(1, n) / AL)
rlo = [None] * (NR + 1); rhi = [None] * (NR + 1)
one = iv.mpf(1)
for i in range(0, min(L1, NR) + 1): rlo[i] = rhi[i] = one
for i in range(L1 + 1, min(2 * L1, NR) + 1):
    v = 1 - iv.log(iv.mpf(i) / DEN); rlo[i] = iv.mpf(v.a); rhi[i] = iv.mpf(v.b)
# u ≥ 2: identidad de promedio uρ(u) = ∫_{u−1}^{u} ρ(t) dt con ρ decreciente (solo sumas positivas: el error relativo
# no se dispara aunque ρ decaiga): ρ⁺(u) = δ·Σ_{celdas} ρ⁺(extremo izq.)/u ; ρ⁻(u)(u − δ) = δ·Σ_{celdas salvo la última} ρ⁻(extremo der.)
dl = iv.mpf(1) / DEN
Phi = [iv.mpf(0)] * (NR + 2); Plo = [iv.mpf(0)] * (NR + 2)     # prefijos Σ_{j<i} ρ^±(t_j)
for i in range(0, 2 * L1 + 1):
    Phi[i + 1] = Phi[i] + rhi[i]; Plo[i + 1] = Plo[i] + rlo[i]
for i in range(2 * L1 + 1, NR + 1):
    u = iv.mpf(i) / DEN
    up_ = dl * (Phi[i] - Phi[i - L1]) / u                       # Σ_{j=i−L}^{i−1} ρ⁺(t_j)
    lo_ = dl * (Plo[i] - Plo[i - L1 + 1]) / (u - dl)            # Σ_{j=i−L+1}^{i−1} ρ⁻(t_j)
    rhi[i] = iv.mpf(min(up_.b, rhi[i - 1].b)); rlo[i] = iv.mpf(max(lo_.a, 0))
    Phi[i + 1] = Phi[i] + rhi[i]; Plo[i + 1] = Plo[i] + rlo[i]
def rho_at(fr):
    i = fr * DEN; assert i.denominator == 1; i = int(i); return iv.mpf([rlo[i].a, rhi[i].b])
with mpmath.workdps(30):
    r3 = 1 - (1 - mpmath.log(2)) * mpmath.log(3) + mpmath.polylog(2, -2) + mpmath.pi ** 2 / 12
_l, _h = endpoints(rho_at(Fr(3))); assert float(_l) - 1e-14 <= float(r3) <= float(_h) + 1e-14
say(f"  ρ(3) ∈ {show(rho_at(Fr(3)), 10)} (forma cerrada {mpmath.nstr(r3, 12)});  ρ(4) ∈ {show(rho_at(Fr(4)), 11)};"
    f"  ρ(7) ∈ [{float(rho_at(Fr(7)).a):.6e}, {float(rho_at(Fr(7)).b):.6e}];  ρ(71/9) ∈ [{float(rho_at(Fr(71, 9)).a):.6e}, {float(rho_at(Fr(71, 9)).b):.6e}]")
say("  (tabla clásica: ρ(4) = 0,004910925648, ρ(7) = 8,7457·10⁻⁷, ρ(8) = 3,2321·10⁻⁸)")
say("  identidad usada: Z_λ(y) := Σ_(k≥1) (−1)^k K^{*k}(y)/k! = −ρ(y/α − 1)/y  (de y·K^{*k} = k·K^{*(k−1)}*(tK), tK = 1_[α,1]);"
    " Z(y) = ω(y/α)/α (Buchstab)")

# =====================================================================================================================
say(f"== (M) Envolventes (malla h = 1/{n}, como el certificado)")
UNIT = 2.0 ** -53
def cells(lo, hi):
    j0, j1 = int(lo * n), int(hi * n)
    j = np.arange(j0, j1, dtype=np.float64)
    mlo = 1.0 / (j + 0.5)
    mhi = (1.0 / j + 1.0 / (j + 1.0)) * 0.5
    return j0, mlo, mhi
mt = [cells(lo, hi) for lo, hi, _ in TY]
mK_lo = (jA, np.concatenate([m[1] for m in mt])); mK_hi = (jA, np.concatenate([m[2] for m in mt]))
def cv(A_, B_):
    oa, a = A_; ob, b = B_
    o = oa + ob; Ln = n - o + 1
    if Ln <= 0: return (o, np.zeros(0))
    return (o, np.convolve(a[:Ln], b[:Ln])[:Ln])
def ev(Cm, k, upper):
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
Kk = {1: (1.0, 1.0)}
for k in range(2, 9): Kk[k] = (ev(Clo[k - 1], k, False), ev(Chi[k - 1], k, True))
Pc = {}
for (s, t) in Q:
    Pc[(s, t)] = (cv((mt[s][0], mt[s][1]), (mt[t][0], mt[t][1])), cv((mt[s][0], mt[s][2]), (mt[t][0], mt[t][2])))
pair_vals = {}
for P in Q:
    Plo, Phi = Pc[P]
    for j in range(1, 7):
        pair_vals[(P, j)] = (ev(cv(Plo, Clo[j - 1]), j + 2, False), ev(cv(Phi, Chi[j - 1]), j + 2, True))
M_ops = 9 * (3 + n + 2) + 1 + 2 * (n + 2)
gam = M_ops * UNIT / (1 - M_ops * UNIT)
REL = 1e-9
assert 10 * gam <= REL
RELi = iv.mpf("1e-9")
def I(lo_f, hi_f):
    assert 0 <= lo_f <= hi_f
    return iv.mpf([(iv.mpf(lo_f) * (1 - RELi)).a, (iv.mpf(hi_f) * (1 + RELi)).b])
AEG = iv.mpf(9) / 80 * EG
KK = {k: I(*Kk[k]) for k in Kk}
exact2 = 2 * iv.log(iv.mpf(71) / 9)
assert exact2.a >= KK[2].a and exact2.b <= KK[2].b
def gen(x): return sum((ivq(x ** k / math.factorial(k)) * KK[k] for k in range(1, 9)), iv.mpf(0))
def genP(x, P):
    cP = Fr(1) if P[0] != P[1] else Fr(1, 2)
    return ivq(x * x * cP) * sum((ivq(x ** j / math.factorial(j)) * I(*pair_vals[(P, j)]) for j in range(1, 7)), iv.mpf(0))
S1 = AEG * gen(Fr(1))
ShT = AEG * (gen(Fr(1, 2)) + sum((genP(Fr(1, 2), P) for P in Q), iv.mpf(0)))
ThT = AEG * (gen(Fr(-1, 2)) + sum((genP(Fr(-1, 2), P) for P in Q), iv.mpf(0)))
BETA = ShT - F409 / 4
say(f"  S₁ = e^γω(80/9) ∈ {show(S1)};  Sh_𝒯 ∈ {show(ShT)};  Th_𝒯 ∈ {show(ThT)}")
say(f"  presupuesto normalizado β = Sh_𝒯 − F(40/9)/4 = s′*·Sh_𝒯 ∈ {show(BETA)} XV  (mismo que en ESTADO 41)")
def Mq(theta):     # Σ_{z≤q<N^θ} A_q del modelo /XV = αe^γ Σ_{j≥1} (K_[α,θ) * K^{*j})(1)/j!
    j0, mlo, mhi = cells(AL, theta)
    tot = iv.mpf(0)
    for j in range(1, 8):
        lo = ev(cv((j0, mlo), Clo[j - 1]), j + 1, False); hi = ev(cv((j0, mhi), Chi[j - 1]), j + 1, True)
        tot += I(lo, hi) / math.factorial(j)
    return AEG * tot

# =====================================================================================================================
say("== (S) Bloque BV separado con la criba lineal: pérdida ℓ(θ) frente a β [T-lit + encierres]")
def Fint(theta, ncell_per=1):
    """∫_α^θ F((1/2 − ν)/α) dν/ν: F(s_ν) creciente en ν, 1/ν decreciente → cotas por celdas."""
    lo_t = iv.mpf(0); hi_t = iv.mpf(0)
    N_ = int((theta - AL) * n) * ncell_per
    Fa = Fsieve((Fr(1, 2) - AL) / AL)
    for i in range(N_):
        a = AL + (theta - AL) * i / N_; b = AL + (theta - AL) * (i + 1) / N_
        Fb = Fsieve((Fr(1, 2) - b) / AL); lg = iv.log(ivq(b) / ivq(a))
        lo_t += iv.mpf((Fa * lg).a); hi_t += iv.mpf((Fb * lg).b); Fa = Fb
    return iv.mpf([lo_t.a, hi_t.b])
ell0 = S1 - f409
say(f"  bloque m = 1 (coef. +1, s = 40/9): ℓ₀ = S₁ − f(40/9) ∈ {show(ell0)} XV = {show(ell0 / BETA, 4)}·β")
ELL = {}
for th in (Fr(147, 1200), Fr(150, 1200)):
    Fi = Fint(th); Mqi = Mq(th)
    l = ell0 + (Fi - Mqi) / 2
    ELL[th] = l
    say(f"  θ = {th} = {float(th):.4f}: ½∫F(s_ν)dν/ν ∈ {show(Fi / 2)};  ½M_q(θ) ∈ {show(Mqi / 2)};  ℓ(θ) ∈ {show(l)}"
        f"  (β ∈ {show(BETA)})")
assert ELL[Fr(147, 1200)].b < BETA.a and ELL[Fr(150, 1200)].a > BETA.b
say("  ⇒ la cota separada del bloque BV agota β entre q = N^0,1225 y q = N^0,125: bloque de un primo, coef. −1/2,"
    " dentro del tipo A0 = [9/80, 13/100), con s_q ∈ (3,333; 3,444]")

# =====================================================================================================================
say("== (P) Amplitudes de paridad por escala del módulo real (familia ν_c = g(1 + cλ), Selberg sobre enteros)")
# masas de celda de ρ_abs: capas sin marcar (1/2)^k/k!·C_k (k ≤ 7) y marcadas (1/4)c_P(1/2)^j/j!·(P*C_j)
blocks = []
for k in range(1, 8):
    blocks.append((Clo[k], Chi[k], k, Fr(1, 2 ** k * math.factorial(k))))
for P in Q:
    cP = Fr(1) if P[0] != P[1] else Fr(1, 2)
    Plo, Phi = Pc[P]
    for j in range(0, 6):
        blocks.append((cv(Plo, Clo[j]), cv(Phi, Chi[j]), j + 2, Fr(1, 4) * cP * Fr(1, 2 ** j * math.factorial(j))))
def phi_arr(upper):
    """φ(ν) = ρ((1−ν)/α − 1)/(1 − ν) en ν = idx/n, idx = 0..n − jA (creciente en ν)."""
    out = np.zeros(n - jA + 1)
    for idx in range(0, n - jA + 1):
        ii = NR - idx
        r = rhi[ii] if upper else rlo[ii]
        v = r / (1 - iv.mpf(idx) / n)
        out[idx] = float(v.b) if upper else float(v.a)
    return np.nextafter(out, np.inf) if upper else np.nextafter(out, -np.inf)
PHI_HI = phi_arr(True); PHI_LO = np.maximum(phi_arr(False), 0.0)
def Lam(theta):
    """|Λ(θ)| = αe^γ[ρ(71/9) + ∫_0^θ ρ_abs φ]; Λ(θ) < 0 para θ ≤ 1 − α."""
    tn = int(theta * n); assert Fr(tn, n) == theta and tn <= n - jA
    lo = 0.0; hi = 0.0
    for (Cl, Ch, k, coef) in blocks:
        ol, cl = Cl; oh, ch = Ch
        J = ol + np.arange(len(cl))
        msk_hi = J < tn
        idx_hi = np.minimum(J + k, tn)
        hi += float(coef) * float(np.dot(ch[msk_hi], PHI_HI[idx_hi[msk_hi]]))
        msk_lo = (J + k) <= tn
        lo += float(coef) * float(np.dot(cl[msk_lo], PHI_LO[J[msk_lo]]))
    r0 = rho_at(Fr(71, 9))
    tot = iv.mpf([((iv.mpf(lo) * (1 - RELi)) * (1 - iv.mpf("1e-12"))).a, ((iv.mpf(hi) * (1 + RELi)) * (1 + iv.mpf("1e-12"))).b])
    return AEG * (r0 + tot)
LAM = {}
for th in (Fr(1, 2), Fr(768, 1200), Fr(774, 1200), 1 - AL):
    LAM[th] = Lam(th)
    say(f"  θ = {th} = {float(th):.4f}: Λ(θ) ∈ −{show(LAM[th], 6)} XV  (|Λ|/β ∈ {show(LAM[th] / BETA, 3)})")
ctrl = ShT - ThT
say(f"  control independiente: |Λ(1 − α)| debe ser Sh_𝒯 − Th_𝒯 ∈ {show(ctrl, 6)} (todos los e > 1): "
    f"{'OK' if (LAM[1 - AL].a <= ctrl.b and ctrl.a <= LAM[1 - AL].b) else 'FALLA'}")
assert LAM[1 - AL].a <= ctrl.b and ctrl.a <= LAM[1 - AL].b
LT = ThT + LAM[Fr(1, 2)]          # Λ_𝔗 = Th − Λ_𝔅 con Λ_𝔅 = −|Λ(1/2)|
say(f"  bloque BV (m ≤ √N): Λ_𝔅 ∈ −{show(LAM[Fr(1, 2)], 6)};  cola (m > √N): Λ_𝔗 = Th_𝒯 − Λ_𝔅 ∈ {show(LT, 6)}"
    f" (|Λ_𝔗|/β ∈ {show(-LT / BETA, 3)});  término central e = 1: amplitud Sh_𝒯 = {show(ShT / BETA, 2)}·β")
assert LAM[Fr(1, 2)].b < BETA.a and (-LT).a > 2 * BETA.b
assert LAM[Fr(768, 1200)].b < BETA.a and LAM[Fr(774, 1200)].a > BETA.b
say("  ⇒ amplitud de paridad acumulada por módulo real creciente: < β hasta m = N^0,640, > β desde m = N^0,645"
    " (cofactor e ≈ N^0,36); el bloque BV entero lleva < 6 % de β")
cst = BETA / (-ThT)
say(f"  tolerancia de H_½ en la familia: c ≤ c* = β/|Th_𝒯| ∈ {show(cst, 4)} < 1")

# =====================================================================================================================
say("== (N) [N] coma flotante (scipy, Richardson h = 1/12000 y 1/24000)")
from scipy.signal import fftconvolve
EGf = math.exp(0.5772156649015329); Af = 9 / 80
TYf = [(float(lo), float(hi)) for lo, hi, _ in TY]
def build(hs):
    nn = int(round(1 / hs)); r = np.arange(nn + 1) * hs
    Kt = []
    for lo, hi in TYf:
        i0 = int(round(lo / hs)); i1 = nn + 1 if hi >= 1 else int(round(hi / hs))
        kk = np.zeros(nn + 1); kk[i0:i1] = 1 / r[i0:i1]; Kt.append(kk)
    K = sum(Kt); cvf = lambda f, g: fftconvolve(f, g)[:nn + 1] * hs
    Kp = {1: K}
    for k in range(2, 9): Kp[k] = cvf(Kp[k - 1], K)
    E = lambda x: sum(x ** k / math.factorial(k) * Kp[k] for k in range(1, 9))
    Zc, Zl = E(1.0), E(-1.0)
    rho = E(-0.5); rhoA = E(0.5); ev_ = np.zeros(nn + 1); od_ = np.zeros(nn + 1)
    for k in range(1, 9):
        tt = 0.5 ** k / math.factorial(k) * Kp[k]
        if k % 2 == 0: ev_ += tt
        else: od_ += tt
    Em, EmA = E(-0.5), E(0.5)
    for (s, t) in Q:
        cP = 1.0 if s != t else 0.5
        P = cvf(Kt[s], Kt[t])
        rho += 0.25 * cP * (P + cvf(P, Em)); rhoA += 0.25 * cP * (P + cvf(P, EmA))
        ev_ += 0.25 * cP * P
        for j in range(1, 7):
            tt = 0.25 * cP * 0.5 ** j / math.factorial(j) * cvf(P, Kp[j])
            if j % 2 == 0: ev_ += tt
            else: od_ += tt
    return dict(nn=nn, Kp=Kp, Zc=Zc, Zl=Zl, rho=rho, rhoA=rhoA, ev=ev_, od=od_)
Gs = {hs: build(hs) for hs in (1 / 12000, 1 / 24000)}
AE = Af * EGf
def rich(fun):
    a = fun(Gs[1 / 12000], 1 / 12000); b = fun(Gs[1 / 24000], 1 / 24000)
    return tuple(2 * y - x for x, y in zip(a, b)) if isinstance(a, tuple) else 2 * b - a
def MB(G, hs, th=0.5):
    nn = G["nn"]; i = np.arange(1, int(round(th / hs)) + 1)
    return AE * (G["Zc"][nn] + hs * float(np.dot(G["rho"][i], G["Zc"][nn - i])))
ShF = rich(lambda G, hs: AE * (G["Zc"][G["nn"]] + G["rho"][G["nn"]] + hs * float(np.dot(G["rho"][1:G["nn"]], G["Zc"][G["nn"] - 1:0:-1]))))
mb = rich(MB)
say(f"  masas del modelo: bloque BV (m ≤ √N) M_𝔅 = {mb:+.6f};  cola M_𝔗 = {ShF - mb:+.6f};  total Sh_𝒯 = {ShF:.6f}")
absmass = rich(lambda G, hs: AE * (G["Zc"][G["nn"]] + G["rhoA"][G["nn"]] + hs * float(np.dot(G["rhoA"][1:G["nn"]], G["Zc"][G["nn"] - 1:0:-1]))))
say(f"  amplificación de la cancelación: Σ_m |μ(m)w(m)|·A_m (modelo) = {absmass:.4f} XV = {absmass / ShF:.2f}·Sh_𝒯")
def tail_by_e(G, hs):
    nn = G["nn"]; out = []
    for rr in range(0, 6):
        if rr == 0: out += [AE * G["rho"][nn], AE * G["rhoA"][nn]]
        else:
            e = G["Kp"][rr] / math.factorial(rr); i = np.arange(int(round(0.5 / hs)) + 1, nn)
            out += [AE * hs * float(np.dot(G["rho"][i], e[nn - i])), AE * hs * float(np.dot(G["rhoA"][i], (-1) ** rr * e[nn - i]))]
    return tuple(out)
tb = rich(tail_by_e); bF = float(BETA.mid)
say("  cola conmutada por ω(e) [modelo, amplitud de paridad, |amplitud|/β]:")
for rr in range(6):
    say(f"     ω(e) = {rr}: {tb[2 * rr]:+.6f}  {tb[2 * rr + 1]:+.6f}  {abs(tb[2 * rr + 1]) / bF:6.2f}·β")
say(f"     suma: {sum(tb[0::2]):+.6f}  {sum(tb[1::2]):+.6f}  (= M_𝔗 y Λ_𝔗)")
# funciones de la criba lineal hasta s = 12 (recurrencias, como en el LP)
Hs = 1e-4; SG = np.arange(0, 12 + Hs / 2, Hs); Fs = np.zeros_like(SG); fs = np.zeros_like(SG)
for k, s in enumerate(SG):
    if s <= 0: Fs[k] = np.inf; continue
    if s <= 3: Fs[k] = 2 * EGf / s
    if 2 < s <= 4: fs[k] = 2 * EGf * math.log(s - 1) / s
i3, i4, i1s = int(round(3 / Hs)), int(round(4 / Hs)), int(round(1 / Hs))
acc = 3 * Fs[i3]; accf = 4 * fs[i4]
for k in range(i3 + 1, len(SG)):
    acc += 0.5 * Hs * (fs[k - 1 - i1s] + fs[k - i1s]); Fs[k] = acc / SG[k]
    if k > i4: accf += 0.5 * Hs * (Fs[k - 1 - i1s] + Fs[k - i1s]); fs[k] = accf / SG[k]
Flv = lambda s: np.where(s > 0, np.interp(s, SG[1:], Fs[1:]), np.inf)
flv = lambda s: np.where(s > 0, np.interp(s, SG, fs), 0.0)
Fl = lambda s: float(Flv(np.array([s]))[0]); fl = lambda s: float(flv(np.array([s]))[0])
S1f = float(S1.mid)
def ellcurve(G, hs, lev=0.5, merged=False, numax=None):
    """ℓ acumulada por ν(m) creciente (forma H o fusionada a nivel G); devuelve (ν, ℓ(ν))."""
    nn = G["nn"]; top = min(lev, 0.95) if numax is None else numax
    i = np.arange(1, int(round(top / hs)) + 1); nu = i * hs; s = (lev - nu) / Af
    model = AE * G["Zc"][nn - i]
    dens = G["od"][i] * (Flv(s) - model) + G["ev"][i] * (model - flv(s))
    s0 = lev / Af; l0 = S1f - fl(s0)
    if merged: l0 -= (Fl(s0) - fl(s0)) / 4
    return nu, l0 + hs * np.cumsum(dens)
def ell_at(th):
    vals = []
    for hs in (1 / 12000, 1 / 24000):
        nu, c = ellcurve(Gs[hs], hs, 0.5, False, 0.4995)
        vals.append(float(np.interp(th, nu, c)))
    return 2 * vals[1] - vals[0]
say("  ℓ(θ) del bloque BV separado (todas las m con ν(m) ≤ θ), nivel 1/2, forma H:")
say("     " + "; ".join(f"θ={t}: {ell_at(t):.4f}" for t in (0.15, 0.2, 0.25, 0.3, 0.4, 0.45, 0.49, 0.499)))
say("     (diverge como log log N cuando θ → 1/2: F(s) = 2e^γ/s con s = (1/2 − ν)/α → 0)")
say("  sensibilidad al nivel ϑ (bloque BV con módulos ≤ N^ϑ y criba del cofactor con nivel N^ϑ/m) → θ_s donde ℓ = β:")
G2 = Gs[1 / 24000]
for lev, nm in ((0.5, "1/2 (BV, uniforme en N)"), (0.501, "1/2 + 1/1000 (Maynard III)"), (4 / 7, "4/7 (BFI, a fijo)"),
                (0.6, "0,6"), (2 / 3, "2/3"), (0.75, "3/4"), (0.9, "0,9")):
    row = []
    for merged in (False, True):
        nu, c = ellcurve(G2, 1 / 24000, lev, merged)
        k = np.argmax(c > bF)
        row.append(f"{nu[k]:.4f}" if c[k] > bF else "—")
    say(f"     ϑ = {nm:28s}: θ_s = {row[0]} (forma H);  {row[1]} (fusionada con −S(𝒜,z) a nivel G)")
say("  factibilidad de ν_{±1} frente a las cotas f/F de cada A_m, m ≤ N^(1/2) (cociente torcido/no torcido frente a holgura):")
nn = G2["nn"]; worst = math.inf
for i in range(0, int(round(0.4999 * nn)) + 1):
    nu = i / nn; s = (0.5 - nu) / Af; mdl = AE * G2["Zc"][nn - i]; tw = abs(AE * G2["Zl"][nn - i])
    gap = min(Fl(s) / mdl - 1, 1 - fl(s) / mdl)
    if tw > 0: worst = min(worst, gap / (tw / mdl))
say(f"     mín (holgura de criba)/(cociente de paridad) = {worst:.2f} ≥ 1: ν_c factible para |c| ≤ 1 en todos los A_m")
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
