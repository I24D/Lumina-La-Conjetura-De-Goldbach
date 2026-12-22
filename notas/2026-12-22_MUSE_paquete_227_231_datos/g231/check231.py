#!/usr/bin/env python3
"""
check231.py — Chequeos [N] del doc 231 (celda de dos semiprimos).

Verifica, por enumeración directa (sin submuestreo silencioso):
 1. La fórmula exacta de T en semiprimos n=rs (doc 199 / doc 228 §1.1),
    en coeficientes enteros exactos de log p, contra la suma de divisores,
    en los tres regímenes de D. (rho=1: se toma z < r.)
 2. La parametrización (a,c): b = b0 + c t, d = d0 - a t, con extremos
    enteros exactos [t_min, t_max]; comparación conjunto a conjunto contra
    fuerza bruta sobre b primo, para N = 2^k y N par genérico (c no | N),
    con umbral de celda D_t (algebra pura con D_t=0 y celda con D_t>0).
 3. Contraejemplo a la comparación por familia: familias con A(a,c)=B(a,c)>0
    (todo t con b primo tiene también d primo), con D_t = floor(sqrt(N)/4)
    (sustituto de régimen finito, declarado: la fórmula asintótica de D es
    degenerada a esta escala; el contraejemplo es sobre la retícula (a,c,t),
    independiente de la fórmula de D).
 4. La identidad ab0 + c d0 = N y los conteos locales nu_p de las dos formas
    lineales: nu_p = 2 (p impar, p no | ac), nu_a = nu_c = 1, nu_2 = 1.
 5. La trampa de pesos: (L - log 3)^2 <= log n * log(N-n) <= (L - log(3/2))^2
    en los puntos de celda hallados en 3.
"""
import math, random, sys
from fractions import Fraction

random.seed(2312026)

# ---------- primos por criba ----------
def sieve(n):
    is_p = bytearray(b"\x01") * (n + 1)
    is_p[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i*i::i] = b"\x00" * len(is_p[i*i::i])
    return is_p

IS_P = sieve(300000)
PRIMES = [i for i in range(2, 300001) if IS_P[i]]
PRIME_SET = set(PRIMES)

