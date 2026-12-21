"""Certificado racional de energías. Python 3.10+ sin dependencias."""
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial as fac, prod, lcm

PERFILES = {
    "h": (0, 3, 1),
    "b": (1, 2, 1),
    "c": (1, 1),
}
GRADOS = {3: 24, 4: 16, 5: 12}
PREC = 10**10


def energia(c):
    return sum(Q(4*i*j*a*b, (i+j-1)*sum(c)**2)
               for i, a in enumerate(c, 1)
               for j, b in enumerate(c, 1))


def capa2(c):
    # P = 1 - h(x) en 0 <= x <= 1/4, P(0)=0.
    P = [Q(0)] + [-sum(Q(a * comb(i,j) * (-4)**j, sum(c))
                       for i,a in enumerate(c,1)) for j in range(1,len(c)+1)]
    # Integrar P(x)^2/x con la serie geométrica truncada de 1/(1-x).
    total = sum(a*b*sum(Q(1, (i+j+r)*4**(i+j+r)) for r in range(32))
                for i,a in enumerate(P[1:],1) for j,b in enumerate(P[1:],1))
    # log 3 = 2 atanh(1/2).
    return total + sum(Q(2,j*2**j) for j in range(1,65,2))


def particiones(n, k, minimo=0):
    if k == 1:
        if n >= minimo:
            yield (n,)
        return
    for i in range(minimo, n//k+1):
        for resto in particiones(n-i, k-1, i):
            yield (i,)+resto


def beta_h(A, r, c):
    """Factor de la integral tras retirar el producto de factoriales."""
    if A == 0:
        return Q(1, fac(r-1))
    if A == r:
        return Q(0)
    B = r-A
    total = Q(0)
    for j in range(B):
        u = A+j
        total += (-1)**j * comb(B-1, j) * sum(
            Q(w * fac(u-1) * fac(i), 4**u * sum(c) * fac(u+i))
            for i, w in enumerate(c, 1))
    return total / (fac(A-1)*fac(B-1))


def resolver(G, V):
    """Eliminación de Bareiss para varias columnas, con verificación exacta."""
    m = len(G)
    mat = [row[:] + [v[i] for v in V] for i, row in enumerate(G)]
    prev = 1
    for i in range(m):
        p = mat[i][i]
        assert p > 0
        for j in range(i+1, m):
            a = mat[j][i]
            for t in range(i+1, m+len(V)):
                mat[j][t], rem = divmod(p*mat[j][t]-a*mat[i][t], prev)
                assert not rem
        prev = p
    for j, v in enumerate(V):
        # z = det(G) G^{-1} v es un vector entero.
        z = [0]*m
        for i in reversed(range(m)):
            num = prev*mat[i][m+j]-sum(mat[i][t]*z[t] for t in range(i+1, m))
            z[i], rem = divmod(num, mat[i][i])
            assert not rem
        assert all(sum(a*b for a, b in zip(row,z)) == prev*y
                   for row, y in zip(G,v))
        yield Q(sum(a*b for a,b in zip(v,z)), prev)


def cota(k, d, perfiles):
    r = k+d
    u = fac(2*r-1)
    # M_a suma los monomios distintos de una órbita de exponentes.
    partes = list(particiones(d,k))
    orbitas = [sorted(set(permutations(a))) for a in partes]
    G = [[len(orbitas[i])*sum(prod(fac(x+y+1) for x,y in zip(a,b))
                               for b in orb)
          for orb in orbitas] for i,a in enumerate(partes)]
    assert G == [list(t) for t in zip(*G)]
    V, escalas = [], []
    for c in perfiles:
        assert all(w >= 0 for w in c) and sum(c)
        B = [beta_h(A, r, c) for A in range(r+1)]
        v = []
        for a,orb in zip(partes,orbitas):
            total = Q(0)
            for mask in range(1 << k):
                A = sum(x+1 for j,x in enumerate(a) if mask >> j & 1)
                total += (-1)**mask.bit_count() * B[A]
            v.append(total*len(orb)*prod(map(fac,a)))
        escala = lcm(*(x.denominator for x in v))
        V.append([int(x*escala) for x in v])
        escalas.append(escala)
    return [x*u/(fac(k)*y*y) for x,y in zip(resolver(G,V),escalas)]


def decimal(x, superior=False):
    a = -((-x*PREC)//1) if superior else (x*PREC)//1
    return str(a//PREC) + "." + str(a%PREC).zfill(10)


def main():
    E = {n:{2:capa2(c)} for n,c in PERFILES.items()}
    for nombre in PERFILES:
        print(f"{nombre} k=2 E >= {decimal(E[nombre][2])}")
    for k, d in GRADOS.items():
        cotas = cota(k, d, list(PERFILES.values()))
        for nombre, valor in zip(PERFILES, cotas):
            E[nombre][k] = valor
            print(f"{nombre} k={k} d={d} E >= {decimal(valor)}", flush=True)
    for nombre, c in PERFILES.items():
        T = energia(c)
        print(f"{nombre} coeficientes={c}/{sum(c)} T={T}")
        for j in (3,4,5):
            tau = T-1-sum(E[nombre][k] for k in range(2,j+1))
            assert tau >= 0
            print(f"  T-1-E2...E{j} <= {decimal(tau, True)}")
    assert E["h"][3]+E["h"][4] > Q(23615,10000)
    assert energia(PERFILES["b"])-1-sum(E["b"][k] for k in (2,3,4)) < Q(51,1000)
    assert energia(PERFILES["c"])-1-E["c"][2]-E["c"][3] < Q(309,1000)


if __name__ == "__main__":
    main()
