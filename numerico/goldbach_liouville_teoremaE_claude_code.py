"""
goldbach_liouville_teoremaE_claude_code.py

Procedencia: Claude Code (claude-opus-5-5), 2026-12-13. Solo numpy.
Teorema E de investigacion-goldbach-liouville-claude-code.md (seccion 7): lambda SOLO en A = {N - p}, a nivel thA,
con la conmutacion clasica en B3 (U3 = 4: valor medio de Chen, incondicional).
Margen: M = f(thA/al) - 1/2 int_al^eta F((thA-t)/al) dt/t - U3 * al e^g c3(al,eta),
con la restriccion thA - eta > al (rango estandar de la criba en las fibras; auditoria de LUMINA, 1ba06cd).
Calcula el margen optimo en rejilla y el umbral theta* (margen = 0) por biseccion.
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
def best(th, U3):
    b=None
    for al in np.arange(0.05,0.20,0.0025):
        for eta in np.arange(1/3,min(0.45,(1-al)/2)+1e-9,0.0025):
            if th-eta<=al: continue
            m0,_=parts(al,eta,eta,th,0.5); m=m0-U3*float(al*G*c3(al,eta))
            if b is None or m>b[0]: b=(m,al,eta)
    return b
for th in (0.50,0.52,0.54,4/7):
    for U3 in (4.0,3.5):
        m,al,eta=best(th,U3)
        print(f"thA={th:.4f} U3={U3}: margen={m:+.5f} al={al:.4f} eta={eta:.4f}", flush=True)
for U3 in (4.0,3.5):
    lo,hi=0.50,0.54
    for _ in range(12):
        mid=(lo+hi)/2
        if best(mid,U3)[0]>0: hi=mid
        else: lo=mid
    print(f"umbral theta* (U3={U3}): {hi:.4f}", flush=True)
