# -*- coding: utf-8 -*-
"""
Control independiente de un contraejemplo al lema de empaquetado de 3 cajas (Maynard III, Teor. 1.2).
Agente: Claude Code (claude-opus-5-5), 2026-12-14.
Método: fuerza bruta sin podas ni mapas de bits. Enumera las 3^r coloraciones y, para cada una,
decide la factibilidad de (B2,B3) por DOS caminos independientes: (1) barrido de B2 sobre una rejilla
racional fina con el intervalo de B3 explícito; (2) la forma cerrada del LP. Debe salir lo mismo.
Estado: [N] verificación de un cálculo exacto.
Fuentes: J. Maynard, arXiv:2006.08250, Teor. 1.2; soporte de Rosser (beta = 2).
No se demuestra Goldbach. Parte de la sección 9 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I control_contraejemplo_claude_code.py
"""
from fractions import Fraction as F
from itertools import product

U = 10**5                      # unidades de 1/U en exponentes de x
DELTA = 99                     # delta = 99/U = 0,00099
C = U // 2 + DELTA             # c = 1/2 + delta
XI = 1                         # margen de estrictez: 1/U

# contraejemplo hallado en t = 0,29615 (unidades de 1/U)
T = 29615
YS = [6364, 6124, 2201, 2147, 1198, 1154, 401, 360, 171, 152, 69, 67]
L = C - T

def soporte(ys, L):
    assert all(ys[i] >= ys[i+1] for i in range(len(ys)-1)), "no decreciente"
    s = 0
    for m, y in enumerate(ys, start=1):
        if m % 2 == 1:
            assert s + 3*y < L, f"falla la condicion impar en m={m}: {s+3*y} >= {L}"
        s += y
    assert s <= L
    return s

def factible_barrido(s2, s3, eps0):
    """Camino 1: barre B2 en pasos de 1/5 de unidad (todas las fronteras tienen denominador 5, porque
    la única fracción es (3/5)B2) sobre el rango legal, y comprueba el intervalo de B3 explícitamente.
    Aritmética entera: se multiplica todo por 5."""
    lo = 5 * max(s2, 40 * DELTA + XI)
    hi = 5 * (U // 20 - 7 * DELTA - XI)
    for b in range(lo, hi + 1):                       # b = 5*B2, o sea B2 en la rejilla 1/5
        # cotas de 25*B3 (la única fracción es (3/5)B2 = 3b/25)
        lo3 = max(25 * s3, 25 * (U // 10 + 12 * DELTA + XI) - 5 * b)
        hi3 = min(25 * (U // 10 - 4 * DELTA - XI) - 3 * b,
                  25 * (s2 + s3 + eps0) - 5 * b)
        if lo3 <= hi3:
            return True, F(b, 5), F(lo3, 25)
    return False, None, None

def factible_cerrada(s2, s3, eps0):
    """Camino 2: forma cerrada. Factible <=> (d) y el intervalo de B2 no vacío."""
    B2min = 40*DELTA + 5*XI
    B2max = U//20 - 7*DELTA - XI
    K23 = U//10 + 12*DELTA + XI
    K3 = U//10 - 4*DELTA - XI
    if s2 + s3 + eps0 < K23:
        return False
    lo = max(s2, B2min)
    if lo > B2max or lo > s2 + eps0:
        return False
    return 3*lo <= 5*(K3 - s3)

if __name__ == "__main__":
    s = soporte(YS, L)
    eps0 = L - s
    print(f"t = {T/U}  L = {L} u = {L/DELTA:.4f} delta   sum(y) = {s}   eps0 = {eps0} u = {eps0/DELTA:.4f} delta")
    print(f"q*d = x^{(T+s)/U:.6f}  (> x^0,5 <=> eps0 <= delta: {eps0 <= DELTA})")
    print(f"r = {len(YS)} primos; 3^r = {3**len(YS)} coloraciones")
    print("primos (en delta):", [round(y/DELTA, 4) for y in YS])

    vistos = set()
    for col in product((0, 1, 2), repeat=len(YS)):
        s2 = sum(y for y, c in zip(YS, col) if c == 1)
        s3 = sum(y for y, c in zip(YS, col) if c == 2)
        vistos.add((s2, s3))
    print(f"pares (s2,s3) distintos entre las 3^r coloraciones: {len(vistos)}")

    # Criba transparente: B2 >= s2, B3 >= s3 y B2 + B3 <= s2 + s3 + eps0 obligan a
    # s2 + s3 + eps0 >= B2 + B3 > 1/10 + 12 delta. Es una desigualdad comprobable a mano.
    K23 = U // 10 + 12 * DELTA + XI
    cerca = [(a, b) for a, b in vistos if a + b + eps0 >= K23]
    print(f"pares que superan la criba s2+s3+eps0 >= 1/10+12delta: {len(cerca)}"
          f"  (los demás, {len(vistos)-len(cerca)}, son infactibles por esa sola desigualdad)")

    ok1 = ok2 = disc = 0
    for s2, s3 in cerca:
        f1, _, _ = factible_barrido(s2, s3, eps0)
        f2 = factible_cerrada(s2, s3, eps0)
        ok1 += f1; ok2 += f2
        if f1 != f2:
            disc += 1
            print(f"  DISCREPANCIA en (s2,s3)=({s2},{s3}): barrido={f1} cerrada={f2}")
    print(f"factibles por barrido: {ok1}; por forma cerrada: {ok2}; discrepancias: {disc}")
    if ok1 == 0 and ok2 == 0 and disc == 0:
        print("CONFIRMADO: ninguna de las 3^r coloraciones admite (B2,B3) en la region de Maynard.")
        print("=> el lema de empaquetado de 3 cajas es FALSO en t = 0,29615 con delta = 0,00099.")
    else:
        print("NO confirmado.")
    print("No se demuestra Goldbach.")
