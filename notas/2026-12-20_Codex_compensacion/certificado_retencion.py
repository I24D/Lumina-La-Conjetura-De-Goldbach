"""Cotas dirigidas de Retencion.md. Python 3.10+ sin dependencias externas."""
from fractions import Fraction as R
from pathlib import Path
import runpy

def check(condition):
    if not condition:
        raise ArithmeticError("Fallo del certificado de retención")

# Se ejecutan los tests previos de raíz, con la misma fórmula de Machin y logaritmos.
if not __debug__:
    raise RuntimeError("Ejecutar sin -O")
prev=runpy.run_path(str(Path(__file__).with_name("certificado_raiz.py")))
logb,d,loss=prev['logb'],prev['d'],prev['loss']
def log_sup(x):
    check(x>=1)
    return logb(x)[1]

def bracket(a):
    k=(a*10**8)//1
    return f"[{k}/10^8, {k+1}/10^8]"

def K(s):
    check(0<=s<R(1,2))
    return 2+1/(R(1,2)-s)

def score(mode,T,tau,eta,x,r,z):
    check(eta<x<R(1,4) and 0<=r<=R(1,2))
    energy=4+log_sup(1/(4*x))+4*r*r/3
    psi=(0,(1+r)**2,-2*r*(1+r),r**2)
    def moment(j):
        return sum(R(coef,i+1+j) for i,coef in enumerate(psi))
    V,U=1-moment(0),R(1,2)-moment(1)
    check(min(V,U)>0)
    cost=tau*energy
    mass=R(0)
    if mode in (2,7):
        mass+=2-4*eta
        cost+=4*tau*(4*x*V+4*x*x*U/(1-2*x))
    if mode in (3,7):
        check(2*x<z<R(1,2) and x<=R(1,16)) # 1-sqrt(x)>=3/4
        mass+=d-8*log_sup(R(2))*eta
        first=2*tau*log_sup(1/(1-2*z))+T*log_sup(2*(1-z))
        r0=R(".29")
        check(r>=r0 and (1/r0-2)**2>2)
        a=x*x*(1+r)**2/(2*r0*r0)
        check(a<=x)
        minor=tau*K(2*a)*(1+r)**2*a**3/(24*x*(1-2*a))
        cost+=8*(first*x*V+(T/(1-x)-8*tau)*x*x*U+minor)
    print("sector",mode,"energía superior",bracket(energy),"coste superior",bracket(cost),
          "masa retenida inferior",bracket(T*mass-cost))
    return T*mass-cost

small=R(1,10**6)
check(R(".0502780376")+loss<R(".05036"))
check(R(".3088580548")+loss<R(".30894"))
s2=score(2,R(151,30),R(".05036"),small,R(".159"),R(".43"),None)
s3=score(3,R(13,3),R(".30894"),small,R(".054"),R(".37"),R(".417"))
s7=score(7,R("5.7"),R(".08546"),R(".0001"),R(".03"),R(".43"),R(".485"))
l6=s2+s3-R("4.85054")
l7=s7-R("4.85054")
print("D6-G inferior",bracket(l6),"D23,7-G inferior",bracket(l7))
check(l6>R("7.76836") and l7>R("12.34721"))
D=prev["D"]
u6=2*R(151,30)+D*R(13,3)-(R(151,30)-4)*4*small
u7=R("5.7")*(2+D)-R("1.7")*4*R(".0001")
print("C+D6 superior",bracket(u6),"C+D23,7 superior",bracket(u7))
check(u6<R("14.953167") and u7<R("17.826952"))
check(2*(R(151,30)-2)+D*R(13,3)<R("10.96"))
check(2*R("3.7")+D*R("5.7")<R("13.83"))
for target,upper in [(R("11.294"),u6),(R("14.167"),u7)]:
    margin=R("3.660101")+target-upper
    check(margin>R(".00014"))
    print("Si liminf D/M alcanza",target,"margen inferior para G/M",bracket(margin))
print("OK")
