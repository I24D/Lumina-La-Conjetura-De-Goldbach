#!/usr/bin/env python3
"""Doc 228 [N]: verificacion de IDENTIDADES exactas (coeficientes enteros de log p).
T(n) = sum_{d|n, d>D} mu(d) log(n/d), n libre de cuadrados.
Comprueba: formula de semiprimos (doc 199) y la clasificacion Omega=3 derivada:
 n=p1 p2 p3 distintos, k=#{pi>D}, m=prod_{pi<=D} pi:
  k=0: T = sum_{parejas>D} log(tercer primo)  (>=0)
  k=1: T = 1_{m>D} * log p_grande
  k=2: T = -log p_pequeno  (= -log m)
  k=3: T = -log n
Sin flotantes: coeficientes enteros sobre la base {log p}."""
import random
from itertools import combinations
from sympy import primerange, factorint

def T_coeffs(primes, D):
    # primes: lista de primos distintos de n. Devuelve dict primo->coef entero de T(n).
    n = 1
    for p in primes: n *= p
    coeffs = {p: 0 for p in primes}
    r = len(primes)
    for mask in range(1 << r):
        d = 1; bits = 0
        for i in range(r):
            if mask >> i & 1: d *= primes[i]; bits += 1
        if d <= D: continue
        mu = (-1) ** bits
        # log(n/d) = suma de log p para p no en d
        for i in range(r):
            if not (mask >> i & 1):
                coeffs[primes[i]] += mu
    return coeffs

def formula_omega3(primes, D):
    small = [p for p in primes if p <= D]
    big = [p for p in primes if p > D]
    k = len(big)
    coeffs = {p: 0 for p in primes}
    if k == 0:
        # suma sobre parejas > D del log del tercer primo
        for i, j in combinations(range(3), 2):
            if primes[i] * primes[j] > D:
                tercer = [primes[t] for t in range(3) if t not in (i, j)][0]
                coeffs[tercer] += 1
    elif k == 1:
        m = 1
        for p in small: m *= p
        if m > D: coeffs[big[0]] += 1
    elif k == 2:
        coeffs[small[0]] -= 1
    elif k == 3:
        for p in primes: coeffs[p] -= 1
    return coeffs

def formula_semiprime(primes, D):
    r, s = primes
    coeffs = {r: 0, s: 0}
    if r > D: coeffs[s] -= 1
    if s > D: coeffs[r] -= 1
    return coeffs

random.seed(228)
primes_pool = list(primerange(2, 5000))
tests3 = tests2 = fails = 0
cellcount = {}
for _ in range(4000):
    ps = sorted(random.sample(primes_pool, 3))
    D = random.choice([10, 30, 86, 158, 273, 500, 1000, 2000])
    a, b = T_coeffs(ps, D), formula_omega3(ps, D)
    tests3 += 1
    k = sum(1 for p in ps if p > D)
    m = 1
    for p in ps:
        if p <= D: m *= p
    cellcount[(k, m > D)] = cellcount.get((k, m > D), 0) + 1
    if a != b:
        fails += 1; print("FALLO Omega3", ps, D, a, b)
for _ in range(2000):
    ps = sorted(random.sample(primes_pool, 2))
    D = random.choice([10, 30, 86, 158, 273, 500, 1000, 2000])
    a, b = T_coeffs(ps, D), formula_semiprime(ps, D)
    tests2 += 1
    if a != b:
        fails += 1; print("FALLO semiprimo", ps, D, a, b)
print(f"Omega=3: {tests3} tests; semiprimos: {tests2} tests; fallos: {fails}")
print("Celdas (k, m>D) tocadas en Omega=3:", dict(sorted(cellcount.items())))
