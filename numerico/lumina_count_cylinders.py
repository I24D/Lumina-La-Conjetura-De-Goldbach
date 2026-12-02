from fractions import Fraction as F
from functools import lru_cache
from math import prod,isqrt

def subsets(m):
    s=m
    while True:
        yield s
        if not s:return
        s=(s-1)&m

def minimal(rs):
    out=[]
    for r in sorted(set(rs),key=lambda x:(x.bit_count(),x)):
        if not any(r&t==t for t in out):out.append(r)
    return tuple(sorted(out))

def cylinder(rs,free,q,order="ascending"):
    @lru_cache(None)
    def go(rs,free):
        if not rs:return F(0),F(0)
        if rs==(0,):return prod((1-q[i] for i in range(len(q)) if free>>i&1),start=F(1)),F(0)
        active=0
        for r in rs:active|=r
        # remove irrelevant variables exactly
        if active!=free:
            h=prod((1-q[i] for i in range(len(q)) if (free^active)>>i&1),start=F(1))
            p,n=go(rs,active);return h*p,h*n
        if order=="ascending": bits=[active&-active]
        elif order=="descending": bits=[1<<(active.bit_length()-1)]
        else: bits=[1<<i for i in range(len(q)) if active>>i&1]
        choices=[]
        for bit in bits:
            i=bit.bit_length()-1
            p0,n0=go(minimal(r for r in rs if not r&bit),free^bit)
            p1,n1=go(minimal(r&~bit for r in rs),free^bit)
            choices.append((p0+q[i]*n1,n0+q[i]*p1))
        return min(choices)
    return go(minimal(rs),free)

def level(z,L):
    allow=[p for p in range(5,z) if all(p%d for d in range(2,isqrt(p)+1))]
    pc=[p for p in allow if p**3<L];k=len(pc);N=1<<k;full=N-1
    q=[F(1,p-1) for p in pc];phi=[1]*N;val=[1]*N;lam=[1]*N
    for b in range(1,N):
        bit=b&-b;i=bit.bit_length()-1;phi[b]=phi[b^bit]*(pc[i]-1);val[b]=val[b^bit]*pc[i]
        P=1;lam[b]=val[b]
        for j,p in enumerate((pc[i] for i in range(k-1,-1,-1) if b>>i&1),1):
            P*=p
            if j%2:lam[b]=max(lam[b],P*p*p)
    C=[]
    for b in range(1,N):
        r=val[b]
        if not(z*r<=L and z**3*r*r>L*L and lam[b]<L):continue
        absent=[p for p in allow if r%p]
        if absent and r*absent[0]**3<L and prod((F(p-2,p-1) for p in absent),start=F(1))<F(1,2):C.append(b)
    U=[any(b&c==c for c in C) for b in range(N)]
    B=[b for b in range(1,N) if lam[b]>=L>lam[b^(b&-b)]]
    mass=old=new=lb=lb_all=negative_u=total=F(0);count=improved=w5=cert=viol=0
    for b in B:
        bit=b&-b;i=bit.bit_length()-1;low=bit-1;high=full&~(low|bit|b)
        a=sum((F((-1)**e.bit_count(),phi[e]) for e in subsets(low) if U[b|e]),F(0))
        ap=sum((F(1,phi[t]) for t in subsets(high) if U[b|t]),F(0))
        ac=sum((F(1,phi[c])*prod((1-q[j] for j in range(i) if not c>>j&1),start=F(1)) for c in C if not c&b),F(0))
        kap=a+ac-ap
        total+=kap/phi[b]
        if U[b]:
            w=sum((F(1,phi[e])*prod((1-q[j] for j in range(i) if not e>>j&1),start=F(1)) for e in subsets(low) if e and e not in C),F(0))
            w+=prod((1-q[j] for j in range(i)),start=F(1))*sum((q[j] for j in range(i+1,k) if not b>>j&1 and (1<<j) not in C),F(0))
            assert 0<=w<=-kap
            lb_all+=w/phi[b];negative_u-=kap/phi[b]
            if b.bit_count()>=5:lb+=w/phi[b]
        if U[b]:continue
        rs=minimal(c&~b for c in C if not (c&~b)&~low)
        p,n=cylinder(rs,low,q);p2,n2=cylinder(rs,low,q,"descending");p3,n3=cylinder(rs,low,q,"optimal")
        assert a==p-n==p2-n2==p3-n3
        assert p3<=min(p,p2)
        tri=sum((F(1,phi[e]) for e in subsets(low) if U[b|e] and not e.bit_count()%2),F(0))
        assert max(a,F(0))<=min(p,p2)<=tri
        # sum bounds over ALL b outside U, rather than assuming the positive set
        u0=max(F(0),tri+ac-ap);u1=max(F(0),p3+ac-ap)
        assert max(F(0),kap)<=u1<=u0
        old+=u0/phi[b];new+=u1/phi[b];mass+=max(F(0),kap)/phi[b]
        count+=1;improved+=u1<u0
        if b.bit_count()>=5:
            w5+=1;cert+=u1==0;viol+=kap>0
    print(z,L,'C',len(C),'boundary',len(B),'outside',count,'improved',improved,'W5 certified',cert,'/',w5,'actual violations',viol)
    print('m+',mass,'UBtri',old,'UBcyl',new,'LB',lb)
    print('LB_all',lb_all,'LOC direct',lb_all>=new,'Eflat',total,'negative_U',negative_u)
    assert total<=new-lb_all
    if mass:print('UBtri/m+',float(old/mass),'UBcyl/m+',float(new/mass),'LB/UBcyl',float(lb/new))
    return mass,old,new,lb

if __name__=='__main__':
    for z,L in [(43,521362),(47,711774),(53,1083840),(43,427749),(61,38694728),(61,302215487),(53,21289842),(71,14632)]:level(z,L)