def is_prime(n):
    if n < 300001:
        return bool(IS_P[n])
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def ceil_div(x, c):  # c > 0
    return -((-x) // c)

# =====================================================================
# Chequeo 1: fórmula de T en semiprimos, coeficientes enteros exactos
# =====================================================================
def T_semiprime_coeffs(r, s, D):
    """T(rs) vía suma de divisores, como dict {primo: coeficiente entero}
    del valor T = sum_p coeff_p * log p.  rho=1 supuesto (z<r)."""
    n = r * s
    divs = [(1, 1), (r, -1), (s, -1), (n, 1)]  # (d, mu(d))
    coeff = {}
    for d, mu in divs:
        if d > D:
            # aporta mu(d) * log(n/d); n/d en {1, r, s}
            m = n // d
            if m == r:
                coeff[r] = coeff.get(r, 0) + mu
            elif m == s:
                coeff[s] = coeff.get(s, 0) + mu
            # m == 1 aporta log 1 = 0
    return {p: c for p, c in coeff.items() if c != 0}

def T_semiprime_closed(r, s, D):
    coeff = {}
    if r > D:
        coeff[s] = coeff.get(s, 0) - 1
    if s > D:
        coeff[r] = coeff.get(r, 0) - 1
    return {p: c for p, c in coeff.items() if c != 0}

gen1 = chk1 = fail1 = 0
regimes = {0: 0, 1: 0, 2: 0}  # 0: D<r, 1: r<=D<s, 2: D>=s
small_primes = [p for p in PRIMES if p < 2000]
for _ in range(6000):
    r, s = sorted(random.sample(small_primes, 2))
    reg = random.randrange(3)
    if reg == 0:
        D = random.randrange(1, r)
    elif reg == 1:
        D = random.randrange(r, s)
    else:
        D = random.randrange(s, 3 * s)
    regimes[reg] += 1
    gen1 += 1
    a = T_semiprime_coeffs(r, s, D)
    b = T_semiprime_closed(r, s, D)
    chk1 += 1
    if a != b:
        fail1 += 1
        print("FALLO ch1", r, s, D, a, b)
print(f"[ch1] T semiprimo: generados={gen1} chequeados={chk1} fallos={fail1} "
      f"regimenes(D<r / r<=D<s / D>=s)={regimes}")

# =====================================================================
# Chequeo 2: parametrización (a,c) y extremos exactos
# =====================================================================
def family_params(N, a, c):
    """Devuelve (b0, d0) con b0 en 1..c-1, a*b0 + c*d0 = N, o None si c | N."""
    if N % c == 0:
        return None
    b0 = (pow(a, -1, c) * N) % c
    assert 1 <= b0 <= c - 1
    d0 = (N - a * b0) // c
    assert a * b0 + c * d0 == N and d0 >= 1
    return b0, d0

def t_bounds(N, a, c, b0, d0, Dt):
    Bmax = ((2 * N - 1) // 3) // a          # mayor b con 3ab < 2N
    Blo = N // (3 * a) + 1                  # menor b con 3ab > N
    t_min = max(ceil_div(a - b0, c), ceil_div(Blo - b0, c), ceil_div(Dt + 1 - b0, c))
    t_max = min((Bmax - b0) // c, (d0 - c) // a, (d0 - Dt - 1) // a)
    return t_min, t_max

def brute_family(N, a, c, Dt):
    """Conjunto de (b,d) primos con ab+cd=N, a<=b, c<=d, b,d>Dt, ab en J."""
    out = set()
    b = a
    # b primo: iterar primos
    for b in [p for p in PRIMES if a <= p and 3 * a * p < 2 * N]:
        if 3 * a * b <= N:
            continue
        q = N - a * b
        if q % c != 0:
            continue
        d = q // c
        if d >= c and d > Dt and b > Dt and is_prime(d):
            out.add((b, d))
    return out

def param_family(N, a, c, Dt):
    fp = family_params(N, a, c)
    if fp is None:
        return None
    b0, d0 = fp
    t_min, t_max = t_bounds(N, a, c, b0, d0, Dt)
    out = set()
    for t in range(t_min, t_max + 1):
        b = b0 + c * t
        d = d0 - a * t
        if is_prime(b) and is_prime(d):
            out.add((b, d))
    return out

gen2 = chk2 = fail2 = pts2 = 0
test_Ns = [2**k for k in (11, 12, 13, 14, 15, 16)] + [30030, 72072, 99990, 2 * 3 * 5 * 7 * 11 * 13 * 17]
for N in test_Ns:
    lim = int(math.isqrt(2 * N // 3))
    cand = [p for p in PRIMES if p <= lim and p % 2 == 1]
    for _ in range(40):
        a, c = random.sample(cand, 2)
        if N % c == 0:
            continue
        for Dt in (0, int(math.isqrt(N)) // 4):
            if Dt > 0 and (a <= Dt or c <= Dt):
                continue
            gen2 += 1
            bf = brute_family(N, a, c, Dt)
            pf = param_family(N, a, c, Dt)
            chk2 += 1
            pts2 += len(bf)
            if bf != pf:
                fail2 += 1
                print("FALLO ch2", N, a, c, Dt, "brute-param:", bf - pf, "param-brute:", pf - bf)
print(f"[ch2] parametrizacion: familias generadas={gen2} chequeadas={chk2} fallos={fail2} "
      f"puntos (b,d) totales en conjuntos brutos={pts2}")

# =====================================================================
# Chequeo 4: ab0 + c d0 = N y conteos locales nu_p
# (usa familias del chequeo 2 regeneradas; conteo propio)
# =====================================================================
gen4 = chk4 = fail4 = 0
for N in [2**k for k in (12, 14, 16)] + [30030, 72072]:
    lim = int(math.isqrt(2 * N // 3))
    cand = [p for p in PRIMES if p <= lim and p % 2 == 1]
    for _ in range(30):
        a, c = random.sample(cand, 2)
        if N % c == 0 or N % a == 0:
            continue
        fp = family_params(N, a, c)
        if fp is None:
            continue
        b0, d0 = fp
        gen4 += 1
        ok = (a * b0 + c * d0 == N)
        # nu_2 = 1
        roots2 = {t for t in (0, 1) if (c * t + b0) % 2 == 0 or (d0 - a * t) % 2 == 0}
        ok = ok and (len(roots2) == 1)
        # nu_a = nu_c = 1
        ra = {t for t in range(a) if (c * t + b0) % a == 0 or (d0 - a * t) % a == 0}
        rc = {t for t in range(c) if (c * t + b0) % c == 0 or (d0 - a * t) % c == 0}
        ok = ok and (len(ra) == 1) and (len(rc) == 1)
        # nu_p = 2 para p impar <= 47, p no | ac y p no | N
        # (las raices coinciden mod p sii p | ab0+cd0 = N; para N=2^k solo p=2)
        for p in [q for q in PRIMES if 3 <= q <= 47 and q != a and q != c and N % q != 0]:
            rp = {t for t in range(p) if (c * t + b0) % p == 0 or (d0 - a * t) % p == 0}
            ok = ok and (len(rp) == 2)
        chk4 += 1
        if not ok:
            fail4 += 1
            print("FALLO ch4", N, a, c, b0, d0)
print(f"[ch4] identidad ab0+cd0=N y nu_p: familias generadas={gen4} chequeadas={chk4} fallos={fail4}")

# =====================================================================
# Chequeo 3: contraejemplo A(a,c) = B(a,c) > 0 por familia
# =====================================================================
gen3 = chk3 = fail3 = 0
examples = []
trap_gen = trap_chk = trap_fail = 0
for k in (13, 15, 17, 19):
    N = 2**k
    Dt = int(math.isqrt(N)) // 4
    lim = int(math.isqrt(2 * N // 3))
    cand = [p for p in PRIMES if Dt < p <= lim]
    L = math.log(N)
    lo_w = (L - math.log(3)) ** 2
    hi_w = (L - math.log(1.5)) ** 2
    for a in cand:
        for c in cand:
            if a == c:
                continue
            gen3 += 1
            fp = family_params(N, a, c)
            b0, d0 = fp
            t_min, t_max = t_bounds(N, a, c, b0, d0, Dt)
            A = 0.0  # suma de la celda: b,d primos
            B = 0.0  # comparación: solo b primo
            nadm = 0
            for t in range(t_min, t_max + 1):
                b = b0 + c * t
                d = d0 - a * t
                if is_prime(b):
                    w = math.log(a * b) * math.log(c * d)
                    B += w
                    if is_prime(d):
                        A += w
                        nadm += 1
                        trap_gen += 1
                        trap_chk += 1
                        if not (lo_w - 1e-9 <= w <= hi_w + 1e-9):
                            trap_fail += 1
                            print("FALLO trampa", N, a, c, t, w, lo_w, hi_w)
            chk3 += 1
            if A > 0 and abs(A - B) < 1e-12:
                examples.append((N, a, c, b0, d0, t_min, t_max, nadm, A))
print(f"[ch3] contraejemplo: familias generadas={gen3} chequeadas={chk3} "
      f"familias con A=B>0: {len(examples)}")
for e in examples[:6]:
    N, a, c, b0, d0, t_min, t_max, nadm, A = e
    print(f"   ejemplo: N={N} a={a} c={c} b0={b0} d0={d0} t en [{t_min},{t_max}] "
          f"t admisibles={nadm} A=B={A:.6f}")
print(f"[ch5] trampa de pesos: puntos generados={trap_gen} chequeados={trap_chk} fallos={trap_fail}")

print("TOTAL: ch1 fallos=%d, ch2 fallos=%d, ch3 (A=B>0 halladas)=%d, ch4 fallos=%d, ch5 fallos=%d"
      % (fail1, fail2, len(examples), fail4, trap_fail))
