#!/usr/bin/env python3
"""V2/V3/V4 numerico (floats), q=5, p=7 (permitidos: primos>=11 para d'';
A_{5,7}: n libres de cuadrados con gcd(n,210)=1).
- K_A(x) = A(x)*ln x ; K_T(y) = T_full(y;qp)*ln y ; comparar K_A con e^gamma*K_T.
- Para (y,alpha): X=y^alpha; S_y por generacion recursiva de d''; descomposicion
  S_y = A(X) + suma_l; cociente S_y/T_full contra e^gamma/alpha."""
import sys
from math import log, gcd
sys.setrecursionlimit(100000)

LIM = 1_100_000
# criba: mu y phi
mu = [1]*(LIM+1); phi = list(range(LIM+1)); is_comp = [False]*(LIM+1)
primes = []
for i in range(2, LIM+1):
    if not is_comp[i]:
        primes.append(i); mu[i] = -1
        for j in range(i, LIM+1, i): phi[j] -= phi[j]//i
    for pr in primes:
        if i*pr > LIM: break
        is_comp[i*pr] = True
        if i % pr == 0:
            mu[i*pr] = 0; break
        mu[i*pr] = -mu[i]
# A_{5,7}: prefijo
A = [0.0]*(LIM+1)
s = 0.0
for n in range(1, LIM+1):
    if mu[n] != 0 and gcd(n, 210) == 1:
        s += mu[n]/phi[n]
    A[n] = s

EG = 1.7810724179901979  # e^gamma
print("== V3: constantes ==")
for x in [10**3, 10**4, 10**5, 10**6]:
    print(f"A({x})*ln x = {A[x]*log(x):.5f}")
def Tfull(y):
    t = 1.0
    for l in primes:
        if l >= y: break
        if l >= 11: t *= (l-2)/(l-1)
    return t
for y in [1009, 10007, 100003]:
    kt = Tfull(y)*log(y)
    print(f"T_full({y})*ln y = {kt:.5f}   e^gamma*K_T = {EG*kt:.5f}")

print("== V4/V2: cociente y descomposicion ==")
def S_fiber(y, X):
    pr = [l for l in primes if 11 <= l < y]
    tot = 1.0; cnt = 1
    def rec(start, n, val):
        nonlocal tot, cnt
        for i in range(start, len(pr)):
            l = pr[i]
            if n*l > X: break
            v = val * (-1.0/(l-1))
            tot += v; cnt += 1
            rec(i+1, n*l, v)
    rec(0, 1, 1.0)
    return tot, cnt

for (y, alpha) in [(1009, 1.25), (1009, 1.5), (1009, 1.75), (10007, 1.5)]:
    Xf = y**alpha; X = int(Xf)
    Sy, cnt = S_fiber(y, X)
    tf = Tfull(y)
    AX = A[X]
    lsum = 0.0
    for l in primes:
        if l < y: continue
        if l > X: break
        if l % 5 == 0 or l % 7 == 0: continue
        lsum += A[int(Xf/l)]/(l-1)
    pred = EG/alpha
    print(f"y={y} alpha={alpha} X={X} d'' generados=chequeados={cnt}")
    print(f"  S_y={Sy:.6f}  A(X)={AX:.6f}  suma_l={lsum:.6f}  residuo_id={Sy-(AX+lsum):.2e}")
    print(f"  A(X)*alpha*ln y={AX*alpha*log(y):.4f}   suma_l*alpha*ln y={lsum*alpha*log(y):.4f}"
          f"   (ln ln y={log(log(y)):.3f})")
    print(f"  S_y/T_full={Sy/tf:.4f}   e^gamma/alpha={pred:.4f}   error_rel={(Sy/tf-pred)/pred:+.3f}")
