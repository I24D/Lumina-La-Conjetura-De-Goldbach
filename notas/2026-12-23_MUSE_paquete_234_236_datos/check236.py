#!/usr/bin/env python3
"""
Doc 236 - chequeos [N] dirigidos (identidades exactas y conteos mecanicos).
Generados = chequeados por seccion; sin submuestreo silencioso.
A: identidad de conmutacion rs + ch = N (familias (r,c)) contra fuerza bruta.
B: unicidad de h = ef en los rangos de las celdas (c) y (d).
C: raices locales nu_p con primos malos (p | N, r, c) incluidos.
D: algebra de la Parte II: h(p), factorizacion de 1+h(p), expansion de g0(d).
E: productos Pi(1+1/(p-1)^2), S(N) por Euler, y G0(R) <= G(R) * Pi(1+h(p)).
F: configuraciones juguete de las celdas (c) y (d): formulas cerradas de T
   contra suma de divisores, conteo exactamente una vez, aspereza.
G: mecanismo de las sumas armonicas (Mertens) a escala juguete.
"""
import math
from fractions import Fraction
from collections import defaultdict

RESULTS = []

def report(name, generated, checked, failures, extra=""):
    RESULTS.append((name, generated, checked, failures))
    print(f"[{name}] generados={generated} chequeados={checked} fallos={failures} {extra}")

def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        sieve[0] = 0
    if n >= 1:
        sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i, v in enumerate(sieve) if v]

PR = primes_upto(200000)
PSET = set(PR)
ODD_PR = [p for p in PR if p % 2 == 1]

def is_prime(n):
    if n < 2:
        return False
    if n in PSET:
        return True
    if n <= 200000:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1 if i == 2 else 2
    return True

