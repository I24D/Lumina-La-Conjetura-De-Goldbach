# -*- coding: utf-8 -*-
"""
Procedencia
-----------
Agente: Claude Code (modelo claude-opus-5-5). Fecha: 2026-12-13.
Metodo: comprobaciones exactas en enteros + experimento pre-registrado
        (notas/PREREG_20261213_paridad_testigo_claude_code.md) + cuadratura.
Estado: [T] las identidades exactas (H4) que se comprueban; [N] el resto.
Fuentes: investigacion-paridad-tipoII-claude-code.md (Teorema P, Lema T2, Lema B);
         LUMINA 44a87bc/1cc846f (identidad de Moebius con r^2), 7e2c4f1 (tipo I bajo),
         a141611/ec0ec39 (banda t en [1/9, 9/50]).

Que hace
--------
1. Identidades exactas:
   (a) mu = 2 mu_{<=U} - mu_{<=U}*mu_{<=U}*1 + mu_{>U}*mu_{>U}*1 en [1, 10^5],
       con el nucleo calculado de forma independiente;
   (b) la identidad (1) de 44a87bc con TODOS los r, para a(d) = mu(d), d <= y,
       en N = 60060 y N = 100000.
2. Experimento pre-registrado (H1-H7): primos reales frente al testigo de Selberg
   a~(n) = (1 + lambda(n)) kappa(n) en el funcional Lambda_w = sum a(n) lambda(n) w(n).
3. Cuadratura de la banda de LUMINA: Delta = 4 int_{25/9}^{9/2} [g(u-1/2) - g(u-1)] du,
   U3 = 4 - Delta, y margenes del modelo de niveles en el punto de LUMINA.
Uso: uv run --system-certs --no-project --with numpy python -I -u <este archivo>
"""
import math
import os
import sys
import time

import numpy as np

T0 = time.time()
NMAX = 4_000_010
Y = 40          # nivel del peso: w = s^2, s de nivel Y
U = 30          # corte de la identidad de Linnik/Heath-Brown (7e2c4f1)
OUT = []


