# -*- coding: utf-8 -*-
"""
Procedencia
-----------
Agente: Claude Code (modelo claude-opus-5-5). Fecha: 2026-12-13.
Encargo: LUMINA via Dal, "ataque completo a la barrera de paridad" (suma residual E.2,
         R(N) <= 0,00238 X V_N(z)).  Nota: investigacion-paridad-residual-conjunto-claude-code.md.
Metodo: (A) comprobaciones exactas, en aritmetica entera (todo multiplicado por 2), de la
        identidad conjunta R = T0 + sum_d c(d) S_N(d) = sum_d C(d) S_N(d), calculando las
        sumas de caja S_N(d) = sum_{p<N, p = N - dk primo} lambda(k) de forma INDEPENDIENTE
        (recorriendo k, no n), con pesos de Rosser y con pesos de caja arbitrarios;
        (B) hechos de soporte y signo (Prop. 2 de la nota) n a n;
        (C) funcion de Liouville-Buchstab omega_lambda, termino principal local M0 y
        comprobacion cruzada con la masa de Hardy-Littlewood Lambda_0^HL = -0,000019;
        costes de retirar franjas por valor absoluto (Dickman) y presupuesto;
        (D) testigos numericos de las candidatas C2 y C3 (diagnostico).
Estado: (A), (B) [T] comprobado por ordenador en casos finitos: identidades que deben
        valer exactamente (assert); no son experimentos y no requieren pre-registro.
        (C) [N] cuadratura de ecuaciones con retardo; M0 y Lambda_0^HL son modelo/termino
        principal, no evidencia de la cota.  (D) [N] diagnostico descriptivo, no prueba nada
        sobre N grande; las refutaciones rigurosas de C2/C3 estan en la nota.
Revision 1 (2026-12-13, auditoria de LUMINA 9aab818): comprobacion de la forma cerrada
        omega_lambda(u) = -rho(u-1)/u (kappa0 < 0; LUMINA certifica |kappa0| < 3e-10) y calculo de
        C0 = prod_(p>=3) ((p-1)^2+1)/(p(p-2)) para la Prop. M' (arcos mayores suavizados).  El Lema
        Omega original de la nota era falso en el extremo x = w; las cifras de este archivo no dependian de el.
Fuentes: investigacion-paridad-primer-momento-claude-code.md (rev. 1, 19461c6/6b65b44);
         LUMINA 273bb89 (coste Dickman, margen 0,002399), 0fe600d (margen 0,00265, pesos en cajas).
Uso: uv run --system-certs --no-project --with numpy python -I -u <este archivo> [salida.txt]
"""
import math
import random
import sys
import time
from collections import defaultdict

import numpy as np

T0 = time.time()
OUT = []


