#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
(EXT-NET) y (NEG-δ) a escala — Claude Code, brazo verificador de la línea
Goldbach.  Solo stdlib.  Código propio (reutiliza solo funciones del
script anterior de Claude Code, pnear_exploracion_claude_code.py, copiadas).

Objetos (docs 109/113/114/122a/128a/129a): P = primos 5 <= p < z;
capa = {r visible, r > 1, u_r in [1, 3/2), Pi(r) < 1/2, Vhat^(r) != {1}};
delta = S - Pi = E_Rem + M - P;  B_ext = sum_capa delta/phi (doc 129a).
Marco = los 60 niveles L = floor(z^5/s) de la regla de muestreo de la serie
(s primo en [z, int(z^(10/3))), 60 índices equiespaciados); capados = los 4
más cercanos a u_L = 2.  Para z grandes la lista de primos de [z, y) se
recorre por criba segmentada (conteo exacto, sin guardarla).

Descomposición exacta usada para leer el neto [T, identidad]:
  B_ext / Q_c = sum_capa (delta/Pi)(r) * g(r) / M_full,
  g(r) = prod_{p|r} 1/(p-2),  porque Pi(r)/phi(r) = Pi_full g(r) y
  Q_c = Pi_full M_full (doc 110).
Aritmética: numeradores enteros sobre Phi = prod(p-1); los cocientes
contra Q_c son fracciones exactas (float solo al imprimir).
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


