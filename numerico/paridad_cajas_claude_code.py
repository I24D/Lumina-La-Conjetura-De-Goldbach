# -*- coding: utf-8 -*-
"""
Procedencia
-----------
Agente: Claude Code (modelo claude-opus-5-5). Fecha: 2026-12-13.
Encargo: LUMINA via Dal, tras su auditoria 3d05bf6 de 4b85cee: orden l > P+(m) en C; pesos por cajas de
         0fe600d; primer prefijo de truncamiento interior que sobrevive a nivel real; cota firmada de una
         franja genuina transportada al balance con -G(N); primer bloqueo con rango y testigo.
Nota: investigacion-paridad-cajas-claude-code.md.
Metodo: (A) orden en C: testigo exacto de LUMINA (N = 1011410452338) reproducido con Miller-Rabin
            determinista; en juguetes, C por enumeracion de pares (l, m) con l > P+(m) = cubo canonico, y la
            version sin orden difiere;
        (B) mapa de truncamiento de los pesos por cajas de 0fe600d con exponentes reales, en aritmetica
            racional exacta (Fraction): umbrales por familia de fibras y por prefijo de Rosser j;
        (C) testigos enteros a exponentes reales del primer prefijo superviviente (fibra de Chen mejorada,
            j = 1) y del primer prefijo interior de Buchstab (j = 3), con margen >= 5e-4 en el exponente,
            muy por encima de xi = 1e-7, rho = 1e-10 y del redondeo de cajas;
        (D) masas en la medida modelo g de las franjas generadas por esos prefijos (integracion numerica);
        (E) familia de prueba Lambda_c = g (1 + c lambda): umbral c0 y tabla del Teorema P.
Estado: (A) [T] casos finitos (assert; identidades exactas, sin pre-registro).
        (B) [T] desigualdades racionales exactas (limite xi, rho, tau -> 0, con margen explicito).
        (C) [T] para el soporte combinatorio de los pesos (regla de cortes de Rosser en los extremos de caja);
            el auxiliar sobre primos < u = C^(eps^2) es trivial a estas escalas para eps <= 1e-2.
        (D) [T] formula de la masa en g; valores [N]; como prediccion para primos [H].
        (E) [T] dados los Lemas B.2-B.4 de 0dc3e97 (con B.2 y B.3 en la forma de 8747403).
Fuentes: 0fe600d (pesos por cajas), 3d05bf6 y 8747403 (LUMINA), 4b85cee, 0dc3e97, 218e7b7.
Uso: uv run --system-certs --no-project --with numpy python -I -u <este archivo> [salida.txt]
"""
import math
import sys
import time
from fractions import Fraction as Fr

import numpy as np

T0 = time.time()
OUT = []


def out(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.append(s)


EG = math.exp(0.5772156649015329)
TARGET = 0.002079
KAPPA0_ABS = 7.63e-10
MFRAK = 0.14983  # cota inferior certificada de sum beta g / XV con los pesos por cajas (0fe600d, 0dc3e97 B.4)


# ---------------------------------------------------------------- primalidad y factorizacion exactas
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)  # determinista para n < 3.3e24


def is_prime(n):
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


assert max(MR_BASES) < 3.3e24


# ---------------------------------------------------------------- criba para juguetes
NMAX = 2_000_000
spf = np.zeros(NMAX + 1, dtype=np.int32)
for i in range(2, int(NMAX ** 0.5) + 1):
    if spf[i] == 0:
        seg = spf[i * i::i]
        seg[seg == 0] = i
        spf[i * i::i] = seg
_idx = np.arange(NMAX + 1)
_z = (spf == 0) & (_idx >= 2)
spf[_z] = _idx[_z]
ISP = (spf == _idx) & (_idx >= 2)
PRIMES = np.nonzero(ISP)[0]
assert int((PRIMES < 10 ** 6).sum()) == 78498
LPF = np.ones(NMAX + 1, dtype=np.int32)  # mayor primo
for p in PRIMES:
    LPF[p::p] = p
