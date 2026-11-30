#!/usr/bin/env python3
# e_largo_claude_code.py  (Claude Code, 2026-11-30)
# Encargo de Lumina Muse: E_largo(L) = sum_{lambda(d) >= L} a(d) F(d),
# la poblacion larga de la reescritura del doc 144 §4.
#
# Reimplementado desde las DEFINICIONES ESCRITAS de los docs 144 §1/§3
# (F, A(d), N(L)), 146 §1 (lambda posicional) y 148 §3.2 (capa por
# predicado). No importa codigo de nadie. Todo en racionales exactos
# (Fraction / enteros de Python); lo unico en coma flotante es el
# cociente E/Q_c que se IMPRIME (redondeo de un racional exacto) y las
# columnas de resumen de los TSV.
#
# Tres rutas exactas independientes para E_largo:
#   (R1) directa: fuerza bruta sobre todo enum, par a par (n, r');
#   (R2) reticulo: identidad de reticulo sobre Pc = {p : p^3 < L}
#        con los primos grandes en forma cerrada;
#   (R3) frontera de Rosser: E = sum_{b in dS} kappa(b)/phi(b);
#   (R4) solo bajo capa prima: formula cerrada con productos de Euler.
# Toda fila de barrido exige R2 == R3 en racionales; R1 se contrasta
# en los niveles de referencia y en todos los marcos z <= 61; R4 en
# todos los niveles de capa prima.
#
# Uso:  python e_largo_claude_code.py <modo>
#   modos: validacion | prefijos | malla | marcos | escala | u34 |
#          capa_prima | niveles | escalon53 | ley | todo
# Las salidas van a resultados/salida_e_largo_<modo>.{txt,tsv}.
# Requiere numpy (solo para los arreglos del reticulo; aritmetica
# exacta en dtype=object).
import math
import os
import sys
import time
from collections import defaultdict
from fractions import Fraction

import numpy as np

OUTDIR = "resultados"


# ====================================================================
# Motor exacto (R2 reticulo, R3 frontera) y descomposicion por fibras
# ====================================================================



def primes_upto(n):
    if n < 2:
        return []
    bs = bytearray(b"\x01") * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i:n + 1:i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if bs[i]]


_PR = {}


def allow_of(z):
    if z not in _PR:
        _PR[z] = [p for p in primes_upto(z - 1) if p >= 5]
    return _PR[z]


def lam_desc(pf):
    """lambda(n) = max(n, max_{m impar} x_m^2 (x_1...x_m)) sobre la
    lista DECRECIENTE de primos de n (doc 146 §1)."""
    best = 1
    prod = 1
    for i, p in enumerate(pf):
        prod *= p
        if i % 2 == 0:
            best = max(best, p * p * prod)
    return max(best, prod)


def frac_prod(vals):
    num = den = 1
    for (a, b) in vals:
        num *= a
        den *= b
    return Fraction(num, den)


class Level:
    """Un nivel (z, L). Pc = primos permitidos con p^3 < L (los unicos
    que pueden aparecer en S o en C, porque lambda(d) >= (max p)^3);
    Big = el resto (p^3 >= L), tratados en forma cerrada."""

    def __init__(self, z, L):
        self.z, self.L = z, L
        allow = allow_of(z)
        self.allow = allow
        self.Pc = [p for p in allow if p ** 3 < L]
        self.Big = [p for p in allow if p ** 3 >= L]
        self.k = len(self.Pc)
        # --- S y su frontera por DFS (S es cerrado por prefijos:
        # quitar el menor primo no aumenta lambda) ---
        S = []          # (mask, n, pf_desc, lam)
        B = []          # frontera dentro del reticulo: (mask, n, pf)
        stack = [(0, 1, (), 1, self.k)]
        while stack:
            mask, n, pf, lam, lim = stack.pop()
            S.append((mask, n, pf, lam))
            for i in range(lim):
                p = self.Pc[i]
                nn = n * p
                pff = pf + (p,)
                ll = max(lam, nn)
                if len(pff) % 2 == 1:
                    ll = max(ll, p * p * nn)
                if ll < L:
                    stack.append((mask | (1 << i), nn, pff, ll, i))
                else:
                    B.append((mask | (1 << i), nn, pff))
        self.S = S
        self.B = B
        # --- productos de Euler exactos ---
        self.Pi_full = frac_prod([(p - 2, p - 1) for p in allow])
        self.Qc = frac_prod([(p * p - 3 * p + 3, (p - 1) ** 2)
                             for p in allow])
        self.G_big = frac_prod([(p, p - 1) for p in self.Big])
        self.Pi_big = frac_prod([(p - 2, p - 1) for p in self.Big])
        # --- capa: predicado del doc 148 §3.2 sobre S ---
        half = Fraction(1, 2)
        C = []
        for (mask, n, pf, lam) in S:
            if n == 1:
                continue
            if z * n > L:
                continue
            if L * L >= z ** 3 * n * n:
                continue
            Pi = self.Pi_full
            for p in pf:
                Pi /= Fraction(p - 2, p - 1)
            if Pi >= half:
                continue
            s1 = None
            for s in allow:
                if n % s:
                    s1 = s
                    break
            if s1 is None or n * s1 ** 3 >= L:
                continue
            C.append((mask, n, pf))
        self.C = C
        self.prime_capa = all(len(pf) == 1 for (_, _, pf) in C)


def popcount_arr(k):
    N = 1 << k
    pc = np.zeros(N, dtype=np.int64)
    for i in range(k):
        pc += (np.arange(N, dtype=np.int64) >> i) & 1
    return pc


class Lattice:
    """Reticulo booleano sobre Pc (bit i <-> Pc[i], orden creciente).
    Arreglos exactos (enteros de Python en dtype=object)."""

    def __init__(self, lv):
        self.lv = lv
        k = lv.k
        self.k = k
        N = 1 << k
        self.N = N
        pc = popcount_arr(k)
        self.omega = pc
        self.mu = np.where(pc % 2 == 0, 1, -1).astype(np.int64)
        # w(n) = prod_{p in Pc, p no | n} (p-1)  (= Phi_c / phi(n))
        w = np.array([1], dtype=object)
        for p in lv.Pc:
            w = np.concatenate([w * (p - 1), w])
        self.w = w
        self.Phi = int(w[0])
        inS = np.zeros(N, dtype=bool)
        for (mask, n, pf, lam) in lv.S:
            inS[mask] = True
        self.inS = inS
        inC = np.zeros(N, dtype=bool)
        for (mask, n, pf) in lv.C:
            inC[mask] = True
        self.inC = inC
        U = inC.copy()
        for i in range(k):
            a = U.reshape(-1, 2, 1 << i)
            a[:, 1, :] |= a[:, 0, :]
        self.inU = U