def primes_upto(n):
    if n < 2:
        return []
    bs = bytearray(b"\x01") * (n + 1)
    bs[0] = bs[1] = 0
    for i in range(2, math.isqrt(n) + 1):
        if bs[i]:
            bs[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return list(compress(range(n + 1), bs))


_PR = primes_upto(200000)


def perm_primes(z):
    return [p for p in _PR[:bisect_left(_PR, z)] if p > 3]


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


# ------------------------------------------------ muestreo exacto de la serie
SEG = 1 << 23


def _segment(lo, hi, base):
    n = hi - lo
    bs = bytearray(b"\x01") * n
    for p in base:
        if p * p >= hi:
            break
        s0 = max(p * p, ((lo + p - 1) // p) * p)
        if s0 >= hi:
            continue
        bs[s0 - lo::p] = bytes(len(range(s0 - lo, n, p)))
    if lo <= 1:
        for k in range(0, min(2, hi) - lo):
            bs[k] = 0
    return bs


def series_sample(z, nsamp=60):
    """Los s de la regla de la serie: primos en [z, y), y = int(z^(10/3)),
    60 índices round(i (N-1)/59).  Exacto por criba segmentada."""
    y = int(z ** (10.0 / 3.0))
    base = primes_upto(math.isqrt(y) + 1)
    counts = []
    lo = z
    while lo < y:
        hi = min(y, lo + SEG)
        counts.append((lo, hi, _segment(lo, hi, base).count(1)))
        lo = hi
    N = sum(c for (_, _, c) in counts)
    if N <= nsamp:
        idxs = list(range(N))
    else:
        idxs = sorted({round(i * (N - 1) / (nsamp - 1.0)) for i in range(nsamp)})
    out = []
    cum = 0
    j = 0
    for (lo, hi, c) in counts:
        if j >= len(idxs):
            break
        if idxs[j] >= cum + c:
            cum += c
            continue
        bs = _segment(lo, hi, base)
        pr = list(compress(range(lo, hi), bs))
        while j < len(idxs) and idxs[j] < cum + c:
            out.append(pr[idxs[j] - cum])
            j += 1
        cum += c
    return out, N, y


def frame_levels_exact(z):
    ss, N, y = series_sample(z)
    D = z ** 5
    s_of = {}
    for s in ss:
        s_of.setdefault(D // s, s)
    levels = sorted(s_of)
    lnz = math.log(z)
    cap = sorted(sorted(levels, key=lambda L: abs(math.log(L) / lnz - 2.0))[:4])
    return levels, s_of, cap, N, y


# ===================================================== evaluador por marco
class Frame:
    """Para un z: los libres de cuadrados d' < z^(3/2) (todo d' de un
    conductor de capa cumple r d' < L y L/r < z^(3/2)), y los productos
    de Euler.  Los conductores se toman de esa lista (niveles bajos) o se
    generan por DFS con poda de Nathanson (niveles altos)."""

    def __init__(self, z):
        self.z = z
        P = perm_primes(z)
        self.P = P
        self.n = len(P)
        self.idx = {p: i for i, p in enumerate(P)}
        self.Phi = math.prod(p - 1 for p in P)
        self.QcN = math.prod(p * p - 3 * p + 3 for p in P)
        self.PifN = math.prod(p - 2 for p in P)
        self.BfN = math.prod(P)
        self.MfullN = math.prod((p - 1) * (p - 2) + 1 for p in P)   # M_full * prod (p-1)(p-2)
        self.MfullD = math.prod((p - 1) * (p - 2) for p in P)
        self.lnz = math.log(z)
        self.B = math.isqrt(z ** 3) + 2
        sf = []
        stack = [(1, 0, 1, 1, 0, ())]
        while stack:
            v, m, mu, ph, i, pf = stack.pop()
            sf.append((v, m, mu, ph, tuple(sorted(pf, reverse=True))))
            for k in range(i, self.n):
                nv = v * P[k]
                if nv >= self.B:
                    break
                stack.append((nv, m | (1 << k), -mu, ph * (P[k] - 1), k + 1, pf + (P[k],)))
        sf.sort()
        self.vals = [t[0] for t in sf]
        self.mask = [t[1] for t in sf]
        self.mu = [t[2] for t in sf]
        self.phi = [t[3] for t in sf]
        self.pf = [t[4] for t in sf]
        self.lam = [lam_of(t[4]) for t in sf]
        self.aN = [t[2] * (self.Phi // t[3]) for t in sf]

    def info(self, pf):
        mask = 0
        for p in pf:
            mask |= 1 << self.idx[p]
        ph = math.prod(p - 1 for p in pf)
        d2 = math.prod(p - 2 for p in pf)
        pr = math.prod(pf)
        piN = self.PifN // d2 * ph
        BN = self.BfN // pr * ph
        return mask, ph, piN, BN

    def conductors(self, L):
        """Conductores de capa del nivel L: generados (por tamaño y u) y
        filtrados (visibles, Pi < 1/2, no degenerados)."""
        z = self.z
        lnz = self.lnz
        top = L // z
        gen = 0
        out = []
        cands = []
        if top < self.B:
            k = bisect_right(self.vals, top)
            for j in range(1, k):
                cands.append(self.pf[j])
        else:
            # DFS en orden decreciente de primos con poda de tamaño y de lam
            P = self.P
            stack = [((), 1, 1, len(P))]
            while stack:
                pf, prod, lmax, kmax = stack.pop()
                if pf:
                    cands.append(pf)
                m = len(pf) + 1
                lim = top // prod
                kk = min(kmax, bisect_right(P, lim))
                for k in range(kk - 1, -1, -1):
                    p = P[k]
                    nprod = prod * p
                    nl = lmax
                    if m % 2 == 1:
                        t = p * p * nprod
                        if t >= L:
                            continue
                        nl = max(nl, t)
                    stack.append((pf + (p,), nprod, nl, k))
        for pf in cands:
            r = math.prod(pf)
            ur = math.log(L / r) / lnz
            if not (1.0 <= ur < 1.5):
                continue
            gen += 1
            if lam_of(pf) >= L:
                continue
            mask, ph, piN, BN = self.info(pf)
            if 2 * piN >= self.Phi:
                continue
            q0 = None
            for i in range(self.n):
                if not (mask >> i) & 1:
                    q0 = self.P[i]
                    break
            if q0 is None or q0 ** 3 * r >= L:
                continue
            out.append((r, pf, mask, ph, piN, BN))
        return out, gen

    def eval_conductor(self, L, c):
        r, pf, mask, ph, piN, BN = c
        k = bisect_right(self.vals, (L - 1) // r)
        S = Rem = Mn = Pn = Tl = Ul = 0
        nhat = 0
        vals, masks, lam, aN, pfs = self.vals, self.mask, self.lam, self.aN, self.pf
        for j in range(k):
            if masks[j] & mask:
                continue
            a = aN[j]
            Tl += a
            Ul += a if a > 0 else -a
            inhat = r * lam[j] < L
            inv = lam_of(sorted(pf + pfs[j], reverse=True)) < L
            if inv:
                S += a
            if inhat:
                nhat += 1
                if not inv:
                    Rem += a
            elif not inv:
                if a < 0:
                    Mn -= a
                else:
                    Pn += a
        delta = S - piN
        Mfar2 = (BN - Ul) - (piN - Tl)
        Pfar2 = (BN - Ul) + (piN - Tl)
        return dict(r=r, pf=pf, delta=delta, ERem=-Rem, Mn=Mn, Pn=Pn,
                    Mfar2=Mfar2, Pfar2=Pfar2, piN=piN, w=self.Phi // ph,
                    nhat=nhat, npairs=k)

    def eval_level(self, L):
        caps, gen = self.conductors(L)
        Sd = Sneg = Sg = 0
        recs = []
        pairs = 0
        nneg = 0
        for c in caps:
            e = self.eval_conductor(L, c)
            pairs += e["npairs"]
            Sd += e["delta"] * e["w"]
            Sg += e["piN"] * e["w"]          # sum Pi/phi (numerador sobre Phi^2)
            if e["delta"] < 0:
                Sneg += -e["delta"] * e["w"]
                nneg += 1
            recs.append(e)
        Q = self.QcN
        return dict(L=L, Bext=Fraction(Sd, Q), NEG=Fraction(Sneg, Q),
                    G=Fraction(Sg, Q), recs=recs, ncap=len(caps), gen=gen,
                    pairs=pairs, nneg=nneg)


# ============== extremos / grande / resto (copiado del script anterior)
class TLev:
    def __init__(self, z, L):
        self.z, self.L = z, L
        P = perm_primes(z)
        self.P = P
        self.n = len(P)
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
        self.mask, self.mu, self.phi, self.lam = {}, {}, {}, {}
        for (v, m, mu, ph) in sf:
            self.mask[v] = m
            self.mu[v] = mu
            self.phi[v] = ph
            self.lam[v] = lam_of([P[i] for i in range(self.n - 1, -1, -1) if (m >> i) & 1])

    def pf(self, v):
        m = self.mask[v]
        return [self.P[i] for i in range(self.n - 1, -1, -1) if (m >> i) & 1]

    def piN(self, v):
        m = self.mask[v]
        out = 1
        for i, p in enumerate(self.P):
            out *= (p - 1) if (m >> i) & 1 else (p - 2)
        return out


def extremes_decomp(lv, caps, maxA=18):
    L, z, Phi, P = lv.L, lv.z, lv.Phi, lv.P
    Aset = sorted({p for r in caps for p in lv.pf(r)})
    if len(Aset) > maxA:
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
    comp = [1] * NA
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
    ExtN = (BfullN - AV1 - Vp1) + (PifN - AVmu - Vpmu)
    SumN1 = BfullN - AV1 - Vp1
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
        inner = (lv.piN(rp) - fac * Gcache[ka]) - Phi * has[ka] - fin.get(rp, 0)
        Y += (Phi // lv.phi[rp]) * inner
    Big = -Phi * SumN1 - Y
    return dict(Ext=Fraction(Phi * ExtN, lv.QcN), Big=Fraction(Big, lv.QcN), nA=na)


# ========================================================= validación
def validate(ref):
    """Contra los valores del informe anterior (vía dirigida validada allí
    contra fuerza bruta): máximos de marco y capados."""
    head("Validación del evaluador nuevo contra el informe anterior (z <= 151)")
    bad = []
    for z, (exp_all, exp_L, exp_cap) in ref.items():
        fr = Frame(z)
        levels, s_of, cap, N, y = frame_levels_exact(z)
        vals = {}
        for L in levels:
            if math.log(L) / math.log(z) > (9.0 if z <= 71 else 2.5):
                continue
            vals[L] = fr.eval_level(L)["Bext"]
        mL = max(vals, key=vals.get)
        mc = max(float(vals[L]) for L in cap if L in vals)
        ok = (abs(float(vals[mL]) - exp_all) < 5e-5 and mL == exp_L and abs(mc - exp_cap) < 5e-5)
        if not ok:
            bad.append(z)
        note("z=%d: max marco %.4f en L=%d (esperado %.4f en L=%d); max capados %.4f "
             "(esperado %.4f)" % (z, float(vals[mL]), mL, exp_all, exp_L, mc, exp_cap))
    check("V.0", "el evaluador nuevo reproduce los máximos de marco y de capados "
          "del informe anterior", not bad, "discrepancias en z = %s" % (bad or "ninguna"))


# ============================================================== barrido
def sweep(zlist, budget_pairs=6_000_000):
    head("Barrido por marco: TODOS los niveles de la muestra de 60 (salvo los "
         "declarados por coste)")
    res = {}
    for z in zlist:
        t1 = time.time()
        fr = Frame(z)
        levels, s_of, cap, N, y = frame_levels_exact(z)
        lnz = fr.lnz
        rows = []
        skipped = []
        for L in levels:
            u = math.log(L) / lnz
            # estimación previa del coste: conductores por DFS si L/z > z^(3/2)
            if L // z >= fr.B:
                if L // z > 4_000_000:
                    skipped.append((L, u, None, None))     # ni siquiera se enumera
                    continue
                caps, gen = fr.conductors(L)
                est = sum(bisect_right(fr.vals, (L - 1) // c[0]) for c in caps)
                if est > budget_pairs:
                    skipped.append((L, u, len(caps), est))
                    continue
            ev = fr.eval_level(L)
            rows.append((L, u, ev))
        res[z] = dict(rows=rows, skipped=skipped, cap=cap, s_of=s_of, N=N, y=y,
                      t=time.time() - t1, fr=fr)
        mx = max(rows, key=lambda r: r[2]["Bext"])
        mc = max((r for r in rows if r[0] in cap), key=lambda r: r[2]["Bext"])
        mn = max(rows, key=lambda r: r[2]["NEG"])
        note("z=%d: %d primos s en [z, y=%d); niveles %d evaluados / %d de la muestra "
             "(%d omitidos por coste, u_L >= %s) en %.1fs | max B_ext/Q_c = %.4f en "
             "L=%d=floor(z^5/%d) (u_L=%.3f, |capa|=%d) | capados max %.4f (L=%d) | "
             "max NEG = %.4f (L=%d, u_L=%.3f, %d negativos)"
             % (z, N, y, len(rows), len(levels), len(skipped),
                ("%.2f" % min(s[1] for s in skipped)) if skipped else "-",
                time.time() - t1, float(mx[2]["Bext"]), mx[0], s_of[mx[0]], mx[1],
                mx[2]["ncap"], float(mc[2]["Bext"]), mc[0], float(mn[2]["NEG"]), mn[0],
                mn[1], mn[2]["nneg"]))
    return res


def decompose_max(res):
    head("Descomposición del nivel maximizante: conductores, delta/Pi, masa g "
         "y piezas extremos / grande / resto")
    out = {}
    for z, R in res.items():
        fr = R["fr"]
        L, u, ev = max(R["rows"], key=lambda r: r[2]["Bext"])
        Qc = Fraction(fr.QcN, fr.Phi ** 2)
        Mfull = Fraction(fr.MfullN, fr.MfullD)
        parts = []
        for e in ev["recs"]:
            contrib = Fraction(e["delta"] * e["w"], fr.QcN)
            gm = Fraction(1, math.prod(p - 2 for p in e["pf"])) / Mfull
            parts.append((contrib, e["r"], gm, Fraction(e["delta"], e["piN"])))
        parts.sort(reverse=True)
        tot = ev["Bext"]
        small = sum((p[0] for p in parts if p[1] <= 13), Fraction(0))
        prime = sum((p[0] for p in parts if is_prime_small(p[1])), Fraction(0))
        G = ev["G"]                 # sum_capa Pi/phi / Q_c = sum g / M_full
        mean = tot / G if G else Fraction(0)
        lv = TLev(z, L)
        caps = [e["r"] for e in ev["recs"]]
        ex = extremes_decomp(lv, caps)
        out[z] = dict(L=L, u=u, tot=tot, small=small, prime=prime, G=G, mean=mean,
                      parts=parts, ex=ex)
        note("z=%d L=%d (u_L=%.3f): B_ext=%.4f | r<=13: %.4f (%.0f %%) | primos: %.4f | "
             "sum_capa g/M_full=%.4f, media ponderada delta/Pi=%.4f | %s"
             % (z, L, u, float(tot), float(small), 100 * float(small / tot), float(prime),
                float(G), float(mean),
                ("ext %.4f, grande %.4f, resto %.4f" % (float(ex["Ext"]), float(ex["Big"]),
                                                        float(tot - ex["Ext"] - ex["Big"])))
                if ex else "extremos: |A| demasiado grande"))
        note("   conductores: " + "; ".join(
            "r=%d (aporte %.4f, g/M %.4f, delta/Pi %.4f)" % (p[1], float(p[0]), float(p[2]),
                                                           float(p[3])) for p in parts[:8]))
    return out


def is_prime_small(n):
    if n < 2:
        return False
    for p in _PR:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    return True


def capped_series(res):
    head("Serie de niveles capados (4 más cercanos a u_L = 2): máximo por z y ajuste")
    xs, ys = [], []
    for z, R in sorted(res.items()):
        cap = R["cap"]
        vals = [(L, u, ev) for (L, u, ev) in R["rows"] if L in cap]
        mx = max(vals, key=lambda r: r[2]["Bext"])
        xs.append(z)
        ys.append(float(mx[2]["Bext"]))
        fr = R["fr"]
        ex = None
        try:
            lv = TLev(z, mx[0])
            ex = extremes_decomp(lv, [e["r"] for e in mx[2]["recs"]])
        except MemoryError:
            ex = None
        note("z=%d: capados max B_ext/Q_c = %.4f en L=%d (u_L=%.3f) | todos: %s%s"
             % (z, ys[-1], mx[0], mx[1], ", ".join("%.4f" % float(v[2]["Bext"]) for v in vals),
                (" | ext %.4f grande %.4f resto %.4f" % (float(ex["Ext"]), float(ex["Big"]),
                 float(mx[2]["Bext"] - ex["Ext"] - ex["Big"]))) if ex else ""))
    return xs, ys


def fit(xs, ys, f):
    X = [f(x) for x in xs]
    n = len(X)
    mx = sum(X) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in X)
    sxy = sum((x - mx) * (y - my) for x, y in zip(X, ys))
    b = sxy / sxx
    a = my - b * mx
    ss = sum((y - a - b * x) ** 2 for x, y in zip(X, ys))
    st = sum((y - my) ** 2 for y in ys)
    return a, b, 1 - ss / st if st else 1.0


def neg_hunt(res, zs_high):
    head("PARTE 2 — (NEG-δ): caza de conductores con delta < 0")
    rows = []
    for z, R in sorted(res.items()):
        fr = R["fr"]
        for (L, u, ev) in R["rows"]:
            if ev["nneg"] == 0:
                continue
            rows.append((float(ev["NEG"]), z, L, u, ev))
    rows.sort(reverse=True)
    for (v, z, L, u, ev) in rows[:12]:
        fr = res[z]["fr"]
        negs = [e for e in ev["recs"] if e["delta"] < 0]
        negs.sort(key=lambda e: e["delta"] * e["w"])
        ex = negs[0]
        Phi = fr.Phi
        note("z=%d L=%d u_L=%.3f: NEG/Q_c = %.4f, %d negativos de %d | peor r=%d: delta=%.4f "
             "= E_Rem %.4f + M_near %.4f + M_far %.4f - P_near %.4f - P_far %.4f"
             % (z, L, u, v, ev["nneg"], ev["ncap"], ex["r"], ex["delta"] / Phi,
                ex["ERem"] / Phi, ex["Mn"] / Phi, ex["Mfar2"] / (2 * Phi),
                ex["Pn"] / Phi, ex["Pfar2"] / (2 * Phi)))
    # envolvente por z y por zona de u
    env = {}
    for (v, z, L, u, ev) in rows:
        zone = "u<2" if u < 2 else ("2<=u<2.5" if u < 2.5 else "u>=2.5")
        k = (z, zone)
        env[k] = max(env.get(k, 0.0), v)
    zs = sorted({k[0] for k in env})
    for z in zs:
        note("z=%d: max NEG/Q_c por zona: %s | conductores negativos (todos los niveles): %d"
             % (z, ", ".join("%s %.4f" % (zone, env[(z, zone)]) for zone in
                            ("u<2", "2<=u<2.5", "u>=2.5") if (z, zone) in env),
                sum(r[2]["nneg"] for r in res[z]["rows"])))
    return rows


def is_prime_mr(n):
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


def low_level_eval(z, L, P, sf, Pi_full_f, Qc_f):
    """Neto de capa en el nivel L (coma flotante; [M]). sf = libres de
    cuadrados < Y ordenados, (v, pf_desc, a)."""
    lnz = math.log(z)
    vals = [t[0] for t in sf]
    top = L // z
    k = bisect_right(vals, top)
    tot = 0.0
    prime_part = 0.0
    small_part = 0.0
    G = 0.0
    rows = []
    for j in range(1, k):
        r, pf, _a = sf[j]
        ur = math.log(L / r) / lnz
        if not (1.0 <= ur < 1.5) or lam_of(pf) >= L:
            continue
        Pi = Pi_full_f
        for p in pf:
            Pi *= (p - 1) / (p - 2)
        if Pi >= 0.5:
            continue
        rs = set(pf)
        q0 = next(p for p in P if p not in rs)
        if q0 ** 3 * r >= L:
            continue
        kk = bisect_right(vals, (L - 1) // r)
        S = 0.0
        terms = []
        for i in range(kk):
            v, dpf, a = sf[i]
            if rs.intersection(dpf):
                continue
            if lam_of(sorted(pf + dpf, reverse=True)) < L:
                terms.append(a)
        S = math.fsum(terms)
        phi = math.prod(p - 1 for p in pf)
        contrib = (S - Pi) / phi / Qc_f
        g = 1.0 / math.prod(p - 2 for p in pf)
        tot += contrib
        G += g
        if len(pf) == 1:
            prime_part += contrib
        if r <= 13:
            small_part += contrib
        rows.append((contrib, r, (S - Pi) / Pi, ur))
    return tot, prime_part, small_part, G, rows


def neg_far(zs, ulo=2.0, uhi=2.4, nlev=9):
    head("PARTE 2b — (NEG-δ) más allá de z = 1009: niveles de L_A con u_L in [%.1f, %.1f] "
         "(s primos propios, coma flotante [M])" % (ulo, uhi))
    for z in zs:
        t1 = time.time()
        P = perm_primes(z)
        Pi_full = math.prod(1 - 1 / (p - 1) for p in P)
        Qc = math.prod(1 - 1 / (p - 1) + 1 / (p - 1) ** 2 for p in P)
        D = z ** 5
        uM = min(uhi, math.log(6e6 * 5) / math.log(z))
        levels = []
        for i in range(nlev):
            u = ulo + (uM - ulo) * i / max(1, nlev - 1)
            t = int(z ** (5 - u))
            while not is_prime_mr(t):
                t += 1
            levels.append((D // t, t))
        Y = max(L // 5 for L, _ in levels) + 2
        sf = []
        stack = [(1, 0, 1, 1, ())]
        while stack:
            v, i, mu, ph, pf = stack.pop()
            sf.append((v, tuple(sorted(pf, reverse=True)), mu / ph))
            for k in range(i, len(P)):
                nv = v * P[k]
                if nv >= Y:
                    break
                stack.append((nv, k + 1, -mu, ph * (P[k] - 1), pf + (P[k],)))
        sf.sort()
        best = (0.0, None)
        for (L, s_) in levels:
            tot, prp, smp, G, rows = low_level_eval(z, L, P, sf, Pi_full, Qc)
            neg = sum(-c for (c, r, dp, ur) in rows if c < 0)
            nn = sum(1 for (c, r, dp, ur) in rows if c < 0)
            worst = min(rows, key=lambda t: t[0]) if rows else None
            if neg > best[0]:
                best = (neg, (L, s_, math.log(L) / math.log(z), nn, len(rows), worst, tot))
        neg, info = best
        if info:
            L, s_, u, nn, nc, worst, tot = info
            note("z=%d (%d niveles, u_L hasta %.2f, %.1fs): max sum delta^-/phi/Q_c = %.4f en "
                 "L=%d=floor(z^5/%d) (u_L=%.3f): %d negativos de %d; peor r=%d (aporte %.4f, "
                 "delta/Pi %.3f) | B_ext del nivel %.4f"
                 % (z, len(levels), uM, time.time() - t1, neg, L, s_, u, nn, nc, worst[1],
                    worst[0], worst[2], tot))
        else:
            note("z=%d: ningún conductor negativo en los niveles medidos" % z)


def far_scan(zs, nlev=10, umax=1.85):
    head("PARTE 1b — más allá de z = 1009: niveles bajos de L_A (u_L in [u_min, %.2f]) "
         "por primos s propios (Miller-Rabin), coma flotante [M]" % umax)
    out = {}
    for z in zs:
        t1 = time.time()
        P = perm_primes(z)
        Pi_full = math.prod(1 - 1 / (p - 1) for p in P)
        Qc = math.prod(1 - 1 / (p - 1) + 1 / (p - 1) ** 2 for p in P)
        Mfull = Qc / Pi_full
        y = int(z ** (10.0 / 3.0))
        D = z ** 5
        # nivel más bajo de L_A: s = mayor primo < y
        s = y - 1
        while not is_prime_mr(s):
            s -= 1
        levels = [(D // s, s)]
        umin = math.log(D // s) / math.log(z)
        # malla adaptativa: que la lista de d' (L/5) no pase de ~6e6
        uM = min(umax, math.log(6e6 * 5) / math.log(z))
        if z == 1009:
            levels.append((148650, D // 148650))      # nivel de la muestra (validación)
        for i in range(1, nlev):
            u = umin + (uM - umin) * i / (nlev - 1)
            t = int(z ** (5 - u))
            while not is_prime_mr(t):
                t += 1
            if t < y:
                levels.append((D // t, t))
        Lmax = max(L for L, _ in levels)
        Y = Lmax                    # d' <= L/r con r >= 5 (y r < L)
        Y = max(L // 5 for L, _ in levels) + 2
        sf = []
        stack = [(1, 0, 1, 1, ())]
        while stack:
            v, i, mu, ph, pf = stack.pop()
            sf.append((v, tuple(sorted(pf, reverse=True)), mu / ph))
            for k in range(i, len(P)):
                nv = v * P[k]
                if nv >= Y:
                    break
                stack.append((nv, k + 1, -mu, ph * (P[k] - 1), pf + (P[k],)))
        sf.sort()
        best = None
        prof = []
        for (L, s_) in levels:
            tot, prp, smp, G, rows = low_level_eval(z, L, P, sf, Pi_full, Qc)
            u = math.log(L) / math.log(z)
            prof.append((u, tot))
            if z == 1009 and L == 148650:
                check("V.1", "vía flotante = vía exacta en z=1009, L=148650 (nivel de la "
                      "muestra: 0,6323)", abs(tot - 0.6323) < 5e-5, "%.6f" % tot)
            if best is None or tot > best[0]:
                best = (tot, L, s_, u, prp, smp, G / Mfull, rows)
        tot, L, s_, u, prp, smp, Gm, rows = best
        rows.sort(reverse=True)
        out[z] = best
        note("z=%d (%d niveles bajos, |SF|=%d, %.1fs): max B_ext/Q_c = %.4f en L=%d=floor(z^5/%d) "
             "(u_L=%.3f) | primos %.4f, r<=13 %.4f (%.0f %%), compuestos %.4f | sum g/M = %.4f, "
             "media delta/Pi = %.4f | top: %s"
             % (z, len(levels), len(sf), time.time() - t1, tot, L, s_, u, prp, smp,
                100 * smp / tot if tot else 0, tot - prp, Gm, tot / Gm if Gm else 0,
                "; ".join("r=%d (%.4f, delta/Pi %.3f, u_r %.3f)" % (r[1], r[0], r[2], r[3])
                          for r in rows[:6])))
        note("   perfil (u_L, B_ext/Q_c): %s" % ", ".join("(%.3f, %.4f)" % pq for pq in sorted(prof)))
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) > 1 and sys.argv[1] == "negfar":
        neg_far([int(a) for a in sys.argv[2:]] or [1009, 1511, 2003])
        return
    if len(sys.argv) > 1 and sys.argv[1] == "far":
        zs = [int(a) for a in sys.argv[2:]] or [1009, 2003, 5003, 10007, 15601, 20011]
        far_scan(zs)
        return
    print("(EXT-NET) y (NEG-δ) a escala — Claude Code. Python %s" % sys.version.split()[0])
    zarg = [int(a) for a in sys.argv[1:]] or [151, 181, 211, 241, 271, 307, 353, 401, 457, 503]
    validate({53: (0.2656, 1756, 0.0867), 71: (0.3239, 1759, 0.0526),
              101: (0.3925, 2190, 0.0386), 151: (0.3895, 4281, 0.1346)})
    zlist = sorted(set([37, 53, 61, 71, 83, 101, 113, 127, 151] + zarg))
    res = sweep(zlist)
    dec = decompose_max(res)
    head("PARTE 1 — serie de máximos de marco y participación de conductores pequeños")
    xs = sorted(res)
    ys = [float(dec[z]["tot"]) for z in xs]
    for z in xs:
        d = dec[z]
        note("z=%d: max B_ext/Q_c=%.4f (u_L=%.3f) | cuota r<=13 = %.3f | sum g/M = %.4f | "
             "media delta/Pi = %.4f" % (z, float(d["tot"]), d["u"], float(d["small"] / d["tot"]),
                                        float(d["G"]), float(d["mean"])))
    big = [z for z in xs if z >= 101]
    for name, f in (("ln z", math.log), ("ln ln z", lambda x: math.log(math.log(x)))):
        a, b, r2 = fit(big, [float(dec[z]["tot"]) for z in big], f)
        note("ajuste max de marco (z >= 101) ~ a + b*%s: a=%.4f, b=%.4f, R^2=%.3f" % (name, a, b, r2))
    xc, yc = capped_series(res)
    bigc = [(x, y) for x, y in zip(xc, yc) if x >= 101]
    for name, f in (("ln z", math.log), ("z", float)):
        a, b, r2 = fit([x for x, y in bigc], [y for x, y in bigc], f)
        note("ajuste capados (z >= 101) ~ a + b*%s: a=%.4g, b=%.4g, R^2=%.3f" % (name, a, b, r2))
    neg_hunt(res, [])
    head("RESUMEN")
    for c in CHECKS:
        if not c[2]:
            print("  FAIL %s: %s | %s" % (c[0], c[1], c[3]))
    print("  %d/%d chequeos PASS | %.1f s" % (sum(1 for c in CHECKS if c[2]), len(CHECKS),
                                               time.time() - T0))


if __name__ == "__main__":
    main()
