#!/usr/bin/env python3
# goldbach_paridad_claude_code.py  (Claude Code, 2026-11-30)
# Tres mediciones/construcciones sobre la barrera de paridad en Goldbach.
#
#  A. "Goldbach-Chowla": C(N) = sum_{p<N} mu(N-p), contra el modelo de
#     signos al azar (raiz cuadrada del numero de terminos no nulos).
#  B. La condicion bilineal (B) del criba asintotico de Friedlander-
#     Iwaniec (Annals 148 (1998), Teorema 1, ec. (B)-(B3)) para la
#     sucesion de Goldbach A_N = {a_n = 1 si N-n es primo y n es libre de
#     cuadrados}:
#        B(N;N',C) = sum_m | sum_{N'<n<=2N', mn<N} gamma(n,C) mu(mn) a_{mn} |
#     con gamma(n,C) = sum_{d|n, d<=C} mu(d). Se compara con el trivial y
#     con A(N) = sum_n a_n.
#  C. Pseudoprimos: un conjunto P' con |pi_{P'}(x) - pi(x)| acotado por
#     una constante pequena en todo x y sin ninguna representacion
#     N_k = a + b (a, b en P') para una sucesion N_k. Prueba que ningun
#     argumento que use solo la funcion de conteo de los primos puede
#     demostrar Goldbach.
#  D. C(N) contra el modelo local de Hardy-Littlewood P_z(N) y contra la
#     formula cerrada del sesgo (residuo en s = 0, 1/zeta(0) = -2).
#  E. Pseudoprimos que ademas conservan pi(x; Q, a) (Q = 30 y Q = 210).
#  F. Condicion (R) de Friedlander-Iwaniec (tipo I, residuo fijo N).
#  G. Sesgo de clase de M0(N) = sum mu(n) Lambda(N-n) (todo N par, FFT)
#     contra la formula de residuo; reproduce y corrige el doc 07.
#
# Conteos y criba: aritmetica entera exacta (numpy int64/bool); los
# cocientes son flotantes de cantidades enteras exactas.  Modelos (D, G):
# coma flotante doble; residuos con mpmath (50 digitos).
# Uso: python goldbach_paridad_claude_code.py <A|B|C|D|E|F|G|todo> [X]
#      (A y B con X = 1e8; C, D, E, F con X = 2e7; G con X = 1e7)
import math
import os
import sys
import time

import numpy as np

OUTDIR = "resultados"


class Out:
    def __init__(self, name):
        os.makedirs(OUTDIR, exist_ok=True)
        self.f = open(os.path.join(OUTDIR, name), "w", encoding="utf-8",
                      newline="\n")

    def __call__(self, s=""):
        print(s, flush=True)
        self.f.write(s + "\n")
        self.f.flush()

    def close(self):
        self.f.close()


