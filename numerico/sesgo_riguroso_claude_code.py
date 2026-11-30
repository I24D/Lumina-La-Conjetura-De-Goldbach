#!/usr/bin/env python3
# sesgo_riguroso_claude_code.py  (Claude Code, 2026-11-30)
# Encargo de Muse del 30/11:
#   Mision 1: ley del sesgo Mobius-Goldbach rigurosa PARA EL MODELO, con
#             (i) polos en Re s = 0, (ii) factores de q que no dividen N y
#             (iii) asimetria N = 1 / N = 2 (mod 3).
#   Mision 2: Chowla-Goldbach para casi todo N (Parseval + Baker-Harman).
#
# Objetos (ver investigacion-sesgo-riguroso-claude-code.md):
#   M0(N)   = sum_{n<N} mu(n) Lambda(N-n)
#   modelo  W_Q(N) = sum_{n<N} mu(n) kappa_Q(N-n),
#           kappa_Q(m) = (Q/phi(Q)) 1[(m,Q)=1]
#   clase   C = {N par : N = a (mod Q) para a en A, X/2 < N <= X}
#   media del modelo  = (Q/phi(Q)) * (1/|A|) sum_a avg_{[X/2,X]} S_{c_a}(t)
#                       + error de discretizacion (se mide)
#   S_c(t)  = sum_{n<=t} mu(n) c(n),  c_a(n) = 1[(a-n, Q) = 1]
#   formula explicita: avg S_c(X) = Res_{s=0}[D_c(s) A(s) X^s / s]
#                       + polos del eje + ceros + O(X^{-1/2}),
#   A(s) = 2 (1 - 2^{-1-s}) / (1 + s)  (media en la ventana (X/2, X]).
#
# Modos:
#   formulas  comprueba las D_c(s) de cada clase contra sumas directas
#   ceros     ceros de zeta, L(s,chi_-3) y L(s,chi_5) hasta altura T, con L'
#   clases    medias de clase: verdad (FFT), modelo exacto, formula explicita
#   porN      N a N: R-modelo, modelo z = 100, modelo de caracter principal
#   mision2   Parseval con constantes, sup |S_mu| certificado, excepcionales
# Uso: python sesgo_riguroso_claude_code.py <modo> [X]
#
# Conteos y criba: enteros exactos (numpy int64). Formulas: mpmath (50
# digitos). FFT: coma flotante doble, contrastada con sumas directas.
import math
import os
import sys
import time

import numpy as np
import mpmath as mp

OUTDIR = "resultados"
ZFILE = os.path.join(OUTDIR, "ceros_L_claude_code.txt")
CHI = {"Z": None, "L3": [0, 1, -1], "L5": [0, 1, -1, -1, 1]}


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


# ---------------------------------------------------------------- criba
def sieve(X):
    """isprime, primos, mu (int8) y Lambda (float64) hasta X, exactos."""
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
        pp = int(p) * int(p)
        if pp <= X:
            mu[pp::pp] = 0
    lam = np.zeros(X + 1)
    for p in primes:
        lp = math.log(int(p))
        pk = int(p)
        while pk <= X:
            lam[pk] = lp
            pk *= int(p)
    return isp, primes, mu, lam


def prime_factors(n):
    fs, d = [], 2
    while d * d <= n:
        if n % d == 0:
            fs.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        fs.append(n)
    return fs


