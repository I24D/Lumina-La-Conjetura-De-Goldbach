# -*- coding: utf-8 -*-
"""
Auditoría independiente de las reducciones de Codex (rama codex/goldbach-reducciones-2026-12-20, commit 1a11ad4):
álgebra de H_f, integrales de referencia, constantes del certificado de la cola, cola k ≥ 7 por Monte Carlo, y
tolerancias de los cuatro objetivos en la escala común de paridad (familia ν_θ de Dualidad.md; nuestra c = −θ).
Agente: Claude Code (claude-opus-5-5), 2026-12-20. Proyecto Goldbach — LUMINA (investigación privada).
Pre-registro: notas/PREREG_20261220_auditoria_codex_reducciones_claude_code.md (sha256 ad3d37b1…).
No ejecuta código de Codex. Sin datos de primos. [T] en lo exacto (Fraction), [N] en lo numérico.
Uso: uv run --system-certs --no-project --with numpy --with mpmath --with scipy python -I -u
     auditoria_codex_reducciones_claude_code.py [salida.txt]
"""
import sys, math, time, itertools, random
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time(); mp.mp.dps = 30; rng = random.Random(20261220)

# ------------------------------------------------------------------ 1. álgebra exacta de H_f
say("== (1) Álgebra de H_f, f(t) = (1 − 2t)₊², en fracciones exactas")
def f(s): return (1 - 2 * s) ** 2 if s < Fr(1, 2) else Fr(0)
def Hf(x):
    tot = Fr(0)
    for r in range(len(x) + 1):
        for S in itertools.combinations(range(len(x)), r):
            tot += (-1) ** r * f(sum((x[i] for i in S), Fr(0)))
    return tot
def g(u): return u * abs(u)
def Hodd(x):   # ½ Σ_S (−1)^{|S|} g(1 − 2 s_S)  (forma por complementos, k impar)
    tot = Fr(0)
    for r in range(len(x) + 1):
        for S in itertools.combinations(range(len(x)), r):
            tot += (-1) ** r * g(1 - 2 * sum((x[i] for i in S), Fr(0)))
    return tot / 2
def perfil(k, den=997):
    cortes = sorted(rng.sample(range(1, den), k - 1))
    pts = [0] + cortes + [den]
    return [Fr(pts[i + 1] - pts[i], den) for i in range(k)]
fallos = {"k1": 0, "k2": 0, "k3": 0, "par0": 0, "k5": 0, "impar": 0}
signos7 = set(); n_k5 = 0
for _ in range(400):
    x = perfil(1); fallos["k1"] += Hf(x) != 1
    x = perfil(2); fallos["k2"] += Hf(x) != 4 * x[0] * x[1]
    x = sorted(perfil(3)); a, b, c = x
    w3 = 8 * a * b if c >= Fr(1, 2) else 2 - 4 * (a * a + b * b + c * c)
    fallos["k3"] += Hf(x) != w3
    for k in (4, 6): fallos["par0"] += Hf(perfil(k)) != 0
    x = perfil(5); h5 = Hf(x); n_k5 += 1; fallos["k5"] += h5 > 0
    for k in (3, 5, 7):
        x = perfil(k); fallos["impar"] += Hf(x) != Hodd(x)
    x = perfil(7); h7 = Hf(x); signos7.add((h7 > 0) - (h7 < 0))
# k = 5 también en perfiles con un factor grande y en la diagonal
for x in ([Fr(1, 5)] * 5, [Fr(1, 10)] * 4 + [Fr(6, 10)], [Fr(1, 20), Fr(1, 20), Fr(3, 10), Fr(3, 10), Fr(3, 10)]):
    fallos["k5"] += Hf(x) > 0
say(f"  k=1 → 1; k=2 → 4xy; k=3 → fórmula de Reduccion_23 §1; k par ∈ {{4,6}} → 0; k=5 → ≤ 0;"
    f" k impar → ½Σ(−1)^|S| g(1−2s), g(u)=u|u|: fallos {fallos} ({n_k5} perfiles k=5)")
