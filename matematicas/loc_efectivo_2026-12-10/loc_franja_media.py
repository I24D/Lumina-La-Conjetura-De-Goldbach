from fractions import Fraction as F
from math import factorial, comb
def exp_lower(x, degree=12):
    return sum(x**k / factorial(k) for k in range(degree + 1))


def exp_upper(x, degree=12):
    tail = x**(degree+1) / factorial(degree+1)
    return exp_lower(x, degree) + tail / (1 - x/(degree+2))


def F_upper(mass):
    def term(k):
        return (comb(k-1, 2) + F(32, 21)) * 2 * (mass/2)**k / factorial(k)
    return sum(term(k) for k in range(3, 9)) + 2*term(9)



N, U = 256, 10**9
lo = [2*U//(N+2*i+2) for i in range(N)]
hi = [(U+N+i-1)//(N+i) for i in range(N)]
outer = reserve = 0
for i in range(N):
    factor = U*(63*N-16*(N+2*i+2))//(63*N)
    for j in range(i,N):
        for k in range(j,N):
            if j+k <= N and 3*i+j+k+5 >= N:
                outer += hi[i]*hi[j]*hi[k]
            if i<j<k and 3*i+j+k >= 2*N:
                reserve += factor*lo[i]*lo[j]*lo[k]
assert outer == 11541569101857291815105845
assert reserve == 29921460966175823300915569945919411
assert F(outer,U**3)+F('0.000000012') < F('.011542')
assert F(reserve,U**4)-F('0.000000012')-F('1e-10') > F('.02992')
m,v=F('.694'),F('.134')
a=[F(6*comb(k-1,2),factorial(k))*m**(k-3) for k in range(3,13)]
b=[F(comb(k-1,2),factorial(k))*v**k for k in range(3,10)]
assert sum(a)+a[-1] < F('1.7') # tail ratio < 1/2
assert sum(b)+b[-1]+v*v*exp_upper(v)*F('.406')/2 < F('.0047')
assert 53*32*(F('.0288')/10**6+F('1e-10'))+32*72*F('4e-8') < F('.0002')
assert 53*F('1e-6')+3*72*F('4e-8') < F('.0002')
gap=F('.02992')-F('1.7')*F('.011542')-F('.0047')-F('.0002')
assert gap==F('.0053986')
print(outer,reserve,float(gap))
