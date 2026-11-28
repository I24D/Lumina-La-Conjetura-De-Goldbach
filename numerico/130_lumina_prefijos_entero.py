#!/usr/bin/env python3
"""Exact first-failure prefix regrouping for the layer net (A=3, E0).
No full Boolean lattice needed except in independent small-case tests.
"""
from fractions import Fraction as F
from math import prod, gcd, isqrt
from collections import defaultdict
import sys

def primes(z):
    a=bytearray(b'\1')*z; a[:2]=b'\0\0'
    for p in range(2,isqrt(z-1)+1):
        if a[p]: a[p*p:z:p]=b'\0'*((z-1-p*p)//p+1)
    return [p for p in range(5,z) if a[p]]

def layer(z,L,P):
    pi=prod((F(q-2,q-1) for q in P),start=F(1)); out=[]
    P=P[::-1]
    def rec(i,r,pf,phi,pi_r):
        for j in range(i,len(P)):
            p=P[j]; t=r*p; ps=pf+(p,)
            if t*z>L or (len(ps)%2 and t*p*p>=L): continue
            pt=pi_r*F(p-1,p-2)
            if L*L<t*t*z**3 and pt<F(1,2) and any(q not in ps and t*q**3<L for q in P):
                out.append((t,ps,phi*(p-1)))
            rec(j+1,t,ps,phi*(p-1),pt)
    rec(0,1,(),1,pi)
    return out

def net(z,L,P,C):
    P=P[::-1]; D=prod(q-1 for q in P)
    lo=prod(q-2 for q in P); hi=1; H={}; scale={}
    for p in P:
        lo//=p-2; hi*=p-1; scale[p]=hi
        h=defaultdict(int)
        for r,pf,phi in C:
            big=prod(q for q in pf if q>=p)
            small=prod(q-2 for q in pf if q<p)
            h[big]+=(-1)**sum(q>=p for q in pf)*(lo//small)
        H[p]=h
    ans=n=active=0
    def rec(i,b,phi,k,divs):
        nonlocal ans,n,active
        for j in range(i,len(P)):
            p=P[j]; c=b*p; fc=phi*(p-1)
            cd=divs+[d*p for d in divs]
            if (k+1)%2 and c*p*p>=L:
                n+=1; inner=sum(H[p].get(d,0) for d in cd)
                if inner: active+=1
                ans+=(scale[p]//fc)*inner
            else: rec(j+1,c,fc,k+1,cd)
    rec(0,1,1,0,[1])
    return F(ans,D),n,active

def lam(pf):
    t=1; v=1
    for i,p in enumerate(pf):
        t*=p
        if i%2==0: v=max(v,t*p*p)
    return max(v,t)

def direct(z,L,P,C):
    enum=[(1,(),1,1)]
    for p in P[::-1]:
        enum += [(d*p,pf+(p,),-mu,phi*(p-1)) for d,pf,mu,phi in enum]
    visible={d for d,pf,mu,phi in enum if lam(pf)<L}
    return sum((-F(mu,phi*phir) for r,pf,phir in C for d,dp,mu,phi in enum if gcd(r,d)==1 and r*d not in visible),F(0))

def prime64(n):
    if n<2:return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True

def frame_level(z,target):
    s=max(z,z**5//target)
    while not prime64(s):s+=1
    # A frame: D=z^5, z <= s < floor(z^(10/3)).
    assert s>=z and s**3<z**10
    return z**5//s,s

def main():
    for z,L in [(37,1286),(37,1358),(37,1437),(37,1529),(53,2585),(53,2745),(61,3926)]:
        P=primes(z); C=layer(z,L,P); a,n,k=net(z,L,P,C); b=direct(z,L,P,C)
        assert a==b
        print(f"exact z={z} L={L} layer={len(C)} prefixes={n} active={k} diff={a-b} PASS",flush=True)
    for z in [97,127,151,199,251,499,997,1999]:
        P=primes(z); qc=prod((1-F(1,p-1)+F(1,(p-1)**2) for p in P),start=F(1))
        pairs=sorted(set(frame_level(z,t) for t in (z*z-1,z*z,z*z+1,3*z*z//4,5*z*z//4,2*z*z,isqrt(z**5))))
        vals=[]
        for L,s in pairs:
            C=layer(z,L,P); a,n,k=net(z,L,P,C); vals.append((a/qc,L,s,len(C),n,k))
        v=max(vals); w=min(vals)
        print(f"z={z} levels={len(vals)} max={float(v[0]):.9f} L={v[1]} s={v[2]} layer={v[3]} prefixes={v[4]} active={v[5]} min={float(w[0]):.9f}",flush=True)
    print("PASS",flush=True)
if __name__=="__main__":main()
