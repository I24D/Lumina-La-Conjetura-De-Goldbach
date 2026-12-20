# -*- coding: utf-8 -*-
# Exploración NO certificada (coma flotante): fracción de la ganancia de nivel capturada por anclas de 2, 3 y 4 primos
# (prefijos minimales anclados en R_{D'}), con los lemas A-D de §9.9 de investigacion-paridad-kappa-minorante-claude-code.md.
# Agente: Claude Code (claude-opus-5-5), 2026-12-15. Estado: [N] estimación; la rejilla de 4 primos es gruesa (45^4).
# F, f de la criba lineal por su ecuación diferencial con retardo (trapecios, paso 2e-4).
# Uso: uv run --system-certs --no-project --with numpy python -I anclaje_exploracion_claude_code.py
# No se demuestra Goldbach. No es ruptura de paridad.
# Exploratorio (float): fracción de la ganancia de nivel capturada por prefijos anclados de longitud 2, 3, 4.
import math, sys
import numpy as np
g = 0.5772156649015329; eg = math.exp(g)
# --- F, f de la criba lineal por la EDR: sF=2e^g (s<=3), sf=0 (s<=2); (sF)'=f(s-1), (sf)'=F(s-1)
H = 2e-4; SMAX = 14.0
n = int(SMAX / H) + 1
S = np.arange(n) * H
Ft = np.zeros(n); ft = np.zeros(n)
i3, i2, i1 = int(round(3 / H)), int(round(2 / H)), int(round(1 / H))
with np.errstate(divide='ignore'):
    Ft[1:] = 2 * eg / S[1:]
Ft[0] = Ft[1]
sF = S * Ft; sf = np.zeros(n)
for k in range(1, n):
    s = S[k]
    if s > 2:
        sf[k] = sf[k-1] + 0.5 * H * (Ft[k-1-i1] + Ft[k-i1])
    if s > 3:
        sF[k] = sF[k-1] + 0.5 * H * (ft[k-1-i1] + ft[k-i1])
        Ft[k] = sF[k] / s
    ft[k] = sf[k] / s if s > 0 else 0
def Ff(x):
    x = np.clip(x, 1e-9, SMAX - 1e-6)
    out = np.where(x <= 3, 2 * eg / x, np.interp(x, S, Ft))
    return out
def ff(x):
    x = np.clip(x, 0, SMAX - 1e-6)
    return np.where(x <= 2, 0.0, np.interp(x, S, ft))

alpha = 9 / 80
d = 0.0005; dM = d + 2e-6; mu = 1e-5
B2lo, B2hi = 40 * dM + mu, 0.05 - 7 * dM - mu
def en_region(s2, s3):
    return (s2 > B2lo) & (s2 < B2hi) & (s3 > 0.1 + 12 * dM - s2 + mu) & (s3 < 0.1 - 4 * dM - 0.6 * s2 - mu)
def anclado(Y):          # Y: lista de arrays (y1..yj); OR sobre asignaciones a cajas 1/2/3
    j = len(Y); ok = np.zeros_like(Y[0], dtype=bool)
    import itertools
    for asg in itertools.product((1, 2, 3), repeat=j):
        if 2 not in asg or 3 not in asg: continue
        s2 = sum(Y[i] for i in range(j) if asg[i] == 2); s3 = sum(Y[i] for i in range(j) if asg[i] == 3)
        ok |= en_region(s2, s3)
    return ok

def ganancia_total(t):
    c = 0.5 + d; L, Lp = c - t, 0.5 - t
    return 2 * eg * alpha * (1 / Lp - 1 / L)

def G(t, j, M):
    """Integral sobre prefijos de longitud j anclados y minimales, dentro de R_{D'}. Punto medio en rejilla M^j."""
    c = 0.5 + d; L, Lp = c - t, 0.5 - t
    top = Lp / 3
    # rejilla en y1 in (0, top), y_k = y_{k-1} * u_k  (u in (0,1))  -> jacobiano y_{k-1}
    h = 1.0 / M
    u = (np.arange(M) + 0.5) * h
    grids = np.meshgrid(*([u] * j), indexing='ij', sparse=False)
    y1 = grids[0] * top
    Y = [y1]; jac = top * np.ones_like(y1)
    for k in range(1, j):
        Y.append(Y[-1] * grids[k]); jac = jac * Y[-2]
    Ysum = sum(Y)
    ok = np.ones_like(y1, dtype=bool)
    pref = np.zeros_like(y1)
    for i in range(j):           # condiciones impares de R_{D'}: sum_{<i} + 3 y_i < L'
        if i % 2 == 0:
            ok &= pref + 3 * Y[i] < Lp
        pref = pref + Y[i]
    ok &= anclado(Y)
    for jj in range(2, j):       # minimalidad: ningún prefijo más corto anclado
        ok &= ~anclado(Y[:jj])
    yj = Y[-1]
    s = (L - Ysum) / yj; sp = (Lp - Ysum) / yj
    dphi = (Ff(sp) - Ff(s)) if j % 2 == 0 else (ff(s) - ff(sp))
    dens = jac / np.prod(np.stack(Y), axis=0)
    val = np.where(ok, (alpha / yj) * dphi * dens, 0.0)
    return val.sum() * h ** j

ts = [0.27, 0.29, 0.31, 0.33, 0.34, 0.362]
for t in ts:
    gt = ganancia_total(t)
    g2 = G(t, 2, 1200); g3 = G(t, 3, 150); g4 = G(t, 4, 45)
    print(f"t={t:.3f}  G_total={gt:.6f}  G2={g2:.6f} ({g2/gt:5.1%})  G3={g3:.6f} ({g3/gt:5.1%})  G4={g4:.6f} ({g4/gt:5.1%})  suma={(g2+g3+g4)/gt:5.1%}")