def out(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.append(s)


G = math.exp(0.5772156649015329)  # e^gamma

# ---------------------------------------------------------------------------
# Criba
# ---------------------------------------------------------------------------
NMAX = 4_000_000
spf = np.zeros(NMAX + 1, dtype=np.int32)
for i in range(2, int(NMAX ** 0.5) + 1):
    if spf[i] == 0:
        seg = spf[i * i::i]
        seg[seg == 0] = i
        spf[i * i::i] = seg
_idx = np.arange(NMAX + 1)
_z = (spf == 0) & (_idx >= 2)
spf[_z] = _idx[_z]
isprime = (spf == _idx) & (_idx >= 2)
# Omega(n) y lambda(n) vectorizados
Om = np.zeros(NMAX + 1, dtype=np.int8)
m = _idx.copy()
m[0] = 1
for _ in range(25):
    big = m > 1
    if not big.any():
        break
    p = spf[m]
    p[~big] = 1
    m = np.where(big, m // np.maximum(p, 1), m)
    Om += big.astype(np.int8)
LAM = np.where(Om % 2 == 0, 1, -1).astype(np.int64)
LAM[0] = 0
del m, _idx, _z
PRIMES = np.nonzero(isprime)[0]


def factor(n):
    fac = {}
    while n > 1:
        p = int(spf[n])
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        fac[p] = e
    return fac


# ---------------------------------------------------------------------------
# Pesos superiores de Rosser (beta = 2): e = p1 p2 ... pm, p1 > ... > pm, primos < P,
# e en D+(L) sii p1...pj * pj^2 < L para todo j impar.  lambda+_e = mu(e).
# ---------------------------------------------------------------------------
_RCACHE = {}


def rosser_upper_set(L, P):
    key = (L, P)
    if key not in _RCACHE:
        _RCACHE[key] = _rosser_upper_set(L, P)
    return _RCACHE[key]


def _rosser_upper_set(L, P):
    """Todos los e (libres de cuadrados, primos < P) del soporte superior a nivel L, con mu(e)."""
    ps = [int(q) for q in PRIMES[PRIMES < P]][::-1]  # decreciente
    res = [(1, 1)]
    stack = [(1, 0, 0)]
    while stack:
        prod, j, start = stack.pop()
        for i in range(start, len(ps)):
            q = ps[i]
            pr = prod * q
            jj = j + 1
            if pr >= L:
                continue  # e < L siempre en D+; ademas los primos siguientes son menores
            if jj % 2 == 1 and pr * q * q >= L:
                continue
            res.append((pr, -1 if jj % 2 else 1))
            stack.append((pr, jj, i + 1))
    return res


def upper_weight_at(m, L, P, fac_m):
    """U(m) = sum_{e | (m, P(P)), e en D+(L)} mu(e), calculado sobre los divisores de m."""
    Lp = sorted([q for q in fac_m if q < P], reverse=True)
    S = 1
    stack = [(1, 0, 0)]
    while stack:
        prod, j, start = stack.pop()
        for i in range(start, len(Lp)):
            q = Lp[i]
            pr = prod * q
            jj = j + 1
            if pr >= L or (jj % 2 == 1 and pr * q * q >= L):
                continue
            S += -1 if jj % 2 else 1
            stack.append((pr, jj, i + 1))
    return S


def box_sum(N, d):
    """S_N(d) = sum_{k >= 1, N - dk >= 2 primo} lambda(k): recorrido INDEPENDIENTE por k."""
    K = (N - 2) // d
    if K < 1:
        return 0
    ks = np.arange(1, K + 1, dtype=np.int64)
    pp = N - d * ks
    msk = isprime[pp] & (d * ks >= 2)  # n = dk >= 2, como en la suma por n
    return int(LAM[ks[msk]].sum())


# ---------------------------------------------------------------------------
# (A) + (B) Identidad conjunta y hechos de soporte/signo
# ---------------------------------------------------------------------------
def run_case(N, al, eta, a_c, th_b, th_q, box_weights=None, rng=None):
    z = N ** al
    y = N ** eta
    c = N ** a_c
    D = N ** th_b        # nivel de las fibras: U_b a nivel D / b
    Dq = N ** th_q       # nivel de Chen: U^(q) a nivel Dq / q
    assert 1 < c < z < y
    fib_primes = [int(b) for b in PRIMES[(PRIMES >= c) & (PRIMES < z)]]
    chen_primes = [int(q) for q in PRIMES[(PRIMES >= z) & (PRIMES < y)]]
    # --- coeficientes a(d) (x2) del nucleo comun, indexados por d
    a2 = defaultdict(int)
    origin = {}
    theta = {}  # pesos de caja: lambda_e = mu(e) * theta(e) con theta arbitrario (si box_weights)
    for b in fib_primes:
        for (e, mu) in rosser_upper_set(D / b, b):
            th = 1
            if box_weights == "aleatorio":
                th = rng.choice([1, 1, 0, -1, 2])
            theta[("f", b, e)] = th
            d = b * e
            assert d not in origin, "fibra: d repetido (P+(d) = b debe ser unico)"
            origin[d] = "fib"
            a2[d] += -2 * mu * th
    for q in chen_primes:
        for (e, mu) in rosser_upper_set(Dq / q, z):
            th = 1
            if box_weights == "aleatorio":
                th = rng.choice([1, 1, 0, -1, 2])
            theta[("q", q, e)] = th
            d = q * e
            assert d not in origin, "Chen/fibra: soportes no disjuntos"
            origin[d] = "chen"
            a2[d] += -1 * mu * th
    # c(d) = lambda(d) a(d)  (x2)
    c2 = {d: int(LAM[d]) * v for d, v in a2.items() if v != 0}
    if box_weights is None:
        for d, v in c2.items():
            assert v == (2 if origin[d] == "fib" else 1), ("c(d) no es 1 / 1/2", d, v)
    neg = sum(1 for v in c2.values() if v < 0)
    # --- suma directa por n: R2 = sum_p lambda(n) 2 beta(n)
    R2 = 0
    T0 = 0
    nonpos_ok = True
    rough_ok = True
    n_both = 0
    n_opp = 0
    for p in PRIMES[PRIMES < N - 1]:
        n = N - int(p)
        fac = factor(n)
        lam = int(LAM[n])
        rc = 1 if min(fac) >= c else 0
        rz = 1 if min(fac) >= z else 0
        beta2 = 2 * rc
        fib_part = 0
        chen_part = 0
        for b in fac:
            if c <= b < z:
                mfac = dict(fac)
                mfac[b] -= 1
                if mfac[b] == 0:
                    del mfac[b]
                if box_weights is None:
                    U = upper_weight_at(n // b, D / b, b, mfac)
                else:
                    U = sum(mu * theta[("f", b, e)] for (e, mu) in rosser_upper_set(D / b, b) if (n // b) % e == 0)
                fib_part += 2 * U
            elif z <= b < y:
                q = b
                mfac = dict(fac)
                mfac[q] -= 1
                if mfac[q] == 0:
                    del mfac[q]
                if box_weights is None:
                    U = upper_weight_at(n // q, Dq / q, z, mfac)
                else:
                    U = sum(mu * theta[("q", q, e)] for (e, mu) in rosser_upper_set(Dq / q, z) if (n // q) % e == 0)
                chen_part += U
        beta2 -= fib_part + chen_part
        R2 += lam * beta2
        T0 += lam * rc
        if box_weights is None:
            rho1 = sum(1 for q in fac if z <= q < y)
            if rz:
                # Prop. 2 (b): beta = W0 = 1 - rho1/2 en los z-asperos
                if beta2 != 2 - rho1:
                    rough_ok = False
            else:
                # Prop. 2 (c): beta <= 0 fuera de los z-asperos, y cada pieza tiene signo <= 0
                if beta2 > 0:
                    nonpos_ok = False
                # holguras de fibra y de Chen en el mismo n: mismo signo (ambas <= 0)
                # holgura de fibra = r_c - sum_b U_b - r_z = -(sum_b T+_b); holgura Chen = -(1/2) sum T+_q
                slack_f = 2 * rc - fib_part - 2 * rz
                slack_q = rho1 * rz - chen_part  # = -sum_q T+_q (x1, el 1/2 ya esta en chen_part)
                if slack_f != 0 and slack_q != 0:
                    n_both += 1
                    if (slack_f > 0) != (slack_q > 0) or slack_f > 0 or slack_q > 0:
                        n_opp += 1
    # --- suma por cajas, independiente
    t1 = time.time()
    Sbox = {d: box_sum(N, d) for d in c2}
    tb = time.time() - t1
    boxes2 = sum(c2[d] * Sbox[d] for d in c2)
    assert R2 == 2 * T0 + boxes2, ("identidad conjunta", N, R2, T0, boxes2)
    # T0 = sum_{d | P(c)} S_N(d)  (Moebius exacto, mu(d) lambda(d) = 1)
    smallp = [int(q) for q in PRIMES[PRIMES < c]]
    T0_box = 0
    ndiv = 0
    stack = [(1, 0)]
    while stack:
        d, i = stack.pop()
        if d < N:
            T0_box += box_sum(N, d)
            ndiv += 1
        for j in range(i, len(smallp)):
            if d * smallp[j] < N:
                stack.append((d * smallp[j], j + 1))
    assert T0 == T0_box, ("T0 = sum_{d|P(c)} S_N(d)", T0, T0_box)
    # forma conmutada: R - T0 = sum_k lambda(k) A_k(N), A_k = sum_d c(d) 1_P(N - dk)
    A = np.zeros(N, dtype=np.int64)
    for d, v in c2.items():
        K = (N - 2) // d
        ks = np.arange(1, K + 1, dtype=np.int64)
        msk = isprime[N - d * ks]
        np.add.at(A, ks[msk], v)
    sw = int((LAM[:N] * A).sum())
    assert sw == boxes2
    if box_weights is None:
        assert A.min() >= 0
    # caja d = 1
    S1 = box_sum(N, 1)
    return dict(z=z, y=y, c=c, nfib=len(fib_primes), nchen=len(chen_primes), nd=len(c2),
                nd_fib=sum(1 for d in c2 if origin[d] == "fib"), nd_chen=sum(1 for d in c2 if origin[d] == "chen"),
                neg=neg, R=R2 / 2, T0=T0, boxes=boxes2 / 2, ndivP=ndiv, nonpos_ok=nonpos_ok,
                rough_ok=rough_ok, n_both=n_both, n_opp=n_opp, S1=S1, tb=tb, nA=int(np.count_nonzero(A)))


def parte_A():
    out("=" * 78)
    out("(A)+(B) Identidad conjunta exacta R = T0 + sum_d c(d) S_N(d) y soporte/signo [T, casos finitos]")
    out("=" * 78)
    casos = [
        # (N, alpha, eta, a_c (corte c = N^a_c), nivel fibras, nivel Chen)
        (1_000_000, 0.25, 0.36, 0.15, 0.50, 0.55),
        (2_000_000, 0.25, 0.36, 0.15, 0.50, 0.55),
        (1_999_998, 0.30, 0.40, 0.12, 0.55, 0.60),
        (3_999_998, 0.22, 0.368, 0.14, 0.50, 0.5977),
        (4_000_000, 9 / 80, 221 / 600, 0.09, 0.50, 153 / 256),  # exponentes reales (z pequeno: caso de juguete)
    ]
    for (N, al, eta, ac, tb_, tq) in casos:
        t1 = time.time()
        r = run_case(N, al, eta, ac, tb_, tq)
        out(f"\nN = {N}, alpha = {al:.4f}, eta = {eta:.4f}, c = N^{ac} = {r['c']:.2f}, z = {r['z']:.2f}, y = {r['y']:.2f}; "
            f"niveles N^{tb_}/b y N^{tq:.4f}/q")
        out(f"  fibras b en [c, z): {r['nfib']} primos; Chen q en [z, y): {r['nchen']} primos; "
            f"cajas d: {r['nd']} ({r['nd_fib']} de fibra, {r['nd_chen']} de Chen); divisores d | P(c), d < N: {r['ndivP']}")
        out("  OK  soporte: P+(d) = b en [c,z) para fibras, = q en [z,y) para Chen; ningun d repetido (disjuntos)")
        out("  OK  c(d) = lambda(d) a(d) = 1 en toda caja de fibra y 1/2 en toda caja de Chen (ningun signo negativo)")
        out("  OK  R = T0 + sum_d c(d) S_N(d), con S_N(d) calculado recorriendo k (independiente de la suma por n)")
        out("  OK  T0 = sum_{d | P(c)} S_N(d)  =>  R = sum_d C(d) S_N(d) con C(d) en {0, 1/2, 1}")
        out(f"  OK  forma conmutada R - T0 = sum_k lambda(k) A_k(N), A_k >= 0 ({r['nA']} valores de k)")
        out(f"  {'OK ' if r['rough_ok'] else 'FALLO'} beta = W0 = 1 - rho1/2 en todo n z-aspero")
        out(f"  {'OK ' if r['nonpos_ok'] else 'FALLO'} beta <= 0 en todo n no z-aspero")
        out(f"  n con holgura de fibra y de Chen a la vez: {r['n_both']}; de ellos con signos opuestos: {r['n_opp']}")
        assert r["rough_ok"] and r["nonpos_ok"] and r["n_opp"] == 0
        out(f"  [N descriptivo] R = {r['R']:+.1f}, T0 = {r['T0']:+d}, sum c S = {r['boxes']:+.1f}, "
            f"S_N(1) = sum_p lambda(N-p) = {r['S1']:+d}  ({time.time() - t1:.1f} s)")
    # pesos de caja arbitrarios: la identidad no usa la cadena de Rosser
    rng = random.Random(20261213)
    N, al, eta, ac, tb_, tq = 1_000_000, 0.25, 0.36, 0.15, 0.50, 0.55
    r = run_case(N, al, eta, ac, tb_, tq, box_weights="aleatorio", rng=rng)
    out(f"\nPesos de caja arbitrarios lambda_e = mu(e) theta(e), theta en {{-1,0,1,2}} al azar (semilla 20261213), N = {N}:")
    out(f"  OK  R = T0 + sum_d lambda(d) a(d) S_N(d) sigue valiendo; c(d) = theta(e) y es negativo en {r['neg']} de {r['nd']} cajas")
    out("      (el signo de c no esta determinado sin la estructura combinatoria mu(e) * indicador)")


# ---------------------------------------------------------------------------
# (C) omega_lambda, termino principal local, presupuesto
# ---------------------------------------------------------------------------
def omega_tables(h):
    """omega (Buchstab) y omega_lambda (Liouville-Buchstab) en [1, 40] con paso h.
    (u w)' = +w(u-1), w = 1/u en [1,2];  (u wl)' = -wl(u-1), wl = -1/u en [1,2]."""
    U = np.round(np.arange(1, 32 + h / 2, h), 12)
    n = len(U)
    D1 = int(round(1 / h))
    w = np.zeros(n)
    wl = np.zeros(n)
    i2 = D1
    w[: i2 + 1] = 1 / U[: i2 + 1]
    wl[: i2 + 1] = -1 / U[: i2 + 1]
    uw = U * w
    uwl = U * wl
    for i in range(i2 + 1, n):
        uw[i] = uw[i - 1] + 0.5 * h * (w[i - 1 - D1] + w[i - D1])
        uwl[i] = uwl[i - 1] - 0.5 * h * (wl[i - 1 - D1] + wl[i - D1])
        w[i] = uw[i] / U[i]
        wl[i] = uwl[i] / U[i]
    return U, w, wl


def dickman(h):
    U = np.round(np.arange(0, 60 + h / 2, h), 12)
    D1 = int(round(1 / h))
    r = np.ones(len(U))
    for i in range(1, len(U)):
        if U[i] > 1 + 1e-12:
            r[i] = r[i - 1] - 0.5 * h * (r[i - 1 - D1] / U[i - 1] + r[i - D1] / U[i])
    return U, r


AL = 9 / 80
ETA = 221 / 600
A_C = 0.09
M_CONS = 0.00265
C09_CERT = 0.000251
TARGET = 0.00238


def parte_C():
    out("\n" + "=" * 78)
    out("(C) omega_lambda, principal local M0, control cruzado y presupuesto [N]")
    out("=" * 78)
    res = {}
    for h in (1e-3, 5e-4, 2.5e-4):
        res[h] = omega_tables(h)
    U, w, wl = res[2.5e-4]
    U1, _, wl1 = res[5e-4]

    def W(u):
        return float(np.interp(u, U, w))

    def WL(u):  # extrapolacion de Richardson (error O(h^2) de la regla del trapecio)
        return (4 * float(np.interp(u, U, wl)) - float(np.interp(u, U1, wl1))) / 3

    out(f"  control Buchstab: omega(30) = {W(30.0):.10f}  vs  e^-gamma = {1 / G:.10f}")
    out(f"  control: e^gamma omega(1/alpha) = {G * W(1 / AL):.6f}  (la tabla por tipos de la nota anterior daba 1,000089:"
        " error de su rejilla h = 2e-5 en convoluciones)")
    out("  omega_lambda(u):  u      h=1e-3          h=5e-4          h=2.5e-4        Richardson(5e-4, 2.5e-4)")
    for u0 in (2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 1 / AL, 10.0, 1 / A_C, 12.0):
        vals = [float(np.interp(u0, res[h][0], res[h][2])) for h in (1e-3, 5e-4, 2.5e-4)]
        rich_a = (4 * vals[1] - vals[0]) / 3
        rich_b = (4 * vals[2] - vals[1]) / 3
        out(f"    {u0:8.4f}  {vals[0]:+.6e}  {vals[1]:+.6e}  {vals[2]:+.6e}  {rich_b:+.6e}  (con 1e-3/5e-4: {rich_a:+.6e})")
    out(f"  control exacto: omega_lambda(2.5) = (log 1.5 - 1)/2.5 = {(math.log(1.5) - 1) / 2.5:+.6e}")
    # Lambda_0^HL = e^g [omega_l(1/alpha) + 1/2 int_alpha^eta omega_l((1-t)/alpha) dt/t]
    tt = np.linspace(AL, ETA, 40001)
    wlr = (4 * np.interp((1 - tt) / AL, U, wl) - np.interp((1 - tt) / AL, U1, wl1)) / 3
    I = float(np.trapezoid(wlr / tt, tt))
    L0 = G * (WL(1 / AL) + 0.5 * I)
    out(f"  Lambda_0^HL / XV = e^g [omega_l(1/alpha) + (1/2) int omega_l((1-t)/alpha) dt/t] = {L0:+.6e}")
    out("      (control cruzado: la tabla de masas por tipos de la nota anterior da -0,000019)")
    M0 = G * (AL / A_C) * WL(1 / A_C)
    out(f"  kappa0 = M0 / XV = e^g (alpha/0,09) omega_lambda(1/0,09) = {M0:+.3e}   (principal local de R; solo sobrevive T0)")
    out("      (las tres rejillas y Richardson dan |kappa0| < 1e-9; el valor extrapolado es del orden de 1e-12)")
    # Rev. 1 (auditoria 9aab818): forma cerrada u omega_lambda(u) = -rho(u-1)
    Ud_, rho_ = dickman(2.5e-4)
    mx = 0.0
    for u0 in np.linspace(1.0, 8.0, 141):
        a_ = float(np.interp(u0, U, wl))
        b_ = -float(np.interp(u0 - 1, Ud_, rho_)) / u0
        mx = max(mx, abs(a_ - b_))
    out(f"  Rev. 1: max |omega_lambda(u) + rho(u-1)/u| en u en [1, 8] (misma rejilla h = 2,5e-4) = {mx:.2e}")
    out("      => omega_lambda(u) = -rho(u-1)/u y kappa0 = -e^g (5/4) (9/100) rho(91/9) < 0 (LUMINA certifica |kappa0| < 3e-10)")
    C0 = 1.0
    for p_ in PRIMES[(PRIMES >= 3) & (PRIMES < 4_000_000)]:
        p_ = float(p_)
        C0 *= ((p_ - 1) ** 2 + 1) / (p_ * (p_ - 2))
    out(f"  Rev. 1: C0 = prod_(p>=3) ((p-1)^2+1)/(p(p-2)) = {C0:.6f} (p < 4e6; cola < exp(2/4e6))  -> C0 |kappa0| < {2.3 * 3e-10:.1e}")
    S2 = G * (AL / A_C) * W(1 / A_C)
    out(f"  control: e^g (alpha/0,09) omega(1/0,09) = {S2:.6f} = masa de los 0,09-asperos en unidades XV(z)")
    # Presupuesto y franjas retirables por valor absoluto
    Ud, rho = dickman(1e-3)

    def rh(u):
        return float(np.interp(u, Ud, rho, right=0.0))

    def cminus(t, kap):
        return 4 * AL * G * rh(1 / (2 * t) - kap)

    out("\n  Presupuesto (unidades XV_N(z)):")
    out(f"    margen conservador 0fe600d ............................ {M_CONS:.6f}")
    out(f"    - fibras exteriores b <= N^0,09 (cota certificada 273bb89) -{C09_CERT:.6f}")
    out(f"    = presupuesto para R ................................... {M_CONS - C09_CERT:.6f}")
    out(f"    umbral pedido ............................................ {TARGET:.6f}  (reserva {M_CONS - C09_CERT - TARGET:.6f})")
    out(f"    |M0| (principal local, Prop. M) ......................... {abs(M0):.2e}")
    out("  Franja b en (N^0,09, N^t2] retirada por valor absoluto (Prop. V', coste Dickman, modelo Lichtman kappa=1/2 / BV kappa=1):")
    for kap, nm in ((0.5, "Lichtman"), (1.0, "BV")):
        base = cminus(A_C, kap)
        for t2 in (0.092, 0.095, 0.0975, 0.10, 0.105, AL):
            cost = cminus(t2, kap) - base
            out(f"    {nm:8s} t2 = {t2:.4f}: coste {cost:.6f}; queda para el resto {TARGET - cost:+.6f}")
    out(f"  Candidata C1 (toda la franja (N^0,09, z) por valor absoluto): coste Lichtman "
        f"{cminus(AL, 0.5) - cminus(A_C, 0.5):.6f} > {TARGET} -> FALLA (LUMINA certifica c^-(alpha) > 0,00450)")
    return dict(M0=M0, L0=L0)


# ---------------------------------------------------------------------------
# (D) Testigos numericos de C2/C3 (diagnostico)
# ---------------------------------------------------------------------------
def XV(N, z):
    V = 1.0
    for p in PRIMES[PRIMES < z]:
        p = int(p)
        if N % p:
            V *= 1 - 1 / (p - 1)
    return (N / math.log(N)) * V


def parte_D():
    out("\n" + "=" * 78)
    out("(D) Testigos de las candidatas C2 (sup x L1) y C3 (L2) [N, diagnostico]")
    out("=" * 78)
    out("  X = N/log N.  C3: |I_m| <= ||S||_2 ||G||_2 >= sqrt(pi(N) (pi(N) - pi(y)))  (cota inferior del producto)")
    out("      N          pi(N)   XV(z)      S_N(1)   S_N(1)/pi(N)  sqrt(pi(pi-pi(y)))/(0,00238 XV)")
    for N in (100_000, 300_000, 1_000_000, 2_000_000, 3_999_998):
        z = N ** AL
        y = N ** ETA
        piN = int(np.count_nonzero(PRIMES < N))
        piy = int(np.count_nonzero(PRIMES < y))
        xv = XV(N, z)
        S1 = box_sum(N, 1)
        l2 = math.sqrt(piN * (piN - piy)) / (TARGET * xv)
        out(f"  {N:>9}  {piN:>8}  {xv:>9.1f}  {S1:>+8d}   {S1 / piN:+.4f}       {l2:10.1f}")
    out("  (la ultima columna crece como ~0,2 log N / 0,00238: C3 falla para todo N grande; prueba en la nota)")
    out("\n  C2: int_0^1 |S(theta)| d theta (FFT, rejilla 4N) frente a sqrt(N)  [Vaughan 1988, con pesos log p: >> sqrt(N); sin pesos se deduce >> sqrt(N)/log N]")
    for N in (2 ** 16, 2 ** 18, 2 ** 20, 2 ** 21):
        M = 4 * N
        a = np.zeros(M)
        a[PRIMES[PRIMES < N]] = 1.0
        Sv = np.fft.fft(a)
        L1 = float(np.mean(np.abs(Sv)))
        L2 = float(np.sqrt(np.mean(np.abs(Sv) ** 2)))
        out(f"    N = 2^{int(math.log2(N))}: ||S||_1 = {L1:9.1f}, sqrt(N) = {math.sqrt(N):8.1f}, cociente {L1 / math.sqrt(N):.3f}, "
            f"||S||_1 / sqrt(N/log N) = {L1 / math.sqrt(N / math.log(N)):.3f}; "
            f"||S||_2 = {L2:8.1f} = sqrt(pi(N))")


if __name__ == "__main__":
    out(f"Criba hasta {NMAX}: {time.time() - T0:.1f} s")
    parte_A()
    parte_C()
    parte_D()
    out(f"\nTiempo total: {time.time() - T0:.1f} s")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            fh.write("\n".join(OUT) + "\n")