def subset_sum(arr, k):
    """out[n] = sum_{m subset n} arr[m] (copia)."""
    out = arr.copy()
    for i in range(k):
        a = out.reshape(-1, 2, 1 << i)
        a[:, 1, :] += a[:, 0, :]
    return out


def superset_sum(arr, k):
    """out[n] = sum_{m superset n} arr[m] (copia)."""
    out = arr.copy()
    for i in range(k):
        a = out.reshape(-1, 2, 1 << i)
        a[:, 0, :] += a[:, 1, :]
    return out


def e_largo_lattice(lv, lat=None):
    """E_largo exacto por la identidad de reticulo:
      E = -G_big * sum_{n in U} sigma_S(n)/phi(n)
          - [Pi_big * sum_{n in U} mu(n)/phi(n) - sum_{n in U cap S} mu/phi]
          - sum_{c in C} W(c)/phi(c),
      W(c) = Pi_z^{(c)} - sum_{m in S, (m,c)=1} mu(m)/phi(m).
    (Derivacion en el doc de entrega, §1.)"""
    if lat is None:
        lat = Lattice(lv)
    k = lat.k
    mu, w, U, Sm = lat.mu, lat.w, lat.inU, lat.inS
    Phi = lat.Phi
    sig = subset_sum(np.where(Sm, mu, 0).astype(np.int64), k)
    A1 = int(np.sum((sig[U].astype(object)) * w[U]))
    A2 = int(np.sum(mu[U].astype(object) * w[U]))
    US = U & Sm
    A3 = int(np.sum(mu[US].astype(object) * w[US]))
    # sum_{m in S, m subset comp(c)} mu(m) w(m)
    sw = np.zeros(lat.N, dtype=object)
    sw[:] = 0
    sw[Sm] = mu[Sm].astype(object) * w[Sm]
    subS = subset_sum(sw, k)
    full = lat.N - 1
    tC = Fraction(0)
    hsum = Fraction(0)
    for (mask, n, pf) in lv.C:
        h = Fraction(1)
        for p in pf:
            h /= (p - 2)
        hsum += h
        tC += Fraction(int(subS[full ^ mask]) * int(w[mask]),
                       Phi * Phi)
    sumW = lv.Pi_full * hsum - tC
    E = (-lv.G_big * Fraction(A1, Phi)
         - (lv.Pi_big * Fraction(A2, Phi) - Fraction(A3, Phi))
         - sumW)
    return E, lat


