# Procedencia: Claude Code (Opus 5.5), 2026-12-21. Comprobación independiente de la identidad de interpolación
# de LUMINA (λ = Σ_k c_k F_k si Ω ≤ 8, F_k = Σ_{d²|n} τ_k(n/d²)) y de su contenido. Código propio.
# Predicción (antes de ejecutar): la identidad se cumple para Ω ≤ 8 y falla en algún n con Ω = 9;
# en n libre de cuadrados F_k(n) = k^Ω(n), así que las D_k son un cambio de base (Vandermonde) de los recuentos A_j.
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import comb
P = [2, 3, 5, 7, 11, 13, 17, 19, 23]
def particiones(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for a in range(min(n, m), 0, -1):
        for r in particiones(n - a, a): yield (a,) + r
def tau_k_pot(k, a): return comb(a + k - 1, a) if k >= 1 else (1 if a == 0 else 0)
def F(k, exps):                      # F_k(n) con n = Π p_i^{e_i}: Σ_{d²|n} τ_k(n/d²), multiplicativa
    tot = 1
    for e in exps: tot *= sum(tau_k_pot(k, e - 2 * j) for j in range(e // 2 + 1))
    return tot
c = [(-1)**k * comb(9, k + 1) for k in range(9)]
print("coeficientes:", c, " Σ|c_k| =", sum(map(abs, c)))
fallos = 0; casos = 0
for Om in range(0, 9):
    for part in particiones(Om):
        casos += 1
        if sum(ck * F(k, part) for k, ck in enumerate(c)) != (-1)**Om: fallos += 1
print(f"identidad para Ω ≤ 8: {casos} patrones de exponentes, fallos {fallos}")
f9 = [p for p in particiones(9) if sum(ck * F(k, p) for k, ck in enumerate(c)) != (-1)**9]
print("Ω = 9: patrones donde falla:", len(f9), "de", sum(1 for _ in particiones(9)))
print("libre de cuadrados: F_k = k^Ω para k ≤ 8, Ω ≤ 8:", all(F(k, (1,)*Om) == k**Om for k in range(9) for Om in range(9)))
print("amplificación Σ_k |c_k|·k^j (error relativo en cada D_k → error en S), por número de factores j:")
for j in range(1, 9): print(f"   j={j}: {sum(abs(ck) * k**j for k, ck in enumerate(c)):,}")
