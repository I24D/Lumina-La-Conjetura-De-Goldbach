"""LOC-flat: exact elimination of the least prime.
Reproduces the recurrence and finite tests in notas/2026-12-02_LUMINA_LOC_recursion.md.
Python standard library only. No floating-point comparisons.
"""
from fractions import Fraction as F
from math import prod,isqrt
from random import Random

def setup(ps):
    n=1<<len(ps)
    r=[1]*n;phi=[1]*n;lam=[1]*n;A=[0]*n;B=[0]*n
    for m in range(1,n):
        i=m.bit_length()-1;t=m^(1<<i);p=ps[i]
        r[m]=r[t]*p;phi[m]=phi[t]*(p-1)
        A[m]=max(p**3,p*B[t]);B[m]=p*A[t];lam[m]=max(r[m],A[m])
    return r,phi,lam

def zeta(a,k):
    a=a[:]
    for i in range(k):
        bit=1<<i
        for m in range(len(a)):
            if m&bit:a[m]+=a[m^bit]
    return a

def calc(ps,L,C):
    r,phi,lam=setup(ps);N=len(r);k=len(ps);D=phi[-1]
    U=[v>0 for v in zeta([int(m in C) for m in range(N)],k)]
    f=[(-1)**m.bit_count() if lam[m]>=L else 0 for m in range(N)]
    z=zeta(f,k)
    J=[z[m]-f[m]-sum(f[m^c] for c in C if m&c==c) for m in range(N)]
    E=F(sum(J[m]*(D//phi[m]) for m in range(N) if U[m]),D)
    return E,U,f,z,phi,lam

def rec(ps,L,C):
    E,U,f,z,phi,lam=calc(ps,L,C)
    s=ps[0];q=F(1,s-1);P=ps[1:];N=1<<len(P)
    C0={c>>1 for c in C if not c&1};C1={c>>1 for c in C if c&1}
    E0,U0,f0,z0,wden,lam0=calc(P,L,C0)
    U1=[U[2*m+1] for m in range(N)]
    cross=[int(lam[2*d]<L<=lam[2*d+1]) for d in range(N)]
    assert all(not d.bit_count()%2 for d in range(N) if cross[d])
    Zcross=zeta(cross,len(P))
    assert all(z0[m]<=0 for m in range(N))
    Dcross=sum((F(Zcross[m]-cross[m]-sum(cross[m^c] for c in C0 if m&c==c),wden[m]) for m in range(N) if U1[m]),F(0))
    K0=-sum((F(z0[m],wden[m]) for m in range(N) if U0[m]),F(0))
    T=sum((F(f0[m],wden[m]) for m in range(N) if U1[m] and not U0[m]),F(0))
    B=-sum((F(f0[m^c],wden[m]) for m in range(N) for c in C1 if m&c==c),F(0))
    assert K0>=0 and Dcross>=0 and B>=0
    assert E==(1-q)*E0+q*(T+B-K0-Dcross)
    return E,E0,T,B,K0,Dcross

def test():
    rng=Random(42);ct=0;fail=0;sing=0;examples=[]
    for ps in [[5,7,11,13,17,19,23],[5,7,11,13,17,19,23,29],[7,11,13,17,19,23]]:
        r,phi,lam=setup(ps);N=len(r)
        for _ in range(250):
            L=rng.randint(ps[-1]**3+1,min(r[-1],10000000))
            pool=[m for m in range(1,N) if lam[m]<L]
            if not pool:continue
            C=set(rng.sample(pool,min(len(pool),rng.randint(1,8))))
            rec(ps,L,C);ct+=1
            good=[m for m in pool if m!=N-1 and r[m]*next(p for i,p in enumerate(ps) if not m>>i&1)**3<L]
            if good:
                c=rng.choice(good);v=calc(ps,L,{c})[0];sing+=1
                if v>0:
                    fail+=1
                    if len(examples)<5:examples.append((ps,L,r[c],v))
    print('recursive identity exact checks',ct,'singleton C4',sing,'fails',fail,'examples',examples)

def primes(z):
    return [p for p in range(5,z) if all(p%d for d in range(2,isqrt(p)+1))]

def real(z,L):
    allow=primes(z);ps=[p for p in allow if p**3<L]
    r,phi,lam=setup(ps);C=set()
    for m in range(1,len(r)):
        v=r[m];absent=[p for p in allow if v%p]
        if absent and lam[m]<L and z*v<=L and L*L<z**3*v*v and v*absent[0]**3<L and prod((F(p-2,p-1) for p in absent),start=F(1))<F(1,2):C.add(m)
    return ps,C

def chain(z,L):
    p,C=real(z,L)
    while p and C:
        E,E0,T,B,K,D=rec(p,L,C)
        yield p[0],len(C),any(c&1 for c in C),T+B-K-D,E,E0
        p=p[1:];C={c>>1 for c in C if not c&1}

def scan(zs,nsample):
    rng=Random(20261202)
    for z in zs:
        ps=primes(z);r,phi,lam=setup(ps);Pi=F(prod(p-2 for p in ps),prod(p-1 for p in ps))
        ev=set()
        for m in range(1,len(r)-1):
            if 2*Pi*F(phi[m],prod(ps[i]-2 for i in range(len(ps)) if m>>i&1))>=1:continue
            s=next(p for i,p in enumerate(ps) if not m>>i&1)
            a=max(lam[m]+1,z*r[m],r[m]*s**3+1);b=isqrt(z**3*r[m]**2-1)
            if a<=min(b,z**4):ev.update([a,min(b,z**4)])
        sample=rng.sample(sorted(ev),min(nsample,len(ev)))
        steps=levels=active=0;bad=[];epos=[]
        for L in sample:
            if not real(z,L)[1]:continue
            levels+=1
            for p,c,a,R,E,E0 in chain(z,L):
                steps+=1;active+=a
                if R>0:bad.append((L,p,c,str(R),str(E),str(E0)))
                if E0>0:epos.append((L,p,str(E0)))
        print(z,'levels',levels,'steps',steps,'active',active,'bad R',len(bad),'bad E0',len(epos),'examples',bad[:3],epos[:3],flush=True)

if __name__=='__main__':
    test()
    cases=[(43,521362),(43,427749),(47,711774),(53,1083840),(61,38694728),(61,302215487),(71,14632)]
    rows=[row for z,L in cases for row in chain(z,L)]
    print('named levels',len(cases),'steps',len(rows),'positive R',sum(row[3]>0 for row in rows),'positive E0',sum(row[5]>0 for row in rows))
    scan([31,37,41,43,47],20)
    scan([53,59,61],5)
    E=rec([5,7,11,13,17,19,23,29],286882,{3})
    assert E[0]==F(2807,7299072)
    print('artificial singleton C4 counterexample',E)
