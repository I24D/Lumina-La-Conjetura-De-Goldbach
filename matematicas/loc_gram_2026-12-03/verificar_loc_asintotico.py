"""Codex (GPT-6), 2026-12-03. Certificados racionales de loc_asintotico.md.
Python estándar. Los intervalos de integración son de exponentes, no de niveles de Goldbach.
"""
from fractions import Fraction as F
from itertools import accumulate
from math import comb, factorial, prod

from verificar_loc import energy, real_layer, subsets, threshold, weight


def exp_lower(x, degree=12):
    return sum(x**k / factorial(k) for k in range(degree + 1))


def exp_upper(x, degree=12):
    tail = x**(degree+1) / factorial(degree+1)
    return exp_lower(x, degree) + tail / (1 - x/(degree+2))


def F_upper(mass):
    def term(k):
        return (comb(k-1, 2) + F(32, 21)) * 2 * (mass/2)**k / factorial(k)
    return sum(term(k) for k in range(3, 9)) + 2*term(9)


def check_short_intervals():
    harmonic_lower = F(sum(10**10//j for j in range(1,10001)), 10**10)
    assert exp_lower(F(92105,10000), 35) > 10001
    assert harmonic_lower - F(92105,10000) > F(577,1000)
    assert 2*exp_lower(F(577,1000))/3 - 1 > F(187,1000)
    assert F(57,100)*exp_lower(F(57,100)) > 1
    assert (1-F(285,1000))*F(187,1000)-F(285,1000)*(1-F(8,15)) > F(7,10000)
    assert exp_lower(F(183,1000)) > F(6,5)
    assert F_upper(F(183,1000)) < F(7,10000)
    assert exp_lower(F(46,125)) > F(13,9)
    assert exp_lower(F(203,500)) > F(3,2)
    assert exp_lower(F(28,125)) > F(5,4)
    assert exp_upper(F(51,100)) < F(5,3)
    assert F(7,8)**4 < F(3,5)
    assert F_upper(F(46,125)) < F(58,10000)
    assert F_upper(F(203,500)) < F(78,10000)
    assert F_upper(F(1,3)) + F_upper(F(28,125)) < F(55,10000)
    base = F(51,100)**3 / 6
    for u, target in [(F(2), F(60,10000)), (F(20,9), F(785,100000))]:
        assert base * F(7,8) * 5*(u-F(3,2))/(4*u) > target
    assert base * F(3,10) > F(66,10000)
    assert exp_upper(F(1,8)) < F(8,7)


def middle_integrals(n=256):
    # I_res: 1/9 <= x <= v <= w <= 1/3. I_ext: 0 <= x <= v <= w <= 1.
    unit = 10**9
    lower = [2*unit//(n+2*i+2) for i in range(n)]
    upper = [(unit+n+i-1)//(n+i) for i in range(n)]
    lo, hi = list(accumulate(lower, initial=0)), list(accumulate(upper, initial=0))
    reserve = outer = 0
    for i in range(n):
        factor = unit*(63*n-16*(n+2*i+2))//(63*n)
        for j in range(i,n):
            start = max(j, n-5-3*i-j)
            end = min(n-1, n-j)
            if start <= end:
                outer += upper[i]*upper[j]*(hi[end+1]-hi[start])
            if j > i:
                start = max(j+1, 2*n-3*i-j)
                if start < n:
                    reserve += factor*lower[i]*lower[j]*(lo[n]-lo[start])
    return F(reserve,unit**4), F(outer,unit**3)


def check_middle_interval():
    neg, pos = middle_integrals()
    assert neg > F(29,1000) and pos < F(12,1000)
    assert exp_lower(F(694,1000)) > 2
    assert exp_lower(F(134,1000)) > F(8,7)
    m = F(694,1000)
    terms = [F(6*comb(k-1,2),factorial(k))*m**(k-3) for k in range(3,13)]
    assert sum(terms) + terms[-1] < F(17,10)
    v = F(134,1000)
    terms = [F(comb(k-1,2),factorial(k))*v**k for k in range(3,10)]
    assert sum(terms) + terms[-1] + v*v*exp_upper(v)*F(406,1000)/2 < F(47,10000)
    assert F(29,1000) > F(12,1000)*F(17,10) + F(47,10000)
    assert 2*m**5 / 120 < F(27,10000)
    print("Intervalo central: reserva >=", float(neg), "integral exterior <=", float(pos))


def check_exact_identity(z, level, lattice):
    masks = list(subsets(lattice))
    layer = real_layer(z,level,lattice)
    f = {n: (-1)**len(n)*int(threshold(n) >= level) for n in masks}
    exterior = sum(weight(n)*(f[n] - sum(f[d] for d in subsets(n)))
                   for n in masks if not any(c <= n for c in layer))
    budget = F(0)
    for c in masks:
        bc = -weight(c)*sum(weight(d)*f[d] for d in subsets(lattice - c))
        assert bc >= 0
        if c and c not in layer:
            budget += bc
    assert energy(lattice,level,layer) == exterior-budget




def check_gram(lattice, level):
    """Contraste por esperanza, núcleo gcd y expansión positiva de los prefijos."""
    masks = list(subsets(lattice))
    visible = {d for d in masks if threshold(d) < level}
    boundary = {b for b in masks if b and b not in visible and b - {min(b)} in visible}
    r = {d: prod(d)*weight(d) for d in masks}
    f = {x: sum((-1)**len(d)*r[d] for d in subsets(x) if d in visible) for x in masks}
    gram = sum((-1)**(len(d)+len(e))*prod(d & e)*weight(d)*weight(e)
               for d in visible for e in visible)
    atom = prod((F(p-1,p) for p in lattice),start=F(1))
    assert gram == atom*sum(weight(x)*f[x]**2 for x in masks) >= atom
    positive_norm = F(1)
    for x in masks:
        if not x:
            continue
        p = min(x)
        g = sum(r[b] for b in boundary if b <= x and min(b)==p)
        assert g == f[x] + f[x-{p}]/(p-1)
        positive_norm += weight(x)*g*g
    pairs = F(1)
    for b in boundary:
        p = min(b)
        assert p**(3**((len(b)+1)//2)) >= level
        high = prod((1+F(1,q-1) for q in lattice if q>p),start=F(1))
        for c in boundary:
            if min(c)==p:
                pairs += F(1,p-1)*high*r[b]*r[c]/prod((b|c)-{p})
    assert pairs == positive_norm


if __name__ == "__main__":
    check_short_intervals()
    check_middle_interval()
    check_exact_identity(71,14632,{5,7,11,13,17,19,23})
    check_exact_identity(43,521362,{7,11,13,17,19,23,29})
    check_gram({3, 5, 7, 11, 13, 17, 19}, 6000)
    check_gram({5, 7, 11, 13, 17, 19, 23, 29}, 521362)
    print("Cotas racionales, identidad de E y dos identidades de Gram verificadas.")
