#!/usr/bin/env python3
"""
Chequeos [N] del doc 233 — solo identidades exactas y conteos mecanicos.
Generados = chequeados por linea; sin submuestreo silencioso.

A: desigualdades elementales en ell (umbrales explicitos del doc):
   (i)   ell^{3/4} >= 2 log ell   en rejilla ell in [3, 10^4]
   (ii)  ell^{3/4} >= 4 log ell   en rejilla ell in [35, 10^4]
   (iii) ell^{3/4} >= 5 log ell   en rejilla ell in [55, 10^4]
   (y registro de fallos justo por debajo de 35 y 55, para delimitar)
B: conteos exactos  #{(a,b,c) in Z^3_{>=1} : abc <= X} <= X (1+log X)^2
   y #{(a,b) : ab <= X} <= X (1+log X),  X en {10,50,100,500,1000,2000}.
C: algebra de rangos de Mertens a escala finita (sanidad, NO evidencia
   asintotica): con x = 2^k, a=0.01, b=0.45:
   | sum_{x^a<p<=x^b} (log p)/p - (b-a) log x | <= 3
   | sum_{x^a<p<=x^b} 1/p - (log log x^b - log log x^a) | <= 1.5
D: escala de la franja (correccion A2 al doc 232): con eps=1/20 fijo,
   D_t = floor(sqrt(x)/4), Y_t = (x/D_t^2)^{1/4}, r0 = x^{1/2-eps/2}:
   cociente [3 D_t/(2 r0)] / [(3/2) x^{eps/2} Y_t^{-2}] in [0.95, 1.05].
"""
import math
from fractions import Fraction

fails_total = 0

# ---------- A ----------
def check_A():
    gen = chk = fl = 0
    # rejilla: pasos de 0.25 en [3,100], luego log-espaciada hasta 10^4
    grid = [3.0 + 0.25 * i for i in range(int((100 - 3) / 0.25) + 1)]
    v = 100.0
    while v < 1e4:
        v *= 1.05
        grid.append(min(v, 1e4))
    for ell in grid:
        gen += 1; chk += 1
        if ell >= 3 and not (ell ** 0.75 >= 2 * math.log(ell)):
            fl += 1; print(f"A(i) FALLO ell={ell}")
    for ell in grid:
        if ell >= 35:
            gen += 1; chk += 1
            if not (ell ** 0.75 >= 4 * math.log(ell)):
                fl += 1; print(f"A(ii) FALLO ell={ell}")
    for ell in grid:
        if ell >= 55:
            gen += 1; chk += 1
            if not (ell ** 0.75 >= 5 * math.log(ell)):
                fl += 1; print(f"A(iii) FALLO ell={ell}")
    # (iv) contencion B_{eps_N} subset D del doc 233 §6:
    # eps_N - 2 log ell/ell >= delta_0  <=>  ell^{2/3}(ell^{1/12}-1) >= 2 log ell
    for ell in grid:
        if ell >= 90:
            gen += 1; chk += 1
            if not (ell ** (2 / 3) * (ell ** (1 / 12) - 1) >= 2 * math.log(ell)):
                fl += 1; print(f"A(iv) FALLO ell={ell}")
    below4 = sum(1 for i in range(200)
                 if not ((55 + 35 * i / 200) ** (2 / 3) *
                         ((55 + 35 * i / 200) ** (1 / 12) - 1)
                         >= 2 * math.log(55 + 35 * i / 200)))
    # delimitacion: contar fallos de (ii) en [30,35) y de (iii) en [45,55)
    below2 = sum(1 for i in range(200)
                 if not ((30 + 5 * i / 200) ** 0.75 >= 4 * math.log(30 + 5 * i / 200)))
    below3 = sum(1 for i in range(200)
                 if not ((45 + 10 * i / 200) ** 0.75 >= 5 * math.log(45 + 10 * i / 200)))
    print(f"A: generados={gen} chequeados={chk} fallos={fl} | "
          f"fallos(ii) en [30,35): {below2}/200; fallos(iii) en [45,55): {below3}/200; "
          f"fallos(iv) en [55,90): {below4}/200")
    return fl

# ---------- B ----------
def check_B():
    gen = chk = fl = 0
    for X in (10, 50, 100, 500, 1000, 2000):
        # pares exactos
        pairs = 0
        for a in range(1, X + 1):
            pairs += X // a
        gen += 1; chk += 1
        if not (pairs <= X * (1 + math.log(X))):
            fl += 1; print(f"B pares FALLO X={X}: {pairs} > {X*(1+math.log(X)):.1f}")
        # triples exactos: sum_a sum_b floor(X/(ab))
        trip = 0
        for a in range(1, X + 1):
            Xa = X // a
            s = 0
            for b in range(1, Xa + 1):
                s += Xa // b
            trip += s
        gen += 1; chk += 1
        if not (trip <= X * (1 + math.log(X)) ** 2):
            fl += 1; print(f"B triples FALLO X={X}: {trip} > {X*(1+math.log(X))**2:.1f}")
        print(f"  B X={X}: pares={pairs} (tope {X*(1+math.log(X)):.0f}), "
              f"triples={trip} (tope {X*(1+math.log(X))**2:.0f})")
    print(f"B: generados={gen} chequeados={chk} fallos={fl}")
    return fl

# ---------- C ----------
def primes_upto(n):
    sv = bytearray(b"\x01") * (n + 1)
    sv[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = b"\x00" * len(sv[i * i::i])
    return [i for i in range(n + 1) if sv[i]]

def check_C():
    gen = chk = fl = 0
    a, b = 0.01, 0.45
    a2 = 0.1  # para (ii): con a=0.01, x^a ~ 1 y log log(x^a) es degenerado
    P = primes_upto(2 ** 20)
    logp = {p: math.log(p) for p in P}
    for k in range(12, 21):
        x = 2.0 ** k
        lo, hi = x ** a, x ** b
        lo2 = x ** a2
        s1 = sum(logp[p] / p for p in P if lo < p <= hi)
        s2 = sum(1.0 / p for p in P if lo2 < p <= hi)
        t1 = (b - a) * math.log(x)
        t2 = math.log(math.log(hi)) - math.log(math.log(lo2))
        gen += 2; chk += 2
        if abs(s1 - t1) > 3:
            fl += 1; print(f"C(i) FALLO k={k}: {s1:.4f} vs {t1:.4f}")
        if abs(s2 - t2) > 1.5:
            fl += 1; print(f"C(ii) FALLO k={k}: {s2:.4f} vs {t2:.4f}")
    print(f"C: generados={gen} chequeados={chk} fallos={fl}")
    return fl

# ---------- D ----------
def check_D():
    gen = chk = fl = 0
    eps = Fraction(1, 20)
    for k in range(10, 19):
        x = 2.0 ** k
        Dt = int(math.sqrt(x) // 4)
        Yt = (x / Dt ** 2) ** 0.25
        r0 = x ** (0.5 - float(eps) / 2)
        lhs = 3 * Dt / (2 * r0)
        rhs = 1.5 * x ** (float(eps) / 2) * Yt ** (-2)
        ratio = lhs / rhs
        gen += 1; chk += 1
        if not (0.95 <= ratio <= 1.05):
            fl += 1; print(f"D FALLO k={k}: cociente={ratio:.4f}")
    print(f"D: generados={gen} chequeados={chk} fallos={fl}")
    return fl

fails_total += check_A()
fails_total += check_B()
fails_total += check_C()
fails_total += check_D()
print(f"TOTAL fallos: {fails_total}")
