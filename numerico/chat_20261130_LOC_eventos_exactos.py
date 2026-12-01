#!/usr/bin/env python3
"""Certificacion finita de W5, COUNT y LOCplano por todos los eventos de L.
Integers only; numpy int64 is bounded explicitly. No float screening.
Usage: python chat_20261130_LOC_eventos_exactos.py [z ...]
Default 26..49. For z<=25 C is empty by C2+C4.
"""
from math import prod,isqrt
from fractions import Fraction
import numpy as np
import sys

def primes(z):
    return [p for p in range(5,z) if all(p%d for d in range(2,isqrt(p)+1))]

def subsets(m):
    s=m
    while True:
        yield s
        if s==0: break
        s=(s-1)&m

class Frame:
    def __init__(self,z):
        self.z=z;self.P=primes(z);k=len(self.P);self.k=k
        N=1<<k;self.N=N;self.full=N-1;self.idx=np.arange(N,dtype=np.int64)
        assert 3*prod(self.P)<2**63
        r=[1]*N;phi=[1]*N;lam=[1]*N;a=[0]*N;bb=[0]*N;pop=[0]*N;pn=[1]*N
        for m in range(1,N):
            j=m.bit_length()-1;q=self.P[j];t=m^(1<<j)
            r[m]=r[t]*q;phi[m]=phi[t]*(q-1);pn[m]=pn[t]*(q-2)
            pop[m]=pop[t]+1;a[m]=max(q**3,q*bb[t]);bb[m]=q*a[t];lam[m]=max(r[m],a[m])
        self.top=max(lam)
        assert self.top+1<2**63
        self.D=phi[-1];self.r=r;self.phi=phi;self.pop=np.array(pop,dtype=np.int8)
        self.lam=np.array(lam,dtype=np.int64)
        self.lo=np.full(N,1,dtype=np.int64);self.hi=np.zeros(N,dtype=np.int64)
        events={1,*[v+1 for v in lam]}
        for m in range(1,N-1):
            comp=self.full^m
            if 2*pn[comp]>=phi[comp]:continue
            q=self.P[(comp&-comp).bit_length()-1]
            l=max(lam[m]+1,z*r[m],r[m]*q**3+1);h=isqrt(z**3*r[m]**2-1)
            if l<=h and l<=self.top:
                self.lo[m]=l;self.hi[m]=min(h,self.top)
                events.update((l,min(h,self.top)+1))
        self.events=sorted(e for e in events if e<=self.top+1)
        self.ph=np.array(phi,dtype=np.int64)
    def evaluate(self,L,detail=False):
        k=sum(p**3<L for p in self.P);N=1<<k;full=N-1;P=self.P[:k];idx=self.idx[:N]
        C=(self.lo[:N]<=L)&(L<=self.hi[:N]);nc=int(C.sum())
        if not nc:return None
        S=self.lam[:N]<L;B=idx[(~S)&S[idx^(idx&-idx)]&(idx>0)];D=self.phi[full]
        U=C.astype(np.int64)
        for j in range(k):
            t=U.reshape(-1,2,1<<j);t[:,1,:]|=t[:,0,:]
        am=U.copy();ap=U.copy();an=np.zeros(N,dtype=np.int64)
        ac=an.copy();aa=an.copy();dl=1
        for j,p in enumerate(P):
            bs=B[(B&-B)==1<<j]
            if len(bs):
                an[bs]=am[bs]*(D//self.ph[bs]//dl)
                v=C.astype(np.int64)
                for i,q in enumerate(P):
                    t=v.reshape(-1,2,1<<i);t[:,1,:]+=(q-2 if i<j else q-1)*t[:,0,:]
                ac[bs]=v[full^bs]
            t=am.reshape(-1,2,1<<j);t[:,0,:]=(p-1)*t[:,0,:]-t[:,1,:]
            dl*=p-1
        dl=D
        for j in reversed(range(k)):
            p=P[j];dl//=p-1;bs=B[(B&-B)==1<<j];aa[bs]=ap[bs]*dl
            t=ap.reshape(-1,2,1<<j);t[:,0,:]=(p-1)*t[:,0,:]+t[:,1,:]
        K=an+ac-aa
        assert np.all(self.pop[B]%2==1)
        W=B[self.pop[B]>=5];pos=B[K[B]>0];neg=W[K[W]<0];pos3=pos[self.pop[pos]==3]
        pm=sum(map(int,K[pos]));p3=sum(map(int,K[pos3]))
        nm=-sum(map(int,K[neg]));total=sum(map(int,K[B]));bad=W[K[W]>0]
        result=(nc,len(B),len(W),D,total,pm,p3,nm,len(bad))
        if detail:
            return result,[(self.r[m],int(an[m]),int(ac[m]),int(aa[m]),int(K[m])) for m in B],[self.r[m] for m in idx[C]]
        return result

def run(z):
    f=Frame(z);nonempty=bad=badA=badCOUNT=badCOUNTA=badLOC=0
    minratio=None;minA=None;firstW=None;tested=0;testedA=0
    for L in f.events:
        r=f.evaluate(L);tested+=1;testedA+=L<=z**4
        if r is None:continue
        nonempty+=1;nc,nb,nw,D,E,pm,p3,nm,w=r
        if w:bad+=1;badA+=L<=z**4;firstW=firstW or L
        if E>0:badLOC+=1;print('LOC COUNTEREXAMPLE',z,L,r,flush=True)
        # Stronger COUNT: all positives, even if W5 fails.
        if nw and pm:
            ratio=Fraction(nm,pm)
            if minratio is None or ratio<minratio[0]:minratio=(ratio,L)
            if L<=z**4 and (minA is None or ratio<minA[0]):minA=(ratio,L)
            if nm<pm:
                badCOUNT+=1;badCOUNTA+=L<=z**4
                print('COUNT COUNTEREXAMPLE',z,L,r,flush=True)
    print(z,'events',tested,'events_A',testedA,'nonempty',nonempty,'W5fail',bad,'W5fail_A',badA,'COUNTfail',badCOUNT,'COUNTfail_A',badCOUNTA,'LOCfail',badLOC,'minratio',minratio,'minA',minA,'firstW',firstW,flush=True)
    return tested,testedA,nonempty,bad,badA,badCOUNT,badLOC

def direct_J(z,L):
    f=Frame(z);result,rows,C=f.evaluate(L,True)
    cs={f.r.index(c) for c in C};S=[x<L for x in f.lam]
    P=[p for p in f.P if p**3<L];N=1<<len(P);D=f.phi[N-1];total=0
    for n in range(N):
        if not any(n&c==c for c in cs):continue
        j=sum((-1)**d.bit_count() for d in subsets(n) if not S[d] and (n^d) and (n^d) not in cs)
        total+=j*(D//f.phi[n])
    assert total==result[4]
    print('J direct',z,L,Fraction(total,D),'COUNTratio',Fraction(result[7],result[5]) if result[5] else None)
    return result,rows,C

if __name__=='__main__':
    zs=list(map(int,sys.argv[1:])) or list(range(26,50))
    totals=[0]*7
    for z in zs:
        totals=[a+b for a,b in zip(totals,run(z))]
    print('TOTAL events, events_A, nonempty, W5fail, W5fail_A, COUNTfail, LOCfail:',totals)
    for z,L in [(31,1527),(37,677876),(41,518376),(43,427749),(43,521362),(43,946039268),(47,568067),(49,699126)]:
        direct_J(z,L)
    r,rows,C=direct_J(43,946039268)
    assert C==[5107219,6951967] and r[4]==-3484741 and r[8]==1
    print('W5 witness:',[(x[0],Fraction(x[-1],r[3])) for x in rows if x[-1]>0], 'C=',C)
