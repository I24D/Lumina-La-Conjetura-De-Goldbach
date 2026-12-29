from itertools import combinations
from fractions import Fraction
from math import prod
P=(5,7,11,13,17,19,23,29,31,37)
S=(41,43,47,53)

def subsets(P):
    for r in range(len(P)+1):
        yield from combinations(P,r)

def rosser(e,s,D):
    acc=s
    for i,p in enumerate(reversed(e),1):
        acc*=p
        if i%2 and acc*p*p>=D:
            return False
    return acc<D

def check():
    sets=rows=first=0
    for D in (10**5,10**6,10**7,10**8):
        H={e for p in S for e in subsets(P) if rosser(e,p,D)}
        H |= {e+(p,) for p in S for e in subsets(P) if rosser(e,p,D)}
        assert all(k in H for h in H for k in subsets(h))
        F={h:(prod(h)**2%173)-83 for h in H}
        for Y in (400,7000,100000,2000000):
            for R in (4,5,6,8):
                J={h for h in H if prod(h)>Y and len(h)<=R}
                U={h:sum((-1)**(len(h)-len(k))*F[k] for k in subsets(h)) for h in J}
                V={h:sum((-1)**(len(h)-len(k))*F[k] for k in subsets(h) if k in J) for h in J}
                for h in J:
                    hs=list(subsets(h))
                    assert U[h]==V[h]+sum((-1)**(len(h)-len(k))*F[k] for k in hs if k not in J)
                    assert F[h]==sum(V[k] for k in hs if k in J)
                    if sum(k in J for k in hs)==1:
                        assert V[h]==F[h]
                        first+=1
                rows+=len(J)
                sets+=1
    # Rational exponent witness, strictly above the half barrier.
    c,q,a,b,d,e=map(Fraction,(".039884",".332",".0555",".0554",".0188",".0187"))
    assert a>b>d>e>0 and a<Fraction(1,10) and q<Fraction(1,3)
    assert max(3*a,a+b+3*d)<Fraction(1,2)-q
    assert c+(1-c)*(q+a+b+d+e)==Fraction(".5011237264")>Fraction(1,2)
    print(f"PASS: {sets} cortes, {rows} identidades, {first} salidas diagonales mínimas.")
    print("PASS: testigo racional en la clase de cuatro primos, exponente 0.5011237264.")

if __name__=="__main__": check()
