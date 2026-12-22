#!/usr/bin/env python3
"""
check232.py — Chequeos [N] de identidades exactas para el doc 232 y las
erratas E1/E2 del doc 231. Solo identidades algebraicas/de conteo finito;
ninguna evidencia asintotica. Generados = chequeados por linea, sin
submuestreo silencioso.
"""
import math
from fractions import Fraction

def primes_upto(n):
    sieve = bytearray(b'\x01') * (n + 1)
    if n >= 0: sieve[0] = 0
    if n >= 1: sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b'\x00' * len(sieve[i * i::i])
    return [i for i, v in enumerate(sieve) if v]

MAXN = 1 << 17
PRIMES = primes_upto(MAXN)
PSET = set(PRIMES)

def is_p(n):
    return n in PSET

def ceil_div(a, b):
    return -((-a) // b)

# ---------------------------------------------------------------------------
# Chequeo A: parametrizacion del doc 232. Fijos (r,c,e) primos distintos,
# gcd(r,ce)=1, ce no divide a N. s0 = N*r^{-1} mod ce en {1..ce},
# f0 = (N - r*s0)/(ce). Formas: s(t) = s0 + ce*t, f(t) = f0 - r*t.
# Intervalo ampliado: t con s(t)>=1, f(t)>=1  <=>  t en [0, floor((f0-1)/r)].
# Se compara contra fuerza bruta sobre (s,f) enteros positivos con rs+ce*f=N,
# y el subconjunto con s,f ambos primos.
# ---------------------------------------------------------------------------
def check_A():
    gen = chk = fail = 0
    Ns = [1 << 10, 1 << 12, 1 << 14, 99982]  # 99982 = 2*49991 (49991 primo)
    assert is_p(49991)
    small = [5, 7, 11, 13, 17, 19, 23, 29]
    for N in Ns:
        fams = []
        for r in small:
            for c in small:
                for e in small:
                    if len({r, c, e}) < 3: continue
                    if c >= e: continue
                    if N % r == 0 or N % c == 0 or N % e == 0: continue
                    if r * c * e >= N: continue
                    fams.append((r, c, e))
        for (r, c, e) in fams:
            gen += 1
            ce = c * e
            s0 = (N * pow(r, -1, ce)) % ce
            ok = True
            if s0 == 0: ok = False
            else:
                if (N - r * s0) % ce != 0: ok = False
                f0 = (N - r * s0) // ce
                if f0 < 1 or r * s0 + ce * f0 != N: ok = False
                else:
                    t_lo, t_hi = 0, (f0 - 1) // r
                    param = {(s0 + ce * t, f0 - r * t) for t in range(t_lo, t_hi + 1)}
                    brute = set()
                    s = 1
                    while r * s < N:
                        rem = N - r * s
                        if rem % ce == 0 and rem // ce >= 1:
                            brute.add((s, rem // ce))
                        s += 1
                    if param != brute: ok = False
                    pp_param = {(s, f) for (s, f) in param if is_p(s) and is_p(f)}
                    pp_brute = {(s, f) for (s, f) in brute if is_p(s) and is_p(f)}
                    if pp_param != pp_brute: ok = False
                    # identidad rs(t)+ce*f(t)=N en todo t del intervalo
                    for t in range(t_lo, t_hi + 1):
                        if r * (s0 + ce * t) + ce * (f0 - r * t) != N: ok = False
                    # longitud del intervalo ampliado <= N/(rce)+1
                    if t_hi - t_lo + 1 > N // (r * ce) + 1: ok = False
            chk += 1
            if not ok: fail += 1
    return gen, chk, fail

# ---------------------------------------------------------------------------
# Chequeo B: raices locales nu_p de las dos formas del doc 232.
# Esperado (N par, r,c,e primos impares distintos, p que no divide a N salvo 2):
#   nu_2 = 1;  nu_p = 1 si p en {r,c,e};  nu_p = 2 en otro caso (p impar).
# ---------------------------------------------------------------------------
def check_B():
    gen = chk = fail = 0
    cases = []
    for N in [1 << 12, 1 << 14, 99982]:
        for (r, c, e) in [(3, 5, 7), (5, 11, 13), (7, 13, 17), (3, 11, 19), (13, 5, 29)]:
            if len({r, c, e}) < 3 or c >= e: continue
            if N % r == 0 or N % c == 0 or N % e == 0: continue
            if r * c * e >= N: continue
            cases.append((N, r, c, e))
    test_primes = [p for p in PRIMES if p <= 47]
    for (N, r, c, e) in cases:
        ce = c * e
        s0 = (N * pow(r, -1, ce)) % ce
        f0 = (N - r * s0) // ce
        for p in test_primes:
            if p != 2 and N % p == 0: continue  # p|N impar: fuera de la formula
            gen += 1
            nu = sum(1 for t in range(p)
                     if (s0 + ce * t) % p == 0 or (f0 - r * t) % p == 0)
            if p == 2: exp = 1
            elif p in (r, c, e): exp = 1
            else: exp = 2
            chk += 1
            if nu != exp: fail += 1
    return gen, chk, fail

# ---------------------------------------------------------------------------
# Formulas del doc 231 §2 (extremos enteros), reutilizadas en C y D.
# ---------------------------------------------------------------------------
def doc231_interval(N, a, c, Dt, strict=False):
    b0 = (N * pow(a, -1, c)) % c
    if b0 == 0: return None
    d0 = (N - a * b0) // c
    Bmax = ((2 * N - 1) // 3) // a
    Blo = N // (3 * a) + 1
    aterm = a + 1 if strict else a      # b >= a   ->  b >= a+1 (estricto)
    cterm = c + 1 if strict else c      # d >= c   ->  d >= c+1 (estricto)
    tmin = max(ceil_div(aterm - b0, c), ceil_div(Blo - b0, c), ceil_div(Dt + 1 - b0, c))
    tmax = min((Bmax - b0) // c, (d0 - cterm) // a, (d0 - Dt - 1) // a)
    return b0, d0, tmin, tmax

# ---------------------------------------------------------------------------
# Chequeo C (errata E1 del doc 231): el intervalo de §2 con b>=a, d>=c admite
# los puntos diagonales b=a / d=c; el intervalo estricto (b>a, d>c) es el
# no-estricto menos exactamente esos puntos; a lo sumo un t por diagonal y
# familia; y el conjunto de puntos de celda (b,d primos, b>a, d>c) del
# intervalo estricto coincide con la fuerza bruta.
# ---------------------------------------------------------------------------
def check_C():
    gen = chk = fail = 0
    diag_families = 0
    diag_points = 0
    for k in range(11, 17):
        N = 1 << k
        for Dt in [0, int(math.isqrt(N)) // 4]:
            cand = [p for p in PRIMES if Dt < p < math.isqrt(N)]
            for a in cand:
                for c in cand:
                    if a == c or a * c >= N: continue
                    r1 = doc231_interval(N, a, c, Dt, strict=False)
                    if r1 is None: continue
                    b0, d0, tmin, tmax = r1
                    if tmax < tmin: continue
                    gen += 1
                    r2 = doc231_interval(N, a, c, Dt, strict=True)
                    _, _, smin, smax = r2
                    full = set(range(tmin, tmax + 1))
                    strict_set = set(range(smin, smax + 1))
                    diag = {t for t in full if b0 + c * t == a or d0 - a * t == c}
                    ok = (strict_set == full - diag)
                    nb = sum(1 for t in full if b0 + c * t == a)
                    nd = sum(1 for t in full if d0 - a * t == c)
                    if nb > 1 or nd > 1: ok = False
                    # fuerza bruta: puntos de celda con b>a, d>c estrictos
                    brute = set()
                    b = a + 1
                    while 3 * a * b < 2 * N:
                        if a * b > N // 3 and b > Dt and is_p(b):
                            rem = N - a * b
                            if rem % c == 0:
                                d = rem // c
                                if d > c and d > Dt and is_p(d):
                                    brute.add(b)
                        b += 1
                    via = {b0 + c * t for t in strict_set
                           if is_p(b0 + c * t) and is_p(d0 - a * t)
                           and b0 + c * t > a and d0 - a * t > c}
                    if via != brute: ok = False
                    if diag: diag_families += 1; diag_points += len(diag)
                    chk += 1
                    if not ok: fail += 1
    return gen, chk, fail, diag_families, diag_points

# ---------------------------------------------------------------------------
# Chequeo D (errata E2 del doc 231): regimen finito Dt = floor(sqrt(N)/4),
# Yt = (N/Dt^2)^{1/4} ~ 2. Subbanda s=1: a,c en (Dt, Dt*Yt].
#   (i)  T(a,c) <= N/(3ac) + 1 siempre.
#   (ii) En la subbanda: T(a,c) <= Yt^4 + 1 (= N/Dt^2 + 1), y EXISTEN
#        familias con T(a,c) > Yt^{4-2s} = Yt^2: el tope Y^{4-2s} NO vale
#        en esta subbanda.
#   (iii) Para a,c >= Dt*Yt (la otra banda): T(a,c) <= Yt^{4-2s} + 1 si vale.
# ---------------------------------------------------------------------------
def check_D():
    gen = chk = fail = 0
    exceed = 0
    maxT_sub = 0
    band3_fail = 0
    band3_n = 0
    for k in [13, 15, 17]:
        N = 1 << k
        Dt = int(math.isqrt(N)) // 4
        Yt = (N / (Dt * Dt)) ** 0.25
        hi_sub = Dt * Yt
        sub = [p for p in PRIMES if Dt < p <= hi_sub]
        for a in sub:
            for c in sub:
                if a == c or a * c >= N: continue
                r = doc231_interval(N, a, c, Dt, strict=False)
                if r is None: continue
                b0, d0, tmin, tmax = r
                T = max(0, tmax - tmin + 1)
                gen += 1
                ok = True
                if T > N / (3 * a * c) + 1: ok = False            # (i)
                if T > Yt ** 4 + 1: ok = False                    # (ii) cota Y^4
                if T > Yt ** 2: exceed += 1                        # supera Y^{4-2s}
                maxT_sub = max(maxT_sub, T)
                chk += 1
                if not ok: fail += 1
        # banda a,c >= Dt*Yt: alli el tope Y^{4-2s} si debe valer
        big = [p for p in PRIMES if hi_sub < p < math.isqrt(N)]
        for a in big:
            for c in big:
                if a == c or a * c >= N: continue
                r = doc231_interval(N, a, c, Dt, strict=False)
                if r is None: continue
                b0, d0, tmin, tmax = r
                T = max(0, tmax - tmin + 1)
                band3_n += 1
                if T > Yt ** 2 + 1: band3_fail += 1
    return gen, chk, fail, exceed, maxT_sub, band3_n, band3_fail

if __name__ == "__main__":
    ga, ca, fa = check_A()
    print(f"A parametrizacion doc232 (intervalo ampliado, identidad, pares primos): "
          f"generados={ga} chequeados={ca} fallos={fa}")
    gb, cb, fb = check_B()
    print(f"B raices locales nu_p: generados={gb} chequeados={cb} fallos={fb}")
    gc, cc, fc, dfam, dpts = check_C()
    print(f"C errata E1 (intervalo estricto = no-estricto - diagonales): "
          f"generados={gc} chequeados={cc} fallos={fc} "
          f"familias_con_diagonal={dfam} puntos_diagonales={dpts}")
    gd, cd, fd, exc, maxT, b3n, b3f = check_D()
    print(f"D errata E2 (longitud en subbanda s=1): generados={gd} chequeados={cd} "
          f"fallos={fd} familias_con_T>Yt^2={exc} maxT_subbanda={maxT} "
          f"banda_a,c>=DtYt: n={b3n} violaciones_tope_Yt^2+1={b3f}")
