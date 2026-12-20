"""Certificado de energía para Compuestos_25.md. Todas las desigualdades se comprueban con fracciones."""
from fractions import Fraction as Q
from math import factorial as fact
from functools import lru_cache
from collections import Counter

def check(b):
    if not b:
        raise ArithmeticError("discrepancia")

@lru_cache(None)
def H(t):
    y=max(Q(0),1-4*t)
    return (3*y*y+y**3)/4

def log_bounds(x):
    z=(x-1)/(x+1)
    n=35
    a=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return a,a+2*z**(2*n+1)/((2*n+1)*(1-z*z))

T=P=Q(0)
for i,a in ((2,Q(3,4)),(3,Q(1,4))):
    for j,b in ((2,Q(3,4)),(3,Q(1,4))):
        T+=a*b*4*i*j/(i+j-1)
        P+=a*b*16*i*j*(i-1)*(j-1)/((i+j-3)*(i+j-2))*(1-Q(1,2*(i+j-1)))
check(T==Q(57,10) and P==Q(141,5))
# (1-H(x))^2 = Σ c_j x^j on [0,1/4]
c=Counter()
for i,a in [(1,9),(2,-24),(3,16)]:
    for j,b in [(1,9),(2,-24),(3,16)]:
        c[i+j]+=a*b
# integral x^(j-1)/(1-x) = log(4/3)-Σ(1/4)^r/r
lo,hi=log_bounds(Q(3))
u,v=log_bounds(Q(4,3))
for j,a in c.items():
    s=sum(Q(1,4**r*r) for r in range(1,j))
    lo+=a*((u if a>=0 else v)-s)
    hi+=a*((v if a>=0 else u)-s)
check(Q("2.2529")<lo<hi<Q("2.253"))
odd=(P/2-3*T+6)/120
even=(P/2-7*T+12*Q("2.253"))/48
loss=Q(576,10**8)
W=T-1-odd-even-loss
check(W>Q('4.649')-Q('0.00001') and W**2>Q('21.61'))
check(T*T-2*T==Q('21.09'))
check((T*Q('3.128')+Q('.0052')-Q('14.27'))<Q('3.57'))
check(W>Q("4.64924"))
check((2-Q(".0004"))*W+(Q("1.127")-Q(".0009"))*(W-Q(".1"))>Q("14.40"))
check(2*(2*(T/2-1)+Q("1.128")*T/2)<Q("14.27"))
print("T P",T,P,"E2 in (2.2529,2.253)")
print("U_odd",odd,"U_even",even,"marked loss",loss)
print("W >=",W,"W^2 >=",W*W,"threshold",T*T-2*T)

def parts(m,b=1):
    if m==0:
        yield ()
    for j in range(b,m+1):
        for rest in parts(m-j,j):
            yield (j,)+rest

def diff(x,m):
    coeff=Counter({0:1})
    for j in x:
        for k,v0 in list(coeff.items()):
            if (k+j)*4<m:
                coeff[k+j]-=v0
    return sum(v0*H(Q(k,m)) for k,v0 in coeff.items())

for m in [8,12,19,27,32]:
    E=Counter()
    for x in parts(m):
        mass=Q(m)
        for j,r in Counter(x).items():
            mass/=j**r*fact(r)
        E[len(x)]+=mass*diff(x,m)**2
    F=[H(Q(j,m)) for j in range(m+1)]
    Tm=m*sum((F[j]-F[j+1])**2 for j in range(m))
    Pm=m*sum((j+1)*(m-j-1)*(F[j]-2*F[j+1]+F[j+2])**2 for j in range(m-1))
    for z in [1,-1,2,-2]:
        check(sum(z**k*v0 for k,v0 in E.items())=={1:Tm,-1:0,2:2*Tm+Pm,-2:0}[z])
    print("mesh",m,"four exact moments OK")

