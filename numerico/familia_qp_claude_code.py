#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
La ley de delta/Pi sobre la familia G = {q*p} (q pequeño fijo, p primo de
capa) — Claude Code, brazo verificador de la línea Goldbach.  Solo stdlib;
código propio.

Definiciones (docs 109/113/114/122a/128a): P = primos 5 <= p < z;
V^(r) = {d' ⊥ r : r d' en V+(L)}, Vhat^(r) = {d' ⊥ r : r lam(d') < L};
S, Shat sus sumas de a = mu/phi; Pi(r) = prod_{p ∤ r} (1 - 1/(p-1));
delta = S - Pi; Add = V \\ Vhat, Rem = Vhat \\ V, Out = el resto;
E_Add = sum_Add a, E_Rem = -sum_Rem a, M/P = masas |a| de Out por signo
(cerca: r d' < L; lejos: forma cerrada de Euler, doc 123b).
Identidades [T]:  delta = (Shat - Pi) + E_Add + E_Rem   (doc 113/114)
                  delta = E_Rem + M - P                 (doc 122a).
capa = {r visible, r > 1, u_r in [1, 3/2), Pi(r) < 1/2, Vhat^(r) != {1}}.

Niveles: L = floor(z^5/s) con s el primer primo >= z^(5-u) para una malla de
u_L (niveles legítimos de L_A; NO la muestra de 60 de la serie).
Modo exacto (z <= 2003): numeradores enteros sobre Phi = prod (p-1).
Modo flotante (z > 2003): math.fsum, validado contra el exacto en z = 2003.
Peso de cada conductor en el neto: g(r) = prod_{p|r} 1/(p-2) (doc 129a);
con submuestreo, pesos estratificados que conservan la masa g (chequeo W.g).
Uso:  python familia_qp_claude_code.py          (plan completo, ~20 min, ~2 GB)
      python familia_qp_claude_code.py rapido   (solo z <= 2003, ~15 s)
"""

import math
import sys
import time
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import compress

T0 = time.time()
CHECKS = []
WCHK = []                                        # masa g conservada por los pesos
QS = [(5,), (7,), (11,), (13,), (7, 5)]          # q (pf decreciente); 35 = 5*7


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
    bs = bytearray(b"\x01") * (n + 1)
    bs[0] = bs[1] = 0
    for i in range(2, math.isqrt(n) + 1):
        if bs[i]:
            bs[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return list(compress(range(n + 1), bs))


_PR = primes_upto(200000)


def perm_primes(z):
    return [p for p in _PR[:bisect_left(_PR, z)] if p > 3]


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


def level_grid(z, us):
    D = z ** 5
    y = int(z ** (10.0 / 3.0))
    out = []
    for u in us:
        t = int(z ** (5 - u))
        while not is_prime_mr(t):
            t += 1
        if z <= t < y:
            out.append((D // t, t))
    return out


class Ctx:
    """Libres de cuadrados d' < Y sobre P, con a = mu/phi exacto (entero
    sobre Phi) o flotante."""

    def __init__(self, z, Y, exact):
        self.z = z
        P = perm_primes(z)
        self.P = P
        self.exact = exact
        self.Phi = math.prod(p - 1 for p in P) if exact else None
        self.lnz = math.log(z)
        self.Pi_full = math.prod(1 - 1 / (p - 1) for p in P)
        self.B_full = math.prod(p / (p - 1) for p in P)
        sf = []
        stack = [(1, 0, 1, 1, ())]
        while stack:
            v, i, mu, ph, pf = stack.pop()
            sf.append((v, tuple(sorted(pf, reverse=True)), mu, ph))
            for k in range(i, len(P)):
                nv = v * P[k]
                if nv >= Y:
                    break
                stack.append((nv, k + 1, -mu, ph * (P[k] - 1), pf + (P[k],)))
        sf.sort()
        self.vals = [t[0] for t in sf]
        self.pf = [t[1] for t in sf]
        self.lam = [lam_of(t[1]) for t in sf]
        if exact:
            self.a = [t[2] * (self.Phi // t[3]) for t in sf]
        else:
            self.a = [t[2] / t[3] for t in sf]

    def Pi_of(self, rpf):
        if self.exact:
            num = math.prod(p - 2 for p in self.P)
            for p in rpf:
                num = num // (p - 2) * (p - 1)
            return num                       # sobre Phi
        v = self.Pi_full
        for p in rpf:
            v *= (p - 1) / (p - 2)
        return v

    def B_of(self, rpf):
        if self.exact:
            num = math.prod(self.P)
            for p in rpf:
                num = num // p * (p - 1)
            return num
        v = self.B_full
        for p in rpf:
            v *= (p - 1) / p
        return v

    def in_capa(self, rpf, L):
        r = math.prod(rpf)
        ur = math.log(L / r) / self.lnz
        if not (1.0 <= ur < 1.5) or lam_of(rpf) >= L:
            return False, ur
        Pi = self.Pi_of(rpf)
        half = (2 * Pi >= self.Phi) if self.exact else (Pi >= 0.5)
        if half:
            return False, ur
        rs = set(rpf)
        q0 = next(p for p in self.P if p not in rs)
        if q0 ** 3 * r >= L:
            return False, ur
        return True, ur

    def conductor(self, rpf, L):
        r = math.prod(rpf)
        rs = set(rpf)
        k = bisect_right(self.vals, (L - 1) // r)
        S = Sh = EA = Rem = Mn = Pn = Tl = Ul = 0
        nadd = nrem = nnear = 0
        exact = self.exact
        terms = {"S": [], "Sh": [], "EA": [], "Rem": [], "Mn": [], "Pn": [], "T": [], "U": []} \
            if not exact else None
        for j in range(k):
            dpf = self.pf[j]
            if rs.intersection(dpf):
                continue
            a = self.a[j]
            inhat = r * self.lam[j] < L
            inv = lam_of(sorted(rpf + dpf, reverse=True)) < L
            if exact:
                Tl += a
                Ul += abs(a)
                if inv:
                    S += a
                if inhat:
                    Sh += a
                if inv and not inhat:
                    EA += a
                    nadd += 1
                if inhat and not inv:
                    Rem += a
                    nrem += 1
                if not inv and not inhat:
                    nnear += 1
                    if a < 0:
                        Mn -= a
                    else:
                        Pn += a
            else:
                terms["T"].append(a)
                terms["U"].append(abs(a))
                if inv:
                    terms["S"].append(a)
                if inhat:
                    terms["Sh"].append(a)
                if inv and not inhat:
                    terms["EA"].append(a)
                    nadd += 1
                if inhat and not inv:
                    terms["Rem"].append(a)
                    nrem += 1
                if not inv and not inhat:
                    nnear += 1
                    if a < 0:
                        terms["Mn"].append(-a)
                    else:
                        terms["Pn"].append(a)
        if not exact:
            f = {k_: math.fsum(v) for k_, v in terms.items()}
            S, Sh, EA, Rem, Mn, Pn, Tl, Ul = (f["S"], f["Sh"], f["EA"], f["Rem"], f["Mn"],
                                             f["Pn"], f["T"], f["U"])
        Pi = self.Pi_of(rpf)
        B = self.B_of(rpf)
        delta = S - Pi
        ERem = -Rem
        Mfar = ((B - Ul) - (Pi - Tl)) / 2 if not exact else Fraction((B - Ul) - (Pi - Tl), 2)
        Pfar = ((B - Ul) + (Pi - Tl)) / 2 if not exact else Fraction((B - Ul) + (Pi - Tl), 2)
        out = dict(r=r, delta=delta, Pi=Pi, Sh=Sh, EA=EA, ERem=ERem, Mn=Mn, Pn=Pn,
                   Mfar=Mfar, Pfar=Pfar, nadd=nadd, nrem=nrem, nnear=nnear, npairs=k)
        if exact:
            out["id1"] = (delta == (Sh - Pi) + EA + ERem)
            out["id2"] = (2 * delta == 2 * ERem + 2 * (Mn - Pn) + 2 * (Mfar - Pfar))
            Fr = lambda x: Fraction(x) / Pi if Pi else Fraction(0)
            out["rat"] = {k_: float(Fr(v)) for k_, v in (("dP", delta), ("mod", Sh - Pi),
                                                       ("EA", EA), ("ER", ERem),
                                                       ("Mn", Mn), ("Mf", Mfar),
                                                       ("Pn", Pn), ("Pf", Pfar))}
        else:
            out["id1"] = abs(delta - ((Sh - Pi) + EA + ERem)) < 1e-10
            out["id2"] = abs(delta - (ERem + Mn + Mfar - Pn - Pfar)) < 1e-9
            out["rat"] = {k_: v / Pi for k_, v in (("dP", delta), ("mod", Sh - Pi), ("EA", EA),
                                                 ("ER", ERem), ("Mn", Mn), ("Mf", Mfar),
                                                 ("Pn", Pn), ("Pf", Pfar))}
        return out


def family_scan(z, us, exact, max_per=None):
    """Para cada nivel de la malla y cada q: todos los p primos (p > max q)
    con q p en capa (generados / en capa / evaluados), y también los
    conductores primos de capa del mismo nivel (comparación)."""
    lv = level_grid(z, us)
    lnz = math.log(z)
    Y = 2
    plan = []
    P = perm_primes(z)
    for (L, s) in lv:
        for qpf in QS:
            q = math.prod(qpf)
            gen = []
            for p in P:
                if p <= max(qpf):
                    continue
                r = q * p
                if r * z > L:
                    break
                ur = math.log(L / r) / lnz
                if 1.0 <= ur < 1.5:
                    gen.append(p)
            plan.append((L, s, qpf, gen))
        Y = max(Y, int(z ** 1.5) + 2)
    ctx = Ctx(z, min(Y, max(L for L, _ in lv) // 5 + 2), exact)
    rows = []
    stats = []
    for (L, s, qpf, gen) in plan:
        incapa = []
        for p in gen:
            rpf = tuple(sorted(qpf + (p,), reverse=True))
            ok, ur = ctx.in_capa(rpf, L)
            if ok:
                incapa.append((p, rpf, ur))
        idx = list(range(len(incapa)))
        if max_per and len(incapa) > max_per:
            idx = sorted({round(i * (len(incapa) - 1) / (max_per - 1)) for i in range(max_per)})
        gs = [gfun(x[1]) for x in incapa]
        wts = strat_w(gs, idx)
        WCHK.append(abs(math.fsum(wts) - math.fsum(gs)))
        for (i, w) in zip(idx, wts):
            (p, rpf, ur) = incapa[i]
            c = ctx.conductor(rpf, L)
            rows.append(dict(z=z, L=L, s=s, uL=math.log(L) / lnz, q=math.prod(qpf), p=p,
                             ur=ur, xp=math.log(p) / lnz, g=gfun(rpf), w=w, **c))
        stats.append((L, math.prod(qpf), len(gen), len(incapa), len(idx)))
    # conductores primos de capa del mismo nivel (curva de referencia)
    prow = []
    for (L, s) in lv:
        cand = []
        for p in P:
            if p * z > L:
                break
            ok, ur = ctx.in_capa((p,), L)
            if ok:
                cand.append((p, ur))
        idx = list(range(len(cand)))
        if max_per and len(cand) > max_per:
            idx = sorted({round(i * (len(cand) - 1) / (max_per - 1)) for i in range(max_per)})
        wts = strat_w([gfun((p,)) for p, _ in cand], idx)
        for (i, w) in zip(idx, wts):
            (p, ur) = cand[i]
            c = ctx.conductor((p,), L)
            prow.append(dict(z=z, L=L, uL=math.log(L) / lnz, q=1, p=p, ur=ur, g=gfun((p,)),
                             w=w, **c))
    return rows, prow, stats, lv, ctx


def fiber_check(ctx, rpf, L):
    """Contraste exacto con el doc 133 (agrupación de M - P por primo mayor q1
    de d' = q1 d'').  Lectura en la que (‡) del doc es exacta: la fibra de q1
    es {d'' : q1 d'' en Out(r)} (cerca y lejos).  Devuelve:
      full_all = suma_{q1 en P, q1 ∤ r} T_full(q1; r)/(q1-1)   (debe ser 1 - Pi)
      full_ne  = lo mismo sobre las fibras no vacías
      errA     = suma_{q1} Err(q1)/(q1-1), Err(q1) = suma_{q1 d'' en V ∪ Vhat} mu/phi
      q1min    = primer q1 con fibra no vacía
      ok_empty = en cada fibra vacía, T_full(q1; r) = Err(q1) exacto (§2 del doc)."""
    r = math.prod(rpf)
    rs = set(rpf)
    Pn = [p for p in ctx.P if p not in rs]
    k = bisect_right(ctx.vals, (L - 1) // r)
    cnt = {}
    err = {}                       # q1 -> suma de -a(d') (unidades 1/Phi) = Err(q1)/(q1-1)·Phi
    for j in range(1, k):
        dpf = ctx.pf[j]
        if rs.intersection(dpf):
            continue
        inhat = r * ctx.lam[j] < L
        inv = lam_of(sorted(rpf + dpf, reverse=True)) < L
        if inv or inhat:
            q1 = dpf[0]
            cnt[q1] = cnt.get(q1, 0) + 1
            err[q1] = err.get(q1, 0) - ctx.a[j]
    Phi = ctx.Phi
    T = Fraction(1)
    full_all = full_ne = Fraction(0)
    errA = errA_ne = Fraction(0)
    q1min = None
    Tstar = None
    gap = False                                    # fibra vacía después de la primera no vacía
    ok_empty = True
    for idx, q1 in enumerate(Pn):
        term = T / (q1 - 1)
        e = Fraction(err.get(q1, 0), Phi)          # = Err(q1)/(q1-1)
        full_all += term
        errA += e
        if cnt.get(q1, 0) == 2 ** idx:             # fibra vacía: todo d'' cae en V ∪ Vhat
            ok_empty = ok_empty and (term == e)
            if q1min is not None:
                gap = True
        else:
            full_ne += term
            errA_ne += e
            if q1min is None:
                q1min, Tstar = q1, T
        T *= Fraction(q1 - 2, q1 - 1)
    return dict(full_all=full_all, full_ne=full_ne, errA=errA, errA_ne=errA_ne, q1min=q1min,
                ok_empty=ok_empty, Pi=T, gap=gap,
                ok_star=(not gap) and full_ne == Tstar - T)


def gfun(rpf):
    """g(r) = prod_{p | r} 1/(p - 2): el peso de r en B_ext/Q_c (doc 129a)."""
    return 1.0 / math.prod(p - 2 for p in rpf)


def strat_w(gs, idx):
    """Pesos estratificados: cada miembro de la lista completa (g en gs) se
    asigna al evaluado más cercano en índice; sin submuestreo, w = g exacto."""
    w = [0.0] * len(idx)
    j = 0
    for i, gi in enumerate(gs):
        while j + 1 < len(idx) and abs(idx[j + 1] - i) < abs(idx[j] - i):
            j += 1
        w[j] += gi
    return w


def bins_of(rows, edges):
    out = {}
    for r in rows:
        for (a, b) in edges:
            if a <= r["ur"] < b:
                out.setdefault((r["q"], (a, b)), []).append(r)
    return out


def fit2(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    if sxx == 0:
        return my, 0.0, 0.0
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    ss = sum((y - a - b * x) ** 2 for x, y in zip(xs, ys))
    st = sum((y - my) ** 2 for y in ys)
    return a, b, (1 - ss / st) if st else 1.0


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    print("Ley de delta/Pi sobre G = {q p} — Claude Code. Python %s" % sys.version.split()[0])
    us = [1.70, 1.80, 1.90, 2.00, 2.10, 2.20]
    plan = [(211, True, None), (503, True, None), (1009, True, None), (2003, True, None),
            (2003, False, None), (5003, False, 40), (10007, False, 25), (20011, False, 14),
            (50021, False, 14), (100003, False, 10)]
    if "rapido" in sys.argv[1:]:                  # prueba corta: solo z <= 2003
        plan = plan[:5]
    QPF = {math.prod(t): t for t in QS}
    FC = []
    allrows = []
    allp = []
    for (z, exact, mx) in plan:
        t1 = time.time()
        rows, prow, stats, lv, ctx = family_scan(z, us, exact, mx)
        bad1 = sum(1 for r in rows + prow if not r["id1"])
        bad2 = sum(1 for r in rows + prow if not r["id2"])
        gen = sum(s[2] for s in stats)
        inc = sum(s[3] for s in stats)
        ev = sum(s[4] for s in stats)
        note("z=%d (%s): %d niveles %s | familia: generados %d, en capa %d, evaluados %d "
             "(%s) | primos de capa evaluados %d | identidades fallidas %d / %d | %.1fs"
             % (z, "exacto" if exact else "flotante", len(lv),
                ["%.3f" % (math.log(L) / math.log(z)) for L, _ in lv], gen, inc, ev,
                "todos" if not mx else "<= %d por (nivel, q), equiespaciados en p" % mx,
                len(prow), bad1, bad2, time.time() - t1))
        for r in rows:
            r["exact"] = exact
        for r in prow:
            r["exact"] = exact
        if exact:
            for r in rows:
                rpf = tuple(sorted(QPF[r["q"]] + (r["p"],), reverse=True))
                fc = fiber_check(ctx, rpf, r["L"])
                Pi = Fraction(r["Pi"], ctx.Phi)
                d = Fraction(r["delta"], ctx.Phi)
                er = Fraction(r["ERem"], ctx.Phi)
                FC.append(dict(z=z, q=r["q"], p=r["p"], ur=r["ur"], uL=r["uL"],
                               id_full=(fc["full_all"] == 1 - Pi and fc["Pi"] == Pi),
                               id_delta=(d == er + fc["full_all"] - fc["errA"]
                                         and d == er + fc["full_ne"] - fc["errA_ne"]),
                               ok_empty=fc["ok_empty"], q1min=fc["q1min"], ok_star=fc["ok_star"],
                               fne=float(fc["full_ne"] / Pi), fall=float(fc["full_all"] / Pi),
                               ene=float(fc["errA_ne"] / Pi), er=float(er / Pi),
                               far=r["rat"]["Mf"] - r["rat"]["Pf"]))
            check("I.%d" % z, "identidades delta = (Shat-Pi)+E_Add+E_Rem = E_Rem+M-P "
                  "exactas (Fraction) en z=%d" % z, bad1 == 0 and bad2 == 0,
                  "%d conductores" % (len(rows) + len(prow)))
        allrows += rows
        allp += prow
    # validación flotante contra exacto (z = 2003, mismos conductores)
    ex = {(r["L"], r["q"], r["p"]): r["rat"]["dP"] for r in allrows if r["z"] == 2003 and r["exact"]}
    fl = {(r["L"], r["q"], r["p"]): r["rat"]["dP"] for r in allrows if r["z"] == 2003 and not r["exact"]}
    common = set(ex) & set(fl)
    err = max(abs(ex[k] - fl[k]) for k in common) if common else 1.0
    check("V.fl", "vía flotante = vía exacta en z=2003 (delta/Pi, mismos conductores)",
          err < 1e-9, "%d conductores, error máx %.1e" % (len(common), err))
    check("W.g", "pesos estratificados conservan la masa g de G_q ∩ capa en cada (nivel, q)",
          max(WCHK) < 1e-12, "%d (nivel, q), desvío máx %.1e" % (len(WCHK), max(WCHK)))
    rows = [r for r in allrows if not (r["z"] == 2003 and not r["exact"])]
    prows = [r for r in allp if not (r["z"] == 2003 and not r["exact"])]
    zs = sorted({r["z"] for r in rows})

    head("1. delta/Pi por q: perfil en p (nivel u_L ~ 2,00) en el z mayor de cada modo")
    for z in (2003, 20011):
        sub = [r for r in rows if r["z"] == z and abs(r["uL"] - 2.0) < 0.02]
        for q in sorted({r["q"] for r in sub}):
            s2 = sorted((r for r in sub if r["q"] == q), key=lambda r: r["p"])
            note("z=%d u_L=%.3f q=%d (%d p): %s" % (
                z, s2[0]["uL"] if s2 else 0, q, len(s2),
                "; ".join("p=%d u_r=%.3f d/Pi=%.3f" % (r["p"], r["ur"], r["rat"]["dP"])
                          for r in s2[::max(1, len(s2) // 8)])))

    head("2. Convergencia en z a u_r fijo: media de delta/Pi por ventana de u_r")
    edges = [(1.0, 1.1), (1.1, 1.2), (1.2, 1.3), (1.3, 1.4), (1.4, 1.5)]
    B = bins_of(rows + prows, edges)
    table = {}
    for (q, e), lst in sorted(B.items()):
        byz = {}
        for r in lst:
            byz.setdefault(r["z"], []).append(r)
        line = []
        for z in zs:
            if z in byz:
                sub = byz[z]
                v = sum(r["rat"]["dP"] for r in sub) / len(sub)
                ilp = sum(1 / math.log(r["p"]) for r in sub) / len(sub)
                table[(q, e, z)] = (v, len(sub), ilp)
                line.append("z=%d: %.3f (n=%d)" % (z, v, len(sub)))
        note("q=%s u_r in [%.1f,%.1f): %s" % ("primo" if q == 1 else q, e[0], e[1], "; ".join(line)))

    head("3. Ajustes por (q, ventana): media(z) ~ a + b/ln z, ~ a + b/ln ln z, ~ a + b/ln p")
    fits = {}
    for q in sorted({k[0] for k in table}):
        for e in edges:
            pts = [(z, table[(q, e, z)][0], table[(q, e, z)][2]) for z in zs
                   if (q, e, z) in table and table[(q, e, z)][1] >= 2]
            if len(pts) < 4:
                continue
            ys = [v for _, v, _ in pts]
            a1, b1, r1 = fit2([1 / math.log(z) for z, _, _ in pts], ys)
            a2, b2, r2 = fit2([1 / math.log(math.log(z)) for z, _, _ in pts], ys)
            a3, b3, r3 = fit2([ilp for _, _, ilp in pts], ys)
            fits[(q, e)] = (a1, r1, a2, r2, a3, r3, pts)
            note("q=%s u_r in [%.1f,%.1f): 1/ln z -> límite %.3f (R^2 %.3f); 1/lnln z -> "
                 "límite %.3f (R^2 %.3f); 1/ln p -> límite %.3f (R^2 %.3f); serie %s"
                 % ("primo" if q == 1 else q, e[0], e[1], a1, r1, a2, r2, a3, r3,
                    ", ".join("%.3f" % v for v in ys)))
    # estabilidad: el mismo ajuste sin el z mayor (si el límite salta, no hay límite medido)
    jumps = []
    for (q, e), (a1, r1, a2, r2, a3, r3, pts) in sorted(fits.items()):
        if len(pts) < 5:
            continue
        sub = pts[:-1]
        b1 = fit2([1 / math.log(z) for z, _, _ in sub], [v for _, v, _ in sub])[0]
        jumps.append(abs(a1 - b1))
        note("q=%s u_r in [%.1f,%.1f): límite 1/ln z con todos %.3f, sin z=%d %.3f (salto %.3f)"
             % ("primo" if q == 1 else q, e[0], e[1], a1, pts[-1][0], b1, abs(a1 - b1)))
    if jumps:
        jumps.sort()
        note("salto del límite al quitar el z mayor: mediana %.3f, máx %.3f (sobre %d ajustes)"
             % (jumps[len(jumps) // 2], jumps[-1], len(jumps)))

    head("4. Universalidad: delta/Pi(q p) frente a delta/Pi(p') primo con el mismo u_r")
    for z in zs:
        for q in (5, 7, 11, 13, 35):
            diffs = []
            for r in rows:
                if r["z"] != z or r["q"] != q:
                    continue
                cands = [pr for pr in prows if pr["z"] == z and pr["L"] == r["L"]]
                if not cands:
                    continue
                best = min(cands, key=lambda pr: abs(pr["ur"] - r["ur"]))
                if abs(best["ur"] - r["ur"]) < 0.03:
                    A, Bq = r["rat"], best["rat"]
                    diffs.append((A["dP"] - Bq["dP"], A["ER"] - Bq["ER"],
                                  (A["Mn"] - A["Pn"]) - (Bq["Mn"] - Bq["Pn"]),
                                  (A["Mf"] - A["Pf"]) - (Bq["Mf"] - Bq["Pf"])))
            if diffs:
                med = lambda k: sorted(d[k] for d in diffs)[len(diffs) // 2]
                d0 = sorted(d[0] for d in diffs)
                note("z=%d q=%d: %d pares (|du_r|<0,03): mediana de [d/Pi(qp) - d/Pi(p')] = %.3f, "
                     "rango [%.3f, %.3f] | medianas de la diferencia por pieza: E_Rem %+.3f, "
                     "Near %+.3f, Far %+.3f"
                     % (z, q, len(diffs), med(0), d0[0], d0[-1], med(1), med(2), med(3)))

    head("5. Descomposición (medias por q y z, sobre toda la familia evaluada)")
    for q in (5, 7, 11, 13, 35):
        for z in zs:
            sub = [r for r in rows if r["z"] == z and r["q"] == q]
            if not sub:
                continue
            m = lambda k: sum(r["rat"][k] for r in sub) / len(sub)
            fa = sum(1 for r in sub if r["nadd"] > 0) / len(sub)
            fr = sum(1 for r in sub if r["nrem"] > 0) / len(sub)
            note("q=%d z=%d (n=%d): d/Pi=%.3f = modelo (Shat-Pi)/Pi %.3f + E_Add/Pi %.3f + "
                 "E_Rem/Pi %.3f | = E_Rem %.3f + M/Pi (%.2f + %.2f) - P/Pi (%.2f + %.2f) | "
                 "con Add: %.0f %%, con Rem: %.0f %%"
                 % (q, z, len(sub), m("dP"), m("mod"), m("EA"), m("ER"), m("ER"), m("Mn"),
                    m("Mf"), m("Pn"), m("Pf"), 100 * fa, 100 * fr))

    head("6. Qué pieza sostiene delta/Pi cuando p crece: descomposición a u_r fijo")
    note("delta/Pi = E_Rem/Pi + Near/Pi + Far/Pi, con Near = M_near - P_near = -suma_Near a "
         "y Far = M_far - P_far = T_< - Pi (forma cerrada);  [mod = (Shat-Pi)/Pi, Add = E_Add/Pi]")
    for (q, e), lst in sorted(B.items()):
        byz = {}
        for r in lst:
            byz.setdefault(r["z"], []).append(r)
        parts = []
        for z in zs:
            if z not in byz:
                continue
            sub = byz[z]
            m = lambda k: sum(r["rat"][k] for r in sub) / len(sub)
            parts.append("z=%d: %.3f = %.3f %+.3f %+.3f [mod %.2f, Add %.2f]"
                         % (z, m("dP"), m("ER"), m("Mn") - m("Pn"), m("Mf") - m("Pf"),
                            m("mod"), m("EA")))
        note("q=%s u_r in [%.1f,%.1f): %s" % ("primo" if q == 1 else q, e[0], e[1],
                                              "; ".join(parts)))

    head("7. Lo que entra en el neto: media g-ponderada de delta/Pi sobre G_q ∩ capa, por nivel")
    note("g(r) = prod 1/(p-2); B_ext/Q_c = suma_capa (delta/Pi) g / M_full (doc 129a).  Con "
         "submuestreo, pesos estratificados (cada p de capa cuenta en el evaluado más cercano): "
         "estimación [M]; sin submuestreo, exacto en la familia")
    for q in (5, 7, 11, 13, 35, 1):
        for z in zs:
            sub = [r for r in rows + prows if r["z"] == z and r["q"] == q]
            if not sub:
                continue
            per = []
            for L in sorted({r["L"] for r in sub}):
                s2 = [r for r in sub if r["L"] == L]
                G = sum(r["w"] for r in s2)
                N = sum(r["w"] * r["rat"]["dP"] for r in s2)
                per.append((L, G, N, N / G if G else 0.0))
            mg = sum(x[3] for x in per) / len(per)
            note("q=%s z=%d: g-media de delta/Pi por nivel %s | media %.3f | masa g por nivel "
                 "%.4f..%.4f | suma g*delta/Pi por nivel %.5f..%.5f"
                 % ("primo" if q == 1 else q, z,
                    "[" + ", ".join("u_L %.2f: %.3f" % (math.log(x[0]) / math.log(z), x[3])
                                    for x in per) + "]", mg,
                    min(x[1] for x in per), max(x[1] for x in per),
                    min(x[2] for x in per), max(x[2] for x in per)))
    head("8. Contraste con el doc 133 (agrupación de M - P por primo mayor q1), exacto")
    note("Lectura en la que (‡) del doc 133 es exacta: fibra de q1 = {d'' : q1 d'' en Out(r)} "
         "(cerca y lejos); Err(q1) = suma de mu/phi sobre los d'' con q1 d'' en V ∪ Vhat")
    ok1 = all(f["id_full"] for f in FC)
    ok2 = all(f["id_delta"] for f in FC)
    ok3 = all(f["ok_empty"] for f in FC)
    check("F.tel", "telescopía: suma_{q1 ∤ r} T_full(q1; r)/(q1-1) = 1 - Pi(r) exacto (Fraction)",
          ok1, "%d conductores q p, z <= 2003" % len(FC))
    check("F.id", "delta = E_Rem + suma_q1 [T_full - Err](q1)/(q1-1) exacto (todas las fibras y "
          "solo las no vacías); fibra vacía => T_full = Err exacto", ok2 and ok3,
          "%d conductores" % len(FC))
    nstar = sum(1 for f in FC if f["ok_star"])
    note("fibras no vacías desde q1* sin huecos, y entonces suma de fibras completas no vacías = "
         "T_full(q1*; r) - Pi(r) exacto: %d / %d conductores" % (nstar, len(FC)))
    for z in sorted({f["z"] for f in FC}):
        for q in (5, 7, 11, 13, 35):
            s = [f for f in FC if f["z"] == z and f["q"] == q]
            if not s:
                continue
            fn = sorted(f["fne"] for f in s)
            ea = sorted(f["ene"] for f in s)
            qm = sorted(f["q1min"] for f in s)
            far = sorted(abs(f["far"]) for f in s)
            note("q=%d z=%d (n=%d): fibras completas no vacías / Pi: mín %.3f, mediana %.3f, máx %.3f "
                 "| suma Err/(q1-1) no vacías / Pi: mediana %.3f | primer q1 con fibra no vacía: %d..%d | "
                 "|Far|/Pi (lo que omite (‡) con fibra solo cercana): mediana %.3f, máx %.3f"
                 % (q, z, len(s), fn[0], fn[len(fn) // 2], fn[-1], ea[len(ea) // 2], qm[0],
                    qm[-1], far[len(far) // 2], far[-1]))
    head("RESUMEN")
    for c in CHECKS:
        if not c[2]:
            print("  FAIL %s: %s | %s" % (c[0], c[1], c[3]))
    print("  %d/%d chequeos PASS | %.1f s" % (sum(1 for c in CHECKS if c[2]), len(CHECKS),
                                               time.time() - T0))


if __name__ == "__main__":
    main()
