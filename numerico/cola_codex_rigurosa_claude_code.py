# -*- coding: utf-8 -*-
"""
Cota rigurosa afinada de la cola de capas altas de la reducción de Codex (Reduccion_23, (6)–(7)):
4·Σ_{k≥7 impar} ∫(H_f)₊ dμ_k ≤ 2(A + S* − D), con
  A_k = (2/(πk!))∫₀^∞ v F(v)^k dv   (mayorante de Fourier de ∫|H_f|dμ_k),
  S_k = ∫H_f dμ_k = (−1)^{(k−3)/2}(2/(πk!))∫₀^∞ v (2 arctan(1/v))^k dv  (EXACTO por capa, no la serie alternada acotada),
  D   = descuento por factor dominante (fórmula de Codex, evaluada aquí con intervalos).
Agente: Claude Code (claude-opus-5-5), 2026-12-20. Proyecto Goldbach — LUMINA (investigación privada).
Rigor: S_k por celdas con aritmética de intervalos (mpmath.iv); A_k por celdas con F decreciente, F evaluada en coma
flotante con margen relativo explícito (cota a priori de errores de redondeo en sumas de términos positivos) y cola de la
serie acotada; trozos [0, v₀] y [V₁, ∞) cerrados por fórmulas. [N] aparte: valor de la cola por Monte Carlo (ESTADO 45).
Uso: uv run --system-certs --no-project --with numpy --with mpmath python -I -u cola_codex_rigurosa_claude_code.py [salida]
"""
import sys, math, time
import numpy as np
from mpmath import iv
import mpmath
OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time(); iv.dps = 25
KS = list(range(7, 42, 2)); KMAX = KS[-1]
PI = iv.pi; BETA = 4 / PI

# ---------------------------------------------------------------- constantes C y δ' de la expansión de F en v pequeño
# F(v) ≤ C + β log(1/v) + δ' v² con C = (8/π) Σ log(2n)/(4n²−1), δ' = (4/π) Σ 1/(4n²(4n²−1))  (log(1+x) ≤ log x + 1/x)
NC = 20000
n = np.arange(1, NC + 1, dtype=np.float64)
sC = math.fsum(np.log(2 * n) / (4 * n * n - 1)); sD = math.fsum(1 / (4 * n * n * (4 * n * n - 1)))
# colas: Σ_{n>M} log(2n)/(4n²−1) ≤ ∫_M^∞ log(2t)/(4t²−1)·(4M²/(4M²−1))... cota simple: ≤ (log(2M)+1)/(3M)
M = NC
tailC_up = (math.log(2 * M) + 1) / (3 * M); tailD_up = 1 / (12 * M ** 3)
REL = 1e-12
C_lo = iv.mpf(8) / PI * iv.mpf(sC * (1 - REL)); C_hi = iv.mpf(8) / PI * iv.mpf((sC + tailC_up) * (1 + REL))
Dp_hi = iv.mpf(4) / PI * iv.mpf((sD + tailD_up) * (1 + REL))
say("== Constantes de la expansión en v pequeño")
say(f"  C ∈ [{float(C_lo.a):.8f}, {float(C_hi.b):.8f}] (Codex: 1,489 < C < 1,493);  δ′ ≤ {float(Dp_hi.b):.6f} (Codex: δ = 0,115)")

