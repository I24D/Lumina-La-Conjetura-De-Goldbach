"""Compara la suma por subconjuntos y por divisores. Sólo casos finitos."""
from math import log,prod,isqrt,fsum
from array import array
from pathlib import Path
from itertools import combinations
import csv

def check(b):
    if not b:
        raise ArithmeticError("discrepancia")

samples=[10000,16384,30030,68072,100000,200000,524288,999998,1000000,1000002,1021020]
upper=max(samples)
spf=array("I",range(upper+1))
for p in range(2,isqrt(upper)+1):
    if spf[p]==p:
        for j in range(p*p,upper+1,p):
            if spf[j]==j:
                spf[j]=p

def factors(n):
    while n>1:
        d=spf[n]
        yield d
        n//=d

def h(y):
    t=max(0,1-4*y)
    return t*t*(3+t)/4

def evaluate(n):
    f=tuple(factors(n))
    k=len(f)
    if k<2 or k>5 or len(set(f))<k:
        return 0,0.,0.
    L=log(n)
    x=[log(p)/L for p in f]
    if x[0]<.0001:
        return 0,0.,0.
    # Como cada exponente es positivo, sólo se añaden divisores de peso <1/4.
    selected=[(0.,1)]
    for u in x:
        selected.extend([(v+u,-s) for v,s in selected if v+u<.25])
    H=fsum(s*h(v) for v,s in selected)
    if n%97==1:
        diff=fsum((-1)**j*h(log(d)/L) for j in range(k+1)
                  for b in combinations(f,j) if (d:=prod(b))**4<n)
        check(abs(diff-H)<1e-9)
    w=0.
    if k==2:
        w=4*prod(x)
    if k==3:
        w=8*x[0]*x[1] if 2*x[2]>=1 else 2-4*sum(t*t for t in x)
    return k,L*H**2,L*w

c2=prod(1-1/(p-1)**2 for p in range(3,10**6+1) if spf[p]==p)
rows=[]
for N in samples:
    M=N/3*2*c2*prod((p-1)/(p-2) for p in set(factors(N)) if p>2)
    d55=d237=0.
    for n in range(N//3+1,N//2+1):
        q=N-n
        i,a,b=evaluate(n)
        if i<2:
            continue
        j,c,d=evaluate(q)
        if j<2:
            continue
        d55+=a*c*(1 if q==n else 2)
        if i+j<=7:
            d237+=b*c+(a*d if q!=n else 0.)
    rows.append([N,round(d55/M,9),round(d237/M,9)])
    print(*rows[-1])
with Path(__file__).with_name("muestras_25.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f)
    w.writerow(["N","D55/M","D23_7/M"])
    w.writerows(rows)
print("OK")

