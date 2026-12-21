"""Verificación racional de las conversiones en Mayorante_raiz y Seis.
Ejecutar también certificado_34.py, certificado_fase.py y certificado_25.py."""
from fractions import Fraction as Q

def logb(x):
    assert x>=1
    if x>2:
        a,b=logb(x/2)
        u,v=logb(Q(2))
        return a+u,b+v
    t=(x-1)/(x+1)
    s=sum(2*t**j/j for j in range(1,42,2))
    return s,s+2*t**43/(43*(1-t*t))

l,u=logb(Q(2))
# Usar Machin para afinar ambos extremos de pi.
def atan(x):
    s=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(20))
    return s,s+x**41/41
a,b=atan(Q(1,5))
e,f=atan(Q(1,239))
d=4*l-(16*b-4*e)**2/6
D=4*u-(16*a-4*f)**2/6
assert Q("1.12765")<d<D<Q("1.12766")
eta=Q(1,10000)
assert Q("4.7")-Q("2.2529")-Q("2.36154")+576*eta**2<Q(".08557")
assert Q(".0854526666")+576*eta**2<Q(".08546")
for lam,tau,claim in [(".00277",".15076","11.544"),(".0016",".08557","12.115"),(".0016",".08546","12.116")]:
    x=Q(lam)
    lower=Q("5.7")*(2+d-(4+8*u)*x)-Q("4.85054")-Q(tau)*(4+logb(1/(4*x))[1])
    assert lower>Q(claim)
    print("D23,7-G lower for tau",tau,"floor*10^6",lower*10**6//1)
eps=Q(1,10**6)
loss=81*eps+48**2*eps**2
assert Q(".0502780376")+loss<Q(".051")
assert Q(".3088580548")+loss<Q(".31")
upper=2*Q(151,30)+D*Q(13,3)+4*(4+8*u)*eps
assert upper-Q("11.30")<Q("3.654")
expected=(2-4*eps)*(Q(151,30)-1-Q(".051"))+(d-8*u*eps)*(Q(13,3)-1-Q(".31"))
assert expected>Q("11.373")
print("Seis upper before discount ceil*10^6",-((-upper*10**6)//1))
print("Seis independent lower floor*10^6",expected*10**6//1)
x2,x3=Q(".0025"),Q(".012")
lo6=(2-4*x2)*Q(151,30)+(d-8*u*x3)*Q(13,3)-Q("4.85054")-Q(".051")*(4+logb(1/(4*x2))[1])-Q(".31")*(4+logb(1/(4*x3))[1])
assert lo6>Q("7.143") and 2*(Q(151,30)-2)+D*Q(13,3)<Q("11.3")
print("Seis pointwise lower floor*10^6",lo6*10**6//1)
print("OK")

