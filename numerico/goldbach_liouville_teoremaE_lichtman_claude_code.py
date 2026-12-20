"""
goldbach_liouville_teoremaE_lichtman_claude_code.py

Procedencia: Claude Code (claude-opus-5-5), 2026-12-13. Solo numpy. Optimizacion en rejilla [N]; no es prueba.
Teorema E (seccion 7 de investigacion-goldbach-liouville-claude-code.md): lambda SOLO en A = {N - p}.
- Parte con lambda: hipotesis LBV_A(Theta) (valores absolutos, nivel Theta).
- Parte sin lambda: niveles de Lichtman (arXiv:2309.08522, Prop. 6.6 y Sec. 7.3), uniformes en |a| < x^(1+eps)
  (caso Goldbach a = N): para un modulo cuyo primo mayor es N^t,
      L(t) = (1+t)/2 si t <= mu1 = (1-thK)/4 ;  1 - (thK+3t)/2 si t > mu1 ;  thK = 7/32 (Kim-Sarnak),
  y siempre al menos 1/2 (Bombieri-Vinogradov). Solo se usa la version de un primo (conservadora).
- Nivel efectivo: th(t) = min(Theta, max(1/2, L(t))).
- Termino principal S(A^-, z) por Buchstab desde z0 = N^a0 (lema fundamental, nivel 1/2):
      LM = (al/a0) f(0.5/a0) - int_{a0}^{al} (al/t^2) F(th(t)/t - 1) dt        (= f(Theta/al) si th = Theta constante)
- Terminos q (q = N^t, t en [al, eta]): 1/2 int F((th(t)-t)/al) dt/t ;  restriccion th(eta) - eta > al.
- Conmutacion en B3 clasica (valor medio de Chen, nivel 1/2, sin lambda): U3 = 4.
Margen M = LM - 1/2 int - U3 al e^g c3(al,eta). Variante "EH": th(t) = Theta en todo (lo que hacia el script teoremaE).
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
thK=7/32; mu1=(1-thK)/4
def Lev(t): t=np.asarray(t,float); return np.maximum(0.5, np.where(t<=mu1,(1+t)/2,1-(thK+3*t)/2))
def integ(a,b,fn,m=3001):
    if b<=a: return 0.0
    x=np.linspace(a,b,m); return float(np.trapezoid(fn(x),x))
def c3(al,eta):
    up=min(eta,1-2*eta)
    return integ(al,up,lambda t: np.log((1-t-eta)/eta)/(t*(1-t)))
A0=0.002
def LM(al,Th,eh):
    th=(lambda t: np.full_like(t,Th)) if eh else (lambda t: np.minimum(Th,Lev(t)))
    u=np.linspace(math.log(A0),math.log(al),40001); t=np.exp(u)
    I=float(np.trapezoid((al/t)*F(th(t)/t-1),u))
    return (al/A0)*float(f(min(Th,0.5)/A0 if not eh else Th/A0)) - I
def qterm(al,eta,Th,eh):
    th=(lambda t: np.full_like(t,Th)) if eh else (lambda t: np.minimum(Th,Lev(t)))
    return 0.5*integ(al,eta,lambda t: F((th(t)-t)/al)/t)
def best(Th,eh,U3=4.0):
    b=None
    for al in np.arange(0.05,0.20,0.0025):
        lm=LM(al,Th,eh)
        for eta in np.arange(1/3,min(0.45,(1-al)/2)+1e-9,0.0025):
            the=Th if eh else min(Th,float(Lev(eta)))
            if the-eta<=al: continue
            m=lm-qterm(al,eta,Th,eh)-U3*al*G*c3(al,eta)
            if b is None or m>b[0]: b=(m,al,eta,lm)
    return b
print("control: LM con nivel constante 0.5, al=0.1 ->", round(LM(0.1,0.5,True),6), " f(5) =", round(float(f(5.0)),6), flush=True)
print("control: margen de Chen con U3=4 (al=0.1, eta=1/3, Theta=1/2):", round(LM(0.1,0.5,True)-qterm(0.1,1/3,0.5,True)-4*0.1*G*c3(0.1,1/3),6), flush=True)
for Th in (0.52,0.54,0.56,0.58,153/256):
    for eh in (True,False):
        r=best(Th,eh)
        tag="EH (todo a Theta)" if eh else "Lichtman anatomico"
        print(f"Theta={Th:.4f} {tag:18s}: margen={r[0]:+.5f} al={r[1]:.4f} eta={r[2]:.4f} LM={r[3]:.5f}", flush=True)
for eh in (True,False):
    lo,hi=0.50,153/256
    if best(hi,eh)[0]<=0: print(f"umbral ({'EH' if eh else 'Lichtman'}): sin margen positivo hasta 153/256", flush=True); continue
    for _ in range(11):
        mid=(lo+hi)/2
        if best(mid,eh)[0]>0: hi=mid
        else: lo=mid
    print(f"umbral Theta* ({'EH' if eh else 'Lichtman'}): {hi:.4f}", flush=True)
