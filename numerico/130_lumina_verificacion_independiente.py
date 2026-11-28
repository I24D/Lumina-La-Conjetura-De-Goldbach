from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction as F
from math import prod
s=spec_from_file_location("m","130_lumina_prefijos_entero.py"); m=module_from_spec(s); s.loader.exec_module(m)

def independently(z,L):
    P=m.primes(z); D=prod(p-1 for p in P); U=prod(p-2 for p in P)
    V=[(1,(),1,1)]
    # DFS on admissible n only, no forbidden-prefix summation.
    def rec(i,n,pf,phi):
        for j in range(i,len(P)):
            p=P[j]; c=n*p; ps=pf+(p,)
            if c>=L or (len(ps)%2 and c*p*p>=L):continue
            V.append((c,ps,phi*(p-1),(-1)**len(ps)))
            rec(j+1,c,ps,phi*(p-1))
    P.reverse(); rec(0,1,(),1); P.reverse()
    C={}
    for r,pf,phi,mu in V:
        if r==1 or r*z>L or L*L>=r*r*z**3:continue
        pi=F(U//prod(p-2 for p in pf),D//phi)
        if pi>=F(1,2):continue
        if not any(q not in pf and r*q**3<L for q in P):continue
        C[r]=(pf,phi,mu)
    S=0
    for n,pf,phi,mu in V:
        divs=[(1,1)]
        for p in pf: divs += [(d*p,-u) for d,u in divs]
        S+=(D//phi)*sum(mu*u for d,u in divs if d in C)
    base=sum(U//prod(p-2 for p in pf) for pf,phi,mu in C.values())
    q=prod(p*p-3*p+3 for p in P)
    v=F((S-base)*D,q)
    return v,len(V),len(C),set(C)
for z,L,s in [(4999,18742499,166566693331),(4999,24990000,124925015051),(1999,2996999,10650677369)]:
    P=m.primes(z); assert m.prime64(z) and m.prime64(s) and L==z**5//s and z<=s and s**3<z**10
    C=m.layer(z,L,P); a,n,k=m.net(z,L,P,C)
    qc=prod((1-F(1,p-1)+F(1,(p-1)**2) for p in P),start=F(1))
    v,nv,nc,C2=independently(z,L)
    assert v==a/qc and C2=={r for r,pf,phi in C}
    print(f"z={z} L={L} s={s} V={nv} capa={nc} diferencia={v-a/qc} ratio={float(v):.12f} exceso_0.32={float(v-F(8,25)):.12f} PASS",flush=True)
