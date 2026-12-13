"""
paridad_verifica_L2_lumina_claude_code.py
Procedencia: Claude Code (claude-opus-5-5), 2026-12-12. Solo numpy.
Reproduccion independiente de la tabla L2 de LUMINA (PR #1, fa7fa55, LOC_auditoria_PT_margen_Chen.md):
f(5), J, c3 (cola de Chen con q2 >= y) y J2W = (1/2) log 18; B_Q y M_sep para Q = 1, 2, 3.
Los prefactores 0,2 e^g y 0,4 e^g se toman de la nota de LUMINA (doc 88, (88.3)); no se verifican aqui.
"""
import math
import numpy as np
g=math.exp(0.5772156649015329)
def I(a,b,fn,n=20001):
    x=np.linspace(a,b,n); y=fn(x); return float(np.trapz(y,x)) if hasattr(np,'trapz') else float(np.trapezoid(y,x))
def F(s):
    s=np.asarray(s,dtype=float); out=np.empty_like(s)
    for i,v in enumerate(s):
        if v<=3: out[i]=2*g/v
        else: out[i]=2*g/v*(1+I(2,v-1,lambda w: np.log(w-1)/w,4001))
    return out
# f(5)
f5=2*g/5*(math.log(4)+I(3,4,lambda t: np.array([I(2,tt-1,lambda u: np.log(u-1)/u,4001) for tt in t])/t,2001))
J=I(0.1,1/3,lambda t: F(5-10*t)/t,4001)
# Chen three-prime integral
def inner(t1): return I(1/3,(1-t1)/2,lambda t2: 1/(t2*(1-t1-t2)),4001)
c3=I(0.1,1/3,lambda t: np.array([inner(tt) for tt in t])/t,2001)
J2W=0.5*math.log(18)
print(f"f(5)={f5:.6f}  J={J:.6f}  c3(cola de Chen, t2>=1/3)={c3:.6f}  J2W=(1/2)log18={J2W:.6f}")
for Q,r in ((1,1.0),(2,0.5),(3,2/3)):
    B=f5-J/2-0.2*g*r*c3; M=B-0.4*g*r*J2W
    print(f"Q={Q}: B_Q={B:+.6f}  M_sep={M:+.6f}  reduccion={1-B/(0.4*g*r*J2W):.4f}")