OM = np.zeros(NMAX + 1, dtype=np.int8)
m_ = _idx.copy()
m_[0] = 1
for _ in range(25):
    big = m_ > 1
    if not big.any():
        break
    pp = spf[m_]
    pp[~big] = 1
    m_ = np.where(big, m_ // np.maximum(pp, 1), m_)
    OM += big.astype(np.int8)
LAM = np.where(OM % 2 == 0, 1, -1).astype(np.int64)
del m_, _idx, _z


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


def upper_weight_at(L, P, fac_m):
    """Rosser superior (beta = 2) puro: U(m) = sum_{e | (m, P(P)), e en D+(L)} mu(e)."""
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


def beta2(n, fac, c, z, y, D, Dq):
    rc = 1 if (not fac or min(fac) >= c) else 0
    b2 = 2 * rc
    for b in fac:
        if c <= b < z or z <= b < y:
            mf = dict(fac)
            mf[b] -= 1
            if mf[b] == 0:
                del mf[b]
            if b < z:
                b2 -= 2 * upper_weight_at(D / b, b, mf)
            else:
                b2 -= upper_weight_at(Dq / b, z, mf)
    return b2


def tau2_formula(l, m, fm, c, z, y, D, Dq):
    """2 tau_l(m) segun la formula impresa de C (definida para todo m): fibra l < z: 2(U_l - r_l);
    Chen l en [z, y): U^(l) - r_z."""
    if c <= l < z:
        r = 1 if (not fm or min(fm) >= l) else 0
        return 2 * upper_weight_at(D / l, l, fm) - 2 * r
    if z <= l < y:
        r = 1 if (not fm or min(fm) >= z) else 0
        return upper_weight_at(Dq / l, z, fm) - r
    return 0


# ================================================================ (A) orden en C
def parte_A():
    out("=" * 78)
    out("(A) Orden l > P+(m) en el salto de holgura C  [T, casos finitos]")
    out("=" * 78)
    # A1. testigo de LUMINA (3d05bf6), Rosser puro de la nota 4b85cee
    r, b, s, p = 19, 20011, 30011, 1000000000039
    n = r * b * s
    N = n + p
    assert N == 1011410452338 and N % 2 == 0
    assert all(is_prime(j) for j in (r, b, s, p))
    assert r ** 80 < N ** 9 < b ** 80          # r < z <= b
    assert b ** 600 < N ** 221 < s ** 600      # b < y <= s
    assert b ** 256 < N ** 153 < (b * r ** 3) ** 256   # 19^3 >= D_q / 20011 > 1
    c19 = r ** 200 > N ** 19                   # 19 >= c = N^(19/200)
    lnN = math.log(N)
    z, y, c = N ** (9 / 80), N ** (221 / 600), N ** (19 / 200)
    D, Dq = N ** 0.5, N ** (153 / 256)
    fm = {r: 1, s: 1}
    t2 = tau2_formula(b, r * s, fm, c, z, y, D, Dq)          # par no canonico (l = 20011, m = 19*30011)
    lam_m = 1  # Omega(19*30011) = 2
    t2_b19 = tau2_formula(r, b * s, {b: 1, s: 1}, c, z, y, D, Dq)  # fibra b = 19, cofactor 20011*30011
    assert t2 == 1 and t2_b19 == 0 and c19
    out(f"  OK  testigo de LUMINA: N = {N}, p = {p}, n = 19*20011*30011; P+(n) = 30011 >= y, salto canonico 0;")
    out(f"      la formula sin orden suma lambda(m) tau_20011(19*30011) = +{lam_m * t2}/2 (y 0 en la fibra 19)")

    # A2. juguetes: C por enumeracion ordenada = cubo canonico; la version sin orden difiere
    for (N, al, eta, ac, th, thq) in [(1_000_000, 0.25, 0.36, 0.15, 0.50, 0.55),
                                      (1_999_998, 0.30, 0.40, 0.12, 0.55, 0.60)]:
        z, y, c, D, Dq = N ** al, N ** eta, N ** ac, N ** th, N ** thq
        canon = 0
        for p in PRIMES[PRIMES < N]:
            n = N - int(p)
            if n < 2:
                continue
            l = int(LPF[n])
            if n % (l * l) == 0 or not (c <= l < y):
                continue
            m = n // l
            fm = factor(m) if m > 1 else {}
            canon += (int(LAM[m]) if m > 1 else 1) * tau2_formula(l, m, fm, c, z, y, D, Dq)
        ordered = unordered = 0
        extra_nz = 0
        for l in PRIMES[(PRIMES >= c) & (PRIMES < y)]:
            l = int(l)
            for m in range(1, (N - 1) // l + 1):
                if m % l == 0 or not ISP[N - l * m]:
                    continue
                fm = factor(m) if m > 1 else {}
                v = (int(LAM[m]) if m > 1 else 1) * tau2_formula(l, m, fm, c, z, y, D, Dq)
                unordered += v
                if m == 1 or int(LPF[m]) < l:
                    ordered += v
                elif v:
                    extra_nz += 1
        assert ordered == canon
        assert unordered != ordered
        out(f"  OK  N = {N}: C ordenado (l > P+(m)) = cubo canonico = {canon}/2; sin orden = {unordered}/2 "
            f"({extra_nz} pares no canonicos con aporte no nulo)")


# ================================================================ (B) mapa de truncamiento
AL, ETA, AC, KAP = Fr(9, 80), Fr(221, 600), Fr(19, 200), Fr(7, 32)
TT, B1, TSTAR = Fr(5089, 20000), Fr(25, 128), Fr(57, 224)


def L1(t):
    return (1 + t) / 2 if t <= B1 else 1 - (KAP + 3 * t) / 2


def parte_B():
    out("\n" + "=" * 78)
    out("(B) Mapa de truncamiento de los pesos por cajas de 0fe600d a exponentes reales  [T, aritmetica exacta]")
    out("=" * 78)
    assert TT < TSTAR and B1 < TT
    # Buchstab: corte interior P ~ b = N^t, nivel interior C_b = N^(L1(t) - t) = N^((1-t)/2)
    assert all(L1(t) == (1 + t) / 2 for t in (AC, AL))
    s_lo, s_hi = (1 - AL) / (2 * AL), (1 - AC) / (2 * AC)
    assert 3 < s_lo < s_hi < 5
    assert AL < Fr(1, 7)          # j = 1 nunca corta: 3t < (1-t)/2  <=>  t < 1/7
    assert AC > Fr(1, 11)         # j = 3 corta en toda la banda: 5t > (1-t)/2  <=>  t > 1/11
    mB = AC + Fr(3, 10) * (1 - AC)
    assert mB == Fr(733, 2000) and (1 - AC) / 10 < AC
    out(f"  Buchstab b = N^t, t in [{AC}, {AL}): s = log C_b / log P in ({float(s_lo):.4f}, {float(s_hi):.4f}) c (3, 5)")
    out(f"      j = 1 (p1^3 >= C_b): vacio (alpha < 1/7);  j = 3 (p1 p2 p3^3 >= C_b): activo para todo t > 1/11")
    out(f"      primer m con truncamiento j = 3: m = b p1 p2 p3 >= N^{mB} = N^{float(mB):.5f} (t = a_c, p_i ~ N^{float((1 - AC) / 10):.4f})")
    # Chen mejorado (switching): t in [alpha, T), corte interior z, C_q = N^(L1(t) - t)
    t1 = (Fr(57, 64) - 3 * AL) * Fr(2, 5)
    assert t1 == Fr(177, 800) and B1 < t1 < TT
    assert (1 - B1) / 2 > 3 * AL  # rama (1+t)/2: j = 1 inactivo
    th0 = t1 + AL
    assert th0 == Fr(267, 800)
    out(f"  Chen mejorado q = N^t, t in [alpha, T): C_q = N^(L1(t) - t); j = 1 (p1^3 >= C_q, p1 < z) activo  <=>  t > t1 = {t1} = {float(t1):.5f}")
    out(f"      primer m: m = p1 q con q -> N^t1, p1 -> z:  m >= N^{th0} = N^{float(th0):.5f}")
    mC3 = AL + Fr(3, 5) * (L1(AL) - AL)
    assert mC3 == Fr(303, 800)
    out(f"      j = 3 para t <= t1: primer m >= N^{mC3} = N^{float(mC3):.5f}")
    # Chen BV: t in [T, eta), C_q = N^(1/2 - t)
    assert Fr(1, 2) - TT < 3 * AL
    mBV = Fr(1, 6) + 2 * TT / 3
    assert (Fr(1, 2) - TT) / 3 < AL
    out(f"  Chen BV q = N^t, t in [T, eta): C_q = N^(1/2 - t); j = 1 activo en toda la banda; primer m >= N^{mBV} = N^{float(mBV):.5f}")
    # j >= 5 en Buchstab
    mB5 = min(t + Fr(5, 7) * ((1 - t) / 2) for t in (AC, AL))
    assert mB5 > th0
    firsts = {"Chen mejorado j=1": th0, "Chen BV j=1": mBV, "Buchstab j=3": mB, "Chen mejorado j=3": mC3, "Buchstab j=5": mB5}
    first = min(firsts, key=firsts.get)
    assert first == "Chen mejorado j=1"
    out(f"  OK  primer prefijo superviviente (por tamano de m): {first}, umbral N^{th0}; "
        f"soporte exacto beta_N(m) = r_z W0 - Phi_fr - Phi_aux para 1 < m < N^(267/800 - O(xi))")
    out("      orden: " + ", ".join(f"{k} {float(v):.5f}" for k, v in sorted(firsts.items(), key=lambda kv: kv[1])))
    return t1


# ================================================================ (C) testigos enteros a exponentes reales
MARGIN = 5e-4


def check_side(lhs_log, rhs_log, lnN, want_less, margins):
    """Comprueba lhs < rhs (o >=) con margen MARGIN en exponente de N y registra el margen."""
    d = (rhs_log - lhs_log) / lnN
    margins.append(abs(d))
    assert (d > MARGIN) if want_less else (d < -MARGIN), (lhs_log, rhs_log, d)
    return True


def L1f(t):
    return (1 + t) / 2 if t <= 25 / 128 else 1 - (7 / 32 + 3 * t) / 2


def box_upper_weight(primes_int, K_log, margins):
    """Peso superior de Rosser sobre los primos interiores dados (decrecientes), cortes cubicos en j impar
    al nivel log C = K_log. Cada comparacion se registra con su margen (el redondeo de cajas y xi, rho la
    desplazan menos que MARGIN)."""
    Lp = sorted(primes_int, reverse=True)
    S = 1
    stack = [(0.0, 0, 0)]
    while stack:
        lp, j, start = stack.pop()
        for i in range(start, len(Lp)):
            q = Lp[i]
            jj = j + 1
            if jj % 2 == 1:
                cut = lp + 3 * math.log(q)
                margins.append(abs(K_log - cut) / LN_CUR[0])
                assert abs(K_log - cut) / LN_CUR[0] > MARGIN
                if cut >= K_log:
                    continue
            S += -1 if jj % 2 else 1
            stack.append((lp + math.log(q), jj, i + 1))
    return S


LN_CUR = [1.0]


def beta_box(fac, N, margins):
    """beta(n) con la regla de soporte de los pesos por cajas de 0fe600d a exponentes reales:
    Buchstab b in [c, z): primos interiores < b, C_b = N^((1-t_b)/2);
    Chen q in [z, N^T): primos interiores < z, C_q = N^(L1(t_q) - t_q);  Chen q in [N^T, y): C_q = N^(1/2 - t_q).
    Devuelve 2 beta (entero) y la lista de terminos."""
    lnN = math.log(N)
    LN_CUR[0] = lnN
    ac, al, eta, T = 19 / 200, 9 / 80, 221 / 600, 5089 / 20000
    for q in fac:  # pertenencia a las bandas con margen
        tq = math.log(q) / lnN
        for edge in (ac, al, eta, T):
            margins.append(abs(tq - edge))
            assert abs(tq - edge) > MARGIN
    primes = sorted(fac)
    assert all(fac[q] == 1 for q in primes)
    rc = 1 if min(primes) >= N ** ac else 0
    b2 = 2 * rc
    terms = [("r_c", 2 * rc)]
    for q in primes:
        tq = math.log(q) / lnN
        rest = [p for p in primes if p != q]
        if ac <= tq < al:
            interior = [p for p in rest if p < q]
            U = box_upper_weight(interior, (1 - tq) / 2 * lnN, margins)
            b2 -= 2 * U
            terms.append((f"Buchstab {q}", -2 * U))
        elif al <= tq < eta:
            interior = [p for p in rest if math.log(p) / lnN < al]
            K = (L1f(tq) - tq) if tq < T else (0.5 - tq)
            U = box_upper_weight(interior, K * lnN, margins)
            b2 -= U
            terms.append((f"Chen {q}", -U))
    return b2, terms


def find_witness(N, core, lmin_exp=0.99):
    """Busca l primo, l > y, con n = core * l < N, n >= N^lmin_exp y N - n primo (descendente)."""
    l = (N - 1) // core
    lo = int(N ** lmin_exp) // core
    while l > lo:
        if is_prime(l) and is_prime(N - core * l):
            return l
        l -= 1
    raise RuntimeError("sin testigo")


def parte_C():
    out("\n" + "=" * 78)
    out("(C) Testigos enteros a exponentes reales (pesos por cajas, margen >= 5e-4 en el exponente)  [T]")
    out("=" * 78)
    res = {}
    # C1: primer prefijo superviviente: fibra de Chen mejorada, j = 1
    N = 10 ** 12
    p1, q = 19, 601
    assert is_prime(p1) and is_prime(q)
    l = find_witness(N, p1 * q)
    n = p1 * q * l
    p = N - n
    assert is_prime(l) and is_prime(p)
    margins = []
    b2, terms = beta_box({p1: 1, q: 1, l: 1}, N, margins)
    lam = -1
    tq = math.log(q) / math.log(N)
    assert 177 / 800 < tq < 5089 / 20000 and b2 == -1
    m = p1 * q
    b2m, _ = beta_box({p1: 1, q: 1}, N, [])
    assert b2m == -1  # beta_N(p1 q) = -1/2: a_m = -lambda(m) beta_N(m) = +1/2
    assert l > N ** (221 / 600)
    out(f"  OK  C1 (Chen mejorado, j = 1): N = 10^12, p = {p}, n = {p1}*{q}*{l}")
    out(f"      t_q = {tq:.5f} in (177/800, T); 19^3 >= C_q: beta(n) = {b2}/2, lambda(n) = -1, lambda beta = +1/2;"
        f" beta_N({m}) = -1/2, a_m = +1/2; l >= y (lado alineado); margen minimo {min(margins):.4f}")
    out("      terminos de 2 beta(n): " + ", ".join(f"{k} {v:+d}" for k, v in terms))
    res["C1"] = (N, p, n)
    # C2: primer prefijo interior de Buchstab, j = 3
    N = 10 ** 18
    bb, q1, q2, q3 = 103, 101, 97, 89
    assert all(is_prime(x) for x in (bb, q1, q2, q3))
    core = bb * q1 * q2 * q3
    l = find_witness(N, core)
    n = core * l
    p = N - n
    assert is_prime(l) and is_prime(p) and l > N ** (221 / 600)
    margins = []
    b2, terms = beta_box({bb: 1, q1: 1, q2: 1, q3: 1, l: 1}, N, margins)
    assert b2 == -2  # beta(n) = -1
    b2m, _ = beta_box({bb: 1, q1: 1, q2: 1, q3: 1}, N, [])
    assert b2m == -2  # beta_N(m) = -1, lambda(m) = +1: a_m = +1
    out(f"  OK  C2 (Buchstab interior, j = 3): N = 10^18, p = {p}, n = {bb}*{q1}*{q2}*{q3}*{l}")
    out(f"      101*97*89^3 >= C_103: beta(n) = {b2 // 2}, lambda(n) = -1, lambda beta = +1; beta_N(m) = -1, a_m = +1;"
        f" margen minimo {min(margins):.4f}")
    out("      terminos de 2 beta(n): " + ", ".join(f"{k} {v:+d}" for k, v in terms))
    res["C2"] = (N, p, n)
    return res


# ================================================================ (D) masas en g
def parte_D():
    out("\n" + "=" * 78)
    out("(D) Masas en la medida modelo g (unidades XV)  [T formula; valores N; como prediccion para primos: H]")
    out("=" * 78)
    A = 9 / 80
    T = 5089 / 20000
    t1 = 177 / 800

    def K(t):
        return (57 / 64 - 2.5 * t) if t < T else (0.5 - t)

    def mass_T1(a, b, n):
        t = a + (np.arange(n) + 0.5) * (b - a) / n
        lo = np.array([K(x) / 3 for x in t])
        aa = 1 - t
        inner = np.where(lo < A, (np.log(A / (aa - A)) - np.log(lo / (aa - lo))) / aa, 0.0)
        return 0.5 * EG * A * float(np.sum(inner / t)) * (b - a) / n

    vals = {}
    for n in (20000, 40000):
        vals[n] = (mass_T1(t1, T, n), mass_T1(T, 221 / 600, n))
    sw, bv = vals[40000]
    assert abs(sum(vals[20000]) - sum(vals[40000])) < 1e-8
    T1g = sw + bv
    out(f"  T1 = 1/2 #{{N-p = p1 q l: q en (N^t1, y), p1 en [C_q^(1/3), z)}}: g = {T1g:.6f} "
        f"(mejorado {sw:.6f} + BV {bv:.6f}) = {T1g / TARGET:.1f} x meta")
    out(f"      barrera de tipo I de una cota superior aislada (Omega impar, nu-): 2 T1^g = {2 * T1g:.6f} = {2 * T1g / TARGET:.1f} x meta")

    # T3B: n = b p1 p2 p3 l, b in [c, z), p3 < p2 < p1 < b, p1 p2 p3^3 >= C_b; lambda beta = +1
    def mass_T3B(nt, ns):
        ac = 19 / 200
        total = 0.0
        tg = ac + (np.arange(nt) + 0.5) * (A - ac) / nt
        for t in tg:
            Kb = (1 - t) / 2
            s1 = (np.arange(ns) + 0.5) * t / ns
            S1, S2 = np.meshgrid(s1, s1, indexing="ij")
            ok = S2 < S1
            lo = (Kb - S1 - S2) / 3
            ok &= lo < S2
            lo = np.maximum(lo, 1e-12)
            Aa = 1 - t - S1 - S2
            inner = np.where(ok, (np.log(S2 / (Aa - S2)) - np.log(lo / (Aa - lo))) / Aa, 0.0)
            total += float(np.sum(inner / (S1 * S2))) * (t / ns) ** 2 / t
        return EG * A * total * (A - ac) / nt

    a1, a2 = mass_T3B(40, 400), mass_T3B(80, 800)
    assert abs(a1 - a2) < 2e-6
    out(f"  T3^B = #{{N-p = b p1 p2 p3 l: b en [c, z), p1 p2 p3^3 >= C_b}}: g = {a2:.6f} (control {a1:.6f}) = {a2 / TARGET:.2f} x meta")
    return T1g, a2


# ================================================================ (E) familia Lambda_c y Teorema P
def parte_E(T1g):
    out("\n" + "=" * 78)
    out("(E) Familia de prueba Lambda_c = g (1 + c lambda), c in [-1, 1]  [T dados B.2-B.4 de 0dc3e97]")
    out("=" * 78)
    c0 = (TARGET + KAPPA0_ABS) / MFRAK
    out(f"  R_c[Lambda_c] >= (kappa0' + c M - o(1)) XV con M >= {MFRAK} (pesos por cajas) y |kappa0'| <= 7.63e-10")
    out(f"  umbral: R_c[Lambda_c] > 0,002079 XV para todo c > c0 = {c0:.6f}")
    Gg = EG * 9 / 80
    P2g = 0.260966  # capa Omega = 2 z-aspera con sus pesos (4b85cee, parte B)
    out("      c        R_c >=     T1        G         T1/G      P2 (par)")
    for c in (0.0, c0, 0.02, 0.1, 0.5, 1.0):
        R = -KAPPA0_ABS + c * MFRAK
        t1c, gc, p2c = (1 - c) * T1g, (1 - c) * Gg, (1 + c) * P2g
        ratio = t1c / gc if gc > 0 else float("nan")
        out(f"      {c:.6f}  {R:+.6f}  {t1c:.6f}  {gc:.6f}  {ratio:.6f}  {p2c:.6f}")
        if c > c0:
            assert R > TARGET
    out(f"  OK  la razon T1/G (misma paridad) no depende de c: {T1g / Gg:.6f}; R_c[Lambda_c] > meta para c > c0")
    prec_single = c0
    prec_ratio = (1 + c0) / (1 - c0)
    out(f"  precision minima de una entrada de paridad cruzada que excluya (c0, 1]:")
    out(f"      cota superior de una franja par <= (1 + c0) x su valor en g = {1 + prec_single:.6f} x")
    out(f"      cota inferior de una franja impar >= (1 - c0) x su valor en g = {1 - prec_single:.6f} x")
    out(f"      comparacion par/impar E <= k O con k <= {prec_ratio:.6f} x (E^g / O^g)")
    return c0


if __name__ == "__main__":
    parte_A()
    parte_B()
    parte_C()
    T1g, T3g = parte_D()
    parte_E(T1g)
    out(f"\nTiempo total: {time.time() - T0:.1f} s")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            fh.write("\n".join(OUT) + "\n")
