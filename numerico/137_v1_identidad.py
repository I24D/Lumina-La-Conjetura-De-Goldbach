#!/usr/bin/env python3
"""V1: verificacion exacta (fracciones) de la identidad de Lumina Chat:
   S_y(X) = A_{q,p}(X) + sum_{y<=l<=X} A_{q,p}(X/l)/(l-1),
   valida para X < y^2. A_{q,p}(x) = sum_{n<=x} mu(n)/phi(n) sobre n libres
   de cuadrados, primos >= 5, coprimos con qp. S_y: mismos n con primos < y.
   Tambien se verifica la particion: cada n de A(X) tiene 0 o exactamente 1
   primo >= y (unicidad de l)."""
from fractions import Fraction
from math import gcd, isqrt

def primes_upto(n):
    s = [True]*(n+1); s[0:2] = [False, False]
    for i in range(2, isqrt(n)+1):
        if s[i]:
            s[i*i::i] = [False]*len(s[i*i::i])
    return [i for i, v in enumerate(s) if v]

def sqfree_factorizations(limit, primes):
    """Genera (n, mu/phi como Fraction) para n<=limit libres de cuadrados
    con factores en `primes`. Devuelve lista ordenada por n."""
    out = [(1, Fraction(1))]
    def rec(start, n, val):
        for i in range(start, len(primes)):
            p = primes[i]
            if n*p > limit: break
            rec(i+1, n*p, val * Fraction(-1, p-1))
            out.append((n*p, val * Fraction(-1, p-1)))
    rec(0, 1, Fraction(1))
    return sorted(out)

def check(q, p, y, alpha):
    X = int(y**alpha)
    assert X < y*y
    pr = [l for l in primes_upto(X) if l >= 5 and (l % q) and (l % p)]
    terms = sqfree_factorizations(X, pr)  # todos los n permitidos <= X
    # A(X) y S_y(X)
    A = sum(v for _, v in terms)
    S = sum(v for n, v in terms if all(f < y for f in fac[n]))
    # suma sobre l
    from bisect import bisect_right
    ns = [n for n, _ in terms]
    pref = [Fraction(0)]
    for _, v in terms: pref.append(pref[-1] + v)
    def Aof(t):  # suma n <= t
        return pref[bisect_right(ns, t)]
    lsum = Fraction(0)
    ls = [l for l in primes_upto(X) if l >= y and l >= 5 and (l % q) and (l % p)]
    for l in ls:
        lsum += Aof(X // l) / (l - 1)
    rhs = A + lsum
    # particion: contar n con >=1 primo >= y y con >=2 primos >= y
    n_ge1 = sum(1 for n, _ in terms if any(f >= y for f in fac[n]))
    n_ge2 = sum(1 for n, _ in terms if sum(1 for f in fac[n] if f >= y) >= 2)
    ok = (S == rhs)
    print(f"q={q} p={p} y={y} alpha={alpha} X={X}: generados=chequeados={len(terms)} "
          f"n(>=1 primo>=y)={n_ge1} n(>=2)={n_ge2} S_y={float(S):.6f} RHS={float(rhs):.6f} "
          f"dif_exacta={S - rhs} IDENTIDAD={'OK' if ok else 'FALLA'}")
    return ok

# factorizaciones para la particion (primos >=5 cualesquiera hasta X)
def build_fac(limit):
    pr = primes_upto(limit)
    fac = {1: []}
    def rec(start, n, fs):
        for i in range(start, len(pr)):
            pp = pr[i]
            if n*pp > limit: break
            fac[n*pp] = fs + [pp]
            rec(i+1, n*pp, fs + [pp])
    rec(0, 1, [])
    return fac

fac = build_fac(400)
allok = True
for (q, p, y, a) in [(11,13,7,1.5), (5,7,11,1.5), (5,11,13,1.25), (5,11,13,1.75),
                     (7,11,13,1.5), (5,7,11,1.25), (5,7,11,1.75), (13,17,11,1.5),
                     (5,7,13,1.1), (5,7,13,1.9)]:
    allok &= check(q, p, y, a)
print("TODAS:", "OK" if allok else "ALGUNA FALLA")
