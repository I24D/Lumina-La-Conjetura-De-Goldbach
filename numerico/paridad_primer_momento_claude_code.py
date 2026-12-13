# -*- coding: utf-8 -*-
"""
Procedencia
-----------
Agente: Claude Code (modelo claude-opus-5-5). Fecha: 2026-12-13.
Metodo: (A) comprobaciones exactas, en aritmetica entera, de las identidades de
        investigacion-paridad-primer-momento-claude-code.md (Lemas 1-3, Prop. 4)
        con pesos de Rosser reales (beta = 2) sobre {N - p : p < N primo};
        (B) cuadratura de los costes de las capas de transicion de Buchstab
        (ecuaciones diferenciales con retardo de F y f);
        (C) masas de Hardy-Littlewood por tipo de factorizacion [H].
Estado: (A) [T] comprobado por ordenador en casos finitos con parametros de prueba.
        No es un experimento: no hay hipotesis empirica que pre-registrar, solo
        identidades que deben valer exactamente (assert).
        (B) [N, modelo de niveles]: las cifras con niveles de Lichtman dependen de
        (H-caja); las de nivel 1/2 (Bombieri-Vinogradov) son incondicionales.
        (C) [H]: modelo de Hardy-Littlewood, no es evidencia.
        Revision 1 (2026-12-13, auditoria de LUMINA 273bb89): parte (B2), comprobacion
        independiente de s(F-f) = 2e^gamma rho(s-1) y de la forma cerrada de c^-(t1);
        el corte de la Prop. V es sobre la fibra exterior b (sin el Lema 2).
Fuentes: investigacion-goldbach-liouville-claude-code.md §7.1 (E.1, E.2), §§7.2, 8;
         investigacion-paridad-tipoII-claude-code.md (Cor. B.1, (W));
         LUMINA/Codex 75c119c, e701fc6, 39e6d87, f6db513, 273bb89 (rama revision/loc-efectivo-2026-12-10).
Uso: uv run --system-certs --no-project --with numpy python -I -u <este archivo>
"""
import math
import time
from collections import defaultdict

import numpy as np

T0 = time.time()
OUT = []


