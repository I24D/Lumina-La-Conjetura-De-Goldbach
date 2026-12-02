from fractions import Fraction as F
from math import prod,isqrt
import numpy as np
import sys,os

# All calculations exact (including layer admission), no floating point.
def scan(z):
 ps=[p for p in range(5,z) if all(p%d for d in range(2,isqrt(p)+1))];k=len(ps);N=1<<k;idx=np.arange(N);lowbit=idx&-idx
 r=[1]*N;lam=[1]*N;phi=[1]*N;A=[0]*N;B=[0]*N;pp=[1]*N
 lo=np.zeros(N,dtype=np.int64);hi=lo.copy();events={1};Pi=F(prod(p-2 for p in ps),prod(p-1 for p in ps))
 for m in range(1,N):
  i=m.bit_length()-1;t=m^(1<<i);p=ps[i];r[m]=r[t]*p;phi[m]=phi[t]*(p-1);pp[m]=pp[t]*(p-2);A[m]=max(p**3,p*B[t]);B[m]=p*A[t];lam[m]=max(r[m],A[m])
  if lam[m]<z**4:events.add(lam[m]+1)
  if m==N-1 or 2*Pi*F(phi[m],pp[m])>=1:continue
  s=next(p for i,p in enumerate(ps) if not m>>i&1);a=max(lam[m]+1,z*r[m],r[m]*s**3+1);b=isqrt(z**3*r[m]**2-1)
  if a<=min(b,z**4):lo[m]=a;hi[m]=b;events.update([a,b+1])
 if os.getenv("TARGET"):events={int(os.getenv("TARGET"))}
 lam=np.array(lam,dtype=object);phi=np.array(phi,dtype=object);pp=np.array(pp,dtype=object);count=pos=bad=locbad=0;tribad=0;pairbad=0;worstpair=None;worsttri=None;worst=None;worstL=None;minE=None
 for L in sorted(events):
  if L>z**4 or L>int(os.getenv("LMAX",str(z**4))):break
  if L<int(os.getenv("LMIN","1")):continue
  j=sum(p**3<L for p in ps);n=1<<j;full=n-1;C=(lo[:n]>0)&(lo[:n]<=L)&(L<=hi[:n]);cs=np.flatnonzero(C)
  if not len(cs):continue
  U=C.copy()
  for i in range(j):
   v=U.reshape(-1,2,1<<i);v[:,1,:]|=v[:,0,:]
  bs=np.flatnonzero((lam[:n]>=L)&(lam[idx[:n]^lowbit[:n]]<L));a=U.astype(object);h=a.copy();u=a.copy();skip=a.copy();sk=np.zeros(n,dtype=object);au=np.zeros(n,dtype=object);am=np.zeros(n,dtype=object);ap=am.copy();bb=[]
  for i in range(j):
   bit=1<<i;b=bs[lowbit[bs]==bit];bb.append(b);am[b]=a[b];au[b]=u[b];sk[b]=skip[b];
   if i>0:
    sv=skip.reshape(-1,2,bit);sv[:,0,:]=(ps[i]-1)*sv[:,0,:]+sv[:,1,:]
   uv=u.reshape(-1,2,bit);uv[:,0,:]=(ps[i]-1)*uv[:,0,:]+uv[:,1,:];v=a.reshape(-1,2,bit);v[:,0,:]=(ps[i]-1)*v[:,0,:]-v[:,1,:]
  for i in reversed(range(j)):
   bit=1<<i;b=bb[i];ap[b]=h[b];v=h.reshape(-1,2,bit);v[:,0,:]=(ps[i]-1)*v[:,0,:]+v[:,1,:]
  mplus=masslb=total=tri=pair=0
  for i,bs_i in enumerate(bb):
   low=(1<<i)-1
   if not len(bs_i):continue
   lc=cs[cs<=low];lowmiss=phi[low]-pp[low]-sum(pp[low^c] for c in lc)
   for b0 in bs_i:
    b=int(b0);high=full&~(low|b);H=phi[high];P=phi[low];dis=cs[(cs&b)==0]
    # global common denominator D=phi[full]
    AC=sum(pp[low&~c]*phi[high&~c] for c in dis)
    kap=int(am[b])*H+AC-int(ap[b])*P
    total+=kap;mplus+=max(0,kap)
    if not U[b]:
     assert (int(am[b])+int(au[b]))%2==0
     T=(int(am[b])+int(au[b]))//2
     tri+=T*H+AC-int(ap[b])*P
     pair+=(T-(int(sk[b]) if i else 0))*H+AC-int(ap[b])*P
    if U[b]:
     lb=lowmiss*H+pp[low]*sum(phi[high^(1<<t)] for t in range(i+1,j) if high>>t&1 and not C[1<<t]);assert 0<=lb<=-kap
     masslb+=lb
  count+=1;assert total<=mplus-masslb
  assert total<=pair-masslb<=tri-masslb
  if pair>masslb:
   pairbad+=1;gap=F(pair-masslb,phi[full])
   if worstpair is None or gap>worstpair[0]:worstpair=(gap,L)
  if tri>masslb:
   tribad+=1
   gap=F(tri-masslb,phi[full]);
   if worsttri is None or gap>worsttri[0]:worsttri=(gap,L)
  if total>0:locbad+=1;print('LOC FAIL',z,L,total,phi[full],flush=True)
  if mplus:
   pos+=1;rat=F(masslb,mplus)
   if worst is None or rat<worst:worst=rat;worstL=L
   if masslb<mplus:bad+=1;print('LB FAIL',z,L,mplus,masslb,phi[full],flush=True)
 print('z',z,'nonempty events',count,'positive',pos,'LB fails',bad,'LOC fails',locbad,'tri fails',tribad,'pair fails',pairbad,'worst pair',worstpair,'worst tri',worsttri,'worst',worst,'L',worstL,'ratio',float(worst) if worst else None,flush=True)
if __name__=='__main__':
 for z in map(int,sys.argv[1:]):scan(z)