def m0_all(mu, lam, X):
    """M0(N) para todo N <= X por FFT; devuelve (m0, error relativo)."""
    size = 1 << int(math.ceil(math.log2(2 * X + 2)))
    m0 = np.fft.irfft(np.fft.rfft(mu[:X + 1].astype(np.float64), size) *
                      np.fft.rfft(lam[:X + 1], size), size)[:X + 1]
    err = 0.0
    for N in (X // 7 * 2, X // 3 * 2, X):
        N = N // 2 * 2
        d = float(np.dot(mu[1:N].astype(np.float64), lam[N - 1:0:-1]))
        err = max(err, abs(d - m0[N]) / max(1.0, abs(d)))
    return m0, err


# ------------------------------------------------- series de Laurent
mp.mp.dps = 50


class Ser:
    """Serie de Laurent truncada: sum_{k<K} c[k] s^(v+k)."""

    def __init__(self, v, c):
        self.v = v
        self.c = [mp.mpmathify(x) for x in c]

    def __mul__(self, o):
        K = min(len(self.c), len(o.c))
        c = [mp.fsum(self.c[i] * o.c[k - i] for i in range(k + 1))
             for k in range(K)]
        return Ser(self.v + o.v, c)

    def coef(self, n):
        k = n - self.v
        return self.c[k] if 0 <= k < len(self.c) else mp.mpf(0)


def taylor_cauchy(f, K, r, M=256):
    # puntos desplazados medio paso: nunca se evalua en s = r (p. ej. el
    # polo de zeta en s = 1 cuando r = 1)
    pts = [r * mp.expjpi(mp.mpf(2 * j + 1) / M) for j in range(M)]
    vals = [f(p) for p in pts]
    return [mp.fsum(vals[j] * pts[j] ** (-k) for j in range(M)) / M
            for k in range(K)]


def Lfun(name, s):
    if name == "Z":
        return mp.zeta(s)
    return mp.dirichlet(s, CHI[name])


_SER_CACHE = {}


def factor_series(name, K):
    """Serie de Laurent en s = 0 de cada factor, con K terminos."""
    key = (name, K)
    if key in _SER_CACHE:
        return _SER_CACHE[key]
    if name == "Z":
        s = Ser(0, [mp.re(x) for x in
                    taylor_cauchy(lambda z: 1 / mp.zeta(z), K, 1)])
    elif name == "L3":      # 1/L(s,chi_-3): regular en 0; polo en s = -1
        s = Ser(0, [mp.re(x) for x in
                    taylor_cauchy(lambda z: 1 / Lfun("L3", z), K,
                                  mp.mpf("0.5"))])
    elif name == "L5":      # 1/L(s,chi_5): polo simple en 0 (chi_5 par)
        s = Ser(-1, [mp.re(x) for x in
                     taylor_cauchy(lambda z: z / Lfun("L5", z), K, 1)])
    elif name.startswith("P"):          # 1/(1 - q^-s)
        q = int(name[1:])
        a = mp.log(q)
        s = Ser(-1, [(-1) ** n * mp.bernoulli(n) * a ** (n - 1) /
                     mp.factorial(n) for n in range(K)])
    elif name == "M2":                  # 1/(1 + 2^-s)
        s = Ser(0, [mp.re(x) for x in
                    taylor_cauchy(lambda z: 1 / (1 + mp.power(2, -z)), K, 1)])
    elif name == "H3":                  # 1/2 - 3^-s
        a = mp.log(3)
        s = Ser(0, [mp.mpf(1) / 2 - 1] + [-(-a) ** n / mp.factorial(n)
                                           for n in range(1, K)])
    elif name.startswith("h"):          # h_q(s) = q/(q-1)[1 - P_q/(q-1)]
        q = int(name[1:])
        P = factor_series("P%d" % q, K)
        c = [-P.coef(-1 + k) / (q - 1) for k in range(K)]   # valuacion -1
        c[1] += 1                                            # + 1 en s^0
        s = Ser(-1, [mp.mpf(q) / (q - 1) * x for x in c])
    elif name == "A":
        s = Ser(0, [mp.re(x) for x in
                    taylor_cauchy(lambda z: 2 * (1 - mp.power(2, -1 - z)) /
                                  (1 + z), K, mp.mpf("0.5"))])
    elif name == "inv_s":
        s = Ser(-1, [1] + [0] * (K - 1))
    else:
        raise ValueError(name)
    _SER_CACHE[key] = s
    return s


def factor_value(name, s):
    """Valor de cada factor en un punto s (fuera de sus polos)."""
    if name in ("Z", "L3", "L5"):
        return 1 / Lfun(name, s)
    if name.startswith("P"):
        return 1 / (1 - mp.power(int(name[1:]), -s))
    if name == "M2":
        return 1 / (1 + mp.power(2, -s))
    if name == "H3":
        return mp.mpf(1) / 2 - mp.power(3, -s)
    if name.startswith("h"):
        q = int(name[1:])
        return mp.mpf(q) / (q - 1) * (1 - factor_value("P%d" % q, s) / (q - 1))
    raise ValueError(name)


def pole_order(fs):
    return sum(1 for f in fs if f.startswith("P") or f.startswith("h")
               or f == "L5")


def residue_poly(terms, averaged=True):
    """Coeficientes p_j con Res_{s=0}[D(s) A(s) X^s/s] = sum_j p_j (log X)^j.
    terms: lista de (coef, [factores]). Sin A(s) si averaged=False."""
    P = max(pole_order(fs) for _, fs in terms) + 1
    K = P + 2
    poly = [mp.mpf(0)] * (P + 1)
    for coef, fs in terms:
        ser = factor_series("inv_s", K)
        if averaged:
            ser = ser * factor_series("A", K)
        for f in fs:
            ser = ser * factor_series(f, K)
        for j in range(0, -ser.v):
            poly[j] += coef * ser.coef(-1 - j) / mp.factorial(j)
    return [float(mp.re(x)) for x in poly]


# ------------------------------------------------------------ clases
# Q/phi(Q)/|A| y descomposicion de D_c (suma sobre los a de la clase).
CLASES = [
    ("todos los N pares", 2, (0,), 2.0, [(1, ["Z", "P2"])]),
    ("3 | N", 6, (0,), 3.0, [(1, ["Z", "P2", "P3"])]),
    ("N = 1 (mod 3)", 6, (4,), 3.0,
     [(1, ["Z", "P2", "P3", "H3"]), (-0.5, ["L3", "M2"])]),
    ("N = 2 (mod 3)", 6, (2,), 3.0,
     [(1, ["Z", "P2", "P3", "H3"]), (0.5, ["L3", "M2"])]),
    ("5 | N", 10, (0,), 2.5, [(1, ["Z", "P2", "P5"])]),
    ("N = +-1 (mod 5)", 10, (4, 6), 1.25,
     [(2, ["Z", "P2"]), (-0.5, ["Z", "P2", "P5"]), (-0.5, ["L5", "M2"])]),
    ("N = +-2 (mod 5)", 10, (2, 8), 1.25,
     [(2, ["Z", "P2"]), (-0.5, ["Z", "P2", "P5"]), (0.5, ["L5", "M2"])]),
    ("7 | N", 14, (0,), 7.0 / 3.0, [(1, ["Z", "P2", "P7"])]),
    ("30 | N", 30, (0,), 3.75, [(1, ["Z", "P2", "P3", "P5"])]),
    ("210 | N", 210, (0,), 4.375, [(1, ["Z", "P2", "P3", "P5", "P7"])]),
]


def c_weight(n, Q, a):
    """c_a(n) = 1[(a - n, Q) = 1] (vector)."""
    w = np.ones(len(n), dtype=bool)
    for q in prime_factors(Q):
        w &= ((a - n) % q) != 0
    return w


def D_value(terms, s):
    tot = mp.mpf(0)
    for coef, fs in terms:
        v = mp.mpf(coef)
        for f in fs:
            v *= factor_value(f, s)
        tot += v
    return tot


def mode_formulas(X=10 ** 6):
    out = Out("salida_sesgo_formulas.txt")
    t0 = time.time()
    isp, primes, mu, lam = sieve(X)
    out("== Comprobacion de las series D_c(s) = sum mu(n) c(n) n^-s de cada "
        "clase (suma directa n <= %d frente a la formula) ==" % X)
    n = np.arange(1, X + 1)
    muf = mu[1:].astype(np.float64)
    for s in (mp.mpf(2), mp.mpc(3, 1)):
        ns = np.exp(-complex(s) * np.log(n.astype(np.float64)))
        for name, Q, A, w, terms in CLASES:
            c = np.zeros(X, dtype=np.float64)
            for a in A:
                c += c_weight(n, Q, a)
            direct = complex(np.sum(muf * c * ns))
            form = complex(D_value(terms, s))
            out("  s=%-8s %-18s directa %+.9f%+.9fi | formula %+.9f%+.9fi |"
                " dif %.1e" % (mp.nstr(s, 4), name, direct.real, direct.imag,
                              form.real, form.imag, abs(direct - form)))
    out("L(0,chi_-3) = %s (debe ser 1/3); L'(0,chi_5) = %s; log((1+sqrt5)/2)"
        " = %s" % (mp.nstr(Lfun("L3", 0), 15),
                   mp.nstr(mp.diff(lambda z: Lfun("L5", z), 0), 15),
                   mp.nstr(mp.log((1 + mp.sqrt(5)) / 2), 15)))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


# ------------------------------------------------------------- ceros
def zeros_L(name, f, parity, T, h, out):
    """Ceros 1/2 + i g de L(s,chi) (chi real primitivo, raiz 1), 0<g<=T."""
    mp.mp.dps = 18
    chi = CHI[name]

    def Zt(t):
        th = (t / 2) * mp.log(mp.mpf(f) / mp.pi) + \
            mp.im(mp.loggamma((mp.mpf(1) / 2 + parity + 1j * t) / 2))
        v = mp.exp(1j * th) * mp.dirichlet(mp.mpf(1) / 2 + 1j * t, chi)
        return v

    zs = []
    t, prev = mp.mpf(h) / 2, None
    maxim = 0.0
    while t <= T:
        v = Zt(t)
        maxim = max(maxim, float(abs(mp.im(v))))
        r = mp.re(v)
        if prev is not None and r * prev[1] < 0:
            g = mp.findroot(lambda u: mp.re(Zt(u)), (prev[0], t),
                            solver="anderson")
            zs.append(g)
        prev = (t, r)
        t += h
    mp.mp.dps = 30
    res = []
    for g in zs:
        g = mp.findroot(lambda u: mp.re(Zt(u)), g)
        rho = mp.mpf(1) / 2 + 1j * g
        d = mp.diff(lambda z: Lfun(name, z), rho)
        res.append((g, d, abs(Lfun(name, rho))))
    pred = (T / (2 * math.pi)) * math.log(f * T / (2 * math.pi * math.e))
    out("  %s: %d ceros con 0 < g <= %g (termino principal de N(T): %.1f) |"
        " max |Im| de la funcion Z: %.1e | max |L(rho)|: %.1e"
        % (name, len(res), T, pred, maxim, max(float(x[2]) for x in res)))
    mp.mp.dps = 50
    return res


def mode_ceros(T=200.0):
    out = Out("salida_sesgo_ceros.txt")
    t0 = time.time()
    out("== Ceros en la recta critica hasta altura T = %g ==" % T)
    rows = []
    mp.mp.dps = 30
    k = 1
    while True:
        rho = mp.zetazero(k)
        if mp.im(rho) > T:
            break
        rows.append(("Z", mp.im(rho), mp.zeta(rho, derivative=1)))
        k += 1
    out("  Z: %d ceros (mpmath.zetazero)" % (k - 1))
    for name, f, par in (("L3", 3, 1), ("L5", 5, 0)):
        for g, d, _ in zeros_L(name, f, par, T, 0.1, out):
            rows.append((name, g, d))
    with open(ZFILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# funcion gamma Re(L'(rho)) Im(L'(rho))  (rho = 1/2 + i "
                 "gamma, gamma > 0; los conjugados se anaden al usarlos)\n")
        for name, g, d in rows:
            fh.write("%s %s %s %s\n" % (name, mp.nstr(g, 25),
                                        mp.nstr(mp.re(d), 20),
                                        mp.nstr(mp.im(d), 20)))
    out("  escritos %d ceros en %s" % (len(rows), ZFILE))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()
    mp.mp.dps = 50


def load_zeros(Tmax):
    zs = {"Z": [], "L3": [], "L5": []}
    with open(ZFILE, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            name, g, dr, di = line.split()
            if float(g) <= Tmax:
                zs[name].append((mp.mpf(g), mp.mpc(mp.mpf(dr), mp.mpf(di))))
    return zs


# ------------------------------------------- formula explicita por clase
def axis_coeffs(terms, Kax=40):
    """Polos en Re s = 0 distintos de s = 0: lista (s_k, coeficiente)."""
    res = []
    for coef, fs in terms:
        for f in fs:
            if f.startswith("P"):
                q = int(f[1:])
                a = mp.log(q)
                ks = [k for k in range(-Kax, Kax + 1) if k != 0]
                poles = [2j * mp.pi * k / a for k in ks]
            elif f == "M2":
                a = mp.log(2)
                poles = [1j * mp.pi * (2 * k + 1) / a
                         for k in range(-Kax - 1, Kax + 1)]
            else:
                continue
            for s in poles:
                v = mp.mpf(coef) / a
                for g in fs:
                    if g != f:
                        v *= factor_value(g, s)
                v *= 2 * (1 - mp.power(2, -1 - s)) / (1 + s) / s
                res.append((complex(s), complex(v)))
    return res


def zero_coeffs(terms, zs):
    """Ceros de zeta / L en los terminos: lista (rho, coeficiente)."""
    res = []
    for coef, fs in terms:
        for f in fs:
            if f not in ("Z", "L3", "L5"):
                continue
            for g, d in zs[f]:
                for rho, dd in ((mp.mpf(1) / 2 + 1j * g, d),
                                (mp.mpf(1) / 2 - 1j * g, mp.conj(d))):
                    v = mp.mpf(coef) / dd
                    for h in fs:
                        if h != f:
                            v *= factor_value(h, rho)
                    v *= 2 * (1 - mp.power(2, -1 - rho)) / (1 + rho) / rho
                    res.append((complex(rho), complex(v)))
    return res


def eval_sum(coeffs, logX):
    if not coeffs:
        return np.zeros(len(logX))
    s = np.array([c[0] for c in coeffs])
    v = np.array([c[1] for c in coeffs])
    return np.real(np.exp(np.outer(logX, s)) @ v)


def mode_clases(X=10 ** 7):
    out = Out("salida_sesgo_clases.txt")
    t0 = time.time()
    isp, primes, mu, lam = sieve(X)
    m0, ferr = m0_all(mu, lam, X)
    out("== Medias de clase de M0: verdad (FFT), modelo exacto y formula "
        "explicita ==")
    out("X max = %d | error relativo FFT frente a suma directa <= %.1e"
        % (X, ferr))
    grid = sorted({int(round(10 ** (4 + 3 * i / 79.0))) // 2 * 2
                   for i in range(80)} | {10 ** 6, X})
    grid = np.array([g for g in grid if g <= X])
    logX = np.log(grid.astype(np.float64))
    n = np.arange(0, X + 1, dtype=np.int64)
    mu64 = mu.astype(np.int64)
    zs200 = load_zeros(200.0)
    zs100 = load_zeros(100.0)
    out("ceros usados (altura <= 200): zeta %d, L(chi_-3) %d, L(chi_5) %d"
        % (len(zs200["Z"]), len(zs200["L3"]), len(zs200["L5"])))
    summary = []
    for name, Q, A, w, terms in CLASES:
        # verdad: N par en la clase, ventana (X/2, X]
        Nn = n.copy()
        inC = (Nn % 2 == 0) & (Nn > 0)
        cl = np.zeros(X + 1, dtype=bool)
        for a in A:
            cl |= (Nn % Q) == a
        inC &= cl
        csM = np.cumsum(np.where(inC, m0, 0.0))
        csC = np.cumsum(inC.astype(np.int64))
        h = grid // 2
        true = (csM[grid] - csM[h]) / (csC[grid] - csC[h])
        # modelo exacto (discreto) y continuo
        num = np.zeros(len(grid))
        den = np.zeros(len(grid))
        avgS = np.zeros(len(grid))
        for a in A:
            c = c_weight(n, Q, a)
            c[0] = False
            mc = mu64 * c
            F = np.cumsum(mc)
            ap = a if a >= 1 else Q
            fa = np.where(n >= ap, (n - ap) // Q + 1, 0)
            H = np.cumsum(mc * fa)
            G = np.cumsum(mc * n)
            num += (fa[grid] * F[grid - 1] - fa[h] * F[h] -
                    (H[grid - 1] - H[h])).astype(np.float64)
            den += (fa[grid] - fa[h]).astype(np.float64)
            avgS += (2.0 / grid) * (grid * F[grid] - h * F[h] -
                                    (G[grid] - G[h]))
        phiQ = 1
        for q in prime_factors(Q):
            phiQ *= q - 1
        model = (Q / phiQ) * num / den
        cont = w * avgS
        # formula explicita
        rp = residue_poly(terms)
        resv = w * np.polyval(rp[::-1], logX)
        axc = axis_coeffs(terms)
        axv = w * eval_sum(axc, logX)
        z1 = w * eval_sum(zero_coeffs(terms, zs100), logX)
        zc2 = zero_coeffs(terms, zs200)
        z2 = w * eval_sum(zc2, logX)
        pred = resv + axv + z2
        out("")
        out("--- %s (Q = %d, residuos %s, peso Q/phi(Q)/|A| = %.4f) ---"
            % (name, Q, A, w))
        out("  polinomio del residuo (en L = log X): %s"
            % " ".join("%+.6g L^%d" % (p, j) for j, p in enumerate(rp)))
        for Xv in (10 ** 6, X):
            i = int(np.nonzero(grid == Xv)[0][0])
            out("  X=%8d | verdad %+10.3f | modelo %+10.3f (continuo "
                "%+10.3f) | residuo %+10.3f | eje %+7.3f | ceros(T<=100) "
                "%+8.3f | ceros(T<=200) %+8.3f | prediccion %+10.3f"
                % (Xv, true[i], model[i], cont[i], resv[i], axv[i], z1[i],
                   z2[i], pred[i]))
        mask = grid >= 10 ** 5
        rms = lambda v: float(np.sqrt(np.mean(v[mask] ** 2)))  # noqa: E731
        out("  rejilla de %d X en [1e5, %d]: RMS(modelo - continuo) %.3g | "
            "RMS(continuo - residuo) %.3g | RMS(continuo - residuo - eje) "
            "%.3g | RMS(continuo - prediccion T<=100) %.3g | RMS(continuo - "
            "prediccion T<=200) %.3g | RMS(verdad - modelo) %.3g"
            % (int(mask.sum()), X, rms(model - cont), rms(cont - resv),
               rms(cont - resv - axv), rms(cont - resv - axv - z1),
               rms(cont - pred), rms(true - model)))
        amp = w * sum(abs(c) for _, c in zc2)
        amp1 = w * max(abs(c) for _, c in zc2) * 2 if zc2 else 0.0
        out("  amplitud de los ceros: sum |c_rho| = %.5f * sqrt(X) (primer "
            "par: %.5f * sqrt(X)); |eje| <= %.4f"
            % (amp, amp1, w * sum(abs(c) for _, c in axc)))
        # cruce: residuo frente a la envolvente de los ceros
        cross = None
        for LX in np.linspace(math.log(10 ** 4), math.log(10 ** 16), 4000):
            if abs(w * np.polyval(rp[::-1], LX)) < amp1 * math.exp(LX / 2):
                cross = LX
                break
        out("  el primer par de ceros supera al residuo desde X ~ %s"
            % ("%.2e" % math.exp(cross) if cross else "> 1e16"))
        summary.append((name, true, model, cont, resv, axv, z2))
    # asimetria mod 3 y mod 5
    out("")
    out("== Asimetrias (diferencia entre clases) ==")
    idx = {s[0]: s for s in summary}
    for c1, c2 in (("N = 1 (mod 3)", "N = 2 (mod 3)"),
                   ("N = +-1 (mod 5)", "N = +-2 (mod 5)")):
        a, b = idx[c1], idx[c2]
        for Xv in (10 ** 6, X):
            i = int(np.nonzero(grid == Xv)[0][0])
            out("  %s menos %s, X=%8d: verdad %+8.3f | modelo %+8.3f | "
                "residuo %+8.3f | eje %+7.3f | ceros %+8.3f | prediccion "
                "%+8.3f" % (c1, c2, Xv, a[1][i] - b[1][i], a[2][i] - b[2][i],
                            a[4][i] - b[4][i], a[5][i] - b[5][i],
                            a[6][i] - b[6][i],
                            (a[4] + a[5] + a[6] - b[4] - b[5] - b[6])[i]))
        mask = grid >= 10 ** 5
        dm = (a[3] - b[3])[mask]
        dp = (a[4] + a[5] + a[6] - b[4] - b[5] - b[6])[mask]
        dr = (a[4] - b[4])[mask]
        out("    rejilla: RMS(dif continua) %.3f | RMS(dif - prediccion) %.3f"
            " | RMS(dif - solo residuo) %.3f | correlacion(dif, prediccion)"
            " %.4f" % (float(np.sqrt(np.mean(dm ** 2))),
                       float(np.sqrt(np.mean((dm - dp) ** 2))),
                       float(np.sqrt(np.mean((dm - dr) ** 2))),
                       float(np.corrcoef(dm, dp)[0, 1])))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


# -------------------------------------------------------------- N a N
SPECIALS = [210210, 510510, 990990, 1000230, 1021020, 2102100, 2552550,
            3003000, 4620000, 6306300, 6636630, 9240000, 9699690, 9999990,
            15015000, 15315300, 16170000, 19399380]
GENERIC = [1271976, 1348426, 4994882, 5305156, 5379928, 5466514]


def mode_porN(X=2 * 10 ** 7):
    out = Out("salida_sesgo_porN.txt")
    t0 = time.time()
    isp, primes, mu, lam = sieve(X)
    zprimes = [int(p) for p in primes[primes <= 100]]
    out("== N a N: factores de los primos q <= 100 que no dividen N ==")
    out("Lambda: M0 = sum mu(n) Lambda(N-n); W_R = c_R sum_{(n,R)=1} mu(n);"
        " W_pc = c_R sum_{(n,R)=1} mu(n) prod_{q no en R} g_q(n);"
        " W_z = sum mu(n) prod_{q<=100} beta_q(N,n).")
    out("g_q(n) = q/(q-1) [(q-2)/(q-1) + 1[q|n]/(q-1)] (parte de caracter "
        "principal de beta_q). Res_R, Res_pc: residuos en s = 0 de "
        "c_R N^s/(s zeta(s)) prod_R (1-q^-s)^-1 [prod h_q(s)].")
    out("C-tipo (modo D): mismos pesos / log(N-n), indicador exacto de primo "
        "si N-n < 10^4; C = sum_{p<N} mu(N-p).")
    rows = []
    for N in SPECIALS + GENERIC:
        R = prime_factors(N)
        cR = 1.0
        for q in R:
            cR *= q / (q - 1.0)
        nn = np.arange(1, N, dtype=np.int64)
        m = (N - nn)
        muf = mu[1:N].astype(np.float64)
        M0 = float(np.dot(muf, lam[N - 1:0:-1]))
        Cv = int(np.sum(mu[N - primes[primes < N]].astype(np.int64)))
        cop = np.ones(N - 1, dtype=bool)
        for q in R:
            cop &= (nn % q) != 0
        wz = np.ones(N - 1)
        wpc = np.where(cop, cR, 0.0)
        for q in zprimes:
            wz *= np.where(m % q == 0, 0.0, q / (q - 1.0))
            if q not in R:
                wpc *= np.where(nn % q == 0, q / (q - 1.0),
                                q * (q - 2.0) / (q - 1.0) ** 2)
        WR = cR * float(np.sum(muf[cop]))
        Wz = float(np.dot(muf, wz))
        Wpc = float(np.dot(muf, wpc))
        logm = np.log(np.maximum(m, 2).astype(np.float64))
        sm = m < 10 ** 4
        exact = isp[m[sm]].astype(np.float64)

        def ctype(wt):
            v = wt / logm
            v[sm] = exact
            return float(np.dot(muf, v))
        PR = ctype(np.where(cop, cR, 0.0))
        Pz = ctype(wz)
        Ppc = ctype(wpc)
        rR = cR * float(np.polyval(residue_poly(
            [(1, ["Z"] + ["P%d" % q for q in R])], averaged=False)[::-1],
            math.log(N)))
        rpc = cR * float(np.polyval(residue_poly(
            [(1, ["Z"] + ["P%d" % q for q in R] +
              ["h%d" % q for q in zprimes if q not in R])],
            averaged=False)[::-1], math.log(N)))
        kind = "esp" if N in SPECIALS else "gen"
        rows.append((kind, N, len(R), M0, WR, Wpc, Wz, rR, rpc, Cv, PR, Ppc,
                     Pz))
        out("%s %9d w=%d | M0 %+10.1f W_R %+10.1f W_pc %+10.1f W_z %+10.1f |"
            " Res_R %+10.1f Res_pc %+10.1f | C %+6d P_R %+8.1f P_pc %+8.1f "
            "P_z %+8.1f" % rows[-1])
    out("")
    out("Cocientes (especiales): media [min, max]")
    esp = [r for r in rows if r[0] == "esp"]

    def st(vals):
        a = np.array(vals)
        return "%.3f [%.3f, %.3f]" % (a.mean(), a.min(), a.max())
    out("  Res_pc/Res_R  = %s   <- factor de caracter principal (formula)"
        % st([r[8] / r[7] for r in esp]))
    out("  W_pc/W_R      = %s   <- lo mismo, medido en el modelo"
        % st([r[5] / r[4] for r in esp]))
    out("  W_z/W_pc      = %s   <- caracteres no principales (dependen de N)"
        % st([r[6] / r[5] for r in esp]))
    out("  M0/W_z        = %s   <- aleatoriedad de Lambda"
        % st([r[3] / r[6] for r in esp]))
    out("  M0/Res_R      = %s" % st([r[3] / r[7] for r in esp]))
    out("  C-tipo: P_pc/P_R = %s | P_z/P_pc = %s | C/P_z = %s | "
        "C/(Res_R/log N) = %s | C/(Res_pc/log N) = %s"
        % (st([r[11] / r[10] for r in esp]), st([r[12] / r[11] for r in esp]),
           st([r[9] / r[12] for r in esp]),
           st([r[9] * math.log(r[1]) / r[7] for r in esp]),
           st([r[9] * math.log(r[1]) / r[8] for r in esp])))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


# ---------------------------------------------------------- mision 2
def mode_mision2(Xs=(10 ** 6, 10 ** 7)):
    out = Out("salida_chowla_casi_siempre.txt")
    t0 = time.time()
    Xmax = max(Xs)
    isp, primes, mu, lam = sieve(Xmax)
    out("== Mision 2: Chowla-Goldbach casi siempre, comprobaciones "
        "numericas ==")
    for X in Xs:
        size = 1 << int(math.ceil(math.log2(2 * X + 2)))
        fm = np.fft.rfft(mu[:X + 1].astype(np.float64), size)
        fl = np.fft.rfft(lam[:X + 1], size)
        conv = np.fft.irfft(fm * fl, size)[:2 * X + 1]
        m0 = conv[:X + 1]
        lhs = float(np.sum(m0[1:] ** 2))
        full = float(np.sum(conv ** 2))
        del conv, fl
        # sup |S_mu| en rejilla fina con cota certificada (Bernstein)
        Mg = 1 << int(math.ceil(math.log2(13 * X)))
        S = np.abs(np.fft.rfft(mu[:X + 1].astype(np.float64), Mg))
        smax = float(S.max())
        amax = int(S.argmax())
        del S
        fac = 1.0 / (1.0 - math.pi * (X - 1) / (2.0 * Mg))
        sup_up = smax * fac
        L2 = float(np.sum(lam[1:X + 1] ** 2))
        psi = float(np.sum(lam[1:X + 1]))
        XlogX = X * math.log(X)
        out("")
        out("X = %d" % X)
        out("  (1) sum_{N<=X} M0(N)^2 = %.6e" % lhs)
        out("  (2) int |S_mu S_Lambda|^2 = sum_{k<=2X} |(mu*Lambda)(k)|^2 = "
            "%.6e   [(1) <= (2): %s]" % (full, lhs <= full))
        out("  (3) sup|S_mu| en rejilla de %d puntos = %.1f (en alfa = %d/%d)"
            "; cota certificada sup <= %.1f (factor %.4f)"
            % (Mg, smax, amax, Mg, sup_up, fac))
        out("      exponente empirico log(sup)/log X = %.4f"
            % (math.log(smax) / math.log(X)))
        out("  (4) sum Lambda(m)^2 = %.6e ; X log X = %.6e ; psi(X)/X = %.6f"
            "  [sum Lambda^2 <= 1.03883 X log X: %s]"
            % (L2, XlogX, psi / X, L2 <= 1.03883 * XlogX))
        out("  (5) cadena: (1) <= (2) <= sup^2 * sum Lambda^2 = %.6e <= "
            "1.03883 X log X sup^2 = %.6e   [%s]"
            % (sup_up ** 2 * L2, 1.03883 * XlogX * sup_up ** 2,
               lhs <= full <= sup_up ** 2 * L2 <= 1.03883 * XlogX *
               sup_up ** 2))
        a = np.abs(m0[2:])
        lo = X // 10
        Nw = np.arange(lo, X + 1)
        out("  max_{X/10 <= N <= X} |M0(N)| / sqrt(N log N) = %.4f"
            % float(np.max(np.abs(m0[lo:X + 1]) / np.sqrt(Nw * np.log(Nw)))))
        for eta in (0.5, 0.45, 0.4, 0.35, 0.3, 0.25, 1 / 6., 1 / 12.,
                    1 / 16., 1 / 24., 1 / 32.):
            thr = X ** (1 - eta)
            cnt = int(np.count_nonzero(a > thr))
            cheb = lhs / thr ** 2
            out("    eta=%.4f umbral X^(1-eta)=%.4g: #{N<=X: |M0|>umbral} = "
                "%d | Chebyshev con (1): %.3g | cota condicional "
                "X^(7/8+2eta) = %.3g" % (eta, thr, cnt, cheb,
                                          X ** (7 / 8. + 2 * eta)))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "clases"
    X = int(float(sys.argv[2])) if len(sys.argv) > 2 else None
    if mode == "formulas":
        mode_formulas(X or 10 ** 6)
    elif mode == "ceros":
        mode_ceros(float(X) if X else 200.0)
    elif mode == "clases":
        mode_clases(X or 10 ** 7)
    elif mode == "porN":
        mode_porN(X or 2 * 10 ** 7)
    elif mode == "mision2":
        mode_mision2()
    else:
        raise SystemExit("modo desconocido")


if __name__ == "__main__":
    main()