def out(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------------------
# (A) Identidades exactas con pesos de Rosser reales
# ---------------------------------------------------------------------------
# Pesos de Rosser con beta = 2 (criba lineal), para cribar por los primos < b a nivel D.
# d = p1 p2 ... pr (p1 > ... > pr) esta en D+ si p1...pm * pm^2 < D para todo m impar,
# y en D- si lo mismo vale para todo m par.  Para cada n se calcula
#   S(n) = sum_{d | (n, P(b)), d en D(+/-)} mu(d)
# y la lista de terminos de transicion: cadenas p1 > ... > pj que dividen a n, con el
# prefijo admisible y la condicion rota por primera vez en j (j impar en D+, par en D-),
# con peso r_{pj}(n/d) = 1_{(n/d, P(pj)) = 1}.


def rosser(L, D, upper, fac):
    """L: primos distintos de n por debajo de b, en orden decreciente.
    Devuelve (S, trans), trans = lista de (prefijo d, j, pj) con r_{pj}(n/d) = 1."""
    S = 1
    trans = []
    stack = [(1, 0, 0)]
    while stack:
        prod, m, start = stack.pop()
        for i in range(start, len(L)):
            p = L[i]
            pr = prod * p
            mm = m + 1
            check = (mm % 2 == 1) if upper else (mm % 2 == 0)
            if check and pr * p * p >= D:
                # transicion en el indice mm; r_p(n/d) = 1 sii ningun primo < p divide n/d
                if all(l >= p for l in fac):  # los primos de la cadena son >= p
                    trans.append((pr, mm, p))
                continue
            S += -1 if mm % 2 else 1
            stack.append((pr, mm, i + 1))
    return S, trans



def factor(n, spf):
    fac = {}
    while n > 1:
        p = int(spf[n])
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        fac[p] = e
    return fac


def omega_big(fac):
    return sum(fac.values())


def run_exact(N, al, eta, a_fl, th_low, th_q, spf, isprime):
    z = N ** al
    y = N ** eta
    w = N ** a_fl
    D = N ** th_low
    Dq_tot = N ** th_q
    stats = defaultdict(int)
    types = defaultdict(lambda: [0, 0])  # (Omega, rho1) -> [cuenta, lam*2W0]
    # acumuladores (todo multiplicado por 2 para trabajar con enteros)
    Lam_A2 = 0      # 2 * sum lambda(n) w_N(n)
    Lam0_2 = 0      # 2 * sum_{n aspero} lambda(n) W0(n)
    SW2 = 0         # 2 * sum_{n aspero} W0(n)
    O2 = 0          # 2 * sum_{n aspero, Omega impar} W0(n)
    trans_signed2 = 0   # 2 * sum de -c * lambda(cofactor) sobre terminos de transicion
    Tminus = 0
    Tplus2 = 0      # sum_q T+_q  (sin el factor 1/2)
    absw_nr2 = 0    # 2 * sum_{n no aspero} |w_N(n)|
    Sw2 = 0         # 2 * sum w_N(n)
    nonpos_ok = True
    by_pmin = defaultdict(lambda: [0, 0])  # P^-(n) -> [2*sum|w|, 2*sum lambda*|w|]
    for p in range(2, N):
        if not isprime[p]:
            continue
        n = N - p
        if n < 2:
            continue
        fac = factor(n, spf)
        Om = omega_big(fac)
        lam = -1 if Om % 2 else 1
        small = sorted([l for l in fac if l < z], reverse=True)
        rough = 1 if not small else 0
        rho1 = sum(1 for l in fac if z <= l < y)
        pmin = min(fac)
        # --- peso inferior combinado de Buchstab: lema fundamental en w, fibras p en [w, z)
        Lw = [l for l in small if l < w]
        S_fl, tr_fl = rosser(Lw, D, False, fac)
        r_w = 1 if not Lw else 0
        lower = S_fl
        terms = []  # (prefijo con todos sus primos, coeficiente*2)
        for (d, j, pj) in tr_fl:
            assert j % 2 == 0
            terms.append((d, 2, "FL"))
        Tfl = r_w - S_fl
        assert Tfl == len(tr_fl) and Tfl >= 0, ("FL", n)
        Tfib_total = 0
        for pf in small:
            if pf < w:
                continue
            # fibra p: p | n, criba de n/p por los primos < p a nivel D/p, pesos superiores
            Lp = [l for l in small if l < pf]
            S_p, tr_p = rosser(Lp, D / pf, True, fac)
            # r_p(n/p): n/p sin primos < p
            r_p = 1 if not Lp else 0
            lower -= S_p
            Tp = S_p - r_p
            assert Tp == len(tr_p) and Tp >= 0, ("fibra", n, pf)
            Tfib_total += Tp
            for (d, j, pj) in tr_p:
                assert j % 2 == 1
                terms.append((d * pf, 2, "fib"))
        # identidad de Buchstab exacta: r_z = r_w - sum_{p|n, w<=p<z} r_p(n/p)
        r_z = rough
        Tm = r_z - lower
        assert Tm == Tfl + Tfib_total and Tm >= 0, ("Tminus", n)
        # --- terminos de Chen: q | n, z <= q < y, pesos superiores de nivel N^th_q / q
        upper_sum = 0
        Tq_total = 0
        for q in fac:
            if not (z <= q < y):
                continue
            S_q, tr_q = rosser(small, Dq_tot / q, True, fac)
            r_nq = rough  # r_z(n/q) = r_z(n) porque q >= z
            Tq = S_q - r_nq
            assert Tq == len(tr_q) and Tq >= 0, ("Chen", n, q)
            upper_sum += S_q
            Tq_total += Tq
            for (d, j, pj) in tr_q:
                assert j % 2 == 1
                terms.append((d * q, 1, "q"))
        # 2 w_N(n)
        w2 = 2 * lower - upper_sum
        W0_2 = 2 - rho1
        # Lema 1: w_N = r_z W0 - T- - (1/2) sum_q T+_q
        assert w2 == r_z * W0_2 - 2 * Tm - Tq_total, ("Lema1", n)
        # Lema 1 (b): w_N <= 0 fuera de los asperos
        if not rough and w2 > 0:
            nonpos_ok = False
        # Lema 2: todo termino de transicion acaba en P^-(n) y su prefijo tiene un numero
        # par de primos, asi que lambda(n) = lambda(n / prefijo)
        for (d, c2, kind) in terms:
            # numero de primos del prefijo (libre de cuadrados)
            k = 0
            dd = d
            for l in fac:
                if dd % l == 0:
                    k += 1
                    dd //= l
            assert dd == 1
            assert k % 2 == 0, ("paridad del prefijo", n, d, kind)
            cof = n // d
            lam_cof = lam  # lambda completamente multiplicativa y lambda(d) = +1
            trans_signed2 += -c2 * lam_cof
            stats["terminos_" + kind] += 1
        if terms:
            assert pmin < z
        Tminus += Tm
        Tplus2 += Tq_total
        Lam_A2 += lam * w2
        Sw2 += w2
        if rough:
            Lam0_2 += lam * W0_2
            SW2 += W0_2
            if lam == -1:
                O2 += W0_2
            t = types[(Om, rho1)]
            t[0] += 1
            t[1] = lam * W0_2
        else:
            absw_nr2 += -w2
            b = by_pmin[pmin]
            b[0] += -w2
            b[1] += lam * (-w2)
        stats["n"] += 1
    # Prop. 4: Lambda_A = Lambda_0 + sum de transicion con signo -c*lambda(cofactor)
    assert Lam_A2 == Lam0_2 + trans_signed2, "Prop 4"
    # Lema 3 (compensacion): Lambda_0 = S_W - 2 O
    assert Lam0_2 == SW2 - 2 * O2, "Lema 3"
    # E.1 en forma de identidad: sum (1 - lambda) w = sum w - Lambda_A
    assert nonpos_ok, "Lema 1(b)"
    return dict(stats=dict(stats), types=dict(types), Lam_A=Lam_A2 / 2, Lam0=Lam0_2 / 2,
                SW=SW2 / 2, O=O2 / 2, Tminus=Tminus, Tplus_half=Tplus2 / 2,
                absw_nr=absw_nr2 / 2, Sw=Sw2 / 2, by_pmin={k: (v[0] / 2, v[1] / 2) for k, v in by_pmin.items()},
                z=z, y=y, w=w)


def parte_A():
    out("=" * 78)
    out("(A) Identidades exactas con pesos de Rosser reales sobre {N - p}")
    out("=" * 78)
    NMAX = 2_000_000
    spf = np.zeros(NMAX + 1, dtype=np.int64)
    for i in range(2, int(NMAX ** 0.5) + 1):
        if spf[i] == 0:
            seg = spf[i * i::i]
            seg[seg == 0] = i
            spf[i * i::i] = seg
    idx = np.arange(NMAX + 1)
    zero = (spf == 0) & (idx >= 2)
    spf[zero] = idx[zero]
    isprime = (spf == idx) & (idx >= 2)
    # parametros de prueba (las identidades valen para cualquier eleccion)
    casos = [
        (1_000_000, 0.20, 0.36, 0.10, 0.50, 0.55),
        (2_000_000, 0.20, 0.36, 0.10, 0.50, 0.55),
        (1_999_998, 0.25, 0.36, 0.12, 0.55, 0.60),
        (1_000_000, 0.30, 0.34, 0.15, 0.60, 0.62),
    ]
    for (N, al, eta, a_fl, thl, thq) in casos:
        t1 = time.time()
        R = run_exact(N, al, eta, a_fl, thl, thq, spf, isprime)
        out(f"\nN = {N}, alpha = {al}, eta = {eta}, lema fundamental en N^{a_fl}, "
            f"nivel inferior N^{thl}, nivel de Chen N^{thq}/q  (z = {R['z']:.2f}, y = {R['y']:.2f}, w = {R['w']:.2f})")
        out(f"  n = N - p evaluados: {R['stats']['n']}; terminos de transicion: "
            f"FL {R['stats'].get('terminos_FL', 0)}, fibras {R['stats'].get('terminos_fib', 0)}, "
            f"Chen {R['stats'].get('terminos_q', 0)}")
        out("  OK  Lema 1 (a): w_N = r_z W0 - T^- - (1/2) sum_q T^+_q, con T^-, T^+_q >= 0 y = numero de cadenas de transicion")
        out("  OK  Lema 1 (b): w_N(n) <= 0 para todo n no aspero")
        out("  OK  Lema 2: toda cadena de transicion acaba en P^-(n) y su prefijo (con p o q) tiene un numero par de primos")
        out("  OK  Prop. 4: Lambda_A = Lambda_0 - sum_terminos c * lambda(cofactor)")
        out("  OK  Lema 3: Lambda_0 = S_W - 2 O")
        out(f"  [N descriptivo, sin hipotesis] Lambda_A = {R['Lam_A']:+.1f}, Lambda_0 = {R['Lam0']:+.1f}, "
            f"S_W = {R['SW']:.1f}, O = {R['O']:.1f}, sum w_N = {R['Sw']:.1f}, "
            f"sum_no-aspero |w_N| = {R['absw_nr']:.1f} (T^- = {R['Tminus']}, (1/2) sum T^+ = {R['Tplus_half']:.1f})")
        ty = sorted(R["types"].items())
        out("  tipos (Omega, rho1) de los n asperos: " + "; ".join(f"({k[0]},{k[1]}): {v[0]} n, lambda*W0 = {v[1] / 2:+.1f}" for k, v in ty))
        out(f"  ({time.time() - t1:.1f} s)")


# ---------------------------------------------------------------------------
# (B) Costes de las capas de transicion (modelo de niveles) [N]
# ---------------------------------------------------------------------------
G = math.exp(0.5772156649015329)
H = 1e-3
S = np.round(np.arange(0, 60 + H / 2, H), 10)
nS = len(S)
DD = int(round(1 / H))
sF = np.zeros(nS)
sf = np.zeros(nS)
Fv = np.zeros(nS)
fv = np.zeros(nS)
for i in range(1, nS):
    s = S[i]
    sF[i] = 2 * G if s <= 3 + 1e-12 else sF[i - 1] + 0.5 * H * (fv[i - 1 - DD] + fv[i - DD])
    sf[i] = 0.0 if s <= 2 + 1e-12 else sf[i - 1] + 0.5 * H * (Fv[i - 1 - DD] + Fv[i - DD])
    Fv[i] = sF[i] / s
    fv[i] = sf[i] / s


def F(s):
    s = np.asarray(s, float)
    return np.where(s <= 3, 2 * G / np.maximum(s, 1e-300), np.interp(s, S, Fv))


def f(s):
    return np.interp(np.asarray(s, float), S, fv)


THK = 7 / 32


def Lsup(t):
    t = np.asarray(t, float)
    mu = (1 - THK) / 4
    v = np.where(t <= mu, (1 + t) / 2, 1 - (THK + 3 * t) / 2)
    v = np.where(2 * t < v, v, 0.5)
    return np.maximum(0.5, v)


A0 = 0.002
AL = 9 / 80
ETA = 1 / 3 + 14 / 400
TH = 153 / 256
M_CERT = 0.002821
M_ENV = 0.006972


def c3(al, eta):
    up = min(eta, 1 - 2 * eta)
    xx = np.linspace(al, up, 3001)
    return float(np.trapezoid(np.log((1 - xx - eta) / eta) / (xx * (1 - xx)), xx))


M_CONS = 0.00265  # margen conservador del proyecto (LUMINA, 273bb89)


def parte_B2():
    """Revision 1 (auditoria de LUMINA, 273bb89): identidad s(F - f)(s) = 2 e^gamma rho(s - 1)
    y forma cerrada c^-(t1) = 4 alpha e^gamma [rho(S-1) + rho(1/(2 t1) - kappa) - rho(S - kappa)],
    S = 1/(2 a0), kappa = 1 (BV) o 1/2 (rama (1+t)/2 de Lichtman).  Reproduccion independiente
    en coma flotante con la rejilla de F y f; la cota certificada es la de LUMINA."""
    out("\n" + "=" * 78)
    out("(B2) Revision 1: comprobacion independiente de s(F-f) = 2e^gamma rho(s-1) y de c^- cerrado [N]")
    out("=" * 78)
    rho = np.ones(nS)
    for i in range(1, nS):
        if S[i] > 1 + 1e-12:
            rho[i] = rho[i - 1] - 0.5 * H * (rho[i - 1 - DD] / S[i - 1] + rho[i - DD] / S[i])

    def rh(u):
        return np.interp(np.asarray(u, float), S, rho, right=0.0)

    ss = np.linspace(1.2, 20, 18801)
    lhs = ss * (F(ss) - f(ss))
    rhs = 2 * G * rh(ss - 1)
    k = int(np.argmax(np.abs(lhs - rhs)))
    out(f"  max |s(F-f)(s) - 2e^g rho(s-1)| en s en [1,2; 20] = {abs(lhs[k] - rhs[k]):.2e} (en s = {ss[k]:.3f})")
    for s0 in (2.0, 3.0, 4.31, 5.0, 5.3125):
        out(f"    s = {s0:<7} s(F-f) = {s0 * float(F(s0) - f(s0)):.6e}   2e^g rho(s-1) = {2 * G * float(rh(s0 - 1)):.6e}")
    Sb = 1 / (2 * A0)
    for nombre, kap, th in (("Lichtman (kappa = 1/2)", 0.5, lambda t: np.minimum(TH, Lsup(t))),
                            ("BV (kappa = 1)", 1.0, lambda t: 0.5 + 0 * np.asarray(t, float))):
        u = np.linspace(math.log(A0), math.log(AL), 40001)
        t = np.exp(u)
        dens = (AL / t) * np.maximum(F(th(t) / t - 1) - f(th(t) / t - 1), 0.0)
        cum = np.concatenate([[0], np.cumsum(0.5 * (dens[1:] + dens[:-1]) * np.diff(u))])
        out(f"  Modelo {nombre}: rho(S-1), rho(S-kappa) con S = {Sb:.0f} son < 1/249! (despreciables)")
        for t1 in (0.08, 0.09, 0.10, AL):
            closed = 4 * AL * G * float(rh(1 / (2 * t1) - kap))
            kk = min(np.searchsorted(t, t1), len(t) - 1)
            out(f"    t1 = {t1:<7.4f} cerrado 4 alpha e^g rho(1/(2t1) - kappa) = {closed:.6e}   cuadratura = {cum[kk]:.6e}")
    c09 = 4 * AL * G * float(rh(1 / 0.18 - 0.5))
    out(f"  Margen conservador M = {M_CONS}: tras retirar las fibras exteriores b <= N^0,09 quedan "
        f"{M_CONS - c09:.6f} (con la cota certificada de LUMINA, < 0,000251: quedan > {M_CONS - 0.000251:.6f})")


def parte_B():
    out("\n" + "=" * 78)
    out("(B) Costes de retirar capas de transicion por valor absoluto [N]")
    out("=" * 78)
    modelos = {
        "Lichtman + (H-caja)": lambda t: np.minimum(TH, Lsup(t)),
        "BV, nivel 1/2 (incondicional)": lambda t: 0.5 + 0 * np.asarray(t, float),
    }
    for nombre, th in modelos.items():
        u = np.linspace(math.log(A0), math.log(AL), 40001)
        t = np.exp(u)
        LM = (AL / A0) * float(f(0.5 / A0)) - float(np.trapezoid((AL / t) * F(th(t) / t - 1), u))
        UM = (AL / A0) * float(F(0.5 / A0)) - float(np.trapezoid((AL / t) * f(th(t) / t - 1), u))
        x = np.linspace(AL, ETA, 20001)
        Q = 0.5 * float(np.trapezoid(F((th(x) - x) / AL) / x, x))
        Qlow = 0.5 * float(np.trapezoid(f((th(x) - x) / AL) / x, x))
        cU = AL * G * c3(AL, ETA)
        out(f"\nModelo: {nombre}")
        out(f"  LM = {LM:.6f}, UM = {UM:.6f}, coste^- total = UM - LM = {UM - LM:.6f}")
        out(f"  Q = {Q:.6f}, Q_inf = {Qlow:.6f}, coste^+ total = Q - Q_inf = {Q - Qlow:.6f}")
        out(f"  Mfrak = LM - Q = {LM - Q:.6f};  alpha e^gamma c3 = {cU:.9f}")
        fl = max(0.0, (AL / A0) * float(F(0.5 / A0) - f(0.5 / A0)))  # F - f >= 0; se recorta el ruido de la cuadratura
        dens = (AL / t) * np.maximum(F(th(t) / t - 1) - f(th(t) / t - 1), 0.0)
        cum = fl + np.concatenate([[0], np.cumsum(0.5 * (dens[1:] + dens[:-1]) * np.diff(u))])
        out(f"  parte del lema fundamental en N^{A0}: {fl:.2e}")
        out("  coste^-(t1) = coste de las capas de Buchstab con primo de transicion p <= N^t1:")
        for t1 in (0.02, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.10, 0.1125):
            k = min(np.searchsorted(t, t1), len(t) - 1)
            out(f"    t1 = {t1:<7} coste^- = {cum[k]:.3e}   s(t1) = theta/t1 - 1 = {float(th(t1)) / t1 - 1:.3f}")
        for Mv, lab in ((M_CERT, "M certificado"), (M_CERT / 2, "M/2"), (M_ENV, "M envolvente")):
            k = np.searchsorted(cum, Mv)
            if k >= len(t):
                out(f"  {lab} = {Mv:.6f}: todas las capas de Buchstab caben (coste {cum[-1]:.6f})")
            else:
                out(f"  {lab} = {Mv:.6f}: se retiran las capas con p <= N^{t[k]:.4f} (coste {cum[k]:.6f}); "
                    f"falta {cum[-1] - Mv:+.6f} para retirar todas")
        # banda q de Chen
        densq = 0.5 * (F((th(x) - x) / AL) - f((th(x) - x) / AL)) / x
        cumq = np.concatenate([[0], np.cumsum(0.5 * (densq[1:] + densq[:-1]) * np.diff(x))])
        out("  coste^+(t2) = coste de las capas de Chen con q en [N^alpha, N^t2]:")
        for t2 in (0.115, 0.12, 0.125, 0.13, 0.15, 0.2, 0.25, 0.3, ETA):
            k = min(np.searchsorted(x, t2), len(x) - 1)
            out(f"    t2 = {t2:<8.4f} coste^+ = {cumq[k]:.6f}")
        for Mv, lab in ((M_CERT, "M certificado"), (M_ENV, "M envolvente")):
            k = min(np.searchsorted(cumq, Mv), len(x) - 1)
            out(f"  {lab}: solo capas de Chen, q <= N^{x[k]:.4f} (coste {cumq[k]:.6f})")


# ---------------------------------------------------------------------------
# (C) Masas de Hardy-Littlewood por tipo (Omega, rho1) [H]
# ---------------------------------------------------------------------------
def parte_C():
    out("\n" + "=" * 78)
    out("(C) Modelo de Hardy-Littlewood: masas por tipo de N - p aspero, en unidades de XV(z) [H]")
    out("=" * 78)
    h = 2e-5
    x = np.arange(0, 1 + h / 2, h)
    n = len(x)
    gs = np.where((x >= AL) & (x < ETA), 1 / np.maximum(x, 1e-12), 0.0)
    gl = np.where((x >= ETA) & (x <= 1), 1 / np.maximum(x, 1e-12), 0.0)

    def conv(a, b):
        return np.convolve(a, b)[:n] * h

    ps = [None, gs]
    for _ in range(2, 9):
        ps.append(conv(ps[-1], gs))
    pl = [None, gl, conv(gl, gl)]
    one = int(round(1 / h))

    def dens(j, m):
        if j == 0:
            return pl[m][one]
        if m == 0:
            return ps[j][one]
        return conv(ps[j], pl[m])[one]

    cf = AL * G
    tot = 0.0
    SW = 0.0
    L0 = 0.0
    rho = 0.0
    mass = {}
    out(" Omega rho1  #grandes   W0    lambda*W0   masa      aporte a Lambda_0")
    for k in range(1, 9):
        for m in range(0, 3):
            j = k - m
            if j < 0 or (j == 0 and m == 0):
                continue
            d = dens(j, m)
            if d <= 0:
                continue
            I = math.comb(k, j) * d / math.factorial(k)
            ms = cf * I
            W0 = 1 - 0.5 * j
            lw = (-1) ** k * W0
            mass[(k, j)] = ms
            tot += ms
            SW += W0 * ms
            L0 += lw * ms
            rho += j * ms
            if ms > 5e-7:
                out(f"  {k}     {j}      {m}      {W0:+.1f}    {lw:+.1f}     {ms:.6f}  {lw * ms:+.6f}")
    c1 = mass[(1, 0)]
    c3s = mass.get((3, 1), 0)
    T33 = mass.get((3, 3), 0)
    odd_neg = sum(-(1 - 0.5 * j) * v for (k, j), v in mass.items() if k >= 5 and k % 2 == 1)
    E2 = mass.get((2, 1), 0) * 0.5 + mass.get((2, 0), 0)
    R = SW - c3s + T33 + 2 * odd_neg
    out(f"  S(A, z)^HL = {tot:.6f}   (1/2) sum rho1 = {rho / 2:.6f}   S_W^HL = {SW:.6f}")
    out(f"  Lambda_0^HL = {L0:+.6f}  (cancelacion de Liouville en los asperos, modelo)")
    out(f"  bloque par Omega = 2 en Lambda_0: {E2:+.6f}; primos: {-c1:+.6f}")
    out(f"  R_N^HL = S_W - c3 + T33 + 2 sum_(5,7)|W0| = {R:.6f};  2 c1^HL = {2 * c1:.6f}")
    need = 0.5 * (R - M_CERT)
    out(f"  Lema 3 con M = {M_CERT}: Lambda_0 <= M  <=>  c1 >= (R_N - M)/2 = {need:.6f} = {need / c1:.4%} de c1^HL")
    LMv = 0.997734
    Qv = 0.847895
    out(f"  masa HL de T^- (S^HL - LM) = {tot - LMv:.6f};  masa HL de (1/2) sum T^+ (Q - (1/2) sum rho1) = {Qv - rho / 2:.6f}")
    out(f"  masa HL de |w_N| fuera de los asperos = {tot - LMv + Qv - rho / 2:.6f}; masa |w_N| total = {SW + tot - LMv + Qv - rho / 2:.6f}")
    out(f"  sum w_N^HL = {SW - (tot - LMv) - (Qv - rho / 2):.6f}  (control: Mfrak = 0.149838)")


if __name__ == "__main__":
    parte_A()
    parte_B()
    parte_B2()
    parte_C()
    out(f"\nTiempo total: {time.time() - T0:.1f} s")
    import os
    import sys
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            fh.write("\n".join(OUT) + "\n")
