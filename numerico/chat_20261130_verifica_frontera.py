#!/usr/bin/env python3
"""Contraste independiente de HOLGURA, FILAS, Lema 5 prima, puente alto
y truncamiento. Solo biblioteca estándar; fracciones e enteros exactos.
La lista de niveles procede del doc 151 (151_clasifica_W5b.py).
No se importa código de los otros agentes.
"""
from fractions import Fraction as F
from math import prod

P=(5,7,11)
U=range(1<<len(P))
pr=lambda m: [p for i,p in enumerate(P) if m>>i&1]
g=lambda m: F(1,prod(p-1 for p in pr(m)))
mu=lambda m: (-1)**m.bit_count()
subs=lambda m: [a for a in U if a&m==a]
pi=lambda m: prod((1-F(1,p-1) for p in pr(m)),start=F(1))
count=inside=outside=0
for cm in range(1<<(len(U)-1)):
    C={i for i in U if i and cm>>(i-1)&1}
    covered=lambda a:any(a&c==c for c in C)
    for b in range(1,len(U)):
        i=(b&-b).bit_length()-1
        low=(1<<i)-1
        high=(len(U)-1)&~(low|b)
        prob=lambda e: g(e)*pi(low^e)
        Aminus=sum((mu(e)*g(e) for e in subs(low) if covered(b|e)),F(0))
        AC=sum((g(c)*pi(low&~c) for c in C if not c&b),F(0))
        Aplus=sum((g(t) for t in subs(high) if covered(b|t)),F(0))
        k=Aminus+AC-Aplus
        defect=sum((g(t)*prob(e) for t in subs(high) for e in subs(low) if covered(b|t) and (e|t) not in C),F(0))
        pos=sum((g(t)*prob(e) for t in subs(high) for e in subs(low) if not covered(b|t) and (e|t) in C),F(0))
        assert k==Aminus+pos-defect
        H=[1<<j for j in range(i+1,len(P)) if high>>j&1 and covered(b|(1<<j))]
        assert Aplus>=sum((g(x) for x in H),F(0))
        assert Aplus>=sum((g(t) for t in subs(high) if any(t&x for x in H)),F(0))
        count+=1
        if covered(b):
            inside+=1
            exact=sum((g(t)*prob(e) for t in subs(high) for e in subs(low) if (e|t) and (e|t) not in C),F(0))
            lb=sum((prob(e) for e in subs(low) if e and e not in C),F(0))+sum((g(1<<j)*pi(low) for j in range(i+1,len(P)) if high>>j&1 and (1<<j) not in C),F(0))
            assert -k==exact and exact>=lb>=0
        else:
            outside+=1
print(f"capas arbitrarias=128; pares (capa,b) generados=chequeados={count}; b en U={inside}; b fuera U={outside}; fallos=0")

def primes_below(z):
    return [p for p in range(5,z) if all(p%d for d in range(2,int(p**.5)+1))]
def layer(z,L):
    allow=primes_below(z)
    P=[p for p in allow if p**3<L]
    pi_full=prod((F(p-2,p-1) for p in allow),start=F(1))
    vals={0:1}; C=set(); candidates=0
    for m in range(1,1<<len(P)):
        ps=[p for j,p in enumerate(P) if m>>j&1]
        r=prod(ps); vals[m]=r
        if z*r>L or z**3*r*r<=L*L: continue
        candidates+=1
        prefix=1; lam=r
        for i,p in enumerate(reversed(ps),1):
            prefix*=p
            if i%2: lam=max(lam,p*p*prefix)
        if lam>=L: continue
        if pi_full/prod((F(p-2,p-1) for p in ps),start=F(1))>=F(1,2):continue
        s1=next((p for p in allow if p not in ps),None)
        if s1 is None or r*s1**3>=L:continue
        C.add(m)
    n=0
    for c in C:
        d=(c-1)&c
        while d:
            r=vals[d]
            if z*r<=L and z**3*r*r>L*L:
                n+=1
                assert d in C
            d=(d-1)&c
    return len(C),candidates,n

levels=[(53,11380),(61,11570),(71,int(71**2.25)),(71,int(71**2.5)),(71,int(71**3)),(71,int(71**3.5)),(71,214122630),(53,53**5//5),(53,int(53**4.5)),(61,61**4),(43,int(43**4.5)),(89,int(89**2.5)),(97,int(97**2.75)),(79,int(79**2.5)),(41,1116707),(41,2825761),(41,45785010),(43,521362),(43,1335078),(43,3418801),(43,22418577),(43,57408363),(47,711774),(47,1863661),(47,4879681),(47,12776617),(47,33453407),(47,87592077),(53,401695),(53,1083840),(53,2924384),(53,7890481),(53,21289842),(53,57443568),(53,154992391),(59,569205),(59,1577546),(59,4372149),(59,12117361),(59,33583120),(59,93075215),(59,257956844),(61,634339),(61,1772778),(61,4954352),(61,13845841),(61,38694728),(61,108139475),(61,302215487)]
levels=list(dict.fromkeys(levels)); ct=0
for z,L in levels:
    nc,ncandidates,n=layer(z,L); ct+=n
    if n: print(f"z={z},L={L}: capa={nc}, divisores propios en banda={n}")
print(f"truncamiento: niveles={len(levels)}, divisores generados=chequeados={ct}, fallos=0")
