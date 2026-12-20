"""
paridad_tabla_empate_claude_code.py
Procedencia: Claude Code (claude-opus-5-5), 2026-12-12. Sin dependencias.
Tabla del Corolario C de investigacion-paridad-P-T-claude-code.md (formulas cerradas, u en (2,3]).
M(t1,t2;u) = f(t1*u)/(e^g*omega(u)) - (2/t2)*rho/(1+rho), rho = log(u-1).
"""
import math
g=math.exp(0.5772156649015329)
def f(s):  # linear sieve lower, valid s<=4
    return 0.0 if s<=2 else 2*g*math.log(s-1)/s
def F(s):  # valid s<=3
    return 2*g/s
def omega(u): # 2<=u<=3
    return (1+math.log(u-1))/u
for u in (3.0, 2.5):
    rho=math.log(u-1)
    print(f"u={u}: rho={rho:.4f}  R_inf={1/(1+rho):.4f}  P/T={(1-rho)/(1+rho):+.4f}")
    print(f"   f(u)/(e^g w(u)) = {f(u)/(g*omega(u)):.6f}   2rho/(1+rho) = {2*rho/(1+rho):.6f}")
    print(f"   F(u)/(e^g w(u)) = {F(u)/(g*omega(u)):.6f}   2/(1+rho)    = {2/(1+rho):.6f}")
    for t1,t2 in ((1,1),(0.9,0.9),(0.8,0.8),(1,0.5),(0.5,1),(0.5,0.5)):
        m=f(t1*u)/(g*omega(u)) - (2/t2)*rho/(1+rho)
        print(f"   theta1={t1:<4} theta2={t2:<4} margen/T = {m:+.4f}")