def sieve(X):
    """isprime (bool) y mu (int8) hasta X, exactos."""
    isp = np.ones(X + 1, dtype=bool)
    isp[:2] = False
    for i in range(2, int(X ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = False
    primes = np.nonzero(isp)[0]
    mu = np.ones(X + 1, dtype=np.int8)
    mu[0] = 0
    for p in primes:
        mu[p::p] *= -1
        pp = p * p
        if pp <= X:
            mu[pp::pp] = 0
    return isp, primes, mu


def mode_A(X):
    out = Out("salida_goldbach_chowla.txt")
    t0 = time.time()
    isp, primes, mu = sieve(X)
    out("== A. Goldbach-Chowla: C(N) = sum_{p<N} mu(N-p) ==")
    out("X = %d | primos = %d | criba exacta en %.0f s"
        % (X, len(primes), time.time() - t0))
    out("z(N) = C(N)/sqrt(T(N)), T(N) = #{p<N : N-p libre de cuadrados}"
        " (modelo de signos al azar: z ~ N(0,1))")
    Ns = sorted({int(round(math.exp(math.log(1e5) + (math.log(X) -
                 math.log(1e5)) * i / 239.0))) // 2 * 2 for i in range(240)})
    special = [30030 * k for k in (7, 33, 333, 3333) if 30030 * k <= X]
    Ns = sorted(set(Ns + special))
    zs = []
    rows = []
    for N in Ns:
        ps = primes[primes < N]
        v = mu[N - ps].astype(np.int64)
        C = int(v.sum())
        T = int(np.count_nonzero(v))
        z = C / math.sqrt(T) if T else 0.0
        zs.append(z)
        rows.append((N, len(ps), T, C, C / T if T else 0.0, z))
    for (N, npr, T, C, r, z) in rows[::12] + [r_ for r_ in rows
                                              if r_[0] in special]:
        out("  N=%10d  pi(N)=%8d  T=%8d  C=%+7d  C/T=%+.5f  z=%+.2f"
            % (N, npr, T, C, r, z))
    za = np.array(zs)
    out("N generados = chequeados = %d (240 log-equiespaciados en "
        "[1e5, X] + %d multiplos de 30030)" % (len(Ns), len(special)))
    out("z: media %+.3f | desviacion tipica %.3f | max |z| %.2f | "
        "fraccion |z|>3: %.3f" % (za.mean(), za.std(), np.abs(za).max(),
                                  float(np.mean(np.abs(za) > 3))))
    big = [r for r in rows if r[0] >= X // 10]
    out("en N >= X/10 (%d valores): max |C/T| = %.5f; 1/sqrt(T) tipico "
        "= %.5f" % (len(big), max(abs(r[4]) for r in big),
                    1 / math.sqrt(np.median([r[2] for r in big]))))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def mode_B(X):
    out = Out("salida_goldbach_bilineal_FI.txt")
    t0 = time.time()
    isp, primes, mu = sieve(X)
    sqf = mu != 0
    out("== B. Condicion bilineal (B) de Friedlander-Iwaniec para la "
        "sucesion de Goldbach ==")
    out("a_n = 1 si N-n es primo y n es libre de cuadrados (n < N). "
        "gamma(n,C) = sum_{d|n, d<=C} mu(d).")
    out("B = sum_m |sum_{N'<n<=2N', mn<N} gamma(n,C) mu(mn) a_{mn}|; "
        "Triv = sum_m sum_n |gamma| a_{mn}; A = sum_n a_n.")
    Gmax = None
    for N in [n for n in (10 ** 6, 10 ** 7, X) if n <= X]:
        N = N // 2 * 2
        nn = np.arange(N)
        a_all = np.zeros(N, dtype=bool)
        a_all[1:] = isp[N - nn[1:]] & sqf[1:N]
        A = int(a_all.sum())
        sq = int(math.isqrt(N))
        # rango (B1) de FI: Delta^-1 sqrt(D) < N' < delta^-1 sqrt(x), con
        # D > x^(2/3): N' entre ~x^(1/3) y ~x^(1/2)
        for Np in sorted({int(round(N ** (1 / 3))), int(round(N ** 0.4)),
                          int(round(N ** 0.45)), sq // 2}):
            for C in (1, 10, 100):
                # gamma(n, C) para n en (Np, 2Np]
                ns = np.arange(Np + 1, 2 * Np + 1)
                gam = np.zeros(len(ns), dtype=np.int64)
                for d in range(1, C + 1):
                    if mu[d] == 0:
                        continue
                    gam += np.where(ns % d == 0, int(mu[d]), 0)
                Bsum = 0
                Triv = 0
                cnt_m = 0
                mmax = (N - 1) // (Np + 1)
                for m in range(1, mmax + 1):
                    nmax = min(2 * Np, (N - 1) // m)
                    if nmax <= Np:
                        break
                    k = nmax - Np
                    mn = m * ns[:k]
                    a = a_all[mn]
                    if not a.any():
                        continue
                    g = gam[:k]
                    s = int(np.sum(g[a] * mu[mn[a]].astype(np.int64)))
                    Bsum += abs(s)
                    Triv += int(np.sum(np.abs(g[a])))
                    cnt_m += 1
                out("  N=%9d N'=%6d C=%3d | m usados=%6d | B=%10d Triv=%10d "
                    "A=%9d | B/Triv=%.4f  B/A=%.5f"
                    % (N, Np, C, cnt_m, Bsum, Triv, A, Bsum / max(Triv, 1),
                       Bsum / max(A, 1)))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def mode_C(X):
    out = Out("salida_pseudoprimos_goldbach.txt")
    t0 = time.time()
    isp, primes, mu = sieve(X)
    out("== C. Pseudoprimos con la funcion de conteo de los primos y "
        "Goldbach falsa en una sucesion N_k ==")
    Nk = []
    n = 30030
    while n <= X:
        Nk.append(n)
        n = n * 8 // 6 * 6 if False else (n * 8) // 6 * 6
    out("N_k (multiplos de 6, N_{k+1} >= 2 N_k): %s" % Nk)
    inP = isp.copy()            # P' empieza siendo los primos
    fake = np.zeros(X + 1, dtype=bool)
    removed_total = 0
    maxdist = 0
    for N in Nk:
        # quitar el mayor elemento de cada par de Goldbach de N
        ps = primes[(primes >= N // 2) & (primes < N)]
        R = ps[inP[N - ps] & inP[ps]]
        removed_total += len(R)
        inP[R] = False
        # anadir un falso (multiplo de 3) cerca de cada primo quitado,
        # en (N/2, N), sin crear sumas N con elementos de P'
        for p in R:
            placed = False
            for dd in range(0, 400):
                for c in (int(p) - dd, int(p) + dd):
                    if c <= N // 2 or c >= N - 3 or c % 3 != 0:
                        continue
                    if inP[c] or fake[c]:
                        continue
                    if inP[N - c]:      # N - c ya en P' (primo o falso)
                        continue
                    inP[c] = True
                    fake[c] = True
                    maxdist = max(maxdist, dd)
                    placed = True
                    break
                if placed:
                    break
            if not placed:
                raise RuntimeError("no se pudo colocar el falso de %d" % p)
    # verificacion exacta: G'(N_k) = 0 para todo k
    Pp = np.nonzero(inP)[0]
    ok_all = True
    for N in Nk:
        lo = Pp[Pp < N]
        g = int(np.count_nonzero(inP[N - lo]))
        gtrue = int(np.count_nonzero(isp[N - primes[primes < N]]))
        ok_all &= (g == 0)
        out("  N=%9d: representaciones con primos = %6d | con P' = %d"
            % (N, gtrue, g))
    # discrepancia de conteo en todo x <= X
    disc = np.cumsum(inP.astype(np.int64)) - np.cumsum(isp.astype(np.int64))
    out("primos quitados = falsos anadidos = %d | distancia maxima primo-"
        "falso = %d" % (removed_total, maxdist))
    out("max_{x<=X} |pi_{P'}(x) - pi(x)| = %d (exacto, todo x <= %d)"
        % (int(np.abs(disc).max()), X))
    # P' sigue siendo "Goldbach" para casi todo N fuera de la sucesion
    rng = np.random.default_rng(1130)
    sample = rng.integers(10 ** 5, X // 2, 300) * 2
    fails = 0
    for N in sample:
        if N in Nk:
            continue
        lo = Pp[Pp < N]
        if not np.any(inP[N - lo]):
            fails += 1
    out("control: %d pares N al azar en [2e5, X] fuera de la sucesion "
        "(semilla 1130): fallan en P' %d" % (len(sample), fails))
    out("=> G'(N_k) = 0 en todos: %s | Tiempo: %.0f s"
        % (ok_all, time.time() - t0))
    out.close()


def prime_factors(n):
    fs = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            fs.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        fs.append(n)
    return fs


def smooth_count(ps, X):
    """#{d <= X : todos los primos de d estan en ps} (d = 1 incluido)."""
    ps = sorted(ps)
    cnt = 0
    stack = [(1, 0)]
    while stack:
        v, i = stack.pop()
        cnt += 1
        for j in range(i, len(ps)):
            w = v * ps[j]
            if w > X:
                break
            stack.append((w, j))
    return cnt


def residue_bias(N, fs):
    """Res_{s=0} [ N^s / (s zeta(s)) * prod_{q in fs} (1 - q^-s)^-1 ].

    Producto de series de Taylor en s = 0 (polo de orden w+1, w = len(fs)):
    1/zeta(s) (mpmath), e^{s log N} y s/(1-q^-s) = (1/a) sum (-1)^n B_n
    (a s)^n / n!, a = log q.  Devuelve None si no hay mpmath."""
    try:
        import mpmath as mp
    except ImportError:
        return None
    mp.mp.dps = 50
    w = len(fs)

    def mult(u, v):
        return [mp.fsum(u[i] * v[n - i] for i in range(n + 1))
                for n in range(w + 1)]

    ser = mp.taylor(lambda s: 1 / mp.zeta(s), 0, w)
    L = mp.log(N)
    ser = mult(ser, [L ** n / mp.factorial(n) for n in range(w + 1)])
    for q in fs:
        a = mp.log(q)
        ser = mult(ser, [(-1) ** n * mp.bernoulli(n) * a ** (n - 1) /
                         mp.factorial(n) for n in range(w + 1)])
    return float(mp.re(ser[w]))


def residue_poly(fs):
    """Coeficientes c_j con Res_{s=0}[x^s/(s zeta(s)) prod_{q in fs}
    (1-q^-s)^-1] = sum_j c_j (log x)^j  (polinomio de grado w = len(fs))."""
    import mpmath as mp
    mp.mp.dps = 50
    w = len(fs)

    def mult(u, v):
        return [mp.fsum(u[i] * v[n - i] for i in range(n + 1))
                for n in range(w + 1)]

    g = mp.taylor(lambda s: 1 / mp.zeta(s), 0, w)
    for q in fs:
        a = mp.log(q)
        g = mult(g, [(-1) ** n * mp.bernoulli(n) * a ** (n - 1) /
                     mp.factorial(n) for n in range(w + 1)])
    return [float(mp.re(g[w - j])) / math.factorial(j) for j in range(w + 1)]


def poly_eval(c, L):
    return sum(cj * L ** j for j, cj in enumerate(c))


def mode_G(X):
    """Sesgo de clase de M0(N) = sum mu(n) Lambda(N-n): datos contra el
    residuo en s = 0 (todo N par en (X/2, X], por FFT)."""
    out = Out("salida_sesgo_clase_residuo.txt")
    t0 = time.time()
    isp, primes, mu = sieve(X)
    lam = np.zeros(X + 1)
    for p in primes:
        lp = math.log(p)
        pk = int(p)
        while pk <= X:
            lam[pk] = lp
            pk *= int(p)
    out("== G. Sesgo de clase de M0(N) = sum_{n<N} mu(n) Lambda(N-n) contra "
        "la formula de residuo en s = 0 ==")
    out("Z = M0/sqrt(V0), V0 = sum mu(n)^2 Lambda(N-n)^2 (exactos, FFT). "
        "Prediccion por N: sesgo_R(N)/sqrt(V0(N)), con")
    out("sesgo_R(N) = prod_{q in R} q/(q-1) * Res_{s=0}[N^s/(s zeta(s)) "
        "prod_{q in R} (1-q^-s)^-1]; para la clase 3 no divide N:")
    out("sesgo = 2[(3/2) Res_{2} - (3/4) Res_{2,3}] (factor local de q=3 "
        "con 3 no divide N; la parte del caracter es O(1)).")
    P = {}
    for R in ([2], [2, 3], [2, 5], [2, 7], [2, 3, 5], [2, 3, 5, 7]):
        P[tuple(R)] = residue_poly(R)
    for Xw in sorted({x for x in (10 ** 6, 10 ** 7, X) if x <= X}):
        size = 1 << int(math.ceil(math.log2(2 * Xw + 2)))
        m0 = np.fft.irfft(np.fft.rfft(mu[:Xw + 1].astype(np.float64), size) *
                          np.fft.rfft(lam[:Xw + 1], size), size)[:Xw + 1]
        v0 = np.fft.irfft(np.fft.rfft((mu[:Xw + 1] != 0).astype(np.float64),
                                      size) *
                          np.fft.rfft(lam[:Xw + 1] ** 2, size), size)[:Xw + 1]
        Ns = np.arange(Xw // 2 + 2 - (Xw // 2) % 2, Xw + 1, 2)
        Z = m0[Ns] / np.sqrt(v0[Ns])
        sv = np.sqrt(v0[Ns])
        L = np.log(Ns.astype(np.float64))

        def bias(R):
            c = 1.0
            for q in R:
                c *= q / (q - 1.0)
            return c * poly_eval(P[tuple(R)], L)
        # comprobacion directa de M0 en unos N
        chk = 0.0
        for N in Ns[:: max(1, len(Ns) // 5)][:5]:
            N = int(N)
            ps = np.arange(1, N)
            direct = float(np.sum(mu[1:N] * lam[N - ps]))
            chk = max(chk, abs(direct - m0[N]) / max(1.0, abs(direct)))
        out("  X=%d: N pares en (X/2, X] = %d | error relativo FFT/directo "
            "<= %.1e" % (Xw, len(Ns), chk))
        cls = [("todos los N pares", np.ones(len(Ns), bool), bias([2])),
               ("3 | N", Ns % 3 == 0, bias([2, 3])),
               ("N = 1 mod 3", Ns % 3 == 1,
                2 * (1.5 * poly_eval(P[(2,)], L) -
                     0.75 * poly_eval(P[(2, 3)], L))),
               ("N = 2 mod 3", Ns % 3 == 2,
                2 * (1.5 * poly_eval(P[(2,)], L) -
                     0.75 * poly_eval(P[(2, 3)], L))),
               ("5 | N", Ns % 5 == 0, bias([2, 5])),
               ("7 | N", Ns % 7 == 0, bias([2, 7])),
               ("30 | N", Ns % 30 == 0, bias([2, 3, 5])),
               ("210 | N", Ns % 210 == 0, bias([2, 3, 5, 7]))]
        for name, sel, b in cls:
            zo = float(Z[sel].mean())
            zp = float((b / sv)[sel].mean())
            out("    %-18s n=%7d | media Z observada %+.4f | prediccion "
                "residuo %+.4f | cociente %.2f"
                % (name, int(sel.sum()), zo, zp, zo / zp))
        out("    varianza de Z (todos): %.4f; tras restar la prediccion de su "
            "clase mod 210: %.4f" % (float(Z.var()), float(
                (Z - _class_pred(Ns, L, P, sv)).var())))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def _class_pred(Ns, L, P, sv):
    """Prediccion por N con R = primos de {2,3,5,7} que dividen N (los demas
    se promedian); solo se usa para la varianza residual."""
    pred = np.zeros(len(Ns))
    for i3 in (0, 1):
        for i5 in (0, 1):
            for i7 in (0, 1):
                sel = ((Ns % 3 == 0) == bool(i3)) & ((Ns % 5 == 0) == bool(i5)) \
                    & ((Ns % 7 == 0) == bool(i7))
                R = [2] + [q for q, f in ((3, i3), (5, i5), (7, i7)) if f]
                key = tuple(R)
                if key not in P:
                    P[key] = residue_poly(R)
                c = 1.0
                for q in R:
                    c *= q / (q - 1.0)
                pred[sel] = (c * poly_eval(P[key], L[sel])) / sv[sel]
    return pred


def mode_D(X):
    """Goldbach-Chowla contra el modelo local de Hardy-Littlewood."""
    out = Out("salida_goldbach_chowla_local.txt")
    t0 = time.time()
    isp, primes, mu = sieve(X)
    out("== D. Goldbach-Chowla contra el modelo local (Hardy-Littlewood) ==")
    out("C(N) = sum_{p<N} mu(N-p).  Modelo: P_z(N) = sum_{m<N} mu(m) w_z(N-m),"
        " w_z(n) = prod_{q<=z} [q/(q-1) si q no divide n, 0 si divide] / log n")
    out("(para n < z^2 se usa el indicador exacto de primo). z' = (C - P_100)/"
        "sqrt(T).  P_R: solo los factores q | N.  Bruto = -2 prod_{q|N} q/(q-1)"
        " Psi_rad(N)(N) / log N, Psi = #enteros <= N con primos de rad(N).")
    rng = np.random.default_rng(1130)
    generic = sorted(set(int(v) * 2 for v in
                         rng.integers(5 * 10 ** 5, X // 2, 24)))
    special = ([30030 * k for k in (7, 33, 70, 100, 210, 333, 500)] +
               [510510 * k for k in (1, 2, 5, 13, 30)] +
               [9699690, 19399380] +
               [2310 * k for k in (433, 2000, 4000, 7000)])
    special = sorted(set(n for n in special if n < X))
    smallp = [int(p) for p in primes[primes <= 100]]
    zg, zpg, rows = [], [], []
    for N in generic + special:
        ps = primes[primes < N]
        v = mu[N - ps].astype(np.int64)
        C = int(v.sum())
        T = int(np.count_nonzero(v))
        n = (N - np.arange(1, N, dtype=np.int64)).astype(np.int32)
        mm = mu[1:N].astype(np.float64)
        logn = np.log(np.maximum(n, 2).astype(np.float64))
        w = np.ones(N - 1)
        P30 = None
        for q in smallp:
            w *= np.where(n % q == 0, 0.0, q / (q - 1.0))
            if q == 29:
                w30 = w / logn
                sm = n < 900
                w30[sm] = isp[n[sm]]
                P30 = float(np.dot(mm, w30))
                del w30
        w /= logn
        sm = n < 10000
        w[sm] = isp[n[sm]]
        P100 = float(np.dot(mm, w))
        fs = prime_factors(N)
        cR = 1.0
        wR = np.ones(N - 1)
        for q in fs:
            cR *= q / (q - 1.0)
            wR *= (n % q != 0)
        wR *= cR / logn
        sm = n < 10000
        wR[sm] = isp[n[sm]]
        PR = float(np.dot(mm, wR))
        del w, wR, n, mm, logn
        psi = smooth_count(fs, N)
        rough = -2.0 * cR * psi / math.log(N)
        res = residue_bias(N, fs)
        resb = cR * res / math.log(N) if res is not None else float("nan")
        z = C / math.sqrt(T)
        zp = (C - P100) / math.sqrt(T)
        kind = "esp" if N in special else "gen"
        if kind == "gen":
            zg.append(z)
            zpg.append(zp)
        rows.append((kind, N, len(fs), T, C, z, P30, P100, zp, PR, psi, rough,
                     resb))
    out("Res = prod_{q|N} q/(q-1) / log N * Res_{s=0}[N^s/(s zeta(s)) "
        "prod_{q|N} (1-q^-s)^-1]  (formula cerrada del sesgo del modelo P_R)")
    out("tipo        N  w(N)       T       C      z      P_30     P_100     z'"
        "      P_R   Psi    bruto       Res")
    for r in rows:
        out("%s %9d  %3d  %7d  %+6d  %+5.2f  %+8.1f  %+8.1f  %+5.2f  %+8.1f"
            "  %5d  %+7.1f  %+8.1f" % r)
    rr = [(r[9] / r[12], r[4] / r[12]) for r in rows
          if r[0] == "esp" and r[12] == r[12]]
    if rr:
        a1 = np.array([u for u, _ in rr])
        a2 = np.array([v for _, v in rr])
        out("especiales: P_R/Res media %.3f (min %.3f, max %.3f) | C/Res media"
            " %.3f (min %.3f, max %.3f)" % (a1.mean(), a1.min(), a1.max(),
                                            a2.mean(), a2.min(), a2.max()))
    zg, zpg = np.array(zg), np.array(zpg)
    out("genericos (%d): z media %+.3f dt %.3f | z' media %+.3f dt %.3f"
        % (len(zg), zg.mean(), zg.std(), zpg.mean(), zpg.std()))
    zs = np.array([r[5] for r in rows if r[0] == "esp"])
    zps = np.array([r[8] for r in rows if r[0] == "esp"])
    out("especiales (%d): z media %+.3f dt %.3f | z' media %+.3f dt %.3f"
        % (len(zs), zs.mean(), zs.std(), zps.mean(), zps.std()))
    out("N generados = chequeados = %d | Tiempo: %.0f s"
        % (len(rows), time.time() - t0))
    out.close()


def mode_E(X, Q, ells, N0, isp, primes):
    """Pseudoprimos que conservan los conteos en progresiones modulo Q."""
    out = Out("salida_pseudoprimos_mod%d.txt" % Q)
    t0 = time.time()
    out("== E. Pseudoprimos que conservan pi(x; %d, a) para toda clase a, "
        "con Goldbach falsa en N_k ==" % Q)
    out("Cada primo quitado b se sustituye por un falso c = b + jQ (misma clase"
        " mod %d) divisible por algun l de %s; como esos l dividen N_k,"
        " N_k - c es multiplo de l." % (Q, ells))
    Nk = []
    n = N0
    while n <= X:
        Nk.append(n)
        n *= 8
    assert all(N % 6 == 0 and all(N % l == 0 for l in ells) for N in Nk)
    out("N_k (N_{k+1} = 8 N_k): %s" % Nk)
    inP = isp.copy()
    nrem = 0
    maxshift = 0
    down = 0
    for N in Nk:
        ps = primes[(primes > N // 2) & (primes < N)]
        R = ps[inP[N - ps]]
        inP[R] = False
        nrem += len(R)
        for b in R:
            b = int(b)
            best = None
            j = 1
            while best is None:
                up, dn = b + j * Q, b - j * Q
                if up >= N and dn <= N // 2:
                    raise RuntimeError("sin hueco para %d" % b)
                for c in (up, dn):
                    if N // 2 < c < N and any(c % l == 0 for l in ells) \
                            and not inP[c] and not inP[N - c]:
                        best = c
                        break
                j += 1
            inP[best] = True
            maxshift = max(maxshift, abs(best - b))
            down += best < b
    Pp = np.nonzero(inP)[0]
    ok = True
    for N in Nk:
        lo = Pp[Pp < N]
        g = int(np.count_nonzero(inP[N - lo]))
        gt = int(np.count_nonzero(isp[N - primes[primes < N]]))
        ok &= g == 0
        out("  N=%9d: representaciones con primos = %6d | con P' = %d"
            % (N, gt, g))
    dmax = int(np.abs(np.cumsum(inP.astype(np.int64)) -
                      np.cumsum(isp.astype(np.int64))).max())
    cmax, cls = 0, -1
    for r in range(Q):
        a = inP[r::Q].astype(np.int64) - isp[r::Q].astype(np.int64)
        m_ = int(np.abs(np.cumsum(a)).max()) if len(a) else 0
        if m_ > cmax:
            cmax, cls = m_, r
    f11 = sum(int(np.count_nonzero(inP[0::l])) - int(np.count_nonzero(
        isp[0::l])) for l in ells)
    out("primos quitados = falsos anadidos = %d | desplazamiento maximo "
        "|c - b| = %d | falsos colocados por debajo de b: %d"
        % (nrem, maxshift, down))
    out("max_{x<=X} |pi_{P'}(x) - pi(x)| = %d (exacto, todo x <= %d)"
        % (dmax, X))
    out("max_{x<=X, a mod %d} |pi_{P'}(x;%d,a) - pi(x;%d,a)| = %d "
        "(clase %d)" % (Q, Q, Q, cmax, cls))
    out("precio: suma sobre l de %s de [pi_{P'}(X;l,0) - pi(X;l,0)] = %d "
        "(esos modulos no se conservan; ver la version diagonal del informe)"
        % (ells, f11))
    sample = np.random.default_rng(1130).integers(10 ** 5, X // 2, 300) * 2
    fails = 0
    for N in sample:
        if int(N) in Nk:
            continue
        lo = Pp[Pp < N]
        if not np.any(inP[N - lo]):
            fails += 1
    out("control: %d pares N al azar en [2e5, X] fuera de la sucesion "
        "(semilla 1130): fallan en P' %d" % (len(sample), fails))
    out("=> G'(N_k) = 0 en todos: %s | Tiempo: %.0f s"
        % (ok, time.time() - t0))
    out.close()


def mode_F(X):
    """Condicion (R) de Friedlander-Iwaniec para la sucesion de Goldbach."""
    out = Out("salida_goldbach_nivel_R.txt")
    t0 = time.time()
    isp, primes, mu = sieve(X)
    out("== F. Condicion (R) de Friedlander-Iwaniec (tipo I, residuo FIJO N) "
        "para la sucesion de Goldbach ==")
    out("a_n = 1 si N-n es primo (1 <= n < N); A_d = #{n : d | n, a_n = 1} ="
        " #{p < N : p = N mod d}; g(d) = 1/phi(d) si (d,N) = 1, 0 si no.")
    out("R(D) = sum_{d<=D, d libre de cuadrados} |A_d - g(d) A|.  Modelo de "
        "signos al azar: R_mod(D) = sum sqrt(2 g(d) A / pi).")
    for N in [n for n in (10 ** 6, 10 ** 7, X) if n <= X]:
        N = N // 6 * 6
        a = np.zeros(N, dtype=bool)
        ps = primes[primes < N]
        a[N - ps] = True
        A = int(a.sum())
        Dmax = int(N ** 0.8)
        phi = np.arange(Dmax + 1, dtype=np.int64)
        for p in primes[primes <= Dmax]:
            phi[p::p] -= phi[p::p] // p
        Ad = np.zeros(Dmax + 1, dtype=np.int64)
        for d in range(1, Dmax + 1):
            Ad[d] = np.count_nonzero(a[d::d])
        dd = np.arange(Dmax + 1)
        cop = np.ones(Dmax + 1, dtype=bool)
        for q in prime_factors(N):
            cop[q::q] = False
        cop[0] = False
        g = np.where(cop, 1.0 / np.maximum(phi, 1), 0.0)
        sq = (mu[:Dmax + 1] != 0)
        sq[0] = False
        r = np.abs(Ad - g * A)
        rm = np.sqrt(2.0 * g * A / math.pi)
        out("  N=%d  A=%d  (factores de N: %s)" % (N, A, prime_factors(N)))
        for th in (0.4, 0.5, 0.55, 0.6, 2 / 3, 0.7, 0.75, 0.8):
            D = int(N ** th)
            sel = sq & (dd <= D)
            R = float(r[sel].sum())
            Rm = float(rm[sel].sum())
            out("    theta=%.3f D=%8d | R(D)/A = %.5f | R_mod/A = %.5f | "
                "R/R_mod = %.3f" % (th, D, R / A, Rm / A, R / Rm))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "todo"
    X = int(float(sys.argv[2])) if len(sys.argv) > 2 else 10 ** 8
    if mode in ("A", "todo"):
        mode_A(X)
    if mode in ("B", "todo"):
        mode_B(X)
    if mode in ("C", "todo"):
        mode_C(min(X, 2 * 10 ** 7))
    if mode in ("D", "todo"):
        mode_D(min(X, 2 * 10 ** 7))
    if mode in ("E", "todo"):
        XE = min(X, 2 * 10 ** 7)
        isp, primes, _ = sieve(XE)
        mode_E(XE, 30, (7, 11, 13), 30030, isp, primes)
        mode_E(XE, 210, (11, 13), 1921920, isp, primes)
    if mode in ("F", "todo"):
        mode_F(min(X, 2 * 10 ** 7))
    if mode in ("G", "todo"):
        mode_G(min(X, 10 ** 7))


if __name__ == "__main__":
    main()
