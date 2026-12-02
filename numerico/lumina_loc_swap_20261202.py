"""Exact integer tests for LOC recursion and conductor replacement, 2026-12-02."""
import numpy as np
from math import prod,isqrt
from fractions import Fraction
from random import Random

def primes(z):return [p for p in range(5,z) if all(p%d for d in range(2,isqrt(p)+1))]
def setup(ps):
 n=1<<len(ps);r=[1]*n;ph=[1]*n;lam=[1]*n;A=[0]*n;B=[0]*n
 for m in range(1,n):
  i=m.bit_length()-1;t=m^(1<<i);p=ps[i];r[m]=r[t]*p;ph[m]=ph[t]*(p-1);A[m]=max(p**3,p*B[t]);B[m]=p*A[t];lam[m]=max(r[m],A[m])
 return r,ph,lam
def zeta(x,ps,weighted=False):
 x=np.array(x,dtype=object)
 for i,p in enumerate(ps):
  v=x.reshape(-1,2,1<<i);v[:,1,:]+=v[:,0,:]*(p-1 if weighted else 1)
 return x
def step(ps,L,C):
 R=ps[1:];r,ph,lam=setup(ps);n=len(r)//2;full=n-1
 C0={c>>1 for c in C if not c&1};C1={c>>1 for c in C if c&1}
 U0=zeta([int(m in C0) for m in range(n)],R)>0;U1=zeta([int(m in C0 or m in C1) for m in range(n)],R)>0
 f=[(-1)**m.bit_count() if lam[2*m]>=L else 0 for m in range(n)];g=[int(lam[2*m]<L<=lam[2*m+1]) for m in range(n)];assert all(not m.bit_count()%2 for m in range(n) if g[m]);Zf=zeta(f,R);Zg=zeta(g,R);F=zeta(f,R,True);G=zeta(g,R,True);assert all(v<=0 for v in Zf)
 w=[ph[2*(full^m)] for m in range(n)];K=-sum(w[m]*Zf[m] for m in range(n) if U0[m]);T=sum(w[m]*f[m] for m in range(n) if U1[m] and not U0[m]);B=-sum(F[full^c] for c in C1);D=sum(w[m]*(Zg[m]-g[m]) for m in range(n) if U1[m])-sum(G[full^c] for c in C0);assert min(K,B,D)>=0
 return (T,B,K,D,ph[-2]),C0
def windows(z):
 ps=primes(z);r,ph,lam=setup(ps);P=Fraction(prod(p-2 for p in ps),prod(p-1 for p in ps));W=[]
 for m in range(1,len(r)-1):
  if 2*P*Fraction(ph[m],prod(p-2 for i,p in enumerate(ps) if m>>i&1))>=1:continue
  s=next(p for i,p in enumerate(ps) if not m>>i&1);a=max(lam[m]+1,z*r[m],r[m]*s**3+1);b=min(z**4,isqrt(z**3*r[m]**2-1))
  if a<=b:W.append((m,a,b))
 return ps,W
def scan(z,limit):
 ps,W=windows(z);ev=sorted({x for _,a,b in W for x in (a,b)});rng=Random(382);ev=ev if len(ev)<=limit else rng.sample(ev,limit);counts=[0]*5;examples=[None]*5
 for L in ev:
  C={m for m,a,b in W if a<=L<=b};P=[p for p in ps if p**3<L];assert all(c<1<<len(P) for c in C)
  while P and C:
   (T,B,K,D,den),C0=step(P,L,C);counts[0]+=1
   for i,test in enumerate([T>K,B>D,T+B>K+D,T>0],1):
    if test:
     counts[i]+=1
     if examples[i] is None:examples[i]=(z,L,P[0],len(C),[str(Fraction(x,den)) for x in (T,B,K,D)])
   P=P[1:];C=C0
 print('recursion',z,len(ev),counts,examples,flush=True)
def check(z,lim):
 ps,W=windows(z);ev=sorted({x for _,a,b in W for x in (a,b)});ev=Random(382).sample(ev,min(lim,len(ev)));counts=[0]*7
 for L in ev:
  P=[p for p in ps if p**3<L];C={m for m,a,b in W if a<=L<=b}
  while P and C:
   s=P[0];r,ph,lam=setup(P);C0={m>>1 for m in C if not m&1};C1={m>>1 for m in C if m&1};counts[0]+=1
   R=P[1:];f=len(R);U0=zeta([int(m in C0) for m in range(1<<f)],R)>0;U1=zeta([int(m in C0 or m in C1) for m in range(1<<f)],R)>0
   for c in C1:
    counts[1]+=1;v=r[2*c];X=0
    for i,x in enumerate(R):
     if c>>i&1 or (c and (1<<i)>=c&-c):continue
     if z*x*v>L or 125*x*v>=L:continue
     if not c.bit_count()%2 and x**3*v>=L:continue
     assert (c|1<<i) in C0,(z,L,s,v,x);X|=1<<i;counts[2]+=1
    if X:counts[3]+=1
    for n in range(1<<f):
     if U1[n] and not U0[n] and n&c==c:
      assert not n&X
      counts[4]+=1
      if lam[2*n]>=L:
       counts[5]+=1
       if not X:counts[6]+=1
   P=R;C=C0
 print('replacement',z,counts,flush=True)
if __name__=='__main__':
 for z in [31,37,41,43,47,53,59,61]:scan(z,20)
 for z in [31,37,41,43,47,53,59,61]:check(z,10)