say(f"  k = 7: signos observados {sorted(signos7)} (ambos signos: {set([-1, 1]) <= signos7})")
say("  Prueba de 'k par ⇒ 0' [T]: s_{S^c} = 1 − s_S y (−1)^{|S^c|} = (−1)^{|S|} para k par ⇒ H = ½Σ(−1)^|S|(1−2s_S)²,"
    " diferencia de orden k de un polinomio de grado 2 ⇒ 0 si k ≥ 3. Para k impar el mismo emparejamiento da la forma con g.")
assert all(v == 0 for v in fallos.values()) and {-1, 1} <= signos7

# ------------------------------------------------------------------ 2. integrales de referencia
say("== (2) Integrales de referencia")
c3 = 4 * mp.log(2) - mp.pi ** 2 / 6
def w3f(x, y):
    z = 1 - x - y
    a, b, c = sorted((x, y, z))
    return 8 * a * b if c >= 0.5 else 2 - 4 * (a * a + b * b + c * c)
I3 = mp.quad(lambda x: mp.quad(lambda y: w3f(x, y) / (6 * x * y * (1 - x - y)), [0, (1 - x) / 2, 1 - x]), [0, 0.25, 0.5, 1])
say(f"  ∫w₂dμ₂ = ∫4x(1−x)/(2x(1−x))dx = 2 (exacto);  ∫w₃dμ₃ (cuadratura) = {mp.nstr(I3, 12)};  4log2 − π²/6 = {mp.nstr(c3, 12)}")
assert abs(I3 - c3) < 1e-6
def hpoly(t): return Fr(3, 4) * (1 - 4 * t) ** 2 + Fr(1, 4) * (1 - 4 * t) ** 3
# integrales exactas sobre [0, 1/4] de polinomios en t (h' y h'' polinomiales allí, nulos después)
import numpy.polynomial.polynomial as P
hc = np.array([Fr(1), Fr(0), Fr(0), Fr(0)], dtype=object)
# h(t) = 3/4 (1−4t)² + 1/4 (1−4t)³ = 1 − 9t + 24t² − 16t³ … se comprueba en puntos
coef = [Fr(1), Fr(-9), Fr(24), Fr(-16)]
for t in (Fr(0), Fr(1, 8), Fr(1, 5)): assert sum(c * t ** i for i, c in enumerate(coef)) == hpoly(t)
d1 = [i * coef[i] for i in range(1, 4)]                 # h'
d2 = [i * d1[i] for i in range(1, 3)]                   # h''
def integra(poly, a, b): return sum(c * (b ** (i + 1) - a ** (i + 1)) / (i + 1) for i, c in enumerate(poly))
def mult(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i + j] += a * b
    return r
Tex = integra(mult(d1, d1), Fr(0), Fr(1, 4))
Pex = integra(mult(mult([Fr(0), Fr(1)], [Fr(1), Fr(-1)]), mult(d2, d2)), Fr(0), Fr(1, 4))
say(f"  T = ∫h′² = {Tex} = {float(Tex)};  P* = ∫t(1−t)h″² = {Pex} = {float(Pex)}  (Codex: 5,7 y 28,2)")
assert Tex == Fr(57, 10) and Pex == Fr(141, 5)

# ------------------------------------------------------------------ 3. constantes del certificado
say("== (3) Constantes de la cola (Reduccion_23 §§3–4), calculadas de forma independiente")
def Fser(v, N=4000):
    s = mp.fsum(mp.log(1 + 4 * n * n / (v * v)) / (4 * n * n - 1) for n in range(1, N + 1))
    tail = mp.quad(lambda t: 4 * t * t / (v * v * (4 * t * t - 1)) * 0 + mp.log(1 + 4 * t * t / (v * v)) / (4 * t * t - 1), [N + 0.5, mp.inf])
    return 4 / mp.pi * (s + tail)
