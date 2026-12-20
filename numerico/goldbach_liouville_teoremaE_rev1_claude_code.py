"""
goldbach_liouville_teoremaE_rev1_claude_code.py

Procedencia: Claude Code (claude-opus-5-5), 2026-12-13. Solo numpy. Optimizacion en rejilla [N]; no es prueba.
Revision 1 del Teorema E tras la auditoria de LUMINA (PR #1, commits c5a206d y 26ea43d):
 (1) Reparacion de soporte: una fibra cuyo primo mayor es N^t solo usa el nivel de Lichtman L(t) si 2t < L(t)
     (vector (Q, v) en D^well); si no, vuelve a Bombieri-Vinogradov (nivel 1/2).
     L(t) = (1+t)/2 si t <= mu1 = (1-thK)/4 ; 1-(thK+3t)/2 si t > mu1 ; siempre >= 1/2.
 (2) Conmutacion de la cola B3 = {N - q1 q2 q3} por Buchstab con niveles por fibra (productos de 3 primos):
     U3eff = (2/e^g) [ (1/(2 a0)) F(1/(2 a0)) - int_{a0}^{1/2} (1/(2 t^2)) f((L(t)-t)/t) dt ]
     (= 2/theta si el nivel es constante theta; con nivel 1/2 da 4).
 Margen: M = LM - Q - U3 al e^g c3(al,eta), con
     LM = (al/a0) f(1/(2 a0)) - int_{a0}^{al} (al/t^2) F(th(t)/t - 1) dt,   Q = 1/2 int_al^eta F((th(t)-t)/al) dt/t,
     th(t) = min(Theta, Lsup(t)) en A (Theta = nivel de la hipotesis de Liouville LBV_A).
 Etiqueta: MODELO DE NIVELES. Requiere la estimacion por cajas de Lichtman uniforme en a = N (para primos y para
 productos de 3 primos); ver investigacion-goldbach-liouville-claude-code.md, seccion 8.
"""
import numpy as np, math
G=math.exp(0.5772156649015329)
H=1e-3; S=np.round(np.arange(0,60+H/2,H),10); n=len(S); D=int(round(1/H))
sF=np.zeros(n); sf=np.zeros(n); Fv=np.zeros(n); fv=np.zeros(n)
for i in range(1,n):
    s=S[i]
    sF[i]=2*G if s<=3+1e-12 else sF[i-1]+0.5*H*(fv[i-1-D]+fv[i-D])
    sf[i]=0.0 if s<=2+1e-12 else sf[i-1]+0.5*H*(Fv[i-1-D]+Fv[i-D])
    Fv[i]=sF[i]/s; fv[i]=sf[i]/s
def F(s): s=np.asarray(s,float); return np.where(s<=3, 2*G/np.maximum(s,1e-300), np.interp(s,S,Fv))
def f(s): return np.interp(np.asarray(s,float),S,fv)
THK=7/32
def Lsup(t):
    t=np.asarray(t,float); mu=(1-THK)/4
    v=np.where(t<=mu,(1+t)/2,1-(THK+3*t)/2)
    v=np.where(2*t<v, v, 0.5)
    return np.maximum(0.5,v)
def integ(a,b,fn,m=3001):
    if b<=a: return 0.0
    x=np.linspace(a,b,m); return float(np.trapezoid(fn(x),x))
def c3(al,eta):
    up=min(eta,1-2*eta)
    return integ(al,up,lambda t: np.log((1-t-eta)/eta)/(t*(1-t)))
A0=0.002
def U3eff(L):
    u=np.linspace(math.log(A0),math.log(0.5),200001); t=np.exp(u)
    return (2/G)*((1/(2*A0))*float(F(0.5/A0))-float(np.trapezoid((1/(2*t))*f((L(t)-t)/t),u)))
def LM(al,Th):
    u=np.linspace(math.log(A0),math.log(al),40001); t=np.exp(u)
    return (al/A0)*float(f(0.5/A0)) - float(np.trapezoid((al/t)*F(np.minimum(Th,Lsup(t))/t-1),u))
def Qt(al,eta,Th): return 0.5*integ(al,eta,lambda t: F((np.minimum(Th,Lsup(t))-t)/al)/t)
def margin(al,eta,Th,U3): return LM(al,Th)-Qt(al,eta,Th)-U3*al*G*c3(al,eta)
def best(Th,U3):
    b=None
    for al in np.arange(0.05,0.20,0.0025):
        lm=LM(al,Th)
        for eta in np.arange(1/3,min(0.45,(1-al)/2)+1e-9,0.0025):
            m=lm-Qt(al,eta,Th)-U3*al*G*c3(al,eta)
            if b is None or m>b[0]: b=(m,al,eta)
    return b
def thr(U3,top):
    if best(top,U3)[0]<=0: return None
    lo,hi=0.50,top
    for _ in range(11):
        mid=(lo+hi)/2
        if best(mid,U3)[0]>0: hi=mid
        else: lo=mid
    return hi
print("controles: U3eff(nivel 1/2) =",round(U3eff(lambda t: np.full_like(t,0.5)),6)," U3eff(0.55 cte) =",round(U3eff(lambda t: np.full_like(t,0.55)),6),"(2/0.55 =",round(2/0.55,6),")",flush=True)
for thk,lab,top in ((7/32,"Kim-Sarnak (thK=7/32)",153/256),(0.0,"Ramanujan-Petersson (thK=0)",0.625)):
    THK=thk
    U=U3eff(Lsup)
    print(f"\n== {lab}: U3eff (cola B3, Buchstab con niveles por fibra) = {U:.6f}",flush=True)
    if thk>0:
        al,eta=9/80,1/3+14/400
        print(f"punto de LUMINA (al=9/80, eta=1/3+14/400, Theta=153/256): margen U3=4 -> {margin(al,eta,153/256,4.0):+.6f} ; U3=U3eff -> {margin(al,eta,153/256,U):+.6f}",flush=True)
        print(f"   al e^g c3 en ese punto = {al*G*c3(al,eta):.9f} ; U3 critico = {4.0+margin(al,eta,153/256,4.0)/(al*G*c3(al,eta)):.4f}",flush=True)
    for U3,ul in ((4.0,"U3=4 (Chen clasico)"),(U,"U3=U3eff")):
        r=best(top,U3)
        t=thr(U3,top)
        print(f"{ul:22s}: mejor margen (Theta={top:.4f}) = {r[0]:+.5f} al={r[1]:.4f} eta={r[2]:.4f} ; umbral Theta* = {('%.4f'%t) if t else 'no basta'}",flush=True)