# ---------------------------------------------------------------- S_k exacto (intervalos)
def Sk(k, ncell=6000):
    # ∫₀^π y^k cos(y/2)/(2 sin³(y/2)) dy  por celdas con extensión por intervalos
    tot = iv.mpf(0)
    for i in range(ncell):
        a = PI * i / ncell; b = PI * (i + 1) / ncell
        Y = iv.mpf([a.a, b.b])
        if i == 0:
            # cerca de 0: y^k cos(y/2)/(2 sin³(y/2)) ≤ y^{k−3}·4·(1/(sinc)^3)… acotar por 4·y^{k−3}·(1/ (1 − y²/24))³
            yb = b.b
            fac = 1 / (1 - iv.mpf(yb) ** 2 / 24) ** 3
            tot += iv.mpf([0, (4 * iv.mpf(yb) ** (k - 2) / (k - 2) * fac).b])
            continue
        tot += (b - a) * (Y ** k * iv.cos(Y / 2) / (2 * iv.sin(Y / 2) ** 3))
    sgn = (-1) ** ((k - 3) // 2)
    return sgn * 2 / (PI * math.factorial(k)) * tot
t1 = time.time()
S = {k: Sk(k) for k in KS}
S3 = Sk(3)
say("== S_k = ∫H_f dμ_k exactos (intervalos)")
say(f"  control k = 3: {mpmath.nstr(S3.a, 10)} … {mpmath.nstr(S3.b, 10)} (4log2 − π²/6 = 1.1276546554)")
say("  " + "; ".join(f"k={k}: [{float(S[k].a):.6e}, {float(S[k].b):.6e}]" for k in KS[:6]))
Ssum = sum((S[k] for k in KS), iv.mpf(0))

# ---------------------------------------------------------------- A_k rigurosos
v0, V1 = 1e-6, 1e4
edges = np.exp(np.linspace(math.log(v0), math.log(V1), 4001))
NF = 4000
nn = np.arange(1, NF + 1, dtype=np.float64)
def F_up(v):
    s = math.fsum(np.log1p(4 * nn * nn / (v * v)) / (4 * nn * nn - 1))
    # cola n > NF: log(1+4n²/v²) ≤ 2 log(2n/v) + v²/(4n²) si 2n ≥ v; aquí v ≤ 1e4 < 2·NF
    tail = (2 * math.log(2 * NF) + 2 + 2 * abs(math.log(v)) + 1) / (3 * NF)
    return 4 / math.pi * (s + tail) * (1 + 1e-12)
Fe = np.array([F_up(v) for v in edges])
# F verdadera es decreciente (cada término lo es): en la celda [a,b], sup F = F(a) ≤ F_up(a). F_up no necesita ser monótona.
def A_up(k):
    # [0, v0]: ∫₀^{v0} v (a + β log(1/v))^k dv con a = C + δ′  ;  w = log(1/v): ∫_{w0}^∞ e^{−2w}(a + βw)^k dw
    a = C_hi + Dp_hi; w0 = iv.mpf(-math.log(v0))
    part0 = iv.mpf(0)
    for l in range(k + 1):
        # ∫_{w0}^∞ w^l e^{−2w} dw = e^{−2 w0} Σ_{i=0}^{l} l!/i! · w0^i / 2^{l−i+1}
        Il = iv.exp(-2 * w0) * sum((iv.mpf(math.factorial(l)) / math.factorial(i) * w0 ** i / iv.mpf(2) ** (l - i + 1) for i in range(l + 1)), iv.mpf(0))
        part0 += iv.mpf(math.comb(k, l)) * a ** (k - l) * BETA ** l * Il
    mid = 0.0
    for i in range(len(edges) - 1):
        a_, b_ = edges[i], edges[i + 1]
        mid += Fe[i] ** k * (b_ * b_ - a_ * a_) / 2
    mid *= (1 + 1e-9)
    part2 = iv.mpf(2) ** k * iv.mpf(V1) ** (2 - k) / (k - 2)
    return 2 / (PI * math.factorial(k)) * (part0 + iv.mpf([0, mid]) + part2)
A = {k: A_up(k) for k in KS}
Asum = sum((iv.mpf(A[k].b) for k in KS), iv.mpf(0))
# cola k > KMAX: A_k ≤ (1/π)(β/2)^k e^{2a/β} + 2^k/(π k!(k−2))  (expansión en [0,1] y 2/v en [1,∞))
a = C_hi + Dp_hi
tailA = sum(((1 / PI) * (BETA / 2) ** k * iv.exp(2 * a / BETA) + iv.mpf(2) ** k / (PI * math.factorial(k) * (k - 2)) for k in range(KMAX + 2, 400, 2)), iv.mpf(0))
A_total = Asum + tailA
S_total = Ssum + iv.mpf([-tailA.b, tailA.b])        # |S_k| ≤ A_k
say("== A_k rigurosos (cota superior)")
say("  " + "; ".join(f"k={k}: {float(A[k].b):.6f}" for k in KS[:6]) + f";  cola k > {KMAX}: ≤ {float(tailA.b):.2e}")
say(f"  A ≤ {float(A_total.b):.8f} (Codex: < 0,24344364);  S* = Σ S_k ∈ [{float(S_total.a):.8f}, {float(S_total.b):.8f}] (Codex: < 0,02174177)")

# ---------------------------------------------------------------- D (fórmula de Codex, evaluada con intervalos)
def Vj(j, b, Cc, beta):
    return sum((Cc ** (j - l) * beta ** l / (math.factorial(j - l) * iv.mpf(b) ** (l + 1)) for l in range(j + 1)), iv.mpf(0))
Cm = iv.mpf(C_lo.a)
Dlow = 4 * iv.e / (9 * PI ** 2) * sum((Vj(j, 2, Cm, BETA) - 2 * PI / 3 * Vj(j, 3, Cm, BETA) for j in range(6, 21, 2)), iv.mpf(0))
say(f"  D ≥ {float(Dlow.a):.8f} (fórmula de Codex con C₋ = cota inferior rigurosa de C; Codex: D > 0,05133682)")

# ---------------------------------------------------------------- resultado
B_codex = 0.42769714
B_new = 2 * (A_total + S_total - Dlow)
say("== Cota de la cola y consecuencia para (1)")
say(f"  4·Σ_(k≥7) ∫(H_f)₊ dμ_k ≤ 2(A + S* − D) ≤ {float(B_new.b):.8f}   (certificado de Codex: 0,42769714)")
say(f"  ⇒ liminf (G + C₂ + C₃)/M ≥ 4 − {float(B_new.b):.6f} = {4 - float(B_new.b):.6f}   (Codex: 3,572302)")
c3 = 4 * math.log(2) - math.pi ** 2 / 6
newc = 4 - float(B_new.b)
th = (2 + c3 - newc) / (2 - c3)
say(f"  objetivo (2) suficiente: C₂+C₃ ≤ {newc:.5f}·M;  tolerancia en ν_θ: θ ≥ {th:.4f} (c ≤ {-th:.3f}; antes 0,507)")
# [N] valor de la cola con Monte Carlo de ESTADO 45 para k = 7, 9 y la cota rigurosa (A_k + S_k)/2 para k ≥ 11
m7, m9 = 0.026615, 0.004706
rest = sum((A[k].b + S[k].b for k in KS if k >= 11), iv.mpf(0)) + 2 * tailA.b
estN = 4 * (m7 + m9) + 2 * float(rest.b)
say(f"  [N] cola con Monte Carlo (k = 7, 9) + 2(A_k + S_k) rigurosa para k ≥ 11: ≈ {estN:.4f} ⇒ (1) ≈ {4 - estN:.4f}")
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