for v in (mp.mpf("0.3"), mp.mpf(1), mp.mpf(4)):
    direct = mp.quad(lambda y: mp.exp(-v * y) * 2 * abs(mp.sin(y)) / y, mp.linspace(0, 60 / v + 40 * mp.pi, 400))
    say(f"  F({mp.nstr(v, 2)}): serie {mp.nstr(Fser(v), 10)}  integral directa {mp.nstr(direct, 10)}")
mp.mp.dps = 20
Fcache = {}
def Fv(v):
    key = mp.nstr(v, 15)
    if key not in Fcache: Fcache[key] = Fser(v, 1500)
    return Fcache[key]
nodes = [mp.mpf(0)] + [mp.mpf(10) ** e for e in np.arange(-8, 3.01, 0.25)] + [mp.inf]
def Ak(k):
    return 2 / (mp.pi * mp.factorial(k)) * mp.quad(lambda v: v * Fv(v) ** k, nodes)
def Sk(k):   # ∫ H_f dμ_k (firmado), k impar ≥ 3
    return (-1) ** ((k - 3) // 2) * 2 / (mp.pi * mp.factorial(k)) * mp.quad(lambda v: v * (2 * mp.atan(1 / v)) ** k, [0, 1, mp.inf])
say(f"  control: ∫H_f dμ₃ por la fórmula firmada = {mp.nstr(Sk(3), 12)} (debe ser 4log2 − π²/6 = {mp.nstr(c3, 12)})")
Avals = {k: Ak(k) for k in range(7, 22, 2)}
A = mp.fsum(Avals.values())
Sstar = mp.fsum(Sk(k) for k in range(7, 41, 2))
say("  A_k: " + "; ".join(f"k={k}: {mp.nstr(Avals[k], 6)}" for k in Avals))
say(f"  A = Σ_(k≥7 impar) A_k ≈ {mp.nstr(A, 10)} (Codex: A < 0,24344364);  S* = Σ ∫H_f dμ_k ≈ {mp.nstr(Sstar, 10)} (Codex: S* < 0,02174177)")

# ------------------------------------------------------------------ 4. cola k ≥ 7 por Monte Carlo
say("== (4) 4·Σ_(k≥7 impar) ∫(H_f)₊ dμ_k por Monte Carlo (Dirichlet(β) como propuesta) [N]")
nprng = np.random.default_rng(20261220)
def Hf_np(X):
    k = X.shape[1]; tot = np.zeros(X.shape[0])
    for r in range(k + 1):
        for S in itertools.combinations(range(k), r):
            s = X[:, list(S)].sum(axis=1) if S else np.zeros(X.shape[0])
            tot += (-1) ** r * np.where(s < 0.5, (1 - 2 * s) ** 2, 0.0)
    return tot
def mc_pos(k, n, beta=0.5, fun=None):
    X = nprng.dirichlet([beta] * k, size=n)
    X = np.clip(X, 1e-300, None)
    w = math.exp(k * math.lgamma(beta) - math.lgamma(k * beta) - math.lgamma(k + 1)) * np.prod(X, axis=1) ** (-beta)
    val = (fun(X) if fun else np.maximum(Hf_np(X), 0)) * w
    return val.mean(), val.std() / math.sqrt(n)
m7, e7 = mc_pos(7, 400000); m9, e9 = mc_pos(9, 60000)
resto = 4 * mp.fsum(Avals[k] for k in Avals if k >= 11)
cola = 4 * (m7 + m9) + float(resto)
say(f"  ∫(H_f)₊dμ₇ ≈ {m7:.6f} ± {e7:.6f};  ∫(H_f)₊dμ₉ ≈ {m9:.6f} ± {e9:.6f};  4·Σ_(k≥11) A_k ≤ {float(resto):.2e}")
say(f"  4·Σ_(k≥7) ∫(H_f)₊ ≈ {cola:.5f} (± {4 * (e7 + e9):.5f}), frente al certificado de Codex 0,42769714")
say(f"  ⇒ la cota inferior de (1) con el valor real de la cola sería ≈ 4 − {cola:.4f} = {4 - cola:.4f} (Codex: 3,572302)")

# ------------------------------------------------------------------ 5. escala común de paridad
say("== (5) Tolerancia de los cuatro objetivos en la familia ν_θ (c = −θ)")
def Dfun(X):
    k = X.shape[1]; tot = np.zeros(X.shape[0])
    for r in range(k + 1):
        for S in itertools.combinations(range(k), r):
            s = X[:, list(S)].sum(axis=1) if S else np.zeros(X.shape[0])
            u = np.clip(1 - 4 * s, 0, None)
            tot += (-1) ** r * (0.75 * u ** 2 + 0.25 * u ** 3)
    return tot ** 2
def hfun(t): return 0.75 * max(1 - 4 * t, 0) ** 2 + 0.25 * max(1 - 4 * t, 0) ** 3
E2 = mp.quad(lambda x: (1 - hfun(x) - hfun(1 - x) + 0) ** 2 / (2 * x * (1 - x)), [0, 0.25, 0.75, 1])
E = {2: float(E2)}
for k, n in ((3, 400000), (4, 300000), (5, 200000)):
    m, e = mc_pos(k, n, beta=0.6, fun=Dfun); E[k] = m
    say(f"  E_{k} = ∫D dμ_{k} ≈ {m:.5f} ± {e:.5f}")
say(f"  E_2 = {mp.nstr(E2, 8)} (Codex: (2,2529; 2,253))")
a_ = E[2] + E[4]; b_ = E[3] + E[5]; c3f = float(c3)
# (2): C2 + C3 = 2(1−θ) + c3(1+θ)
th2 = (2 + c3f - 3.57) / (2 - c3f)
# H-A: D55 = (a+b)² + θ(a−b)²
refA = (a_ + b_) ** 2; slA = (a_ - b_) ** 2; thA = (21.10 - refA) / slA
# H-B: Σ W_i E_j (1 + θ(−1)^{i+j}), W2 = 2, W3 = c3; pares (2,2..5), (3,2..4)
pares = [(2, j) for j in (2, 3, 4, 5)] + [(3, j) for j in (2, 3, 4)]
Wn = {2: 2.0, 3: c3f}
refB = sum(Wn[i] * E[j] for i, j in pares); slB = sum(Wn[i] * E[j] * (-1) ** (i + j) for i, j in pares)
thB = (14.27 - refB) / slB
say(f"  (2) C₂+C₃ ≤ 3,57: C₂+C₃(θ) = {2 + c3f:.5f} − {2 - c3f:.5f}·θ ⇒ hace falta θ ≥ {th2:.4f}, es decir c ≤ {-th2:.3f}")
say(f"  H-A D₅₅ ≥ 21,10: D₅₅(θ) ≈ {refA:.3f} + {slA:.3f}·θ ⇒ θ ≥ {thA:.4f}, c ≤ {-thA:.3f}  (con k ≤ 5, sin el corte η)")
say(f"  H-B D₂₃,₇ ≥ 14,27: D₂₃,₇(θ) ≈ {refB:.3f} + {slB:.3f}·θ ⇒ θ ≥ {thB:.4f}, c ≤ {-thB:.3f}")
say(f"  E⁺(N) ≤ 0,44M: es la parte de arcos menores del margen de (2) (Casi_todos_23); en la familia la misma tolerancia que (2) [P]")
say("  Referencias en la misma escala (ESTADO 41–43): T1 c ≤ 0,0066; T1′ con niveles de Lichtman c ≤ 0,070; H_½ c ≤ 0,36")
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
