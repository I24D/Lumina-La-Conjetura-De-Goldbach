"""Cotas dirigidas para Reduccion_23.md. Sólo biblioteca estándar, sin red."""
from fractions import Fraction as Q
from math import factorial as fac

def check(ok):
    if not ok:
        raise ArithmeticError("Fallo del certificado")

def bracket(x):
    scale = 10**8
    n = (x*scale).__floor__()
    return f"[{n}/{scale}, {n+1}/{scale}]"

def atan_bounds(x, r=12):
    s = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(2*r))
    return s, s+x**(4*r+1)/(4*r+1)

def log_bounds(n):
    # n entero positivo. Reducción binaria a [1,2] y serie de atanh.
    def log_series(a):
        t = (a-1)/(a+1)
        k = 20
        s = 2*sum(t**(2*j+1)/(2*j+1) for j in range(k))
        return s, s+2*t**(2*k+1)/((2*k+1)*(1-t*t))
    k = n.bit_length()-1
    a,b = log_series(Q(2))
    c,d = log_series(Q(n,2**k))
    return k*a+c, k*b+d

def exp_upper(t):
    k = 36
    check(0 < t < k)
    return sum(t**j/fac(j) for j in range(k))+t**k/fac(k)/(1-t/(k+1))

a,b = atan_bounds(Q(1,5))
c,d = atan_bounds(Q(1,239))
p,q = Q("3.14159"),Q("3.14160")
check(p < 16*a-4*d < 16*b-4*c < q)
low,high = Q("1.489"),Q("1.493")
n = 32
logs = [log_bounds(2*j) for j in range(1,n+2)]
Cmin = 8/q*sum(logs[j-1][0]/(4*j*j-1) for j in range(1,n+1))+2/q*(logs[n][0]+1)/(n+1)
Cmax = 8/p*sum(logs[j-1][1]/(4*j*j-1) for j in range(1,n+1))+2/p*(logs[n-1][1]+1)/n*Q(4*n*n,4*n*n-1)
delta = Q("0.115")
dmax = (sum(Q(1,j*j*(4*j*j-1)) for j in range(1,n+1))+Q(1,9*n**3))/p
check(low < Cmin < Cmax < high and dmax < delta)
print("C inferior",bracket(Cmin),"C superior",bracket(Cmax),"delta superior",bracket(dmax))

r = 2/p
A0 = exp_upper(high*q/2)/p*r**7/(1-r**2)
A1 = delta/(2*p)*exp_upper((high+delta)*q)*(r/2)**6/(1-(r/2)**2)
A2 = 2/p*Q(128,5*fac(7))/(1-Q(4,72))
A = A0+A1+A2
S = 2/p/fac(7)*14*(q**5/5-p**7/42+q**9/1296)
print("A superior",bracket(A),"S superior",bracket(S))
check(A < Q("0.244") and S < Q("0.022"))

# V_n(b) = integral de 0 a 1 de v^(b-1) (C+beta log(1/v))^n/n!
def V(n,b,C,beta):
    return sum(C**(n-j)*beta**j/(fac(n-j)*b**(j+1)) for j in range(n+1))

eil = sum(Q(1,fac(j)) for j in range(9))
D = Q(0)
for j in (6,8,10,12,14,16,18,20):
    # Usar la MISMA minorante lineal de F antes de aplicar exp(-t)>=1-t.
    diff = V(j,2,low,4/q) - 2*q/3*V(j,3,low,4/q)
    check(diff>0)
    D += 4*eil/(9*q*q)*diff
print("D inferior",bracket(D))
check(D > Q("0.050"))
tail = 2*(A+S-D)
print("Cota superior de la cola positiva en unidades M",bracket(tail))
check(tail < Q("0.432"))
u,v = log_bounds(2)
check(Q("1.127") < 4*u-q*q/6 < 4*v-p*p/6 < Q("1.128"))
print("Certificado racional OK")

