"""Dos recuentos independientes, control adverso y experimentos con momentos."""
from collections import defaultdict
from itertools import combinations
from math import ceil, exp, factorial, isqrt, log, prod, sqrt
from random import Random

def check(ok):
    if not ok:
        raise ArithmeticError("Comprobación fallida")

def sieve(X):
    composite = [False]*(X+1)
    mu = [1]*(X+1)
    for p in range(2,X+1):
        if not composite[p]:
            for j in range(p,X+1,p):
                mu[j] *= -1
                if j>p:
                    composite[j] = True
            for j in range(p*p,X+1,p*p):
                mu[j] = 0
    return composite,mu

def weights(X):
    comp,mu = sieve(X)
    R = int(exp(sqrt(log(X))))
    f = [0.]*(X+1)
    for d in range(1,R+1):
        if mu[d]:
            for t in range(1,X//d+1):
                if comp[t*d]:
                    f[t*d] -= mu[d]*log(t)
    return R,f

def calibrated(X):
    comp,mu=sieve(X)
    R=int(exp(sqrt(log(X))))
    Q=isqrt(R)
    phi=list(range(R+1))
    for p in range(2,R+1):
        if not comp[p]:
            for i in range(p,R+1,p):
                phi[i]=phi[i]//p*(p-1)
    def coeff(level):
        v=[0.]*(R+1)
        for d in range(1,level+1):
            v[d]=d*sum(mu[q]*mu[q//d]/phi[q] for q in range(d,level+1,d))
        return v
    low,full=coeff(Q),coeff(R)
    a,b=low[1],full[1]
    check(b>a)
    F=[0.]*(X+1)
    for d in range(1,R+1):
        for n in range(d,X+1,d):
            if comp[n]:
                F[n]-=low[d]+(full[d]-low[d])*(log(n)-a)/(b-a)
    if X<=1024:
        from math import gcd
        for n in range(2,X+1):
            def direct(u):
                return sum(mu[q]*mu[q//gcd(q,n)]/phi[q//gcd(q,n)] for q in range(1,u+1))
            w=direct(Q)+(direct(R)-direct(Q))*(log(n)-a)/(b-a)
            if comp[n]:
                check(abs(F[n]+w)<1e-9)
            elif n>R:
                check(abs(log(n)-w)<1e-9)
    return R,F

def square(v):
    # Sustitución en base potencia de dos, con dígitos de signo arbitrario.
    size = len(v)
    cap = size*max(1,max(map(abs,v)))**2
    width = (cap.bit_length()+1+7)//8
    mid = 1 << (width*8-1)
    def pack(sign):
        return int.from_bytes(b''.join(max(sign*x,0).to_bytes(width,"little") for x in v),"little")
    value = pack(1)-pack(-1)
    count = 2*size-1
    offset = int.from_bytes(mid.to_bytes(width,"little")*count,"little")
    buf = (value*value + offset).to_bytes(count*width,"little")
    return [int.from_bytes(buf[i:i+width],"little")-mid for i in range(0,len(buf),width)]

def differences(v):
    return tuple(v[j]-v[i] for i,j in combinations(range(len(v)),2))

def shape_count(f,k):
    # Agrupar por distancias consecutivas y emparejar en sentido inverso.
    groups = defaultdict(list)
    for v in combinations([i for i,x in enumerate(f) if x],k):
        if len(set(differences(v)))!=k*(k-1)//2:
            continue
        shape = tuple(b-a for a,b in zip(v,v[1:]))
        mask = sum(1<<i for i in v)
        groups[shape].append((mask,prod(f[i] for i in v)))
    return factorial(k)*sum(x*y for shape,items in groups.items()
                            for u,x in items for v,y in groups.get(shape[::-1],())
                            if not u&v)

def by_sum(f,k):
    # Fijar por separado cada centro y elegir una de las dos orientaciones.
    X = len(f)-1
    value=0
    for s in range(2,2*X+1):
        use = [j for j in range(max(1,s-X),min(X,s-1)+1) if f[j]*f[s-j] and 2*j!=s]
        for v in combinations(use,k):
            if any(s-j in v for j in v):
                continue
            if len(set(differences(v))) == k*(k-1)//2:
                value += prod(f[i]*f[s-i] for i in v)
    return factorial(k)*value

def exact_tests():
    # Pesos enteros auxiliares. No se redondean logaritmos en estas identidades.
    rng = Random(257934)
    trials=0
    for X in (13,18,26,32,38):
        comp,_=sieve(X)
        for _ in range(3):
            v = [rng.choice((-3,-1,1,2)) if c else 0 for c in comp]
            e = square(v)
            check(e==[sum(v[i]*v[s-i] for i in range(max(1,s-X),min(s-1,X)+1))
                      for s in range(2*X+1)])
            for k in (2,4):
                a=shape_count(v,k)
                check(a==by_sum(v,k))
                trials+=1
                if X==38 and k==4:
                    print("k=4 X=38 T entero",a)
    # Dos copias disjuntas de una regla de seis marcas con distancias distintas.
    v=[0]*151
    marks=(0,1,4,10,12,17)
    for j,i in enumerate(marks):
        v[40+i]=j+1
        v[120-i]=j-2 if j!=2 else 7
    a=shape_count(v,6)
    check(a and a==by_sum(v,6))
    print("k=6 T auxiliar",a,"contrastes exactos",trials+1)

def band_tests():
    from math import lcm
    # Prueba por períodos sin aritmética de coma flotante.
    def c(p,n):
        return p-1 if n%p==0 else -1
    tests=0
    for p in (3,5,7,11,13,17):
        for q in (3,5,7,11,13,17):
            period=lcm(p,q)
            for s in range(period):
                value=sum(c(p,n)*c(q,s-n) for n in range(period))
                check(value==(period*c(p,s) if p==q else 0))
                tests+=1
    print("ortogonalidad de períodos",tests)
    print("X k norma de u*u / X, norma de (f-u)*(f-u) / X")
    for X in (1024,4096,16384,65536):
        comp,_=sieve(X)
        R,f=calibrated(X)
        Q=isqrt(R)
        k=2*ceil(log(X))
        primes=[p for p in range(Q+1,2*Q+1) if not comp[p]]
        u=[0.]+[2*sqrt(log(X))*sum(c(p,n)/(p-1) for p in primes)
                for n in range(1,X+1)]
        def norm(v):
            e=square([round(t*10**9) for t in v])
            return sum(abs(t/(10**18*X))**k for t in e)**(1/k)
        print(X,k,f"{norm(u):.6f}",f"{norm([a-b for a,b in zip(f,u)]):.6f}")

def experiments(method):
    print(method.__name__)
    print("X R k E(X)/X max|E|/X norma_k/X adversario_E(X)/X")
    for X in (128,256,512,1024,4096,16384,65536):
        R,f=method(X)
        scale=10**9
        e=[x/scale**2 for x in square([round(x*scale) for x in f])]
        for s in (X//2,X,3*X//2):
            val=sum(f[i]*f[s-i] for i in range(max(1,s-X),min(X,s-1)+1))
            check(abs(e[s]-val)<X*(max(map(abs,f))+1)*2/scale)
        k=2*ceil(log(X))
        norm=sum(abs(x/X)**k for x in e)**(1/k)
        comp,_=sieve(X)
        g=[0]*(X+1)
        rng=Random(X)
        for n in range(1,X//2):
            if comp[n] and comp[X-n]:
                g[n]=rng.choice((-2,2))
                g[X-n]=-g[n]
        z=square(g)[X]
        check(z == -sum(x*x for x in g))
        print(X,R,k,*(f"{y:.6f}" for y in (e[X]/X,max(map(abs,e))/X,norm,z/X)))

if __name__=="__main__":
    exact_tests()
    experiments(weights)
    experiments(calibrated)
    band_tests()
