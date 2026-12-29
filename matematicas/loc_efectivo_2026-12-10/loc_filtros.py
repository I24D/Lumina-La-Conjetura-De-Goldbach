"""Certificados enteros de los filtros auxiliares, con exclusiones."""
from math import isqrt, prod

RANGE = (0, 1, 5, 10, 20, 30, 50)
SCALE = 10**30

def primes(n):
    sieve = bytearray(b'\x01')*(n+1)
    sieve[:2] = b'\x00\x00'
    for i in range(2, isqrt(n)+1):
        if sieve[i]:
            sieve[i*i::i] = b'\x00'*((n-i*i)//i+1)
    return [i for i in range(5,n+1) if sieve[i]]

def missing(C, P):
    d, M = 3*(C+3), 128
    while 2**M <= 6*(M+1)**(d+1)*M**(1+isqrt(M-1)):
        M *= 2
    A = 1
    last = None
    for p in P:
        if p > M:
            break
        if A <= p**d:
            last = p
        A *= p
    assert P[-1]>M and A>(M+1)**d
    return last, M

def density(C, P):
    A = phi = 1
    for k,p in enumerate(P,1):
        A *= p
        phi *= p-1
        if (A.bit_length()-1)*phi > 9*(C+3)*A:
            break
    bound = SCALE
    for p in P[k-1:]:
        # Redondeo hacia arriba: bound/SCALE no subestima el producto.
        bound = (bound*(p-2)+p-2)//(p-1)
        if 2*bound < SCALE:
            return k,p
    raise AssertionError("Hace falta extender la criba")

def first_density_threshold(P):
    # Sólo para C=0: refina caso por caso los primeros k.
    A=1
    pstar=0
    k0,_=density(0,P)
    for k in range(k0):
        n=d=1
        for p in P[k:]:
            n *= p-2
            d *= p-1
            if 2*n<d:
                if A <= p**3:
                    pstar=max(p,pstar)
                break
        A *= P[k]
    assert pstar==1117
    r=prod(P[:8])
    at=[p for p in P[8:] if p<1117]
    assert r<=1117**3 and 2*prod(p-2 for p in at)>=prod(p-1 for p in at)
    return pstar

def main():
    P=primes(2500000)
    want=[(79507,3659),(226981,7159),(2571353,32717),(12649337,99991),
          (90518849,355937),(310288733,807251),(1605723211,2326403)]
    for C,(z,pstar) in zip(RANGE,want):
        p,M=missing(C,P)
        k,p0=density(C,P)
        assert (p**3,p0)==(z,pstar)
        print(C,k,p0,p,M,p**3)
    print("Umbral exacto de Pi para C=0:",first_density_threshold(P))
    # En el caso C=0 el límite simultáneo falla en z=43^3.
    z=43**3
    r=prod(p for p in P if p<43)
    L=z*r
    assert r<=z**3 and L<=z**4 and 43**3*r==L and z**3*r*r>L*L
    pp=[p for p in reversed(P[:11])]
    assert max([r]+[prod(pp[:i])*pp[i-1]**2 for i in range(1,len(pp)+1,2)])<L

if __name__=="__main__":
    main()
