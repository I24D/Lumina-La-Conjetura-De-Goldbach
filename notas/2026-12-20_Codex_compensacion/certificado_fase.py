"""Reproduce la mejora de la cota con fracciones. Ejecutar junto a certificado_23.py."""
from pathlib import Path
import runpy
from fractions import Fraction as Q
from math import factorial as fac

base=runpy.run_path(str(Path(__file__).with_name("certificado_23.py")))
check,V,show,log_bounds,exp_upper=(base[s] for s in ('check','V','bracket','log_bounds','exp_upper'))
p,q=base['p'],base['q']
l,L=log_bounds(2)
C,c=Q('1.49222'),Q('1.48966')
d=Q('0.1131')
check(c<base['Cmin'] and C>base['Cmax'] and d>base['dmax'])
check(Q(7,10)-Q(7,10)**3/6 > 2/p and 3 < p*(1-Q(49,1200)))
# A. Hasta k=25 usar el binomio; después, estimar con C+d en vez de C.
a=Q(0)
for k in range(7,26,2):
    a+=sum(d**j/fac(j)*V(k-j,2+2*j,C,4/p) for j in range(k+1))
    a+=((Q(5,4)**2-1)/2*(C+d)**k+2**k*Q(5,4)**(2-k)/(k-2))/fac(k)
r=2/p
a+=exp_upper((C+d)*q/2)*r**27/(2*(1-r*r))
a+=Q(2**27,25*fac(27))/(1-Q(4,28*29))
a*=2/p
# S. zeta(3) desde abajo mediante la serie positiva y el resto integral.
zeta=sum(Q(1,n**3) for n in range(1,101))+Q(1,2*101**2)
s=1-4*l+q**2/6+2*q*q*L/3-3*zeta-p**4/120
# D. En 0<v<=1, t>=1 se integra exp(-2vt/(3+3t)) >= 1-2vt/(3+3t).
D=Q(0)
for j in range(6,31,2):
    D+=(l-Q(1,2))*V(j,2,c,4/q)-V(j,3,c,4/q)/12
D*=8/q**2
tail=2*(a+s-D)
print("Fase: A superior",show(a),"S superior",show(s),"D inferior",show(D))
print("Fase: cola superior",show(tail),"cota inferior",show(4-tail))
check(a<Q('.24007781') and s<Q('.01519109') and D>Q('.08531965'))
check(tail<Q('0.33989846') and 4-tail>Q('3.660101'))

