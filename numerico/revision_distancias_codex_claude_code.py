# Procedencia: Claude Code (Opus 5.5), 2026-12-21. Revisión independiente del borrador de Codex
# «Goldbach mediante distancias distintas entre compuestos» (commit 0dbadaf, notas/2026-12-21_Codex_distancias/).
# Código propio desde las definiciones del borrador; NO ejecuta verifica_distancias.py.
# Comprueba: W(p) = log p para primos p > R; E(X)/X; P*P(X)/X − 𝔖(X); la norma M_k^{1/k}/X con k = 2⌈log X⌉,
# y el emparedado max|E| ≤ M_k^{1/k} ≤ (2X)^{1/k}·max|E|, es decir, que (H) es en esencia una cota del máximo.
import numpy as np, math, sys, time
T0 = time.time()
def criba(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i*i::i] = False
    return s
def mu_phi(D):
    mu, ph = [0] * (D + 1), [0] * (D + 1)
    for q in range(1, D + 1):
        m, x, f, p = 1, q, q, 2
        while p * p <= x:
            if x % p == 0:
                x //= p; f = f // p * (p - 1)
                if x % p == 0: m = 0
                while x % p == 0: x //= p
                m = -m if m else 0
            p += 1
        if x > 1: f = f // x * (x - 1); m = -m if m else 0
        mu[q], ph[q] = m, f
    return mu, ph
for e in [int(a) for a in (sys.argv[1:] or ["16", "18", "20", "22"])]:
    X = 2 ** e; L = math.log(X); R = math.floor(math.exp(math.sqrt(L))); Q = math.isqrt(R); k = 2 * math.ceil(L)
    isp = criba(X); mu, ph = mu_phi(R)
    n = np.arange(0, X + 1, dtype=np.int64)
    V = {}
    for D in (Q, R):
        v = np.zeros(X + 1)
        for q in range(1, D + 1):
            if mu[q] == 0: continue
            g = np.gcd(n, q)                       # μ(q)c_q(n)/φ(q) = μ(g)/φ(q/g), g = (n, q), q libre de cuadrados
            tabla = np.zeros(q + 1)
            for d in range(1, q + 1):
                if q % d == 0: tabla[d] = mu[d] / ph[q // d]
            v += tabla[g]
        V[D] = v
    G = {D: sum(1 / ph[q] for q in range(1, D + 1) if mu[q]) for D in (Q, R)}
    with np.errstate(divide="ignore"):
        b = (np.log(np.maximum(n, 1)) - G[Q]) / (G[R] - G[Q])
    W = V[Q] + b * (V[R] - V[Q])
    comp = ~isp & (n >= 4)
    f = np.where(comp, -W, 0.0); f[0] = 0.0
    pr = np.nonzero(isp)[0]; grandes = pr[pr > R]
    errW = float(np.max(np.abs(W[grandes] - np.log(grandes))))
    nf = 4 * X; F = np.fft.rfft(f, nf); E = np.fft.irfft(F * F, nf)[2:2 * X + 1]   # E(s), s = 2..2X
    EX_dir = float(np.dot(f[1:X], f[X - 1:0:-1]))
    P = np.where(isp, np.log(np.maximum(n, 1)), 0.0); PP = float(np.dot(P[1:X], P[X - 1:0:-1]))
    C2 = float(np.prod([1 - 1 / (p - 1) ** 2 for p in pr[pr > 2]]))
    S = 2 * C2 * math.prod((p - 1) / (p - 2) for p in pr[(pr > 2) & (pr <= X)] if X % p == 0)
    a = np.abs(E) / X; mx = float(a.max())
    lg = np.log(a[a > 0]); top = lg.max(); norma = math.exp(top + math.log(np.exp(k * (lg - top)).sum()) / k)
    print(f"X = 2^{e}: L = {L:.3f}, R = {R}, Q = {Q}, k = {k}; G_Q = {G[Q]:.4f}, G_R = {G[R]:.4f}; max_(p>R) |W(p) − log p| = {errW:.1e}")
    print(f"   E(X)/X = {E[X - 2] / X:+.4f} (directa {EX_dir / X:+.4f});  (P*P)(X)/X = {PP / X:.4f}, 𝔖(X) = {S:.4f}, "
          f"P*P/X − 𝔖 = {PP / X - S:+.4f};  resto (aproximación por W) = {(E[X - 2] - PP) / X + S:+.4f}")
    print(f"   norma M_k^(1/k)/X = {norma:.3f};  max_s |E(s)|/X = {mx:.3f};  (2X)^(1/k) = {(2 * X) ** (1 / k):.4f};  "
          f"emparedado max ≤ norma ≤ (2X)^(1/k)·max: {mx <= norma * (1 + 1e-12) <= (2 * X) ** (1 / k) * mx * (1 + 1e-12)};  "
          f"fracción de s con |E(s)| > X: {float((a > 1).mean()):.3f}")
print(f"tiempo {time.time() - T0:.0f} s")