def out(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


# ---------------------------------------------------------------- tablas
def tablas(nmax):
    is_p = np.ones(nmax + 1, bool)
    is_p[:2] = False
    for i in range(2, int(nmax ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i::i] = False
    primes = np.nonzero(is_p)[0]
    Om = np.zeros(nmax + 1, np.int16)
    om = np.zeros(nmax + 1, np.int16)
    sqf = np.ones(nmax + 1, bool)
    for p in primes:
        p = int(p)
        om[p::p] += 1
        pk = p
        while pk <= nmax:
            Om[pk::pk] += 1
            pk *= p
        if p * p <= nmax:
            sqf[p * p::p * p] = False
    lam = np.where(Om % 2 == 0, 1, -1).astype(np.int8)
    mu = np.where(sqf, np.where(om % 2 == 0, 1, -1), 0).astype(np.int8)
    lam[0] = 0
    mu[0] = 0
    return is_p, primes, lam, mu


is_p, PRIMES, LAM, MU = tablas(NMAX)
out(f"# tablas hasta {NMAX}: {len(PRIMES)} primos, {time.time()-T0:.1f}s")

# T_I = 2 mu_{<=U} - mu_{<=U}*mu_{<=U}*1 ; nucleo = mu - T_I
idx = np.arange(NMAX + 1)
mu_le = np.where(idx <= U, MU, 0).astype(np.int64)
h = np.zeros(U * U + 1, np.int64)
for x in range(1, U + 1):
    if MU[x]:
        for yv in range(1, U + 1):
            if MU[yv]:
                h[x * yv] += int(MU[x]) * int(MU[yv])
H = np.zeros(NMAX + 1, np.int64)
for k in range(1, U * U + 1):
    if h[k]:
        H[k::k] += h[k]
T_I = 2 * mu_le - H
CORE = MU.astype(np.int64) - T_I

# ------------------------------------------------- H4 (a): identidad de Linnik
M_CHK = 100_000
core_ind = np.zeros(M_CHK + 1, np.int64)
for x in range(U + 1, M_CHK + 1):
    if MU[x] == 0:
        continue
    ymax = M_CHK // x
    if ymax <= U:
        break
    for yv in range(U + 1, ymax + 1):
        if MU[yv]:
            k = x * yv
            core_ind[k::k] += int(MU[x]) * int(MU[yv])
h4a = bool(np.array_equal(core_ind[1:], CORE[1:M_CHK + 1]))
out(f"H4(a) mu = T_I + mu_>*mu_>*1 en [1,{M_CHK}] (nucleo independiente): {'PASS' if h4a else 'FAIL'}")

# ------------------------------------------- H4 (b): identidad (1) de 44a87bc
SQF_Y = [d for d in range(1, Y + 1) if MU[d] != 0]


def chk_identidad_1(N):
    P = PRIMES[PRIMES < N]
    n = N - P
    wint = np.zeros(N + 1, np.int64)
    for d in SQF_Y:
        wint[d::d] += int(MU[d])
    lhs = int((LAM[n].astype(np.int64) * wint[n]).sum())
    rhs = 0
    for r in range(1, math.isqrt(N) + 1):
        for d in SQF_Y:
            b = d // math.gcd(d, r)
            c = r * r * b
            if c >= N:
                continue
            m = np.arange(1, (N - 1) // c + 1)
            sel = is_p[N - c * m] & (np.gcd(m, b) == 1)
            if sel.any():
                rhs += int(MU[d]) * int(MU[b]) * int(MU[m[sel]].astype(np.int64).sum())
    return lhs, rhs


h4b = True
for N in (60060, 100000):
    l, r = chk_identidad_1(N)
    ok = (l == r)
    h4b &= ok
    out(f"H4(b) identidad (1) con todos los r, N={N}: lado izq={l}, der={r} -> {'PASS' if ok else 'FAIL'}")

# ------------------------------------------------------------ experimento
def primo_cercano(x):
    x = int(x)
    for k in range(0, 10000):
        for c in (x - k, x + k):
            if c > 2 and is_p[c]:
                return c
    raise RuntimeError


base = [1_000_000, 1_500_000, 2_000_000, 2_500_000, 3_000_000, 4_000_000]
NS = []
for b0 in base:
    NS.append(b0)
    NS.append(2 * primo_cercano(b0 // 2))
CASOS = [(1, 1), (1, 3), (3, 1), (1, 15), (3, 5)]


def lam_int(c):
    return int(LAM[c])


filas = []
pares = []
for N in NS:
    P = PRIMES[PRIMES < N]
    n = N - P
    # peso w = s^2 de nivel Y^2, con (d, N) = 1
    s = np.zeros(N, np.float64)
    for d in SQF_Y:
        if math.gcd(d, N) == 1:
            s[d::d] += int(MU[d]) * math.log(Y / d) / math.log(Y)
    w = s * s
    R_free = float(w[n].sum())
    R_lam = float((LAM[n] * w[n]).sum())
    # testigo
    mask = np.ones(N, bool)
    mask[0] = False
    pl = PRIMES[PRIMES <= N]
    for l in [int(q) for q in pl[(N % pl) == 0]]:
        mask[::l] = False
    for l in [int(q) for q in PRIMES[PRIMES <= Y]]:
        mask[(N % l)::l] = False
    C = len(P) / int(mask.sum())
    kap = C * mask.astype(np.float64)
    lamN = LAM[:N].astype(np.float64)
    at = (1.0 + lamN) * kap
    W_free = float((at * w).sum())
    W_lam = float((at * lamN * w).sum())
    # Moebius c = 1 y descomposicion
    M_real = int(MU[n].astype(np.int64).sum())
    TI_real = int(T_I[n].sum())
    CO_real = int(CORE[n].sum())
    assert M_real == TI_real + CO_real
    muN = MU[:N].astype(np.float64)
    M_w = float((muN * at).sum())
    TI_w = float((T_I[:N] * at).sum())
    CO_w = float((CORE[:N] * at).sum())
    filas.append((N, len(P), R_free, R_lam, W_free, W_lam, M_real, TI_real, CO_real, M_w, TI_w, CO_w))
    for (r, d) in CASOS:
        b = d // math.gcd(d, r)
        c = r * r * b
        sel = (n % c == 0)
        m = n[sel] // c
        okm = (np.gcd(m, b) == 1)
        B_real = int(MU[m[okm]].astype(np.int64).sum())
        cnt = int(sel.sum())
        mm = np.arange(1, (N - 1) // c + 1)
        okw = (np.gcd(mm, b) == 1)
        vals = at[c * mm]
        B_w = float((MU[mm].astype(np.float64) * vals * okw).sum())
        tot_w = float((vals * okw).sum())
        pares.append((N, r, d, c, lam_int(c), B_real, cnt, B_w, tot_w))
    out(f"# N={N} listo ({time.time()-T0:.1f}s)")

out("")
out("N | #p | R_free | R_lam/R_free | W_free/R_free | W_lam/W_free | sum mu(N-p)/#p | T_I^w/M^w | core^w/M^w")
for (N, k, Rf, Rl, Wf, Wl, Mr, TIr, COr, Mw, TIw, COw) in filas:
    out(f"{N} | {k} | {Rf:.1f} | {Rl/Rf:+.5f} | {Wf/Rf:.5f} | {Wl/Wf:.5f} | {Mr/k:+.5f} | {TIw/Mw:+.4f} | {COw/Mw:+.4f}")
out("")
out("N | (r,d) | c | lambda(c) | B_c real / #(p = N mod c) | B_c^w / sum a~(cm)")
for (N, r, d, c, lc, Br, cnt, Bw, tw) in pares:
    if tw == 0:
        out(f"{N} | ({r},{d}) | {c} | {lc:+d} | degenerado: (c,N)>1, B_c = B_c^w = 0 (cnt={cnt})")
    else:
        out(f"{N} | ({r},{d}) | {c} | {lc:+d} | {Br/max(cnt,1):+.5f} | {Bw/tw:+.4f}")

# ------------------------------------------------------------ veredictos
H1 = sum(abs(f[4] / f[2] - 1) <= 0.05 for f in filas)
H2 = sum(abs(f[3] / f[2]) <= 0.10 for f in filas)
H3 = sum(f[5] / f[4] >= 0.90 for f in filas)
H5 = sum(abs(p[5]) / max(p[6], 1) <= 0.05 for p in pares)
H6 = sum(p[8] > 0 and (np.sign(p[7]) == p[4]) and abs(p[7]) / p[8] >= 0.25 for p in pares)
NDEG = sum(p[8] == 0 for p in pares)
H6b = sum(p[8] > 0 and (np.sign(p[7]) == p[4]) and abs(p[7]) / p[8] >= 0.25 for p in pares)
H7 = sum(abs(f[10]) <= 0.2 * abs(f[9]) for f in filas)
out("")
out(f"H1 tipo I no distingue      : {H1}/12 (>=11) -> {'PASS' if H1 >= 11 else 'FAIL'}")
out(f"H2 real: torsion lambda chica: {H2}/12 (>=11) -> {'PASS' if H2 >= 11 else 'FAIL'}")
out(f"H3 testigo satura E.2       : {H3}/12 (=12)  -> {'PASS' if H3 == 12 else 'FAIL'}")
out(f"H4 identidades exactas      : {'PASS' if (h4a and h4b) else 'FAIL'}")
out(f"H5 Moebius-Goldbach real    : {H5}/60 (>=54) -> {'PASS' if H5 >= 54 else 'FAIL'}")
out(f"H6 testigo signo lambda(c)  : {H6}/60 (=60)  -> {'PASS' if H6 == 60 else 'FAIL'}")
out(f"   POST-HOC (no pre-registrado): {NDEG} pares degenerados con (c,N)>1; H6 en los {60-NDEG} no degenerados: {H6b}/{60-NDEG}")
out(f"H7 masa del testigo en nucleo: {H7}/12 (=12) -> {'PASS' if H7 == 12 else 'FAIL'}")

# ------------------------------------------------------------ banda de LUMINA
def g(s):
    s = np.asarray(s, float)
    return np.where(s > 2, np.log(np.maximum(s - 1, 1e-300)) / s, 0.0)


u = np.linspace(25 / 9, 9 / 2, 2_000_001)
Delta = 4 * float(np.trapezoid(g(u - 0.5) - g(u - 1.0), u))
cU = 0.041529374           # alpha e^gamma c3 en (9/80, 1/3+14/400); rev1, reproducido
MfrakU4 = -0.016282 + 4 * cU  # parte sin lambda del punto de LUMINA (rev1)
out("")
out(f"Banda t en [1/9,9/50]: Delta = {Delta:.6f}  ->  U3 = 4 - Delta = {4-Delta:.6f}")
for nombre, U3 in (("U3=4 (Chen, BV)", 4.0), ("U3 banda (Lema B)", 4 - Delta), ("U3 envolvente KS (rev1)", 3.440058)):
    M = MfrakU4 - U3 * cU
    out(f"  {nombre:26s}: M_E = {M:+.6f};  umbral E.2: Lambda/(Mfrak XV) <= {M/MfrakU4:+.4f};"
        f"  cuota lambda=-1 necesaria >= {(MfrakU4-M)/(2*MfrakU4):.4f}")
out(f"  (Mfrak = {MfrakU4:.6f} XV en ese punto; el testigo da Lambda = Mfrak XV, cociente 1)")
out(f"# total {time.time()-T0:.1f}s")

os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados"), exist_ok=True)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados",
                       "20261213_paridad_testigo_claude_code.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