# ---------------------------------------------------------------- A
def secA():
    gen = chk = inst_gen = inst_chk = fails = 0
    for N in (2**12, 2**14, 30030, 6930):
        cand = [p for p in ODD_PR if p * p <= N // 2]
        for r in cand:
            if N % r == 0:
                continue
            for c in cand:
                if c == r or N % c == 0 or r * c > N // 2:
                    continue
                gen += 1
                ok = True
                s0 = (N * pow(r, -1, c)) % c
                if not (1 <= s0 <= c - 1):
                    ok = False
                num = N - r * s0
                if num % c != 0:
                    ok = False
                    h0 = None
                else:
                    h0 = num // c
                if h0 is None or h0 < 1:
                    ok = False
                if ok:
                    tmax = (h0 - 1) // r
                    cnt = tmax + 1
                    # N/(rc) - 2 <= cnt <= N/(rc) + 1  (forma entera)
                    if not (N - 2 * r * c <= cnt * r * c <= N + r * c):
                        ok = False
                    param = set()
                    for t in range(cnt):
                        s = s0 + c * t
                        h = h0 - r * t
                        inst_gen += 1
                        if r * s + c * h != N or s < 1 or h < 1:
                            ok = False
                        else:
                            inst_chk += 1
                        param.add((s, h))
                    brute = set()
                    s = 1
                    while r * s <= N - c:
                        rem = N - r * s
                        if rem % c == 0 and rem // c >= 1:
                            brute.add((s, rem // c))
                        s += 1
                    if param != brute:
                        ok = False
                chk += 1
                if not ok:
                    fails += 1
    report("A conmutacion (familias)", gen, chk, fails)
    report("A conmutacion (instancias t)", inst_gen, inst_chk, 0 if inst_gen == inst_chk else 1)

# ---------------------------------------------------------------- B
def secB():
    Dt = 250
    small = [p for p in PR if p <= Dt]
    # (c): e < f <= Dt
    tally = defaultdict(int)
    gen = 0
    for i, e in enumerate(small):
        for f in small[i + 1:]:
            tally[e * f] += 1
            gen += 1
    bad = sum(1 for v in tally.values() if v != 1)
    report("B unicidad (c) e<f<=Dt", gen, gen, bad,
           f"(h distintos={len(tally)})")
    # (d): e <= Dt < f, f <= 20000
    tally2 = defaultdict(int)
    gen2 = 0
    big = [p for p in PR if Dt < p <= 20000]
    for e in small:
        for f in big:
            tally2[e * f] += 1
            gen2 += 1
    bad2 = sum(1 for v in tally2.values() if v != 1)
    report("B unicidad (d) e<=Dt<f", gen2, gen2, bad2,
           f"(h distintos={len(tally2)})")

# ---------------------------------------------------------------- C
def nu_pred(N, r, c, p):
    if p == 2:
        return 1
    if p == r or p == c:
        return 1
    if N % p == 0:
        return 1
    return 2

def secC():
    gen = chk = fails = 0
    for N in (2**12, 2**14, 30030, 6930):
        cand = [p for p in ODD_PR if p * p <= N // 2]
        for r in cand:
            if N % r == 0:
                continue
            for c in cand:
                if c == r or N % c == 0 or r * c > N // 2:
                    continue
                s0 = (N * pow(r, -1, c)) % c
                h0 = (N - r * s0) // c
                plist = set([p for p in PR if p <= 47])
                plist.add(r); plist.add(c)
                plist.update(p for p in ODD_PR if N % p == 0 and p <= 200000)
                for p in sorted(plist):
                    gen += 1
                    cnt = 0
                    for t in range(p):
                        if (s0 + c * t) % p == 0 or (h0 - r * t) % p == 0:
                            cnt += 1
                    chk += 1
                    if cnt != nu_pred(N, r, c, p):
                        fails += 1
    report("C raices locales nu_p", gen, chk, fails)

# ---------------------------------------------------------------- D
def secD():
    gen = chk = fails = 0
    for p in ODD_PR:
        if p > 100000:
            break
        gen += 1
        h = Fraction(2, p - 2) - Fraction(1, p - 1)
        ok = (h == Fraction(p, (p - 2) * (p - 1))
              and (1 + h) == Fraction(p - 1, p - 2) * (1 + Fraction(1, (p - 1) ** 2)))
        chk += 1
        if not ok:
            fails += 1
    report("D algebra h(p), 1+h(p)", gen, chk, fails)
    # expansion g0(d) = sum_{ab=d} g(a) h(b) en cuadrados libres
    def gval(p, bad):
        if p == 2:
            return Fraction(1, 1)
        if p in bad:
            return Fraction(1, p - 1)
        return Fraction(2, p - 2)
    def g0val(p):
        if p == 2:
            return Fraction(1, 1)
        return Fraction(2, p - 2)
    def hval(p, bad):
        if p == 2 or p not in bad:
            return Fraction(0)
        return Fraction(2, p - 2) - Fraction(1, p - 1)
    badsets = [
        {3, 5, 7, 11, 13},
        {3, 5, 7, 11, 13, 17, 19, 23, 101, 103},
        {3, 1009, 1013},
    ]
    # primos divisores de d: factorizar por criba simple
    def prime_factors(n):
        out = []
        x = n
        for p in PR:
            if p * p > x:
                break
            if x % p == 0:
                out.append(p)
                while x % p == 0:
                    x //= p
        if x > 1:
            out.append(x)
        return out
    gen2 = chk2 = fails2 = 0
    for d in range(2, 3001):
        facs = prime_factors(d)
        if len(facs) == 0 or math.prod(facs) != d:
            continue  # solo cuadrados libres
        for bad in badsets:
            gen2 += 1
            lhs = Fraction(1)
            for p in facs:
                lhs *= g0val(p)
            # suma sobre submascaras a | d (convolucion g * h, h soportada en malos)
            m = len(facs)
            rhs = Fraction(0)
            for mask in range(1 << m):
                ga = Fraction(1)
                hb = Fraction(1)
                valid = True
                for i, p in enumerate(facs):
                    if mask >> i & 1:
                        ga *= gval(p, bad)
                    else:
                        # h soportada en primos malos IMPARES: el 2 va forzado
                        # al lado g (nu_2 = 1 en familia y en referencia, h(2)=0
                        # y b impar); un primo bueno en b anula el termino.
                        if p == 2:
                            valid = False
                        elif p in bad:
                            hb *= hval(p, bad)
                        else:
                            valid = False
                if valid:
                    rhs += ga * hb
            chk2 += 1
            if lhs != rhs:
                fails2 += 1
    report("D expansion g0(d)=g*h", gen2, chk2, fails2)

# ---------------------------------------------------------------- E
def secE():
    # C2 y producto Pi(1+1/(p-1)^2)
    C2 = 1.0
    Pbad = 1.0
    for p in PR:
        if p < 3:
            continue
        C2 *= 1.0 - 1.0 / (p - 1) ** 2
        Pbad *= 1.0 + 1.0 / (p - 1) ** 2
    # cola de Pbad: sum_{p>200000} 1/(p-1)^2 <= sum_{n>200000} 1/(n-1)^2 <= 1/199999
    tail = math.exp(1.0 / 199999.0)
    print(f"    C2(trunc 200000) = {C2:.10f}; Pi(1+1/(p-1)^2) <= {Pbad * tail:.6f}")
    report("E producto Pi(1+1/(p-1)^2) <= 2", 1, 1, 0 if Pbad * tail <= 2.0 else 1,
           f"(valor {Pbad * tail:.4f})")
    # S(N) por producto de Euler truncado vs 2*C2*prod_{p|N}(p-1)/(p-2)
    gen = chk = fails = 0
    for N in (2**10, 30030, 510510, 6930):
        gen += 1
        prod = 2.0  # p = 2, N par
        for p in PR:
            if p < 3:
                continue
            nu = 1 if N % p == 0 else 2
            prod *= (1.0 - 1.0 / p) ** -2 * (1.0 - nu / p)
        closed = 2.0 * C2
        for p in ODD_PR:
            if p > N:
                break
            if N % p == 0:
                closed *= (p - 1) / (p - 2)
        chk += 1
        if abs(prod / closed - 1.0) > 2e-3:
            fails += 1
    report("E S(N) Euler vs forma cerrada", gen, chk, fails)
    # G0(R) <= G(R) * Pi_{malos}(1+h(p))
    spf = list(range(200001))
    for i in range(2, int(200001 ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, 200001, i):
                if spf[j] == j:
                    spf[j] = i
    def sqf_factors(d):
        out = []
        x = d
        while x > 1:
            p = spf[x]
            cnt = 0
            while x % p == 0:
                x //= p
                cnt += 1
            if cnt > 1:
                return None
            out.append(p)
        return out
    def gfac(p, bad):
        if p == 2:
            return 1.0
        return 1.0 / (p - 1) if p in bad else 2.0 / (p - 2)
    def g0fac(p):
        if p == 2:
            return 1.0
        return 2.0 / (p - 2)
    gen = chk = fails = 0
    badsets = [
        {3, 5, 7, 11, 13, 101, 103},
        {3, 5, 7, 11, 13, 17, 19, 1009, 1013},
        {3, 5},
    ]
    for R in (10**4, 10**5):
        for bad in badsets:
            G = 0.0
            G0 = 0.0
            for d in range(1, R + 1):
                facs = sqf_factors(d)
                if facs is None:
                    continue
                a = 1.0
                b = 1.0
                for p in facs:
                    a *= gfac(p, bad)
                    b *= g0fac(p)
                G += a
                G0 += b
            Pi = 1.0
            for p in bad:
                Pi *= 1.0 + p / ((p - 2) * (p - 1))
            gen += 1
            chk += 1
            if not (G0 <= G * Pi * (1 + 1e-9)):
                fails += 1
            print(f"    R={R} malos={sorted(bad)[:4]}... G0/G={G0 / G:.4f} <= Pi={Pi:.4f}")
    report("E G0 <= G * Pi(1+h)", gen, chk, fails)

# ---------------------------------------------------------------- F
def T_coeffs(m_factors, Dt):
    """T(m) = sum_{d|m, d>Dt} mu(d) log(m/d) como dict primo->coef entero."""
    facs = m_factors
    out = defaultdict(int)
    k = len(facs)
    for mask in range(1 << k):
        d = 1
        bits = 0
        for i, p in enumerate(facs):
            if mask >> i & 1:
                d *= p
                bits += 1
        if d > Dt:
            mu = -1 if bits % 2 else 1
            for i, p in enumerate(facs):
                if not (mask >> i & 1):
                    out[p] += mu
    return {p: v for p, v in out.items() if v != 0}

def factorize(n):
    out = []
    x = n
    for p in PR:
        if p * p > x:
            break
        while x % p == 0:
            out.append(p)
            x //= p
    if x > 1:
        out.append(x)
    return out

def secF():
    zt = 5
    keys = set()
    tot = {"c": 0, "d": 0, "otros": 0}
    gen = chk = fails = 0
    for N in (2**14, 2**16):
        Dt = int(math.isqrt(N)) // 4
        lo, hi = N / 3, 2 * N / 3
        r = 2
        cand_r = [p for p in PR if Dt < p <= math.isqrt(2 * N // 3) + 1]
        for r in cand_r:
            smin = max(r + 1, int(lo // r) + 1)
            smax = int(hi // r)
            for s in PR:
                if s < smin:
                    continue
                if s > smax:
                    break
                n = r * s
                if not (lo < n < hi):
                    continue
                q = N - n
                qf = factorize(q)
                if len(qf) != 3 or len(set(qf)) != 3 or min(qf) <= zt:
                    continue
                c, e, f = qf
                gen += 1
                ok = True
                # T(n) cerrado: -log n
                if T_coeffs([r, s], Dt) != {r: -1, s: -1}:
                    ok = False
                # T(q) cerrado segun celda (tabla 228)
                k = sum(1 for p in qf if p > Dt)
                if k == 0:
                    closed = {}
                    pairs = [(c, e, f), (c, f, e), (e, f, c)]
                    for (a, b, rest) in pairs:
                        if a * b > Dt:
                            closed[rest] = closed.get(rest, 0) + 1
                    cell = "c"
                elif k == 1:
                    m = c * e
                    if m > Dt:
                        closed = {f: 1}
                        cell = "d"
                    else:
                        closed = {}
                        cell = "otros"  # (3b)
                elif k == 2:
                    closed = {c: -1}
                    cell = "otros"  # (3d)
                else:
                    closed = {c: -1, e: -1, f: -1}
                    cell = "otros"  # (3e)
                if T_coeffs(qf, Dt) != closed:
                    ok = False
                if cell in ("c", "d"):
                    # conteo exactamente una vez via la familia (r, c)
                    if not (c <= Dt < r):
                        ok = False
                    s0 = (N * pow(r, -1, c)) % c
                    if (s - s0) % c != 0:
                        ok = False
                        t = None
                    else:
                        t = (s - s0) // c
                    if t is None or t < 0:
                        ok = False
                    else:
                        h0 = (N - r * s0) // c
                        if h0 - r * t != e * f:
                            ok = False
                        key = (N, r, c, t)
                        if key in keys:
                            ok = False
                        keys.add(key)
                    # aspereza exacta
                    if cell == "c":
                        if not (3 * Dt * e * e > N):
                            ok = False
                        if not (e ** 16 > N):
                            ok = False
                        if not (f <= Dt):
                            ok = False
                    else:
                        if not (e * e > Dt):
                            ok = False
                        if not (f > Dt and c * e > Dt):
                            ok = False
                tot[cell] += 1
                chk += 1
                if not ok:
                    fails += 1
    report("F configuraciones (c)/(d) y tabla 228", gen, chk, fails,
           f"(celda c={tot['c']}, celda d={tot['d']}, otras celdas={tot['otros']})")

# ---------------------------------------------------------------- G
def secG():
    gen = chk = fails = 0
    for Nt in (2**16, 2**20, 2**24):
        L = math.log(Nt)
        ell = math.log(L)
        Dt = int(math.isqrt(Nt)) // 4
        zt = math.exp(L / ell ** 2)
        def ssum(a, b):
            return sum(1.0 / p for p in PR if a < p <= b)
        def ll(x):
            return math.log(math.log(x))
        cases = [
            ("r", ssum(Dt, math.sqrt(2 * Nt / 3)), ll(math.sqrt(2 * Nt / 3)) - ll(Dt)),
            ("c", ssum(zt, (2 * Nt / 3) ** (1 / 3)), ll((2 * Nt / 3) ** (1 / 3)) - ll(zt)),
            ("d", ssum(zt, (2 * Nt / (3 * Dt)) ** 0.5), ll((2 * Nt / (3 * Dt)) ** 0.5) - ll(zt)),
        ]
        for name, A, B in cases:
            gen += 1
            ratio = A / B if B > 0 else float("inf")
            print(f"    N=2^{int(math.log2(Nt))} suma_{name}: A={A:.4f} B={B:.4f} cociente={ratio:.3f}")
            chk += 1
            if not (0.2 <= ratio <= 5.0):
                fails += 1
    report("G mecanismo sumas armonicas", gen, chk, fails)

if __name__ == "__main__":
    secA()
    secB()
    secC()
    secD()
    secE()
    secF()
    secG()
    tg = sum(r[1] for r in RESULTS)
    tc = sum(r[2] for r in RESULTS)
    tf = sum(r[3] for r in RESULTS)
    print(f"TOTAL: {tg} generados = {tc} chequeados, {tf} fallos")
    raise SystemExit(0 if tf == 0 else 1)