def boundary_decomp(lv, lat):
    """kappa(b)/phi(b) exacto para cada b de la frontera dentro del
    reticulo, y el bloque de primos grandes en forma cerrada.
    Devuelve (lista de (b, mask, pf, val, Aplus, Aminus, AC) con
    val = kappa(b)/phi(b) y las tres piezas ya divididas por phi(b)),
    K_big, bloque_big."""
    k = lat.k
    Phi = lat.Phi
    mu, w, U = lat.mu, lat.w, lat.inU
    # SupHi: superset-sum sobre bits > i0 (progresivo desde arriba)
    base_hi = np.zeros(lat.N, dtype=object)
    base_hi[:] = 0
    base_hi[U] = w[U]
    base_lo = np.zeros(lat.N, dtype=object)
    base_lo[:] = 0
    base_lo[U] = mu[U].astype(object) * w[U]
    byi0 = {}
    for (mask, n, pf) in lv.B:
        i0 = (mask & -mask).bit_length() - 1
        byi0.setdefault(i0, []).append((mask, n, pf))
    suphi = {}
    arr = base_hi.copy()
    for j in range(k - 1, -1, -1):
        for (mask, n, pf) in byi0.get(j, []):
            suphi[mask] = int(arr[mask])
        a = arr.reshape(-1, 2, 1 << j)
        a[:, 0, :] += a[:, 1, :]
    suplo = {}
    arr = base_lo.copy()
    for j in range(k):
        for (mask, n, pf) in byi0.get(j, []):
            suplo[mask] = int(arr[mask])
        a = arr.reshape(-1, 2, 1 << j)
        a[:, 0, :] += a[:, 1, :]
    # gamma_{i0}(c) = prod_{p<p0, p no|c}(p-2) * prod_{p>p0, p no|c}(p-1)
    Pc = lv.Pc
    Cl = [(mask, n, pf) for (mask, n, pf) in lv.C]
    gam = {}
    for i0 in list(byi0.keys()) + [k]:
        g = []
        for (cm, cn, cpf) in Cl:
            v = 1
            for j, p in enumerate(Pc):
                if (cm >> j) & 1:
                    continue
                if j < i0:
                    v *= (p - 2)
                elif j > i0:
                    v *= (p - 1)
            g.append((cm, v))
        gam[i0] = g
    rows = []
    Gb = lv.G_big
    for i0, lst in byi0.items():
        p0 = Pc[i0]
        for (mask, n, pf) in lst:
            # phi_{>p0}(b)
            ph = 1
            for j in range(i0 + 1, k):
                if (mask >> j) & 1:
                    ph *= (Pc[j] - 1)
            acs = 0
            for (cm, v) in gam[i0]:
                if cm & mask == 0:
                    acs += v
            # sum_{c perp b} gamma(c) / phi_{>p0}(b) es entero
            assert acs % ph == 0
            Ap = Gb * Fraction(suphi[mask], Phi)
            Am = Fraction(int(mu[mask]) * suplo[mask], Phi)
            Ac = Fraction(acs // ph, Phi)
            rows.append((n, mask, pf, Am + Ac - Ap, Ap, Am, Ac))
    # bloque de primos grandes: kappa(p) = Pi_{Big<p} * K_big
    sumUmu = int(np.sum(mu[U].astype(object) * w[U]))
    gk = sum(v for (cm, v) in gam[k])
    K_big = Fraction(sumUmu + gk, Phi)
    big_block = K_big * (1 - lv.Pi_big)
    return rows, K_big, big_block


def lam_all(lv):
    """lambda exacto de cada mascara del reticulo (recurrencia por el
    menor primo: lambda(n) = max(lambda(n/p0), n, [omega impar] p0^2 n))."""
    k = lv.k
    N = 1 << k
    lam = [1] * N
    val = [1] * N
    om = [0] * N
    for m in range(1, N):
        low = m & -m
        i = low.bit_length() - 1
        prev = m ^ low
        p = lv.Pc[i]
        val[m] = val[prev] * p
        om[m] = om[prev] + 1
        v = max(lam[prev], val[m])
        if om[m] % 2 == 1:
            v = max(v, p * p * val[m])
        lam[m] = v
    return lam, val


def elem_sym_signed(xs, J):
    """[(-1)^j e_j(xs) para j < J] exactos y la cola j >= J como
    prod(1 - x) - suma parcial."""
    e = [Fraction(1)] + [Fraction(0)] * (J - 1)
    for x in xs:
        for j in range(J - 1, 0, -1):
            e[j] -= e[j - 1] * x
    tot = Fraction(1)
    for x in xs:
        tot *= (1 - x)
    return e, tot - sum(e, Fraction(0))


LAMBUCKETS = [(1, 2), (2, 4), (4, 16), (16, 256), (256, None)]


def lam_bucket(lam, L):
    r = Fraction(lam, L)
    for (a, b) in LAMBUCKETS:
        if r >= a and (b is None or r < b):
            return "[%d,%s)" % (a, "inf" if b is None else str(b))
    raise ValueError


def fiber_groups(lv, lat, J=12):
    """sum a(d)F(d) sobre las fibras largas, EXACTO, agrupado por
    (omega(d), clase de lambda(d)/L, d en U). d = d_s * d_b con d_s en
    el reticulo de Pc y d_b sobre Big (d_b != 1 => lambda(d) >= L).
      a(d)F(d) = mu(d)[SupU(d_s) G_big/(Phi d_b)
                       - ([d_s in U] Phi w(d_s) + CC(d_s) w(d_s))/(Phi^2 phi(d_b))]
    con SupU(d_s) = sum_{n sup d_s, n in U} w(n) y
    CC(d_s) = sum_{c in C, c perp d_s} w(c)."""
    k = lat.k
    Phi = lat.Phi
    mu, w, U, Sm = lat.mu, lat.w, lat.inU, lat.inS
    base = np.zeros(lat.N, dtype=object)
    base[:] = 0
    base[U] = w[U]
    supU = superset_sum(base, k)
    cw = np.zeros(lat.N, dtype=object)
    cw[:] = 0
    cw[lat.inC] = w[lat.inC]
    ccs = subset_sum(cw, k)
    full = lat.N - 1
    lam, val = lam_all(lv)
    E1, t1 = elem_sym_signed([Fraction(1, p) for p in lv.Big], J)
    E2, t2 = elem_sym_signed([Fraction(1, p - 1) for p in lv.Big], J)
    Ej1 = E1 + [t1]
    Ej2 = E2 + [t2]
    acc = {}   # (omega_s, bucket_s, U) -> [X1 sum (d_s no en S), X2 ..., X1 todos, X2 todos]
    for m in range(lat.N):
        X1 = int(mu[m]) * int(supU[m])
        X2 = int(mu[m]) * ((Phi if U[m] else 0) + int(ccs[full ^ m])) \
            * int(w[m])
        key = (int(lat.omega[m]), lam_bucket(lam[m], lv.L) if not Sm[m]
               else "S", bool(U[m]))
        a = acc.setdefault(key, [0, 0])
        a[0] += X1
        a[1] += X2
    groups = {}
    Gb = lv.G_big
    for (om, bk, uf), (X1, X2) in acc.items():
        # j = 0: solo d_s fuera de S
        if bk != "S":
            v = Gb * Fraction(X1, Phi) - Fraction(X2, Phi * Phi)
            key = (om, bk, uf)
            groups[key] = groups.get(key, Fraction(0)) + v
        for j in range(1, J + 1):
            if j - 1 >= len(lv.Big):
                break
            v = (Gb * Fraction(X1, Phi) * Ej1[j]
                 - Fraction(X2, Phi * Phi) * Ej2[j])
            omk = om + j if j < J else ("%d+" % (om + J))
            key = (omk, "con primo >= L^(1/3)", uf)
            groups[key] = groups.get(key, Fraction(0)) + v
    return groups


# ====================================================================
# Ruta directa (R1), independiente
# ====================================================================



def direct_level(z, L, fibers=False):
    allow = allow_of(z)
    K = len(allow)
    N = 1 << K
    val = [1] * N
    phi = [1] * N
    mu = [1] * N
    lam = [1] * N
    pfl = [()] * N
    for m in range(1, N):
        low = m & -m
        i = low.bit_length() - 1
        prev = m ^ low
        p = allow[i]
        val[m] = val[prev] * p
        phi[m] = phi[prev] * (p - 1)
        mu[m] = -mu[prev]
        pfl[m] = tuple(sorted(pfl[prev] + (p,), reverse=True))
    for m in range(N):
        lam[m] = lam_desc(pfl[m])
    Pi_full = frac_prod([(p - 2, p - 1) for p in allow])
    half = Fraction(1, 2)
    inC = [False] * N
    for m in range(1, N):
        n = val[m]
        if lam[m] >= L or z * n > L or L * L >= z ** 3 * n * n:
            continue
        Pi = Pi_full
        for p in pfl[m]:
            Pi /= Fraction(p - 2, p - 1)
        if Pi >= half:
            continue
        s1 = next((s for s in allow if n % s), None)
        if s1 is None or n * s1 ** 3 >= L:
            continue
        inC[m] = True
    Cmasks = [m for m in range(N) if inC[m]]
    inU = [False] * N
    for m in range(N):
        for c in Cmasks:
            if c & m == c:
                inU[m] = True
                break
    Nset = [m for m in range(N) if inU[m] and lam[m] >= L]
    E_long = defaultdict(int)     # phi(n) -> sum mu(d), d largo
    E_short = defaultdict(int)
    ext = defaultdict(int)
    gen = chk = 0
    fib = defaultdict(Fraction) if fibers else None
    for nm in Nset:
        fn = phi[nm]
        ext[fn] += 1 + mu[nm]
        sub = nm
        while True:
            sub = (sub - 1) & nm
            # sub recorre los divisores propios d de n (r' = n/d)
            if sub == 0:
                break
            d = sub
            rp = nm ^ d
            if inC[rp]:
                continue
            gen += 1
            if lam[d] >= L:
                E_long[fn] += mu[d]
            else:
                E_short[fn] += mu[d]
            if fibers:
                fib[d] += Fraction(1, phi[rp])
            chk += 1
    El = sum((Fraction(v, k) for k, v in E_long.items()), Fraction(0))
    Es = sum((Fraction(v, k) for k, v in E_short.items()), Fraction(0))
    Ex = sum((Fraction(v, k) for k, v in ext.items()), Fraction(0))
    Qc = frac_prod([(p * p - 3 * p + 3, (p - 1) ** 2) for p in allow])
    out = dict(E_long=El, S_corto=Es, B_ne=El + Es, B_ext=Ex,
               Qc=Qc, nN=len(Nset), pairs_gen=gen, pairs_chk=chk,
               C=sorted(val[m] for m in Cmasks))
    if fibers:
        out["fib"] = fib
        out["val"] = val
        out["lam"] = lam
        out["mu"] = mu
        out["phi"] = phi
        out["pfl"] = pfl
        out["inU"] = inU
    return out


# ====================================================================
# Capa prima: formula cerrada (R4) y cotas
# ====================================================================



def e2plus(qs):
    pr = Fraction(1)
    s = Fraction(0)
    for q in qs:
        x = Fraction(1, q - 2)
        pr *= (1 + x)
        s += x
    return pr - 1 - s


def closed_form_prime(lv):
    assert lv.prime_capa
    Cp = sorted(pf[0] for (_, _, pf) in lv.C)
    Cs = set(Cp)
    allow = lv.allow
    # prefijos Pi_{<p} y productos G_{>p} sobre allow
    Pi_lt = {}
    acc = Fraction(1)
    for p in allow:
        Pi_lt[p] = acc
        acc *= Fraction(p - 2, p - 1)
    G_gt = {}
    acc = Fraction(1)
    for p in reversed(allow):
        G_gt[p] = acc
        acc *= Fraction(p, p - 1)
    Pi_Pc = Fraction(1)
    for p in lv.Pc:
        Pi_Pc *= Fraction(p - 2, p - 1)
    E = -e2plus(Cp) * (Pi_Pc - lv.Pi_full)
    for (mask, n, pf) in lv.B:
        p0 = pf[-1]
        bs = set(pf)
        phi = 1
        for p in pf:
            phi *= (p - 1)
        G = G_gt[p0]
        for p in pf:
            if p > p0:
                G /= Fraction(p, p - 1)
        Pl = Pi_lt[p0]
        Clt = [q for q in Cp if q < p0]
        Cgt = [q for q in Cp if q > p0]
        if bs & Cs:
            k = (Pl * (1 + sum((Fraction(1, q - 2) for q in Clt), Fraction(0))
                       + sum((Fraction(1, q - 1) for q in Cgt if q not in bs),
                             Fraction(0)))
                 - G)
        else:
            prod = Fraction(1)
            for q in Cgt:
                prod *= Fraction(q - 1, q)
            k = (-Pl * e2plus(Clt)
                 + Pl * sum((Fraction(1, q - 1) for q in Cgt), Fraction(0))
                 - G * (1 - prod))
        assert k <= 0, "kappa > 0 bajo capa prima en b=%d" % n
        E += k / phi
    return E


def bounds_prime(lv, rows):
    """(cota inferior de |E|, cota superior de |E|) bajo capa prima.
    rows = salida de boundary_decomp (para sum A+)."""
    Cp = [pf[0] for (_, _, pf) in lv.C]
    e2 = e2plus(Cp)
    Pi_Pc = Fraction(1)
    for p in lv.Pc:
        Pi_Pc *= Fraction(p - 2, p - 1)
    lower = e2 * (Pi_Pc - lv.Pi_full)
    Aplus = sum((r[4] for r in rows), Fraction(0))
    sS = Fraction(0)
    for (mask, n, pf, lam) in lv.S:
        phi = 1
        for p in pf:
            phi *= (p - 1)
        sS += Fraction((-1) ** len(pf), phi)
    upper = Aplus + e2 * (sS - lv.Pi_full)
    return lower, upper, Aplus, sS - lv.Pi_full


# ====================================================================
# Barridos
# ====================================================================



def frame_levels(z):
    """Marco A del doc 120a: D = z^5, y = int(z^(10/3)), L = D // s,
    s primo en [z, y) con (s, 3) = 1; 60 s log-uniformes (extremos
    incluidos) si hay mas de 60 (la regla del doc 109)."""
    y = int(z ** (10.0 / 3.0))
    spr = [p for p in primes_upto(y - 1) if p >= z and math.gcd(p, 3) == 1]
    if len(spr) > 60:
        idx = sorted({round(i * (len(spr) - 1) / 59.0) for i in range(60)})
        spr = [spr[i] for i in idx]
    return sorted({z ** 5 // s for s in spr})


COLS = ["z", "L", "u", "k", "nS", "ndS_lat", "nBig", "nC", "nCp", "nCc",
        "prime_capa", "E_over_Qc", "sign", "big_over_Qc",
        "BU_over_Qc", "BnoU_over_Qc", "n_kpos", "kpos_over_Qc",
        "e2plus", "eq_routes", "secs"]


def analyse(z, L):
    t = time.time()
    lv = Level(z, L)
    E, lat = e_largo_lattice(lv)
    rows, Kb, bb = boundary_decomp(lv, lat)
    Eb = sum((r[3] for r in rows), Fraction(0)) + bb
    q = lv.Qc
    BU = sum((r[3] for r in rows if lat.inU[r[1]]), Fraction(0))
    BnU = sum((r[3] for r in rows if not lat.inU[r[1]]), Fraction(0))
    kpos = [r for r in rows if r[3] > 0]
    kpm = sum((r[3] for r in kpos), Fraction(0))
    if bb > 0:
        kpm += bb
    nkp = len(kpos) + (len(lv.Big) if Kb > 0 else 0)
    # e2+ de la parte prima de C (definido siempre; es la pieza del
    # bloque grande solo bajo capa prima)
    xs = [Fraction(1, pf[0] - 2) for (_, _, pf) in lv.C if len(pf) == 1]
    pr = Fraction(1)
    for x in xs:
        pr *= (1 + x)
    e2 = pr - 1 - sum(xs, Fraction(0))
    nCp = sum(1 for (_, _, pf) in lv.C if len(pf) == 1)
    sg = (E > 0) - (E < 0)
    rec = dict(z=z, L=L, u=math.log(L) / math.log(z), k=lv.k,
               nS=len(lv.S), ndS_lat=len(lv.B), nBig=len(lv.Big),
               nC=len(lv.C), nCp=nCp, nCc=len(lv.C) - nCp,
               prime_capa=int(lv.prime_capa),
               E_over_Qc=float(E / q), sign=sg,
               big_over_Qc=float(bb / q), BU_over_Qc=float(BU / q),
               BnoU_over_Qc=float(BnU / q), n_kpos=nkp,
               kpos_over_Qc=float(kpm / q), e2plus=float(e2),
               eq_routes=int(E == Eb), secs=time.time() - t)
    return rec, E, lv


def levels_for(mode):
    out = []
    if mode == "malla":
        plans = [(53, 626, 4000, 1), (53, 4005, 20000, 5)]
        for z in (43, 61, 71, 79, 89, 97, 101, 151, 211, 307, 503,
                  1009):
            plans.append((z, 626, 20000, 5))
        seen = set()
        for (z, a, b, st) in plans:
            for L in range(a, b + 1, st):
                if (z, L) not in seen:
                    seen.add((z, L))
                    out.append((z, L))
    elif mode == "marcos":
        for z in (17, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71):
            for L in frame_levels(z):
                out.append((z, L))
    elif mode == "escala":
        for u in (1.8, 2.0, 2.2, 2.5, 3.0, 4.0):
            for z in primes_upto(2000):
                if z < 17:
                    continue
                L = int(z ** u)
                k = sum(1 for p in primes_upto(z - 1)
                        if p >= 5 and p ** 3 < L)
                if k > 18:
                    break
                out.append((z, L))
    elif mode == "u34":
        out = levels_u34()
    else:
        for tok in mode.split(","):
            a, b = tok.split(":")
            out.append((int(a), int(eval(b))))
    return out




# ====================================================================
# Modos de salida
# ====================================================================

class Out:
    def __init__(self, name):
        os.makedirs(OUTDIR, exist_ok=True)
        self.path = os.path.join(OUTDIR, name)
        # LF siempre: las salidas son identicas byte a byte en todo SO
        self.f = open(self.path, "w", encoding="utf-8", newline="\n")

    def __call__(self, s=""):
        print(s)
        self.f.write(s + "\n")
        self.f.flush()

    def close(self):
        self.f.close()


def frac_str(x, maxlen=240):
    s = "%d/%d" % (x.numerator, x.denominator)
    if len(s) <= maxlen:
        return s
    return "(racional exacto: numerador de %d digitos, denominador de %d)" % (
        len(str(abs(x.numerator))), len(str(x.denominator)))


REFS = [  # (z, L, S_largo/Q_c publicado doc 144 T4, B_ne/Qc, B_ext^ext/Qc)
    (53, 2585, -0.030007, -0.511867, +0.598562),
    (53, 2745, -0.016077, -0.289274, +0.326853),
    (53, 2922, -0.016077, -0.289274, +0.326853),
    (53, 3122, -0.016077, -0.289274, +0.326853),
    (53, 53 ** 5 // 5, -0.000252, +0.000193, +0.000252),
    (61, 3450, -0.018503, -0.334905, +0.380408),
]


def mode_validacion():
    out = Out("salida_e_largo_validacion.txt")
    t0 = time.time()
    out("== VALIDACION: E_largo por tres rutas exactas ==")
    out("(R1) directa par a par sobre todo enum | (R2) reticulo | "
        "(R3) frontera de Rosser")
    out("")
    out("-- A. Los seis niveles de los docs 142/143/144 --")
    okA = True
    for (z, L, ref, refne, refext) in REFS:
        lv = Level(z, L)
        E2, lat = e_largo_lattice(lv)
        rows, Kb, bb = boundary_decomp(lv, lat)
        E3 = sum((r[3] for r in rows), Fraction(0)) + bb
        d = direct_level(z, L)
        E1 = d["E_long"]
        q = lv.Qc
        same = (E1 == E2 == E3)
        pub = (abs(float(E1 / q) - ref) < 5e-7
               and abs(float(d["B_ne"] / q) - refne) < 5e-7
               and abs(float(d["B_ext"] / q) - refext) < 5e-7)
        okA &= same and pub
        out("(z, L) = (%d, %d): |C| = %d %s | pares externos no extremos "
            "generados = %d, chequeados = %d"
            % (z, L, len(lv.C), "C = %s" % d["C"] if len(d["C"]) <= 8
               else "(capa compuesta)", d["pairs_gen"], d["pairs_chk"]))
        out("   E_largo/Q_c = %+.9f (publicado %+.6f) | B_ext^ne/Q_c = "
            "%+.6f (pub. %+.6f) | B_ext^ext/Q_c = %+.6f (pub. %+.6f)"
            % (float(E1 / q), ref, float(d["B_ne"] / q), refne,
               float(d["B_ext"] / q), refext))
        out("   R1 == R2 == R3 en racionales: %s | coincide con lo "
            "publicado a 6 decimales: %s" % (same, pub))
        out("   E_largo = %s" % frac_str(E1))
    out("  => A: %s" % ("PASS (6 de 6)" if okA else "FAIL"))
    out("")
    out("-- B. Ruta directa contra el motor en TODOS los niveles de los "
        "marcos z <= 61 (60 niveles por z, sin muestreo) --")
    okB = True
    totg = totc = 0
    for z in (17, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):
        levels = frame_levels(z)
        g = c = bad = 0
        pairs = 0
        for L in levels:
            g += 1
            lv = Level(z, L)
            E2, lat = e_largo_lattice(lv)
            rows, Kb, bb = boundary_decomp(lv, lat)
            E3 = sum((r[3] for r in rows), Fraction(0)) + bb
            d = direct_level(z, L)
            pairs += d["pairs_chk"]
            c += 1
            if not (d["E_long"] == E2 == E3):
                bad += 1
        okB &= (bad == 0)
        totg += g
        totc += c
        out("  z=%d: niveles generados = %d, chequeados = %d, "
            "discrepancias R1/R2/R3 = %d | pares (n, r') recorridos = %d"
            % (z, g, c, bad, pairs))
    out("  => B: %s (%d niveles generados = %d chequeados)"
        % ("PASS" if okB else "FAIL", totg, totc))
    out("")
    out("-- C. Descomposicion por fibras: grupos (omega(d), lambda(d)/L, "
        "d en U) del motor contra la suma fibra a fibra de R1 --")
    okC = True
    for (z, L) in [(53, 2585), (53, 2745), (61, 3450), (53, 53 ** 5 // 5),
                   (43, 30000), (47, 200000), (53, 11380), (53, 19972)]:
        lv = Level(z, L)
        E2, lat = e_largo_lattice(lv)
        g = fiber_groups(lv, lat)
        d = direct_level(z, L, fibers=True)
        gd = {}
        nfib = 0
        for dm, F in d["fib"].items():
            if d["lam"][dm] < L:
                continue
            nfib += 1
            pf = d["pfl"][dm]
            om = len(pf)
            if max(pf) ** 3 >= L:
                key = (om, "con primo >= L^(1/3)", d["inU"][dm])
            else:
                key = (om, lam_bucket(d["lam"][dm], L), d["inU"][dm])
            gd[key] = gd.get(key, Fraction(0)) + \
                Fraction(d["mu"][dm], d["phi"][dm]) * F
        same = (all(gd.get(k, 0) == v for k, v in g.items())
                and all(g.get(k, 0) == v for k, v in gd.items()))
        okC &= same and sum(g.values(), Fraction(0)) == E2
        out("  (%d, %d): fibras largas recorridas = %d | grupos = %d | "
            "identicos grupo a grupo: %s" % (z, L, nfib, len(g), same))
    out("  => C: %s" % ("PASS" if okC else "FAIL"))
    out("")
    out("Tiempo: %.1f s | %s" % (time.time() - t0,
                                 "PASS" if okA and okB and okC else "FAIL"))
    out.close()


COMPACT = ["z", "L", "u", "k", "nS", "ndS_lat", "nBig", "nC", "nCp", "nCc",
           "prime_capa", "E_over_Qc", "sign", "big_over_Qc", "BU_over_Qc",
           "BnoU_over_Qc", "n_kpos", "eq_routes"]


def mode_sweep(mode):
    levels = levels_for(mode)
    out = Out("salida_e_largo_%s.tsv" % mode)
    t0 = time.time()
    out.f.write("# e_largo_claude_code.py modo=%s | niveles generados=%d\n"
                % (mode, len(levels)))
    out.f.write("# E_over_Qc etc.: cociente flotante de un racional exacto;"
                " eq_routes=1 si (R2) == (R3) en racionales\n")
    out.f.write("\t".join(COMPACT) + "\n")
    done = bad = 0
    for (z, L) in levels:
        rec, E, lv = analyse(z, L)
        done += 1
        bad += 1 - rec["eq_routes"]
        out.f.write("\t".join(("%.6g" % rec[c]) if isinstance(rec[c], float)
                              else str(rec[c]) for c in COMPACT) + "\n")
    out.f.write("# niveles chequeados=%d | discrepancias R2/R3=%d | "
                "%.1f s\n" % (done, bad, time.time() - t0))
    out.close()
    print("modo %s: generados=%d chequeados=%d discrepancias=%d (%.1f s)"
          % (mode, len(levels), done, bad, time.time() - t0))


def levels_u34():
    out = []
    for z in (29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71):
        a, b = z ** 3, z ** 4
        pts = sorted({int(round(math.exp(math.log(a) + (math.log(b) -
                     math.log(a)) * i / 119))) for i in range(120)})
        out += [(z, x) for x in pts]
    return out


def read_tsv(name):
    rows = []
    p = os.path.join(OUTDIR, name)
    for line in open(p, encoding="utf-8"):
        if line.startswith("#") or line.startswith("z\t"):
            continue
        c = line.rstrip("\n").split("\t")
        rows.append(dict(zip(COMPACT, c)))
    return rows


def mode_capa_prima():
    out = Out("salida_e_largo_capa_prima.txt")
    t0 = time.time()
    out("== CAPA PRIMA: formula cerrada (R4) == motor, kappa(b) <= 0 en "
        "cada b, y cota de dos lados ==")
    lv_list = []
    for name in ("salida_e_largo_malla.tsv", "salida_e_largo_marcos.tsv",
                 "salida_e_largo_escala.tsv", "salida_e_largo_u34.tsv"):
        if not os.path.exists(os.path.join(OUTDIR, name)):
            continue
        for r in read_tsv(name):
            if r["prime_capa"] == "1" and int(r["nC"]) > 0:
                lv_list.append((int(r["z"]), int(r["L"])))
    lv_list = sorted(set(lv_list))
    n = eq = lowok = upok = nb = 0
    rl, ru = [], []
    e_zero_c2 = 0
    for (z, L) in lv_list:
        lv = Level(z, L)
        E, lat = e_largo_lattice(lv)
        rows, Kb, bb = boundary_decomp(lv, lat)
        Ecf = closed_form_prime(lv)       # asserta kappa(b) <= 0
        nb += len(rows) + len(lv.Big)
        n += 1
        eq += (Ecf == E)
        lo, up, Ap, ex = bounds_prime(lv, rows)
        aE = -E
        lowok += (lo <= aE)
        upok += (aE <= up)
        if len(lv.C) >= 2 and E == 0:
            e_zero_c2 += 1
        if aE > 0:
            rl.append(float(lo / aE))
            ru.append(float(aE / up))
    out("niveles de capa prima no vacia (union de los barridos): "
        "generados = %d, chequeados = %d" % (len(lv_list), n))
    out("elementos de frontera b revisados uno a uno: %d | kappa(b) > 0: 0 "
        "(assert en cada b)" % nb)
    out("formula cerrada (R4) == motor (R2) en racionales: %d de %d"
        % (eq, n))
    out("niveles con |C| >= 2 y E = 0: %d" % e_zero_c2)
    out("cota inferior |E| >= e2+(C)(Pi_Pc - Pi_full): se cumple en %d de %d"
        % (lowok, n))
    out("cota superior |E| <= sum_{n in U} N_d(n)/phi(n) + e2+(C)"
        "(sum_S mu/phi - Pi_full): se cumple en %d de %d" % (upok, n))
    rl.sort()
    ru.sort()

    def q(v, f):
        return v[int(f * (len(v) - 1))]
    out("cota inferior / |E|: min %.4f p10 %.4f mediana %.4f p90 %.4f "
        "max %.4f" % (rl[0], q(rl, .1), q(rl, .5), q(rl, .9), rl[-1]))
    out("|E| / cota superior: min %.4f p10 %.4f mediana %.4f p90 %.4f "
        "max %.4f" % (ru[0], q(ru, .1), q(ru, .5), q(ru, .9), ru[-1]))
    out("Tiempo: %.1f s | %s" % (time.time() - t0, "PASS" if (
        eq == n and lowok == n and upok == n and e_zero_c2 == 0) else "FAIL"))
    out.close()


NAMED = [
    ("ref doc 142", 53, 2585),
    ("ref doc 143, capado", 53, 2745),
    ("ref doc 143, z = 61", 61, 3450),
    ("ref doc 143, nivel grande", 53, 53 ** 5 // 5),
    ("marco A z=71, minimo de E/Q_c en los marcos", 71, 2213),
    ("capa prima, z grande (u = 1,8)", 199, int(199 ** 1.8)),
    ("primer E > 0 de la malla (z = 53)", 53, 11380),
    ("primer E > 0 en un marco A (z = 61)", 61, 11570),
    ("marco A z=53 con E > 0", 53, 19972),
    ("marco A, maximo de E/Q_c", 71, 49784),
    ("u = 2, z = 593", 593, int(593 ** 2.0)),
    ("marco A z=71, u = 4", 71, 25411681),
]


def mode_niveles():
    out = Out("salida_e_largo_niveles.txt")
    t0 = time.time()
    out("== NIVELES NOMBRADOS: E_largo exacto, frontera y fibras ==")
    out("Todo cociente /Q_c es el redondeo de un racional exacto. "
        "Fibras: todas las d con lambda(d) >= L, sin muestreo.")
    for (lab, z, L) in NAMED:
        lv = Level(z, L)
        E, lat = e_largo_lattice(lv)
        rows, Kb, bb = boundary_decomp(lv, lat)
        E3 = sum((r[3] for r in rows), Fraction(0)) + bb
        g = fiber_groups(lv, lat)
        q = lv.Qc
        Cl = sorted(n for (_, n, _) in lv.C)
        PiPc = Fraction(1)
        for p in lv.Pc:
            PiPc *= Fraction(p - 2, p - 1)
        hC = Fraction(0)
        for (_, n, pf) in lv.C:
            h = Fraction(1)
            for p in pf:
                h /= (p - 2)
            hC += h
        out("")
        out("### %s: (z, L) = (%d, %d), u_L = %.4f" % (
            lab, z, L, math.log(L) / math.log(z)))
        out("|Pc| = %d (primos con p^3 < L) | |Big| = %d | |S| = %d | "
            "|frontera| = %d en el reticulo + %d primos grandes"
            % (lv.k, len(lv.Big), len(lv.S), len(lv.B), len(lv.Big)))
        out("capa: %d elementos (%d primos, %d compuestos)%s" % (
            len(lv.C), sum(1 for (_, _, pf) in lv.C if len(pf) == 1),
            sum(1 for (_, _, pf) in lv.C if len(pf) > 1),
            ": %s" % Cl if len(Cl) <= 12 else "; menores: %s" % Cl[:8]))
        out("E_largo/Q_c = %+.9f | rutas R2 == R3: %s | E_largo = %s"
            % (float(E / q), E == E3, frac_str(E)))
        if lv.prime_capa and lv.C:
            out("formula cerrada de capa prima (R4) == motor: %s"
                % (closed_form_prime(lv) == E))
        BU = sum((r[3] for r in rows if lat.inU[r[1]]), Fraction(0))
        BnU = sum((r[3] for r in rows if not lat.inU[r[1]]), Fraction(0))
        kp = [r for r in rows if r[3] > 0]
        out("frontera: bloque de primos grandes (1-Pi_Big)K_big = %+.6f Q_c"
            " | b en U: %+.6f Q_c | b no en U (reticulo): %+.6f Q_c"
            % (float(bb / q), float(BU / q), float(BnU / q)))
        out("   K_big = %+.6f = P(X in C) %.6f + E[nu(X)] %+.6f | "
            "kappa(b) > 0 en %d b del reticulo (todos fuera de U: %s), masa "
            "%+.6f Q_c" % (float(Kb), float(PiPc * hC), float(Kb - PiPc * hC),
                           len(kp), all(not lat.inU[r[1]] for r in kp),
                           float(sum((r[3] for r in kp), Fraction(0)) / q)))
        if len(lv.B) <= 8:
            for r in sorted(rows):
                out("   b = %d %s: kappa/phi = %+.6f Q_c (A+ %.6f, A- %+.6f,"
                    " A^C %.6f; en U: %s)" % (
                        r[0], r[2], float(r[3] / q), float(r[4] / q),
                        float(r[5] / q), float(r[6] / q),
                        bool(lat.inU[r[1]])))
        # fibras agregadas
        byom = defaultdict(Fraction)
        bylam = defaultdict(Fraction)
        byU = defaultdict(Fraction)
        for (om, bk, uf), v in g.items():
            omk = om if (isinstance(om, int) and om < 9) else ">=9"
            byom[omk] += v
            bylam[bk] += v
            byU[uf] += v
        out("fibras por omega(d) (Q_c): " + " | ".join(
            "%s: %+.6f" % (k, float(byom[k] / q)) for k in sorted(
                byom, key=lambda x: (isinstance(x, str), str(x)))))
        order = ["[1,2)", "[2,4)", "[4,16)", "[16,256)", "[256,inf)",
                 "con primo >= L^(1/3)"]
        out("fibras por lambda(d)/L (Q_c): " + " | ".join(
            "%s: %+.6f" % (k, float(bylam[k] / q)) for k in order
            if k in bylam))
        out("fibras por d en U (Q_c): en U %+.6f | fuera de U %+.6f" % (
            float(byU.get(True, Fraction(0)) / q),
            float(byU.get(False, Fraction(0)) / q)))
        pos = sum((v for v in g.values() if v > 0), Fraction(0))
        neg = sum((v for v in g.values() if v < 0), Fraction(0))
        out("masa de los grupos de fibras: positiva %+.6f Q_c, negativa "
            "%+.6f Q_c (|E| / masa absoluta = %.4f)" % (
                float(pos / q), float(neg / q),
                float(abs(E) / (pos - neg)) if pos - neg else 0.0))
    out("")
    out("Tiempo: %.1f s" % (time.time() - t0))
    out.close()


def mode_escalon53():
    out = Out("salida_e_largo_escalon53.txt")
    t0 = time.time()
    out("== E(53, L) para L en [626, 9625] (region de la serie): funcion "
        "escalonada de L ==")
    out("Cada fila: intervalo maximal de L con el mismo (S, C); E solo "
        "depende de (S, C) y de z. Niveles generados = chequeados = 9000.")
    prev = None
    start = None
    rowsout = []
    n = 0
    for L in range(626, 9626):
        lv = Level(53, L)
        key = (tuple(sorted(x[1] for x in lv.S)),
               tuple(sorted(x[1] for x in lv.C)))
        n += 1
        if key != prev:
            if prev is not None:
                rowsout.append((start, L - 1, prev, Eprev, qprev))
            E, lat = e_largo_lattice(lv)
            prev, start, Eprev, qprev = key, L, E, lv.Qc
    rowsout.append((start, 9625, prev, Eprev, qprev))
    for (a, b, key, E, q) in rowsout:
        out("L en [%5d, %5d]: |S| = %3d  C = %-22s  E/Q_c = %+.6f" % (
            a, b, len(key[0]), list(key[1]), float(E / q)))
    out("niveles generados = chequeados = %d | intervalos = %d | %.1f s"
        % (n, len(rowsout), time.time() - t0))
    out.close()


def mode_ley():
    out = Out("salida_e_largo_ley.txt")
    t0 = time.time()
    CQ = 3 * math.exp(-0.5772156649015329)
    pr = 1.0
    for p in primes_upto(10 ** 6):
        if p >= 5:
            pr *= 1 + 1.0 / (p - 1) ** 3
    CQ *= pr
    out("== LEY DE ESCALA a u fijo: L = floor(z^u), z primo creciente "
        "mientras |Pc| <= 18 ==")
    out("C_Q = lim Q_c log z = 3 e^(-gamma) prod_{p>=5}(1 + 1/(p-1)^3) = "
        "%.6f (producto hasta 10^6, flotante)" % CQ)
    out("Columnas: E/Q_c, E (sin normalizar), Q_c log z, K_big, "
        "P(X in C), bloque grande/Q_c, parte U/Q_c")
    for (z, L) in levels_for("escala"):
        lv = Level(z, L)
        E, lat = e_largo_lattice(lv)
        rows, Kb, bb = boundary_decomp(lv, lat)
        PiPc = Fraction(1)
        for p in lv.Pc:
            PiPc *= Fraction(p - 2, p - 1)
        hC = Fraction(0)
        for (_, nn, pf) in lv.C:
            h = Fraction(1)
            for p in pf:
                h /= (p - 2)
            hC += h
        q = lv.Qc
        BU = sum((r[3] for r in rows if lat.inU[r[1]]), Fraction(0))
        out("u=%.1f z=%5d L=%8d |C|=%3d(%2dp)  E/Q_c=%+.5f  E=%+.6f  "
            "Q_c log z=%.4f  K_big=%+.5f  P(X in C)=%.5f  grande/Q_c=%+.5f "
            " U/Q_c=%+.5f" % (
                math.log(L) / math.log(z) + 1e-9, z, L, len(lv.C),
                sum(1 for (_, _, pf) in lv.C if len(pf) == 1),
                float(E / q), float(E), float(q) * math.log(z), float(Kb),
                float(PiPc * hC), float(bb / q), float(BU / q)))
    out("Tiempo: %.1f s" % (time.time() - t0))
    out.close()


def rosser_prefix(pf, L):
    """Prefijo de Rosser de d (lista decreciente pf): el primer prefijo
    con lambda >= L. Es el unico b de la frontera con d = b*e,
    primos(e) < p(b)."""
    for t in range(1, len(pf) + 1):
        if lam_desc(pf[:t]) >= L:
            return pf[:t]
    return None


def mode_prefijos():
    out = Out("salida_e_largo_prefijos.txt")
    t0 = time.time()
    out("== PARTICION POR PREFIJO DE ROSSER: para cada b de la frontera, "
        "sum_{d larga, prefijo(d) = b} a(d)F(d) == kappa(b)/phi(b) ==")
    out("Lado izquierdo: fibras F(d) de la ruta directa R1 (fibra a fibra)."
        " Lado derecho: kappa(b) del motor (R3); primos grandes p: "
        "Pi_{Big<p} K_big/(p-1).")
    tot = ok = fib = 0
    for (z, L) in [(53, 2585), (53, 2745), (61, 3450), (53, 11380),
                   (53, 19972), (61, 11570), (47, 200000),
                   (53, 53 ** 5 // 5), (43, 30000), (71, 2213)]:
        lv = Level(z, L)
        E, lat = e_largo_lattice(lv)
        rows, Kb, bb = boundary_decomp(lv, lat)
        d = direct_level(z, L, fibers=True)
        grp = {}
        nf = 0
        for dm, F in d["fib"].items():
            if d["lam"][dm] < L:
                continue
            nf += 1
            b = 1
            for p in rosser_prefix(d["pfl"][dm], L):
                b *= p
            grp[b] = grp.get(b, Fraction(0)) + \
                Fraction(d["mu"][dm], d["phi"][dm]) * F
        want = {r[0]: r[3] for r in rows}
        PiB = Fraction(1)
        for p in lv.Big:
            want[p] = PiB * Kb / (p - 1)
            PiB *= Fraction(p - 2, p - 1)
        keys = set(want) | set(grp)
        good = sum(1 for k in keys if grp.get(k, 0) == want.get(k, 0))
        tot += len(keys)
        ok += good
        fib += nf
        out("  (%d, %d): fibras largas = %d | prefijos b generados = %d, "
            "chequeados = %d, iguales en racionales = %d"
            % (z, L, nf, len(keys), len(keys), good))
    out("  => %d de %d prefijos identicos (%d fibras largas) | %.1f s | %s"
        % (ok, tot, fib, time.time() - t0, "PASS" if ok == tot else "FAIL"))
    out.close()


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "validacion"
    if mode == "todo":
        for m in ("validacion", "prefijos", "malla", "marcos", "escala",
                  "u34", "capa_prima", "niveles", "escalon53", "ley"):
            run(m)
    else:
        run(mode)


def run(mode):
    if mode == "validacion":
        mode_validacion()
    elif mode in ("malla", "marcos", "escala"):
        mode_sweep(mode)
    elif mode == "u34":
        mode_sweep("u34")
    elif mode == "capa_prima":
        mode_capa_prima()
    elif mode == "prefijos":
        mode_prefijos()
    elif mode == "niveles":
        mode_niveles()
    elif mode == "escalon53":
        mode_escalon53()
    elif mode == "ley":
        mode_ley()
    else:
        raise SystemExit("modo desconocido: %s" % mode)


if __name__ == "__main__":
    main()
