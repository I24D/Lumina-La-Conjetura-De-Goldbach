"""
goldbach_liouville_fase_claude_code.py

Procedencia: Claude Code (claude-opus-5-5), 2026-12-12. Solo numpy.
Calcula el margen del Teorema D de investigacion-goldbach-liouville-claude-code.md:
  M(al,eta,ka;thA,th2,U3) = f(thA/al) - 1/2 int_al^min(ka,eta) F((thA-t)/al) dt/t
                            - (1/th2) int_ka^eta f((1-t)/al) dt/t - U3 * al e^g c3(al,eta)
con c3(al,eta) = int_al^min(eta,1-2eta) ln((1-t-eta)/eta) dt/(t(1-t)) (cola de Chen q1<y<=q2<=q3).
(1) Control: parametros de Chen (al=1/10, eta=ka=1/3, th=1/2) con U3=2 da 0.061404; con U3=4, -0.113496.
(2) Diagrama de fases: para thA dado, U3* = max m0/p3; nivel Liouville minimo en B3: thB = 1/U3*.
F, f: sistema con retardo de la criba lineal (mismo integrador que paridad_identidad_criba_claude_code.py).
Es una optimizacion en rejilla: los umbrales son cotas inferiores de lo alcanzable con esta familia de pesos.
"""
import numpy as np, math
G=math.exp(0.5772156649015329)
H=1e-3; S=np.round(np.arange(0,40+H/2,H),10); n=len(S); D=int(round(1/H))
sF=np.zeros(n); sf=np.zeros(n); Fv=np.zeros(n); fv=np.zeros(n)
for i in range(1,n):
    s=S[i]
    sF[i]=2*G if s<=3+1e-12 else sF[i-1]+0.5*H*(fv[i-1-D]+fv[i-D])
    sf[i]=0.0 if s<=2+1e-12 else sf[i-1]+0.5*H*(Fv[i-1-D]+Fv[i-D])
    Fv[i]=sF[i]/s; fv[i]=sf[i]/s
def F(s): s=np.asarray(s,float); return np.where(s<=3, 2*G/np.maximum(s,1e-300), np.interp(s,S,Fv))
def f(s): return np.interp(np.asarray(s,float),S,fv)
def integ(a,b,fn,m=3001):
    if b<=a: return 0.0
    x=np.linspace(a,b,m); return float(np.trapezoid(fn(x),x))
def c3(al,eta):
    up=min(eta,1-2*eta)
    return integ(al,up,lambda t: np.log((1-t-eta)/eta)/(t*(1-t)))
def parts(al,eta,ka,th,th2):
    m0 = f(th/al) - 0.5*integ(al,min(ka,eta),lambda t: F((th-t)/al)/t) - (1/th2)*integ(ka,eta,lambda t: f((1-t)/al)/t)
    return float(m0), float(al*G*c3(al,eta))
m0,p3=parts(0.1,1/3,1/3,0.5,0.5)
print(f"(1) Chen: m0={m0:.6f} p3={p3:.6f} margen U3=2: {m0-2*p3:.6f}  U3=4: {m0-4*p3:.6f}", flush=True)
def Ustar(th):
    best=None
    for al in np.arange(0.06,0.14,0.0025):
        for eta in np.arange(1/3,min(0.40,(1-al)/2)+1e-9,0.0025):
            p3=float(al*G*c3(al,eta))
            if p3<=0: continue
            for ka in np.arange(max(al+0.0025,eta-0.06),min(eta,th-1e-3)+1e-9,0.0025):
                m0,_=parts(al,eta,ka,th,0.5)
                if m0>0 and (best is None or m0/p3>best[0]): best=(m0/p3,al,eta,ka,m0,p3)
    return best
for th in (0.50,0.49,0.48,0.47):
    b=Ustar(th)
    print(f"(2) thA={th}: U3*={b[0]:.4f} thB_min={1/b[0]:.4f} al={b[1]:.4f} eta={b[2]:.4f} ka={b[3]:.4f} m0={b[4]:.6f} p3={b[5]:.6f}", flush=True)
