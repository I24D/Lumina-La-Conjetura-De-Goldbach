# -*- coding: utf-8 -*-
"""
Procedencia
-----------
Agente: Claude Code (modelo claude-opus-5-5). Fecha: 2026-12-13.
Encargo: LUMINA via Dal, "Ataque A" sobre R_c(N) con c = N^0,095 (a partir de 218e7b7 y 9aab818).
Nota: investigacion-paridad-ataqueA-claude-code.md.
Metodo: (A) comprobaciones exactas (aritmetica entera, todo x2) de la descomposicion de R_c por el
        mayor primo l = P+(n), n = l m en orden canonico: beta_{N,c}(n) = 0 si P+(n) < c; termino n = 1;
        terminos con l^2 | n; clases no reducidas (m, N) > 1; suma por franjas diadicas de m
        recalculada con un criba independiente del mayor primo;
        (B) kappa0 para c = N^0,095: forma cerrada -e^g (alpha/0,095) rho(1/0,095 - 1)/(1/0,095), con
        Richardson, y cota rigurosa gruesa por la identidad integral de Dickman (metodo de LUMINA, 9aab818);
        (C) tabla del deficit de la criba conmutada (linear sieve: F, f) frente a lo requerido;
        (D) masas descriptivas por franjas de m en casos de juguete.
Estado: (A) [T] comprobado en casos finitos (identidades exactas, assert; sin pre-registro).
        (B) [N] y cota rigurosa gruesa [T]. (C) [N] valores de f y F (ecuaciones con retardo).
        (D) [N] descriptivo: no prueba nada para N grande.
Fuentes: investigacion-paridad-residual-conjunto-claude-code.md (16f4f7b, 218e7b7); LUMINA 9aab818, 0fe600d.
        (D) [H] masas de Hardy-Littlewood de las franjas principales.
Uso: uv run --system-certs --no-project --with numpy python -I -u <este archivo> [salida.txt]
"""
import math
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


G = math.exp(0.5772156649015329)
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
PRIMES = np.nonzero(isprime)[0]
assert len(PRIMES) == 283146 and int((PRIMES < 10 ** 6).sum()) == 78498  # pi(4e6), pi(1e6)
# mayor factor primo, criba INDEPENDIENTE (recorre primos crecientes y sobrescribe)
lpf = np.ones(NMAX + 1, dtype=np.int32)
for p in PRIMES:
    lpf[p::p] = p
