"""Doc 227, chequeos [N] puntuales (no barridos):
(A) Errata E1: marginales izq/der de noC bajo (A,A) en el diseno del doc 225:
    recomputo por fila Sigma(AA&nc_izq) y Sigma(AA&nc_der) y comparo con aa_ncL del CSV.
(B) Identidad del estrato p^2: U_D(p^2 w) = log p * M_D(w) - sum_{d|w, D/p<d<=D} mu(d) log(pw/d)
    para p>z, p no divide a w, por enumeracion directa de divisores.
(C) Identidad de dos terminos en forma divisor: U_D(pu) = log p*M_D(u) - W~(u),
    W~(u) = sum_{d|u, D/p<d<=D} mu(d) log(u/d), p>z, p no divide a u.
"""
import sys, math, random
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/goldbach/g220')
import core
from core import _init_global, J_range

_init_global(1200000)
mu = core._mu

def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return ds

def U(n, D):
    return sum(mu[d] * math.log(n / d) for d in divisors(n) if d > D)

def M(n, D):
    return sum(mu[d] for d in divisors(n) if d > D)

def Wt(n, D, p):
    return sum(mu[d] * math.log(n / d) for d in divisors(n) if D / p < d <= D)

random.seed(227)
# (C) identidad dos terminos
worst = 0.0
for _ in range(400):
    p = random.choice([7, 11, 13, 17, 19, 23, 29, 31, 37])
    u = random.randint(2, 3000)
    if u % p == 0:
        continue
    D = random.choice([22, 40, 55, 80, 111, 200])
    lhs = U(p * u, D)
    rhs = math.log(p) * M(u, D) - Wt(u, D, p)
    worst = max(worst, abs(lhs - rhs))
print(f"(C) dos terminos: peor error {worst:.3e} (400 tests)")

# (B) identidad estrato p^2: U_D(p^2 w) = log p*M_D(w) - sum_{D/p<d<=D} mu(d) log(pw/d)
def Wt2(w, D, p):
    return sum(mu[d] * math.log(p * w / d) for d in divisors(w) if D / p < d <= D)
worst = 0.0
for _ in range(400):
    p = random.choice([7, 11, 13, 17, 19, 23, 29, 31, 37])
    w = random.randint(2, 800)
    if w % p == 0:
        continue
    D = random.choice([22, 40, 55, 80, 111, 200])
    lhs = U(p * p * w, D)
    rhs = math.log(p) * M(w, D) - Wt2(w, D, p)
    worst = max(worst, abs(lhs - rhs))
print(f"(B) estrato p^2: peor error {worst:.3e} (400 tests)")

# (A) marginales del doc 225 por fila
import csv
NPMAX = 50000 // 7 + 2
spf = np.zeros(NPMAX + 1, dtype=np.int64)
for q in range(2, NPMAX + 1):
    if spf[q] == 0:
        spf[q] = q
        if q * q <= NPMAX:
            for m in range(q * q, NPMAX + 1, q):
                if spf[m] == 0:
                    spf[m] = q
lam_pos = np.zeros(NPMAX + 1, dtype=bool)
for q in range(2, NPMAX + 1):
    if spf[q] == q:
        pk = q
        while pk <= NPMAX:
            lam_pos[pk] = True
            if pk > NPMAX // q: break
            pk *= q
is_prime = (spf == np.arange(NPMAX + 1)) & (np.arange(NPMAX + 1) >= 2)
Carr = (~lam_pos) & (~is_prime) & (np.arange(NPMAX + 1) > 1)
ncarr = ~Carr

rows = list(csv.DictReader(open('/home/hatch/workspace/goldbach/g225/225_pairs.csv')))
random.seed(225)
sample = [r for r in rows if (int(r['z']), int(r['p'])) in {(5, 7), (5, 13), (11, 13)}]
sample = random.sample(sample, 15)
print("(A) fila (z,N,p): aa(CSV) aa_ncL(CSV) | izq recalc | der recalc | iguales?")
allok = True
for r in sample:
    z, N, p, D = int(r['z']), int(r['N']), int(r['p']), int(r['D'])
    lo, hi = J_range(N)
    start = ((lo + p - 1) // p) * p
    idx = np.arange(start, hi, p)
    n1 = idx // p; m1 = (N - idx) // p
    B = max(z, D / p)
    Aarr = (spf > B); Aarr[0] = False; Aarr[1] = True
    AA = Aarr[n1] & Aarr[m1]
    left = int((AA & ncarr[n1]).sum()); right = int((AA & ncarr[m1]).sum())
    aa = int((AA).sum())
    ok = (left == right) and (left == int(r['aa_ncL'])) and (aa == int(r['aa']))
    allok &= ok
    print(f"  ({z},{N},{p}): {r['aa']} {r['aa_ncL']} | {left} | {right} | {ok}")
print("(A) todas las filas de la muestra:", allok)
