"""Ensayos independientes del certificado. Python estándar. Datos de N finitos."""
from array import array
from math import log,prod,sqrt,isqrt,fsum,pi
from bisect import bisect_left,bisect_right
from itertools import combinations
from decimal import Decimal
from fractions import Fraction
import csv
from pathlib import Path

def check(b):
    if not b:
        raise ArithmeticError("discrepancia")

def parts(n,k,m=1):
    if k==1:
        if n>=m:
            yield (n,)
        return
    for a in range(m,n//k+1):
        for rest in parts(n-a,k-1,a):
            yield (a,)+rest

def transform(x):
    # Coeficientes de producto (1-X^a), evaluados contra la potencia truncada.
    n=sum(x)
    coeff=[1]+[0]*(n//2)
    for a in x:
        for j in range(n//2,a-1,-1):
            coeff[j]-=coeff[j-a]
    return sum(c*(n-2*j)**2 for j,c in enumerate(coeff))

def mesh():
    n=48
    total=0
    for k in range(1,12):
        counts=[0,0,0]
        for x in parts(n,k):
            total+=1
            h=transform(x)
            if k==1:
                check(h==n*n)
            if k==2:
                check(h==4*prod(x))
            if k==3:
                a,b,c=x
                check(h==(8*a*b if 2*c>=n else 2*n*n-4*sum(t*t for t in x)))
                check(0<=h*n<=18*a*b*c)
            if k>=4 and (k%2==0 or 2*x[-1]>=n):
                check(h==0)
            if k==5:
                check(h<=0)
            counts[1+(h>0)-(h<0)]+=1
        print("k",k,"neg cero pos",*counts)
    print("perfiles",total)

samples=sorted(set([10**j for j in range(4,8)]+[2**j for j in range(14,24)]+
                   [30030*i for i in (1,4,11,32,64,128,256)]+
                   [1000000+2*i for i in range(24)]+[9999998,68072,1000002,5000000]))

def sieve(upper):
    spf=array('I',range(upper+1))
    for j in range(2,isqrt(upper)+1):
        if spf[j]==j:
            for m in range(j*j,upper+1,j):
                if spf[m]==m:
                    spf[m]=j
    return spf,[j for j in range(2,upper+1) if spf[j]==j]

def factors(n):
    while n>1:
        p=spf[n]
        yield p
        n//=p

def solve(N):
    # Usar producto truncado en 10^6. Error relativo menor que 1/(10^6-1).
    M=N/3*2*c2*prod((p-1)/(p-2) for p in set(factors(N)) if p>2)
    g=s2=s3=p2=p3=p2full=p3full=0.
    for i in range(bisect_right(primes,N//3),bisect_left(primes,(2*N+2)//3)):
        q=primes[i]
        n=N-q
        check(3*n>N and 3*n<2*N)
        if spf[n]==n:
            g+=log(n)*log(q)
            continue
        p=tuple(factors(n))
        k=len(p)
        if k>3:
            continue
        unique=len(set(p))==k
        if k==2:
            term=4*prod(map(log,p))*log(q)/log(n)
            p2full+=term if unique else term/2
            if unique:
                p2+=term
        if k==3:
            term=18*prod(map(log,p))*log(q)/log(n)**2
            p3full+=term if unique else (term/6 if p[0]==p[2] else term/2)
            if unique:
                p3+=term
        if not unique:
            continue
        # Segunda evaluación por divisores con producto <= sqrt(n).
        v=fsum((-1)**j*(log(n)-2*log(d))**2
               for j in range(k+1) for sub in combinations(p,j)
               if (d:=prod(sub))**2<=n)*log(q)/log(n)
        if k==2:
            check(abs(v-term)<1e-9)
            s2+=v
        else:
            a,b,c=map(log,p)
            w=8*a*b if p[2]**2>=n else 2*log(n)**2-4*(a*a+b*b+c*c)
            check(abs(v-w*log(q)/log(n))<1e-9 and v<=term+1e-9)
            s3+=v
    check(abs(s2-p2)<1e-6 and s3<=p3+1e-6)
    return [N]+[round(v/M,9) for v in (g,s2,s3,s2+s3,p2+p3,p2full+p3full,g+s2+s3)]

if __name__=='__main__':
    mesh()
    spf,primes=sieve(max(samples))
    c2=prod(1-1/(p-1)**2 for p in primes if 2<p<=10**6)
    rows=[solve(n) for n in samples]
    header=['N','G/M','C2/M','C3/M','C23/M','P_distintos/M','P_todos/M','(G+C23)/M']
    with Path(__file__).with_name('muestras_23.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(len(rows),"casos finitos. Extremos de la muestra:")
    for j,name in enumerate(header[1:],1):
        print(name,min((r[j],r[0]) for r in rows),max((r[j],r[0]) for r in rows))
    print('OK')