Om = np.zeros(NMAX + 1, dtype=np.int8)
m_ = _idx.copy()
m_[0] = 1
for _ in range(25):
    big = m_ > 1
    if not big.any():
        break
    pp = spf[m_]
    pp[~big] = 1
    m_ = np.where(big, m_ // np.maximum(pp, 1), m_)
    Om += big.astype(np.int8)
LAM = np.where(Om % 2 == 0, 1, -1).astype(np.int64)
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
    """U(m) = sum_{e | (m, P(P)), e en D+(L)} mu(e) (Rosser superior, beta = 2)."""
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
    """2 beta_{N,c}(n) con los pesos de Rosser de la nota (fibras b en [c,z) a nivel D/b, Chen q en [z,y) a nivel Dq/q)."""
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


def parte_A():
    out("=" * 78)
    out("(A) Ataque A: descomposicion de R_c por el mayor primo l = P+(n), n = l m  [T, casos finitos]")
    out("=" * 78)
    casos = [
        (1_000_000, 0.25, 0.36, 0.15, 0.50, 0.55),
        (1_999_998, 0.30, 0.40, 0.12, 0.55, 0.60),
        (3_999_998, 0.22, 0.368, 0.14, 0.50, 0.5977),
        (4_000_000, 9 / 80, 221 / 600, 0.095, 0.50, 153 / 256),  # exponentes reales, c = N^0,095 (juguete)
    ]
    for (N, al, eta, ac, th, thq) in casos:
        t1 = time.time()
        z, y, c, D, Dq = N ** al, N ** eta, N ** ac, N ** th, N ** thq
        R2 = 0
        n1 = 0
        sq2 = 0
        nonred2 = 0
        nonred_cnt = 0
        smooth_nonzero = 0
        bil_cnt = 0
        zy = z * y
        fr_Pprim = fr_Pneg = fr_Q = 0  # franja m en [z, zy): m primo (+), lambda(m)=+1 con beta<0 (+), negativos
        fr_Q_terms = defaultdict(int)
        fr_sq = fr_sq_cnt = fr_sq_viol = 0
        bands = defaultdict(int)       # (Omega(m), j diadico) -> 2 * sum -lambda(m) beta(n)
        bands_abs = defaultdict(int)
        by_sign = defaultdict(int)     # signo de -lambda(m) beta -> suma
        for p in PRIMES[PRIMES < N]:
            n = N - int(p)
            fac = factor(n) if n > 1 else {}
            b2 = beta2(n, fac, c, z, y, D, Dq)
            lam = int(LAM[n]) if n > 1 else 1
            R2 += lam * b2
            if n == 1:
                n1 += lam * b2
                continue
            l = int(lpf[n])
            assert l == max(fac)
            if l < c and b2 != 0:
                smooth_nonzero += 1
            if n % (l * l) == 0:
                sq2 += lam * b2
                continue
            m = n // l
            assert int(lpf[m]) < l if m > 1 else True
            if math.gcd(m, N) > 1:
                nonred2 += lam * b2
                nonred_cnt += 1
                # (m, N) > 1 obliga a p | (m, N): p es un primo de N
                assert N % int(p) == 0 and m % int(p) == 0
            lm = int(LAM[m]) if m > 1 else 1
            assert lam == -lm
            if l >= y:
                # Prop. A(e): para l >= y el peso solo depende de m (cajas b|m, q|m, e|m): beta(l m) = beta_N(m)
                assert b2 == beta2(m, factor(m) if m > 1 else {}, c, z, y, D, Dq)
                bil_cnt += 1
            j = int(math.log2(m)) if m > 1 else -1
            key = (int(Om[m]) if m > 1 else 0, j)
            bands[key] += -lm * b2
            if z <= m < zy:
                contrib = -lm * b2
                fm = factor(m)
                if any(e >= 2 and q >= z for q, e in fm.items()):
                    # cuadrado pertinente q^2 | m, q >= z: se aparta (coste << N^{1-alpha+o(1)})
                    fr_sq += abs(b2)
                    fr_sq_cnt += 1
                    if contrib < 0 or (lm == 1 and b2 > 0):
                        fr_sq_viol += 1
                elif contrib < 0:
                    # Lema S: el tipo (a) (lambda(m)=+1, beta>0) es vacio si m < zy
                    assert lm == -1 and int(Om[m]) >= 3 and b2 < 0
                    fr_Q += -contrib
                    fr_Q_terms[int(Om[m])] += -contrib
                elif isprime[m]:
                    assert b2 in (0, 1, 2)
                    fr_Pprim += contrib
                else:
                    fr_Pneg += contrib
            bands_abs[key] += abs(b2)
            by_sign[1 if -lm * b2 > 0 else (-1 if -lm * b2 < 0 else 0)] += -lm * b2
        assert smooth_nonzero == 0, "beta debe anularse si P+(n) < c"
        tot = n1 + sq2 + sum(bands.values())
        assert tot == R2
        V = 1.0
        for q in PRIMES[PRIMES < z]:
            if N % int(q):
                V *= 1 - 1 / (int(q) - 1)
        XV = (N / math.log(N)) * V
        out(f"\nN = {N}, alpha = {al:.4f}, eta = {eta:.4f}, c = N^{ac} = {c:.2f}, z = {z:.2f}, y = {y:.2f}  (XV = {XV:.1f})")
        out("  OK  beta_{N,c}(n) = 0 para todo n = N - p con P+(n) < c")
        out(f"  OK  R_c = [n = 1] + [l^2 | n] + sum_m (-lambda(m)) A_m(N), con l = P+(n) de la criba independiente; "
            f"lambda(n) = -lambda(m) en todos los terminos")
        out(f"  OK  beta(l m) = beta_N(m) en los {bil_cnt} terminos con l = P+(n) >= y (forma bilineal; cajas sobre m)")
        out(f"  OK  clases no reducidas (m, N) > 1: {nonred_cnt} terminos, todos con p | (m, N)")
        out(f"  [N] R_c = {R2 / 2:+.1f} = {R2 / 2 / XV:+.5f} XV;  n = 1: {n1 / 2:+.1f};  l^2 | n: {sq2 / 2:+.1f};  "
            f"no reducidas: {nonred2 / 2:+.1f}")
        out(f"  [N] parte positiva de -lambda(m)beta: {by_sign[1] / 2:+.1f} ({by_sign[1] / 2 / XV:+.4f} XV); "
            f"parte negativa: {by_sign[-1] / 2:+.1f} ({by_sign[-1] / 2 / XV:+.4f} XV)")
        agg = defaultdict(lambda: [0, 0])
        for (om, j), v in bands.items():
            agg[om][0] += v
            agg[om][1] += bands_abs[(om, j)]
        out("  [N] por Omega(m): " + "; ".join(f"Omega(m)={k}: firmado {v[0] / 2 / XV:+.4f}, |.| {v[1] / 2 / XV:.4f}"
                                              for k, v in sorted(agg.items())))
        out(f"  OK  Lema S en la franja m in [z, zy) = [{z:.1f}, {zy:.1f}), m sin q^2 con q >= z: todo termino de signo negativo "
            f"tiene lambda(m) = -1, Omega(m) >= 3 y beta < 0; m primo da 2beta in {{0,1,2}}")
        out(f"  [N] cuadrados pertinentes apartados (q^2 | m, q >= z): {fr_sq_cnt} terminos, sum|beta| = {fr_sq / 2:.1f} "
            f"({fr_sq / 2 / XV:.5f} XV); de ellos {fr_sq_viol} violarian el Lema S (p.ej. n = 593 * 41^2 con N = 10^6)")
        out(f"  [N] franja: P_prim = {fr_Pprim / 2 / XV:+.4f} XV, P_otros = {fr_Pneg / 2 / XV:+.4f} XV, Q = {fr_Q / 2 / XV:.4f} XV, "
            f"Q/(P_prim+P_otros) = {fr_Q / max(fr_Pprim + fr_Pneg, 1):.4f}; Q por Omega(m): "
            + ", ".join(f"{k}: {v / 2 / XV:.4f}" for k, v in sorted(fr_Q_terms.items())))
        out(f"  ({time.time() - t1:.1f} s)")


def dickman(h, umax=40.0):
    """rho por la forma integral estable u rho(u) = int_{u-1}^{u} rho (trapecio implicito, todo positivo)."""
    D1 = int(round(1 / h))
    n = int(round(umax / h)) + 1
    U = np.arange(n) * h
    r = np.ones(n)
    run = float(sum(r[1:D1]))  # j = 1..D1-1; el primer paso del bucle lo desplaza a j = 2..D1
    for i in range(D1 + 1, n):
        run += r[i - 1] - r[i - D1]          # ahora run = sum_{j=i-D1+1}^{i-1} r[j]
        r[i] = h * (0.5 * r[i - D1] + run) / (U[i] - 0.5 * h)
    return U, r


def I_ein(a):
    """int_0^a (e^t - 1)/t dt = sum_{j>=1} a^j/(j j!) (serie positiva)."""
    t, s, j = a, 0.0, 1
    while True:
        term = t / j
        s += term
        if term < 1e-18 * s:
            break
        j += 1
        t *= a / j
    return s


def parte_B():
    out("\n" + "=" * 78)
    out("(B) kappa0' para el corte c = N^0,095  [N + cota rigurosa]")
    out("=" * 78)
    al, ac = 9 / 80, 0.095
    u = 1 / ac
    v = u - 1
    vals = {}
    for h in (1e-3, 5e-4):
        U, r = dickman(h, 12.0)
        vals[h] = r
        k = lambda x: r[int(round(x / h))]
        out(f"  h = {h}: rho(3) = {k(3):.10f} (lit. 0.0486083883), rho(4) = {k(4):.10e} (lit. 4.910925648e-3), "
            f"rho(10) = {k(10):.6e} (lit. 2.770e-11)")
    U1, r1 = dickman(1e-3, 12.0)
    U2, r2 = dickman(5e-4, 12.0)
    a1 = float(np.interp(v, U1, r1))
    a2 = float(np.interp(v, U2, r2))
    rich = (4 * a2 - a1) / 3
    k0 = -G * (al / ac) * rich / u
    out(f"  rho({v:.4f}): h=1e-3 {a1:.6e}, h=5e-4 {a2:.6e}, Richardson {rich:.6e}")
    out(f"  kappa0' = -e^g (alpha/0,095) rho(u-1)/u = {k0:+.4e}  (negativo; Rev. 1 daba -3,7e-12 para c = N^0,09)")
    # comprobacion de la transformada de Laplace: int_0^inf rho(u) e^{a u} du = exp(g + I(a))
    for a in (1.0, 2.0):
        num = float(np.trapezoid(r2 * np.exp(a * U2), U2)) if hasattr(np, "trapezoid") else float(np.trapz(r2 * np.exp(a * U2), U2))
        out(f"  Laplace a = {a}: numerico {num:.8f} vs exp(g + I(a)) = {G * math.exp(I_ein(a)):.8f}")
    # cota rigurosa: rho decreciente => rho(v) e^{av}(1-e^{-a})/a <= int_{v-1}^{v} rho e^{au} <= exp(g + I(a))
    best = min((a * G * math.exp(I_ein(a)) * math.exp(-a * v) / (1 - math.exp(-a)), a)
               for a in np.arange(1.0, 6.0, 0.01))
    rho_ub = best[0] * (1 + 1e-9)
    out(f"  cota: rho(v) <= a e^(g + I(a)) e^(-a v) / (1 - e^-a); optimo a = {best[1]:.2f}: rho({v:.4f}) <= {rho_ub:.4e}")
    assert rich <= rho_ub
    k0ub = G * (al / ac) * rho_ub / u
    out(f"  => |kappa0'| <= {k0ub:.3e} [T];  C0 |kappa0'| <= 2,15 x {k0ub:.3e} = {2.15 * k0ub:.3e}")
    # metodo de LUMINA (9aab818) como contraste
    s3 = I_ein(3.0)
    out(f"  contraste (metodo de LUMINA): e^(-3(v-1)) exp(1 + I(3)) / v = {math.exp(-3 * (v - 1)) * math.exp(1 + s3) / v:.3e}")


def parte_D():
    out("\n" + "=" * 78)
    out("(D) Masas HL de las franjas principales del residual  [H: Hardy-Littlewood; normalizado por XV]")
    out("=" * 78)
    al, eta = 9 / 80, 221 / 600
    k = al * G  # conteo de p con N-p primo / XV
    Lr = lambda a, b: math.log(b / (1 - b)) - math.log(a / (1 - a))
    out(f"  n primo (m = 1): -alpha e^g = {-k:+.6f}")
    pz = 0.5 * Lr(al, eta)
    py = Lr(eta, 0.5)
    out(f"  m primo (n = l q, q < l): beta = 1/2 si q in [z,y), 1 si q >= y, 0 si q in [c,z) -> {k * (pz + py):+.6f}")
    zy = al + eta
    out(f"  franja m primo en [z, zy) = [N^{al:.4f}, N^{zy:.4f}): {k * (pz + Lr(eta, zy)):+.6f}  (no o(1))")
    # n = q1 q2 l, q1 in [z,y), y <= q2 < l: lambda = -1, beta = 1/2
    nt = 2000
    I = 0.0
    h1 = (eta - al) / nt
    for i in range(nt):
        t1 = al + (i + 0.5) * h1
        b = (1 - t1) / 2
        if b <= eta:
            continue
        # int_{eta}^{b} dt2/(t2(1-t1-t2)) = (1/(1-t1)) [ln(t2/(1-t1-t2))]
        c1 = 1 - t1
        I += h1 / t1 * (math.log(b / (c1 - b)) - math.log(eta / (c1 - eta))) / c1
    out(f"  n = q1 q2 l (q1 in [z,y), y <= q2 < l): beta = 1/2, lambda = -1 -> {-k * 0.5 * I:+.6f}  (m = q1 q2 >= zy)")
    out("  Los terminos con beta < 0 (n no z-aspero) completan el total; bajo HL el total es kappa0' XV + o(XV) (seccion 5 de la nota).")


def parte_C():
    out("\n" + "=" * 78)
    out("(C) Deficit de la criba conmutada en una franja de signo fijo  [N]")
    out("=" * 78)
    H = 1e-3
    S = np.round(np.arange(0, 20 + H / 2, H), 10)
    DD = int(round(1 / H))
    n = len(S)
    sF = np.zeros(n)
    sf = np.zeros(n)
    Fv = np.zeros(n)
    fv = np.zeros(n)
    for i in range(1, n):
        s = S[i]
        sF[i] = 2 * G if s <= 3 + 1e-12 else sF[i - 1] + 0.5 * H * (fv[i - 1 - DD] + fv[i - DD])
        sf[i] = 0.0 if s <= 2 + 1e-12 else sf[i - 1] + 0.5 * H * (Fv[i - 1 - DD] + Fv[i - DD])
        Fv[i] = sF[i] / s
        fv[i] = sf[i] / s
    out("  Cribar la sucesion conmutada {N - l m} (primos l, m en la franja) hasta sqrt(N) con nivel N^theta:")
    out("  s = 2 theta; en unidades del conteo esperado de primos, cota superior 2 e^-g F(s), inferior 2 e^-g f(s).")
    for th in (0.5, 4 / 7, 1.0, 1.5, 2.0, 2.5):
        s = 2 * th
        Fs = float(np.interp(s, S, Fv)) if s > 0 else float("inf")
        fs = float(np.interp(s, S, fv))
        out(f"    theta = {th:.4f}: s = {s:.3f}, superior {2 / G * Fs:.4f}, inferior {2 / G * fs:.4f}")
    k = int(np.searchsorted(2 / G * fv, 0.99))
    out(f"  inferior >= 0,99 del esperado exige s >= {S[k]:.3f}, es decir nivel N^{S[k] / 2:.3f} > N (imposible: el nivel es <= N)")
    out("  Con lo probado para sucesiones bilineales (theta = 1/2, Bombieri-Vinogradov para convoluciones): intervalo [0, 4]."
        " Ni en el limite theta = 1: [0, 2].")


if __name__ == "__main__":
    out(f"Criba hasta {NMAX}: {time.time() - T0:.1f} s")
    parte_A()
    parte_B()
    parte_C()
    parte_D()
    out(f"\nTiempo total: {time.time() - T0:.1f} s")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            fh.write("\n".join(OUT) + "\n")
