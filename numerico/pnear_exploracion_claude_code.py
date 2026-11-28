#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
(P-NEAR) y exploración de frontera de la ruta con signo (docs 122–129).
Claude Code, brazo verificador de la línea Goldbach.  Solo stdlib.

Reimplementación propia desde las definiciones ESCRITAS de los docs 109,
110, 113, 114, 122a, 123b, 125a, 128a, 129a (sin importar código de
nadie). De los scripts de la serie solo se tomó, leyéndola, la regla de
selección de niveles (muestreo de 60 primos s por índice y "cap = 4
niveles más cercanos a u_L = 2"), que no está escrita en los docs.

Objetos (por nivel L, parámetro z; P = primos 5 <= p < z):
  a(d') = mu/phi; V^(r) = {d' ⊥ r : lam(r d') < L}; Vhat^(r) = {d' ⊥ r :
  r lam(d') < L}; lam(d) = max(d, max_{m impar} p_m^2 P_m).
  Out(r) = complemento de V ∪ Vhat entre los d' ⊥ r;  Far = {r d' >= L};
  Near = Out ∩ {r d' < L};  M, P = masas |a| de Out con mu = -1 / +1.
  capa = {r visible, r > 1, u_r in [1, 3/2), Pi(r) < 1/2, Vhat^(r) != {1}}.
  delta = S - Pi = E_Rem + M - P;  B_ext = sum_capa delta/phi (doc 129a).
Aritmética: numeradores enteros sobre Phi = prod (p-1) (exacto); los
cocientes contra Q_c son fracciones exactas convertidas a float solo
para imprimir.
"""

import math
import sys
import time
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import compress

A = 3
T0 = time.time()
CHECKS = []
LOG = []


def check(cid, desc, ok, detail=""):
    CHECKS.append((cid, desc, bool(ok), detail))
    print("  [%s] %s: %s%s" % ("PASS" if ok else "FAIL", cid, desc,
                               (" | " + detail) if detail else ""))
    sys.stdout.flush()


def head(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)
    sys.stdout.flush()


def note(t):
    print("    " + t)
    sys.stdout.flush()


# ------------------------------------------------------------ aritmética
def primes_upto(n):
    if n < 2:
        return []
    bs = bytearray(b"\x01") * (n + 1)
    bs[0] = bs[1] = 0
    for i in range(2, math.isqrt(n) + 1):
        if bs[i]:
            bs[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return list(compress(range(n + 1), bs))


_PR = primes_upto(2_000_000)


def perm_primes(z):
    return [p for p in _PR[:bisect_left(_PR, z)] if p > 3]


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def lam_of(pf):
    prod = 1
    lam = 1
    for i, p in enumerate(pf):
        prod *= p
        if i % 2 == 0:
            t = p * p * prod
            if t > lam:
                lam = t
    return max(lam, prod)


def sample_sprimes(z, y, nsamp=60):
    spr = [p for p in primes_upto(y - 1) if p >= z and math.gcd(p, A) == 1]
    if len(spr) <= nsamp:
        return spr
    idx = sorted({round(i * (len(spr) - 1) / (nsamp - 1.0)) for i in range(nsamp)})
    return [spr[i] for i in idx]


def frame_levels(z, D, y, cap=None, near_u=None, nsamp=60):
    lv = sorted({D // s for s in sample_sprimes(z, y, nsamp)})
    if cap is not None and len(lv) > cap:
        lnz = math.log(z)
        lv.sort(key=lambda L: abs(math.log(L) / lnz - near_u))
        lv = sorted(lv[:cap])
    return lv


def frameA(z):
    return z ** 5, int(z ** (10.0 / 3.0))


# ===================================================== nivel dirigido
class TLev:
    """Nivel L con parámetro z, sin enumerar 2^|P|: solo los libres de
    cuadrados n < L (todo lo de la capa vive ahí) y formas cerradas de
    Euler para lo lejano. Numeradores enteros sobre Phi = prod(p-1)."""

    def __init__(self, z, L):
        self.z, self.L = z, L
        P = perm_primes(z)
        self.P = P
        self.n = len(P)
        self.idx = {p: i for i, p in enumerate(P)}
        self.Phi = math.prod(p - 1 for p in P)
        self.QcN = math.prod(p * p - 3 * p + 3 for p in P)
        self.lnz = math.log(z)
        sf = []
        stack = [(1, 0, 1, 1, 0)]
        while stack:
            v, m, mu, ph, i = stack.pop()
            sf.append((v, m, mu, ph))
            for k in range(i, self.n):
                nv = v * P[k]
                if nv >= L:
                    break
                stack.append((nv, m | (1 << k), -mu, ph * (P[k] - 1), k + 1))
        sf.sort()
        self.vals = [t[0] for t in sf]
        self.mask = {}
        self.mu = {}
        self.phi = {}
        self.lam = {}
        for (v, m, mu, ph) in sf:
            self.mask[v] = m
            self.mu[v] = mu
            self.phi[v] = ph
            pf = [P[i] for i in range(self.n - 1, -1, -1) if (m >> i) & 1]
            self.lam[v] = lam_of(pf)

    def pf(self, v):
        m = self.mask[v]
        return [self.P[i] for i in range(self.n - 1, -1, -1) if (m >> i) & 1]

    def piN(self, v):
        m = self.mask[v]
        out = 1
        for i, p in enumerate(self.P):
            out *= (p - 1) if (m >> i) & 1 else (p - 2)
        return out

    def BN(self, v):
        m = self.mask[v]
        out = 1
        for i, p in enumerate(self.P):
            out *= (p - 1) if (m >> i) & 1 else p
        return out

    def q0(self, v):
        m = self.mask[v]
        for i in range(self.n):
            if not (m >> i) & 1:
                return self.P[i]
        return None

    def capa(self):
        L, z = self.L, self.z
        out = []
        for v in self.vals:
            if v == 1:
                continue
            if v * z > L:
                break
            ur = math.log(L / v) / self.lnz
            if not (1.0 <= ur < 1.5):
                continue
            if self.lam[v] >= L:
                continue
            if 2 * self.piN(v) >= self.Phi:
                continue
            q0 = self.q0(v)
            if q0 is None or q0 ** 3 * v >= L:
                continue
            out.append(v)
        return out

    def conductor(self, r, keep_near=False):
        L, Phi = self.L, self.Phi
        mr = self.mask[r]
        k = bisect_right(self.vals, (L - 1) // r)
        S = Sh = Rem = Mn = Pn = Tl = Ul = 0
        near = []
        nhat = 0
        near_om = {}
        for d in self.vals[:k]:
            if self.mask[d] & mr:
                continue
            aN = self.mu[d] * (Phi // self.phi[d])
            Tl += aN
            Ul += abs(aN)
            inhat = r * self.lam[d] < L
            inv = self.lam[r * d] < L
            if inhat:
                nhat += 1
                Sh += aN
            if inv:
                S += aN
            if inhat and not inv:
                Rem += aN
            if not inhat and not inv:
                if aN < 0:
                    Mn -= aN
                else:
                    Pn += aN
                om = bin(self.mask[d]).count("1")
                near_om[om] = near_om.get(om, 0) + 1
                if keep_near:
                    near.append(d)
        piN = self.piN(r)
        BN = self.BN(r)
        # piezas lejanas (forma cerrada, doc 123b §1): numeradores x2
        Mfar2 = (BN - Ul) - (piN - Tl)
        Pfar2 = (BN - Ul) + (piN - Tl)
        return dict(r=r, S=S, Sh=Sh, ERem=-Rem, Mn=Mn, Pn=Pn, Tl=Tl,
                    Ul=Ul, piN=piN, BN=BN, Mfar2=Mfar2, Pfar2=Pfar2,
                    delta=S - piN, nhat=nhat, near=near, near_om=near_om,
                    w=Phi // self.phi[r])


def level_summary(lv, keep=False):
    """Sumas sobre la capa (numeradores sobre Phi^2) y chequeos de
    identidad por conductor."""
    caps = lv.capa()
    tot = dict(SMn=0, SPn=0, SMf2=0, SPf2=0, Sd=0, Sdneg=0, SER=0, SPi=0,
               n=len(caps), idbad=0, omn={}, SPn_prime=0, SPn_comp=0)
    recs = []
    for r in caps:
        c = lv.conductor(r, keep_near=keep)
        w = c["w"]
        # identidad delta = E_Rem + M - P  (doc 122a), con M,P = near + far
        lhs2 = 2 * c["delta"]
        rhs2 = 2 * c["ERem"] + 2 * (c["Mn"] - c["Pn"]) + (c["Mfar2"] - c["Pfar2"])
        if lhs2 != rhs2:
            tot["idbad"] += 1
        tot["SMn"] += c["Mn"] * w
        tot["SPn"] += c["Pn"] * w
        if bin(lv.mask[r]).count("1") == 1:
            tot["SPn_prime"] += c["Pn"] * w
        else:
            tot["SPn_comp"] += c["Pn"] * w
        tot["SMf2"] += c["Mfar2"] * w
        tot["SPf2"] += c["Pfar2"] * w
        tot["Sd"] += c["delta"] * w
        if c["delta"] < 0:
            tot["Sdneg"] += -c["delta"] * w
        tot["SER"] += c["ERem"] * w
        for om, k in c["near_om"].items():
            tot["omn"][om] = tot["omn"].get(om, 0) + k
        recs.append(c)
    Q = lv.QcN
    fr = lambda x: Fraction(x, Q)
    tot["SM"] = fr(tot["SMn"]) + Fraction(tot["SMf2"], 2 * Q)
    tot["SP"] = fr(tot["SPn"]) + Fraction(tot["SPf2"], 2 * Q)
    tot["Pnear"] = fr(tot["SPn"])
    tot["Mnear"] = fr(tot["SMn"])
    tot["Pfar"] = Fraction(tot["SPf2"], 2 * Q)
    tot["Mfar"] = Fraction(tot["SMf2"], 2 * Q)
    tot["Bext"] = fr(tot["Sd"])          # = sum_capa delta/phi / Q_c
    tot["NEG"] = fr(tot["Sdneg"])
    tot["BRem"] = fr(-tot["SER"])
    tot["Snet"] = tot["SM"] - tot["SP"]
    tot["recs"] = recs
    tot["caps"] = caps
    return tot


# ======================================== fórmula de P_near (primos)
def pnear_prime_formula(lv, p0):
    """P_near(p0) por la fórmula de pares (válida si L/p0 < 5005, i.e.
    no caben cuádruples): PA (fibras completas sobre q1 en Q(p0)) + PB
    (fallo de Nathanson en la posición 3)."""
    L = lv.L
    P = [q for q in lv.P if q != p0]
    Q = [q for q in P if q > p0 and q ** 3 >= L and p0 * q < L]
    PA = Fraction(0)
    for q1 in Q:
        s = Fraction(0)
        for q2 in P:
            if q2 >= q1 or p0 * q1 * q2 >= L:
                break
            s += Fraction(1, q2 - 1)
        PA += Fraction(1, q1 - 1) * s
    PB = Fraction(0)
    for q1 in P:
        if q1 > p0 and q1 ** 3 >= L:
            continue                      # esa es la región A
        if p0 * q1 ** 3 < L:
            continue                      # q1 q2 en Vhat
        for q2 in P:
            if q2 >= q1 or p0 * q1 * q2 >= L:
                break
            mn = min(p0, q2)
            if mn * mn * p0 * q1 * q2 >= L:
                PB += Fraction(1, (q1 - 1) * (q2 - 1))
    return PA, PB, Q


def fiber_check(lv, p0, near):
    """Fibras completas: para q1 en Q(p0), {q1 d'' : P+(d'') < q1,
    p0 ∤ d'', p0 q1 d'' < L} ⊆ Near; Near = ⊔ fibras ⊔ resto; y la masa
    con signo de cada fibra es -(1/(q1-1)) T(q1), T = sum mu(d'')/phi(d'')."""
    L, Phi = lv.L, lv.Phi
    nearset = set(near)
    Q = [q for q in lv.P if q != p0 and q > p0 and q ** 3 >= L and p0 * q < L]
    bad_incl = 0
    covered = set()
    net_fib = Fraction(0)
    Tvals = []
    for q1 in Q:
        T = Fraction(0)
        lim = (L - 1) // (p0 * q1)
        k = bisect_right(lv.vals, lim)
        for d2 in lv.vals[:k]:
            pf = lv.pf(d2)
            if pf and (pf[0] >= q1):
                continue
            if lv.mask[d2] & lv.mask[p0]:
                continue
            T += Fraction(lv.mu[d2], lv.phi[d2])
            n = q1 * d2
            if n not in nearset:
                bad_incl += 1
            covered.add(n)
        Tvals.append((q1, T))
        net_fib += -Fraction(1, q1 - 1) * T
    net_fib_direct = sum((Fraction(lv.mu[d], lv.phi[d]) for d in covered), Fraction(0))
    rest = [d for d in near if d not in covered]
    rest_big = sum(1 for d in rest if lv.pf(d)[0] in set(Q))
    return dict(bad_incl=bad_incl, net_ok=(net_fib == net_fib_direct),
                n_cov=len(covered), n_rest=len(rest), rest_big=rest_big,
                Tvals=Tvals)


# ============================ extremos y conductor grande (dirigido)
def extremes_decomp(lv, caps):
    """B_ext^ext, B_big (externos con u(r') < 1) y B_rest, exactos, sin
    enumerar n >= L: inclusión-exclusión sobre los subconjuntos de A =
    primos de los conductores de capa, más la enumeración finita de
    V+(L). Devuelve numeradores sobre Phi^2."""
    L, z, Phi, P = lv.L, lv.z, lv.Phi, lv.P
    Aset = sorted({p for r in caps for p in lv.pf(r)})
    if len(Aset) > 12:
        return None
    ai = {p: i for i, p in enumerate(Aset)}
    na = len(Aset)
    NA = 1 << na

    def amask(v):
        out = 0
        for p in lv.pf(v):
            if p in ai:
                out |= 1 << ai[p]
        return out
    has = bytearray(NA)
    for r in caps:
        has[amask(r)] = 1
    for i in range(na):
        b = 1 << i
        for m in range(NA):
            if m & b and has[m ^ b]:
                has[m] = 1
    comp = [1] * NA        # prod_{p in A \ m} (p-1)
    muA = [1] * NA
    for m in range(NA):
        c = 1
        s = 1
        for i, p in enumerate(Aset):
            if (m >> i) & 1:
                s = -s
            else:
                c *= (p - 1)
        comp[m] = c
        muA[m] = s
    outP = math.prod(p for p in P if p not in ai)
    outP2 = math.prod(p - 2 for p in P if p not in ai)
    BfullN = math.prod(P)
    PifN = math.prod(p - 2 for p in P)
    AV1 = outP * sum(comp[m] for m in range(NA) if not has[m])
    AVmu = outP2 * sum(muA[m] * comp[m] for m in range(NA) if not has[m])
    Vplus = [v for v in lv.vals if lv.lam[v] < L]
    Vp1 = Vpmu = 0
    fin = {}
    for v in Vplus:
        if not has[amask(v)]:
            continue
        Vp1 += Phi // lv.phi[v]
        Vpmu += lv.mu[v] * (Phi // lv.phi[v])
        m = lv.mask[v]
        s = m
        while True:
            # r' = submáscara s, d'' = v / r'
            rp = 1
            for i in range(lv.n):
                if (s >> i) & 1:
                    rp *= P[i]
            if rp * z <= L and rp != v:
                d2 = v // rp
                fin[rp] = fin.get(rp, 0) + lv.mu[d2] * (Phi // lv.phi[d2])
            if s == 0:
                break
            s = (s - 1) & m
    ExtN = (BfullN - AV1 - Vp1) + (PifN - AVmu - Vpmu)     # sobre Phi
    SumN1 = BfullN - AV1 - Vp1                             # sobre Phi
    Gcache = {}
    Y = 0
    for rp in lv.vals:
        if rp * z > L:
            break
        ka = amask(rp)
        if ka not in Gcache:
            g = 0
            free = (NA - 1) ^ ka
            s = free
            while True:
                if not has[ka | s]:
                    # prod_{p in (A\ka)\s}(p-1) = comp[s | ka] (los de ka no cuentan)
                    g += muA[s] * comp[s | ka]
                if s == 0:
                    break
                s = (s - 1) & free
            Gcache[ka] = g
        mr = lv.mask[rp]
        fac = 1
        for i, p in enumerate(P):
            if (mr >> i) & 1:
                fac *= (p - 1)
            elif p not in ai:
                fac *= (p - 2)
        AVr = fac * Gcache[ka]
        inner = (lv.piN(rp) - AVr) - Phi * has[ka] - fin.get(rp, 0)
        Y += (Phi // lv.phi[rp]) * inner
    Big = -Phi * SumN1 - Y
    return dict(Ext=Phi * ExtN, Big=Big, nA=na, A=Aset, nV=len(Vplus))


# ===================================================== fuerza bruta
class BBase:
    _c = {}

    @classmethod
    def get(cls, z):
        if z not in cls._c:
            cls._c[z] = BBase(z)
        return cls._c[z]

    def __init__(self, z):
        self.z = z
        P = perm_primes(z)
        self.P = P
        n = len(P)
        self.n = n
        N = 1 << n
        self.N = N
        val = [1] * N
        mu = [1] * N
        phi = [1] * N
        for m in range(1, N):
            low = m & -m
            i = low.bit_length() - 1
            pm = m ^ low
            val[m] = val[pm] * P[i]
            mu[m] = -mu[pm]
            phi[m] = phi[pm] * (P[i] - 1)
        self.val, self.mu, self.phi = val, mu, phi
        self.lam = [lam_of([P[i] for i in range(n - 1, -1, -1) if (m >> i) & 1])
                    for m in range(N)]
        self.Phi = math.prod(p - 1 for p in P)
        self.QcN = math.prod(p * p - 3 * p + 3 for p in P)
        self.w = [self.Phi // phi[m] for m in range(N)]
        piN = [0] * N
        for m in range(N):
            o = 1
            for i, p in enumerate(P):
                o *= (p - 1) if (m >> i) & 1 else (p - 2)
            piN[m] = o
        self.piN = piN


def brute_level(z, L, localize=False):
    """Todo por enumeración completa de los libres de cuadrados sobre P:
    capa, delta, E_Rem, M, P (con lejos exacto), B(L), B_ext, B_Rem,
    extremos, conductor grande, y (opcional) la localización del 129a."""
    b = BBase.get(z)
    N, val, mu, lam, w, Phi = b.N, b.val, b.mu, b.lam, b.w, b.Phi
    lnz = math.log(z)
    capa = bytearray(N)
    caps = []
    for m in range(1, N):
        r = val[m]
        if lam[m] >= L or r * z > L:
            continue
        ur = math.log(L / r) / lnz
        if not (1.0 <= ur < 1.5):
            continue
        if 2 * b.piN[m] >= Phi:
            continue
        q0 = None
        for i in range(b.n):
            if not (m >> i) & 1:
                q0 = b.P[i]
                break
        if q0 is None or q0 ** 3 * r >= L:
            continue
        capa[m] = 1
        caps.append(m)
    # por conductor (lado capa)
    Sd = SER = SM = SP = 0
    full_mask = N - 1
    for m in caps:
        r = val[m]
        S = Rem = Mo = Po = 0
        free = full_mask ^ m
        s = free
        while True:
            d = s
            aN = mu[d] * w[d]
            inhat = r * lam[d] < L
            inv = lam[m | d] < L
            if inv:
                S += aN
            if inhat and not inv:
                Rem += aN
            if not inhat and not inv:
                if aN < 0:
                    Mo -= aN
                else:
                    Po += aN
            if s == 0:
                break
            s = (s - 1) & free
        delta = S - b.piN[m]
        Sd += delta * w[m]
        SER += -Rem * w[m]
        SM += Mo * w[m]
        SP += Po * w[m]
    # lado divisores (Identidad C y descomposición 129a)
    Btot = Bext = BRem = Bee = Bbig = 0
    worst_full = 0
    nN = 0
    nterms = 0
    loc = {k: [0, 0, 0, 0, 0] for k in (1.5, 2.0, 4.0)}  # floats
    loc = {k: [0.0, 0.0, 0.0, 0.0, 0.0] for k in (1.5, 2.0, 4.0)}
    ne_abs = c1 = bn = 0.0
    capset = caps
    has = bytearray(N)
    for m in caps:
        has[m] = 1
    for i in range(b.n):
        bit = 1 << i
        for m in range(N):
            if m & bit and has[m ^ bit]:
                has[m] = 1
    u_of = None
    if localize:
        u_of = [math.log(L / val[m]) / lnz for m in range(N)]
    for n in range(1, N):
        if not has[n] or lam[n] < L:
            continue
        nN += 1
        full = ret = pI = ext = ee = big = 0
        wn = w[n]
        s = n
        while True:
            rp = s
            d = n ^ s
            mud = mu[d]
            full += mud
            if capa[rp]:
                if val[rp] * lam[d] >= L:
                    ret += mud
                else:
                    pI += mud
            else:
                ext += mud
                nterms += 1
                if rp == 0 or rp == n:
                    ee += mud
                else:
                    if val[rp] * z > L:
                        big += mud
                    if localize:
                        aw = 1.0 / b.phi[n]
                        wv = mud * aw
                        rho1 = val[rp] * lam[d] / L
                        urp = u_of[rp]
                        du = max(0.0, 1.0 - urp, urp - 1.5)
                        ne_abs += aw
                        if 0.5 <= rho1 <= 2.0:
                            c1 += aw
                        zd = z ** du
                        if zd <= 2.0:
                            bn += aw
                        for kap in (1.5, 2.0, 4.0):
                            if (1.0 / kap <= rho1 <= kap) or zd <= kap:
                                loc[kap][0] += aw
                            else:
                                loc[kap][1] += aw
                                loc[kap][2] += wv
                                if urp > 1.5:
                                    loc[kap][3] += aw
                                else:
                                    loc[kap][4] += aw
            if s == 0:
                break
            s = (s - 1) & n
        worst_full = max(worst_full, abs(full))
        Btot += (full - ret) * wn
        Bext += ext * wn
        BRem += pI * wn
        Bee += ee * wn
        Bbig += big * wn
    Q2 = b.QcN            # sumas capa: num/Phi^2 ; lado n: num/Phi -> x Phi
    return dict(
        ncap=len(caps), nN=nN, nterms=nterms, worst_full=worst_full,
        Sd=Fraction(Sd, Q2), SER=Fraction(SER, Q2),
        SM=Fraction(SM, Q2), SP=Fraction(SP, Q2),
        Btot=Fraction(Btot * Phi, Q2), Bext=Fraction(Bext * Phi, Q2),
        BRem=Fraction(BRem * Phi, Q2), Bee=Fraction(Bee * Phi, Q2),
        Bbig=Fraction(Bbig * Phi, Q2),
        loc=loc, ne_abs=ne_abs, c1=c1, bn=bn,
        caps=[val[m] for m in caps])


# ============================================================ PARTE 1
def part1_frames():
    head("PARTE 1 — (P-NEAR): medición exacta en los marcos de la serie")
    frames = []
    for z in (17, 29, 37):
        D, y = frameA(z)
        frames.append(("A", z, frame_levels(z, D, y)))
    frames.append(("B", 29, frame_levels(29, 29 ** 6, 29 ** 3)))
    D, y = frameA(53)
    frames.append(("S", 53, frame_levels(53, D, y, 4, 2.0)))
    out = {}
    idbad = 0
    allrec = []
    for (tag, z, levels) in frames:
        best = None
        pooled = [Fraction(0)] * 4
        for L in levels:
            lv = TLev(z, L)
            s = level_summary(lv)
            idbad += s["idbad"]
            pooled[0] += s["Pnear"]
            pooled[1] += s["SP"]
            pooled[2] += s["SM"]
            pooled[3] += s["Bext"]
            if best is None or s["Pnear"] > best[1]["Pnear"]:
                best = (L, s)
            allrec.append((tag, z, L, s))
        out[(tag, z)] = (best, pooled, len(levels))
        L, s = best
        note("%s z=%d (%d niveles): max sum_capa P_near/phi/Q_c = %.4f en L=%d "
             "(|capa|=%d; P_far %.4f, SP %.4f, SM %.4f, Snet %.4f, B_ext %.4f, "
             "sum delta^-/phi %.4f) | pooled P_near %.4f"
             % (tag, z, len(levels), float(s["Pnear"]), L, s["n"], float(s["Pfar"]),
                float(s["SP"]), float(s["SM"]), float(s["Snet"]), float(s["Bext"]),
                float(s["NEG"]), float(pooled[0])))
    check("P1.id", "identidad delta = E_Rem + M - P (con lejos cerrado) exacta "
          "en todos los conductores de capa de los marcos", idbad == 0,
          "fallos %d" % idbad)
    return out, allrec


def validate_targeted():
    head("Validación: vía dirigida = fuerza bruta (z = 29, 37 todos los niveles; "
         "z = 53 estrés)")
    bad = 0
    nlev = 0
    for (z, levels) in ((29, frame_levels(29, *frameA(29))),
                        (37, frame_levels(37, *frameA(37))),
                        (29, frame_levels(29, 29 ** 6, 29 ** 3)),
                        (53, frame_levels(53, *frameA(53), 4, 2.0))):
        for L in levels:
            t = level_summary(TLev(z, L))
            bf = brute_level(z, L)
            nlev += 1
            for key in ("SM", "SP", "BRem"):
                if t[key] != bf[key]:
                    bad += 1
            if t["Bext"] != bf["Sd"] or bf["Sd"] != bf["Bext"]:
                bad += 1
            if bf["Btot"] != bf["Bext"] + bf["BRem"]:
                bad += 1
            if bf["Btot"] != bf["SM"] - bf["SP"]:
                bad += 1
            if bf["worst_full"] != 0:
                bad += 1
    check("V.0", "SM, SP, B_Rem, B_ext idénticos por ambas vías; B = B_ext + B_Rem "
          "= Snet y Möbius completo = 0, en fracciones exactas", bad == 0,
          "%d niveles, discrepancias %d" % (nlev, bad))


def part1_formula():
    head("PARTE 1.2 — Fórmula exacta de P_near en conductores primos")
    cases = []
    for z in (29, 37):
        for L in frame_levels(z, *frameA(z)):
            cases.append((z, L))
    for L in frame_levels(29, 29 ** 6, 29 ** 3):
        cases.append((29, L))
    for z in (53, 61, 67, 71, 83, 97, 113, 127, 151):
        for L in frame_levels(z, *frameA(z), 4, 2.0):
            cases.append((z, L))
    n_prime = n_ok = n_fib = n_om4 = 0
    n_comp = 0
    shareA = []
    fib_bad = 0
    restbig = 0
    Tsamp = []
    for (z, L) in cases:
        lv = TLev(z, L)
        for r in lv.capa():
            c = lv.conductor(r, keep_near=True)
            if c["near_om"].get(4, 0) or any(k >= 4 for k in c["near_om"]):
                n_om4 += 1
            if bin(lv.mask[r]).count("1") != 1:
                n_comp += 1
                continue
            n_prime += 1
            Pn = Fraction(c["Pn"], lv.Phi)
            PA, PB, Q = pnear_prime_formula(lv, r)
            if PA + PB == Pn:
                n_ok += 1
            if Pn > 0:
                shareA.append(float(PA / Pn))
            fc = fiber_check(lv, r, c["near"])
            if fc["bad_incl"] == 0 and fc["net_ok"]:
                n_fib += 1
            else:
                fib_bad += 1
            restbig += fc["rest_big"]
            if len(Tsamp) < 400:
                Tsamp += [(z, L, r, q1, float(T)) for (q1, T) in fc["Tvals"]]
    check("F.1", "P_near(p0) = PA + PB exacto (Fraction) en todos los conductores "
          "primos de capa", n_ok == n_prime and n_prime > 0,
          "%d/%d conductores primos; %d compuestos aparte" % (n_ok, n_prime, n_comp))
    check("F.2", "ningún ausente cercano con omega(d') >= 4 en conductores de capa "
          "(L/r < z^(3/2) < 5005 para z <= 292)", n_om4 == 0, "casos %d" % n_om4)
    check("F.3", "fibras completas: para q1 en Q(p0) toda la fibra q1*d'' "
          "(P+(d'') < q1, p0 ∤ d'', p0 q1 d'' < L) está en Near, y su masa con "
          "signo es -(1/(q1-1)) T(q1)", fib_bad == 0 and restbig == 0,
          "%d/%d conductores; elementos del resto con primo mayor en Q: %d"
          % (n_fib, n_prime, restbig))
    if shareA:
        shareA.sort()
        note("fracción PA/P_near en conductores primos: mín %.3f, mediana %.3f, máx %.3f"
             % (shareA[0], shareA[len(shareA) // 2], shareA[-1]))
    if Tsamp:
        Ts = sorted(t[4] for t in Tsamp)
        note("T(q1) = sum_{d''} mu/phi en las fibras (muestra de %d): mín %.4f, "
             "mediana %.4f, máx %.4f" % (len(Ts), Ts[0], Ts[len(Ts) // 2], Ts[-1]))
    return shareA


def part1_asymptotic():
    head("PARTE 1.3 — Cota inferior por fibras a gran escala (u_L ≈ 2)")
    rows = []
    for z in (151, 1009, 10007, 100003, 1000003):
        P = perm_primes(z)
        s = None
        for cand in range(z ** 3, z ** 3 + 10 ** 7):
            if is_prime(cand):
                s = cand
                break
        L = z ** 5 // s
        uL = math.log(L) / math.log(z)
        Pi_full = math.prod(1 - 1 / (p - 1) for p in P)
        Qc = math.prod(1 - 1 / (p - 1) + 1 / (p - 1) ** 2 for p in P)
        lnz = math.log(z)
        w = [1.0 / (p - 1) for p in P]
        pref = [0.0]
        for x in w:
            pref.append(pref[-1] + x)

        def S_below(x):          # sum_{q in P, q < x} 1/(q-1)
            return pref[bisect_left(P, x)]
        # capa_1: primos p0 con u in [1, 3/2), p0^3 < L, Pi(p0) < 1/2, 125 p0 < L
        cap1 = []
        for p0 in P:
            if p0 * z > L:
                break
            ur = math.log(L / p0) / lnz
            if not (1.0 <= ur < 1.5) or p0 ** 3 >= L:
                continue
            if Pi_full * (p0 - 1) / (p0 - 2) >= 0.5:
                continue
            q0 = 5 if p0 != 5 else 7
            if q0 ** 3 * p0 >= L:
                continue
            cap1.append(p0)
        a = math.ceil(L ** (1 / 3))
        while (a - 1) ** 3 >= L:
            a -= 1
        while a ** 3 < L:
            a += 1
        iQ = bisect_left(P, a)               # Q = P[iQ:]  (q^3 >= L, q < z)
        WQ = pref[len(P)] - pref[iQ]         # M_near^(1) (lema de ventana, 125a)
        # G[i] = sum_{j < i} w_j S(P_j)
        G = [0.0]
        for j, q in enumerate(P):
            G.append(G[-1] + w[j] * pref[j])

        def W_upto(x):           # sum_{q in P, q <= x} w(q)
            return pref[bisect_right(P, x)]
        tot = 0.0
        tot_m = 0.0
        for p0 in cap1:
            # PA(p0) = sum_{q1 in Q} w(q1) * sum_{q2 < b(q1), q2 != p0} w(q2),
            # b(q1) = min(q1, (L-1)//(p0 q1) + 1)   [q2 < q1 y p0 q1 q2 < L]
            # tramo 1: q1 <= (L-1)//(p0 q1) + 1  -> b = q1 (segmento inicial de Q)
            lo, hi = iQ, len(P)
            while lo < hi:
                mid = (lo + hi) // 2
                q1 = P[mid]
                if q1 <= (L - 1) // (p0 * q1) + 1:
                    lo = mid + 1
                else:
                    hi = mid
            t = lo                                    # P[iQ:t] tramo 1
            acc = G[t] - G[iQ]
            # tramo 2: q1 in P[t:], b = (L-1)//(p0 q1) + 1; intercambio de suma
            if t < len(P):
                qmax2 = (L - 1) // (p0 * P[t])        # q2 <= qmax2
                for j in range(bisect_right(P, qmax2)):
                    q2 = P[j]
                    hi1 = min(z - 1, (L - 1) // (p0 * q2))
                    if hi1 < P[t]:
                        continue
                    acc += w[j] * (W_upto(hi1) - pref[t])
            # q2 = p0 se excluye (p0 < L^(1/3) <= q1): cuenta si p0 < b(q1)
            c1 = pref[t] - pref[iQ]
            hi2 = (L - 1) // (p0 * p0)
            c2 = max(0.0, W_upto(min(z - 1, hi2)) - pref[t]) if hi2 >= (P[t] if t < len(P) else z) else 0.0
            PA = acc - (c1 + c2) / (p0 - 1)
            tot += PA / (p0 - 1)
            tot_m += WQ / (p0 - 1)
        rows.append((z, L, uL, len(cap1), tot, tot / Qc, tot_m / Qc, Qc * lnz,
                     math.log(lnz)))
        note("z=%d L=%d (u_L=%.3f): |capa_1|=%d, sum PA/phi = %.4f, /Q_c = %.4f "
             "| (contraste) sum M_near^(1)/phi/Q_c = %.4f | Q_c ln z = %.4f"
             % (z, L, uL, len(cap1), tot, tot / Qc, tot_m / Qc, Qc * lnz))
    grow = all(rows[i + 1][5] > rows[i][5] for i in range(len(rows) - 1))
    check("F.4", "la cota inferior por fibras de sum_capa P_near/phi/Q_c crece "
          "sin cota con z (0,068 ln z ln ln z asintótico)", grow,
          "; ".join("z=%d: %.3f" % (r[0], r[5]) for r in rows))
    return rows


def part1_pfar_lb():
    head("PARTE 1.4 — (P-FAR): cota inferior por pares lejanos x in (3/4, 1)")
    rows = []
    for z in (151, 1009, 10007, 100003, 1000003):
        P = perm_primes(z)
        lnz = math.log(z)
        s = next(c for c in range(z ** 3, z ** 3 + 10 ** 7) if is_prime(c))
        L = z ** 5 // s
        Pi_full = math.prod(1 - 1 / (p - 1) for p in P)
        Qc = math.prod(1 - 1 / (p - 1) + 1 / (p - 1) ** 2 for p in P)
        lo = z ** 0.75
        ws = [1.0 / (q - 1) for q in P if q > lo]
        pairs = (math.fsum(ws) ** 2 - math.fsum(x * x for x in ws)) / 2
        cap1 = []
        for p0 in P:
            if p0 * z > L:
                break
            ur = math.log(L / p0) / lnz
            if not (1.0 <= ur < 1.5) or p0 ** 3 >= L:
                continue
            if Pi_full * (p0 - 1) / (p0 - 2) >= 0.5:
                continue
            if (5 if p0 != 5 else 7) ** 3 * p0 >= L:
                continue
            cap1.append(p0)
        # todo par q1 > q2 > z^(3/4) cumple p0 q1 q2 >= L (L/p0 <= z^(3/2)):
        # es lejano, mu = +1, y p0 < z^(2/3) no lo divide
        okfar = all(L // p0 < lo * lo for p0 in cap1)
        lb = pairs * math.fsum(1.0 / (p0 - 1) for p0 in cap1)
        rows.append((z, pairs, lb, lb / Qc, okfar))
        note("z=%d: masa de pares lejanos por conductor = %.4f (lím (1/2)log^2(4/3) "
             "= %.4f); sum_capa1 P_far/phi >= %.4f; /Q_c >= %.4f; pares todos "
             "lejanos: %s" % (z, pairs, 0.5 * math.log(4 / 3) ** 2, lb, lb / Qc, okfar))
    grow = all(rows[i + 1][3] > rows[i][3] for i in range(len(rows) - 1))
    check("F.5", "la cota inferior de sum_capa P_far/phi/Q_c crece sin cota: "
          "(P-FAR) también es falsa", grow and all(r[4] for r in rows),
          "; ".join("z=%d: %.3f" % (r[0], r[3]) for r in rows))


# ============================================================ PARTE 2
def scaled_frames(zlist, umax=2.5):
    head("PARTE 2 — Escala: z = %s (niveles de la muestra de 60 con u_L <= %.2f)"
         % (", ".join(map(str, zlist)), umax))
    res = {}
    for z in zlist:
        t1 = time.time()
        D, y = frameA(z)
        allv = frame_levels(z, D, y)
        cap4 = frame_levels(z, D, y, 4, 2.0)
        lnz = math.log(z)
        levels = [L for L in allv if math.log(L) / lnz <= umax]
        rows = []
        for L in levels:
            lv = TLev(z, L)
            s = level_summary(lv)
            ex = None
            if L in cap4 and s["n"] > 0:
                ex = extremes_decomp(lv, s["caps"])
            rows.append((L, math.log(L) / lnz, s, ex))
        res[z] = (rows, cap4, len(allv), len(levels))
        mx = max(rows, key=lambda r: r[2]["Pnear"])
        mxb = max(rows, key=lambda r: abs(r[2]["Bext"]))
        neg = max(float(r[2]["NEG"]) for r in rows)
        note("z=%d: %d/%d niveles (u_L<=%.2f) en %.1fs | max P_near/Q_c=%.4f (L=%d), "
             "max |B_ext|/Q_c=%.4f (L=%d), max SM/Q_c=%.4f, max SP/Q_c=%.4f, "
             "max sum delta^-/phi/Q_c=%.4f"
             % (z, len(levels), len(allv), umax, time.time() - t1,
                float(mx[2]["Pnear"]), mx[0], float(mxb[2]["Bext"]), mxb[0],
                max(float(r[2]["SM"]) for r in rows), max(float(r[2]["SP"]) for r in rows),
                neg))
        for (L, u, s, ex) in rows:
            if ex is None:
                continue
            QcN = math.prod(p * p - 3 * p + 3 for p in perm_primes(z))
            Bext = s["Bext"]
            Bee = Fraction(ex["Ext"], QcN)
            Bbig = Fraction(ex["Big"], QcN)
            ne = Bext - Bee
            note("   L=%d u=%.3f: B_ext=%.4f = ext %.4f + ne %.4f (grande %.4f, "
                 "resto %.4f) | P_near %.4f, SP %.4f, SM %.4f, |A|=%d"
                 % (L, u, float(Bext), float(Bee), float(ne), float(Bbig),
                    float(ne - Bbig), float(s["Pnear"]), float(s["SP"]),
                    float(s["SM"]), ex["nA"]))
    return res


def validate_extremes():
    head("Validación de la descomposición por extremos (dirigida contra fuerza bruta)")
    bad = 0
    n = 0
    for z in (37, 53, 61):
        for L in frame_levels(z, *frameA(z), 4, 2.0):
            lv = TLev(z, L)
            s = level_summary(lv)
            if s["n"] == 0:
                continue
            ex = extremes_decomp(lv, s["caps"])
            bf = brute_level(z, L)
            n += 1
            QcN = lv.QcN
            if Fraction(ex["Ext"], QcN) != bf["Bee"] or Fraction(ex["Big"], QcN) != bf["Bbig"]:
                bad += 1
                note("discrepancia z=%d L=%d: ext %s vs %s; big %s vs %s"
                     % (z, L, float(Fraction(ex["Ext"], QcN)), float(bf["Bee"]),
                        float(Fraction(ex["Big"], QcN)), float(bf["Bbig"])))
    check("V.1", "B_ext^ext y B_big por inclusión-exclusión = enumeración completa "
          "(fracciones exactas)", bad == 0 and n > 0, "%d niveles, discrepancias %d" % (n, bad))


def reproduce_129a():
    head("Reproducción del doc 129a (K0 identidad, K1 extremos, K2 localización)")
    tot = {"ne": 0.0, "c1": 0.0, "bn": 0.0}
    loc = {k: [0.0] * 5 for k in (1.5, 2.0, 4.0)}
    allok = True
    lines = []
    for z in (37, 53, 61):
        D, y = frameA(z)
        lvls = sorted(set(frame_levels(z, D, y, 4, 2.0)) | {z ** 5 // 5})
        for L in lvls:
            bf = brute_level(z, L, localize=True)
            ok = (bf["Btot"] == bf["Bext"] + bf["BRem"] and bf["Bext"] == bf["Sd"]
                  and bf["BRem"] == -bf["SER"] and bf["worst_full"] == 0)
            allok &= ok
            tot["ne"] += bf["ne_abs"]
            tot["c1"] += bf["c1"]
            tot["bn"] += bf["bn"]
            for k in loc:
                for i in range(5):
                    loc[k][i] += bf["loc"][k][i]
            lines.append((z, L, bf))
            note("z=%d L=%d: |N|=%d, términos externos %d | B/Qc=%.4f B_ext=%.4f "
                 "B_Rem=%.4f ext=%.4f ne=%.4f | %s"
                 % (z, L, bf["nN"], bf["nterms"], float(bf["Btot"]), float(bf["Bext"]),
                    float(bf["BRem"]), float(bf["Bee"]), float(bf["Bext"] - bf["Bee"]),
                    "ok" if ok else "FALLA"))
    check("R129.K0", "B = B_ext + B_Rem, B_ext = sum_capa delta/phi, B_Rem = "
          "-sum E_Rem/phi, Möbius completo = 0: exacto en los 15 niveles", allok, "")
    ne = tot["ne"]
    note("localización pooled: masa ne = %.4f; rho1 en [1/2,2]: %.4f (%.1f %%); "
         "z^du <= 2: %.4f (%.1f %%)" % (ne, tot["c1"], 100 * tot["c1"] / ne, tot["bn"],
                                         100 * tot["bn"] / ne))
    for k in (1.5, 2.0, 4.0):
        far = loc[k][1]
        note("kappa=%.1f: lejana abs %.4f (%.1f %%), con signo %.4f, lado u>3/2 %.4f, "
             "lado u<1 %.4f (%.1f %%)" % (k, far, 100 * far / ne, loc[k][2], loc[k][3],
                                          loc[k][4], 100 * loc[k][4] / max(far, 1e-300)))
    exp = dict(ne=5.2760, c1=0.0193, bn=3.1209, f15=2.5413, f2=2.1525, f4=1.5118,
               g2=2.1391, s15=-1.0646, s2=-1.0550, s4=-0.7422, p2=0.0133)
    got = dict(ne=ne, c1=tot["c1"], bn=tot["bn"], f15=loc[1.5][1], f2=loc[2.0][1],
               f4=loc[4.0][1], g2=loc[2.0][4], s15=loc[1.5][2], s2=loc[2.0][2],
               s4=loc[4.0][2], p2=loc[2.0][3])
    okk = all(abs(got[k] - exp[k]) < 5e-4 for k in exp)
    check("R129.K2", "porcentajes de localización del 129a (5,2760; 0,4 %; 59,2 %; "
          "48/41/29 %; 99,4 %; signos -1,0646/-1,0550/-0,7422)", okk,
          "; ".join("%s=%.4f" % (k, got[k]) for k in exp))
    return lines


def reproduce_anchors():
    head("Anclas de los docs 123b / 128a / 129a (marcos capados + nivel grande)")
    exp_SM = {37: (0.1956, 1529), 53: (0.3152, 2585), 61: (0.1955, 4214),
              67: (0.2089, 4911), 71: (0.2598, 5402)}
    exp_SP = {37: 0.1097, 53: 0.2285, 61: 0.1500, 67: 0.1493, 71: 0.2114, 83: 0.2986}
    exp_net = {37: (0.0933, 1286), 53: (0.0867, 2585), 61: (0.0557, 3926),
               67: (0.0681, 4573), 71: (0.0719, 4707), 83: (0.0670, 6081)}
    exp_pool = {37: 0.517, 53: 0.756, 61: 0.741, 67: 0.694, 71: 0.759, 83: 0.840}
    bad = []
    tab = {}
    for z in (37, 53, 61, 67, 71, 83):
        D, y = frameA(z)
        lv_ = frame_levels(z, D, y, 4, 2.0)
        if z <= 71:
            lv_ = sorted(set(lv_) | {z ** 5 // 5})
        rows = []
        for L in lv_:
            # el nivel grande z^5//5 (s = 5 < z) NO está en L_A; se incluye
            # solo para reproducir las anclas tal como las calculó la serie
            s = level_summary(TLev(z, L))
            rows.append((L, s))
        smx = max(rows, key=lambda r: r[1]["SM"])
        pmx = max(float(r[1]["SP"]) for r in rows)
        nmx = max(rows, key=lambda r: r[1]["Snet"])
        sm = sum(r[1]["SM"] for r in rows)
        sp = sum(r[1]["SP"] for r in rows)
        tab[z] = (float(smx[1]["SM"]), smx[0], pmx, float(nmx[1]["Snet"]), nmx[0],
                  float(sp / sm))
        note("z=%d: max SM/Qc=%.4f (L=%d) | max SP/Qc=%.4f | max Snet/Qc=%.4f (L=%d) "
             "| SP/SM pooled=%.3f%s" % ((z,) + tab[z] + (
                 " [sin nivel grande, como el doc]" if z > 71 else "",)))
        if z in exp_SM:
            # empates: el máximo exacto puede alcanzarse en varios niveles;
            # se exige el valor y que el nivel citado por el doc lo alcance
            atdoc = [r[1]["SM"] for r in rows if r[0] == exp_SM[z][1]]
            if not (abs(tab[z][0] - exp_SM[z][0]) < 5e-5 and atdoc
                    and atdoc[0] == smx[1]["SM"]):
                bad.append("SM%d" % z)
            elif smx[0] != exp_SM[z][1]:
                note("   (empate exacto: SM máx también en L=%d, el nivel del doc)"
                     % exp_SM[z][1])
        if abs(tab[z][2] - exp_SP[z]) >= 5e-5:
            bad.append("SP%d" % z)
        if not (abs(tab[z][3] - exp_net[z][0]) < 5e-5 and tab[z][4] == exp_net[z][1]):
            bad.append("net%d" % z)
        if abs(tab[z][5] - exp_pool[z]) >= 5e-4:
            bad.append("pool%d" % z)
    check("R.anc", "anclas SM, SP, Snet y SP/SM pooled de los docs 123b/128a "
          "reproducidas", not bad, "discrepancias: %s" % (bad or "ninguna"))
    return tab


def full_frame_scan(zlist):
    head("ANOMALÍA — el neto de capa B_ext en TODOS los niveles muestreados "
         "(no solo los 4 capados cerca de u_L = 2)")
    out = {}
    negs = []
    bf_ok = True
    for z in zlist:
        D, y = frameA(z)
        s_of = {}
        for s_ in sample_sprimes(z, y):
            s_of.setdefault(D // s_, s_)
        allv = frame_levels(z, D, y)
        cap4 = set(frame_levels(z, D, y, 4, 2.0))
        lnz = math.log(z)
        umax = 9.0 if z <= 71 else 2.5
        rows = []
        nneg = 0
        for L in allv:
            u = math.log(L) / lnz
            if u > umax:
                continue
            lv = TLev(z, L)
            s = level_summary(lv)
            rows.append((L, u, s))
            for c in s["recs"]:
                if c["delta"] < 0:
                    nneg += 1
                    if len(negs) < 6:
                        negs.append((z, L, c["r"], float(Fraction(c["delta"], lv.Phi)),
                                     float(Fraction(c["ERem"], lv.Phi))))
        allmax = max(rows, key=lambda r: r[2]["Bext"])
        capmax = max((r for r in rows if r[0] in cap4), key=lambda r: r[2]["Bext"])
        smmax = max(rows, key=lambda r: r[2]["SM"])
        smcap = max((r for r in rows if r[0] in cap4), key=lambda r: r[2]["SM"])
        pnmax = max(rows, key=lambda r: r[2]["Pnear"])
        out[z] = (allmax, capmax, smmax, smcap, len(rows), len(allv))
        note("z=%d (%d/%d niveles): max B_ext/Q_c = %.4f en L=%d = floor(z^5/%d) "
             "(u_L=%.3f, |capa|=%d) | capados: %.4f (L=%d) | max SM/Q_c = %.4f "
             "(u_L=%.3f), capados %.4f | max P_near/Q_c = %.4f (u_L=%.3f) | "
             "conductores de capa con delta<0: %d"
             % (z, len(rows), len(allv), float(allmax[2]["Bext"]), allmax[0],
                s_of[allmax[0]], allmax[1], allmax[2]["n"], float(capmax[2]["Bext"]),
                capmax[0], float(smmax[2]["SM"]), smmax[1], float(smcap[2]["SM"]),
                float(pnmax[2]["Pnear"]), pnmax[1], nneg))
        if z <= 61:
            bf = brute_level(z, allmax[0])
            bf_ok &= (bf["Sd"] == allmax[2]["Bext"] == bf["Bext"])
    note("ejemplos de delta < 0 en la capa (z, L, r, delta, E_Rem): %s" % negs)
    check("A.0", "los máximos de marco completo de B_ext se confirman por fuerza "
          "bruta (z <= 61: B_ext por divisores = sum_capa delta/phi, exacto)", bf_ok, "")
    # desglose del nivel máximo en el z mayor
    zt = zlist[-1]
    L, u, s = out[zt][0]
    lv = TLev(zt, L)
    parts = []
    for c in s["recs"]:
        r = c["r"]
        val = Fraction(c["delta"] * c["w"], lv.QcN)
        parts.append((float(val), r, lv.pf(r), math.log(L / r) / lv.lnz,
                      float(Fraction(c["delta"], lv.Phi)), float(Fraction(lv.piN(r), lv.Phi))))
    parts.sort(reverse=True)
    pr = sum(p[0] for p in parts if len(p[2]) == 1)
    note("desglose z=%d L=%d: aporte de conductores primos %.4f de %.4f; top-6: %s"
         % (zt, L, pr, sum(p[0] for p in parts),
            "; ".join("r=%d u_r=%.3f delta=%.4f Pi=%.4f aporte=%.4f"
                      % (p[1], p[3], p[4], p[5], p[0]) for p in parts[:6])))
    exceed = [z for z in zlist if float(out[z][0][2]["Bext"]) > 0.09335]
    check("A.1", "¿el neto de capa B_ext = sum_capa delta/phi queda <= 0,093 Q_c "
          "(cota de ventana de los docs 128/129) en TODOS los niveles muestreados?",
          not exceed, "lo supera en z = %s (máximos en niveles u_L ~ 5/3, fuera de "
          "los 4 capados)" % exceed)
    return out


def hunt_129b():
    head("Reproducción independiente de la caza completa del doc 129b "
         "(z = 127..151, 60 niveles, sin submuestreo)")
    tot = {"t": [0, 0, 0, 0, 0, 0], "c": [0, 0, 0, 0, 0, 0]}
    # [generadas, no degeneradas, con Rem, E_Rem>0, omega=3 en Vhat, omega=3 en Rem]
    shapes = {}
    per_z_c = []
    maxw = 0
    for z in (127, 131, 137, 139, 149, 151):
        P = perm_primes(z)
        z3 = z ** 3
        nc_z = 0
        for L in frame_levels(z, *frameA(z)):
            # candidatos: libres de cuadrados r >= 5 con L^2 < r^2 z^3 y r < L/343
            hi = L // 343 + 2
            cands = []
            stack = [(1, 0, ())]
            while stack:
                v, i, pf = stack.pop()
                if v >= 5 and L * L < v * v * z3 and 343 * v < L:
                    cands.append((v, pf))
                for k in range(i, len(P)):
                    nv = v * P[k]
                    if nv >= hi:
                        break
                    stack.append((nv, k + 1, pf + (P[k],)))
            for (r, pf) in cands:
                if L > 1331 * r:
                    kind = "t"
                elif L >= z * r:
                    kind = "c"
                else:
                    continue
                pfd = tuple(sorted(pf, reverse=True))
                if lam_of(pfd) >= L:
                    continue                      # no visible
                tot[kind][0] += 1
                # fibra modelo Vhat^(r): d' ⊥ r con r lam(d') < L
                rs = set(pf)
                avail = sorted((p for p in P if p not in rs), reverse=True)
                vhat = [(1, ())]
                st2 = [(0, (), 1)]
                while st2:
                    start, ch, pr = st2.pop()
                    for k in range(start, len(avail)):
                        p = avail[k]
                        npr = pr * p
                        if r * npr >= L:
                            continue
                        nch = ch + (p,)
                        if len(nch) % 2 == 1 and r * p * p * npr >= L:
                            continue
                        vhat.append((npr, nch))
                        st2.append((k + 1, nch, npr))
                if len(vhat) < 2:
                    continue
                tot[kind][1] += 1
                if kind == "c":
                    nc_z += 1
                tot[kind][4] += sum(1 for (d, ch) in vhat if len(ch) == 3)
                erem = Fraction(0)
                rem = []
                for (d, ch) in vhat:
                    if d == 1:
                        continue
                    if lam_of(tuple(sorted(pf + ch, reverse=True))) >= L:
                        rem.append(d)
                        mu = -1 if len(ch) % 2 else 1
                        erem -= Fraction(mu, math.prod(q - 1 for q in ch))
                        if len(ch) == 3:
                            tot[kind][5] += 1
                        maxw = max(maxw, len(ch))
                        shapes[(kind, d)] = shapes.get((kind, d), 0) + 1
                if rem:
                    tot[kind][2] += 1
                if erem > 0:
                    tot[kind][3] += 1
        per_z_c.append(nc_z)
    note("objetivo (1331, z^1.5): generadas %d, no degeneradas %d, con Rem %d, "
         "E_Rem>0 %d, omega=3 en Vhat %d, omega=3 en Rem %d" % tuple(tot["t"]))
    note("control (343, 1331]: generadas %d, no degeneradas %d, con Rem %d, "
         "E_Rem>0 %d, omega=3 en Vhat %d, omega=3 en Rem %d" % tuple(tot["c"]))
    note("control no degeneradas por z: %s | omega máx en Rem: %d | formas de Rem: %s"
         % (per_z_c, maxw, dict(sorted(shapes.items()))))
    ok = (tot["t"][:3] == [3259, 3210, 887] and tot["c"][:3] == [29337, 26995, 678]
          and tot["t"][3] == tot["c"][3] == 0 and tot["t"][4] == tot["c"][4] == 0
          and per_z_c == [3144, 3551, 4164, 4518, 5583, 6035])
    check("R129b", "caza del 129b reproducida: 3259/3210/887 (objetivo) y "
          "29337/26995/678 (control); E_Rem>0 en ninguna; omega=3 en ninguna fibra",
          ok, "")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    print("(P-NEAR) y frontera de la ruta con signo — Claude Code. Python %s"
          % sys.version.split()[0])
    validate_targeted()
    p1, allrec = part1_frames()
    shareA = part1_formula()
    asym = part1_asymptotic()
    part1_pfar_lb()
    reproduce_anchors()
    validate_extremes()
    reproduce_129a()
    hunt_129b()
    full_frame_scan([37, 53, 61, 67, 71, 83, 89, 97, 101, 103, 107, 109, 113,
                     127, 131, 137, 139, 149, 151])
    scaled_frames([83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151])
    head("RESUMEN")
    npass = sum(1 for c in CHECKS if c[2])
    for c in CHECKS:
        if not c[2]:
            print("  FAIL %s: %s | %s" % (c[0], c[1], c[3]))
    print("  %d/%d chequeos PASS | %.1f s" % (npass, len(CHECKS), time.time() - T0))


if __name__ == "__main__":
    main()
