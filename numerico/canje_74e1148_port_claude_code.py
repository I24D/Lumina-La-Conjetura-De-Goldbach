# -*- coding: utf-8 -*-
"""
Port a Python del verificador BigInt de LUMINA en 74e1148 (LI_fibras_grandes_nivel_condicional.md): ganancias del canje nivel–paridad.
Agente: Claude Code (claude-opus-5-5), 2026-12-14.
Método: aritmética entera exacta (S = 10^24; log por serie de atanh hasta k = 159 más cola geométrica; gamma con H_1024 y cota de Euler–Maclaurin; exp a 30 términos con cola 2/31!). Todos los argumentos son positivos, así que // coincide con la división BigInt de JS. Control independiente en coma flotante.
Estado: [N] reproducción de una certificación aritmética de LUMINA; las ganancias son [N dado HL(c)].
Fuentes: LUMINA IA, commit 74e1148 (rama revision/loc-efectivo-2026-12-10); forma cerrada Q(c; A, B) = (alpha e^gamma / c) log(B(c-A)/(A(c-B))) de 74e1148.
No se demuestra Goldbach. Parte de la sección 8 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I canje_74e1148_port_claude_code.py
"""
from fractions import Fraction
import math
S = 10**24
def up(x, y):
    assert x >= 0 and y > 0
    return (x + y - 1) // y
def log(a, b):
    p, q = a - b, a + b
    assert p > 0
    lo = hi = 0
    for k in range(1, 160, 2):
        n, d = 2 * S * p**k, k * q**k
        lo += n // d; hi += up(n, d)
    hi += up(2 * S * p**161, 161 * q**159 * (q*q - p*p))
    return lo, hi
N = 1024
ll, lh = log(2, 1)
h0 = sum(S // j for j in range(1, N + 1))
h1 = sum(up(S, j) for j in range(1, N + 1))
gl = h0 - 10 * lh - up(S, 2 * N)
gh = h1 - 10 * ll - S // (2 * N) + up(S, 12 * N * N)
assert 0 < gl < gh < S
def exp(g, upper):
    p = t = S
    for i in range(1, 31):
        p = up(p * g, S * i) if upper else p * g // (S * i)
        t += p
    fac = math.factorial(31)
    return t + up(2 * S, fac) if upper else t
el, eh = exp(gl, False), exp(gh, True)
def Q(a, b, t=5089, T=20000, e=221, E=600):
    l, h = log(e * (T * a - t * b), t * (E * a - e * b))
    d = 80 * a * S
    return 9 * b * el * l // d, up(9 * b * eh * h, d)
l, h = Q(1, 2)
out = []
for a, b, A, B in [(51, 100, 2088099, 2088107), (55, 100, 8593118, 8593125)]:
    u, v = Q(a, b)
    assert not ((l - v) * 10**8 < A * S or (h - u) * 10**8 > B * S), "intervalo"
    out.append(f"{a}/{b}: ganancia en [{A}; {B}] / 10^8  (bruto [{(l-v)/S:.10f}, {(h-u)/S:.10f}])")
L, H = Q(1, 2, 311, 1000, 329, 1000)
U, V = Q(51, 100, 311, 1000, 329, 1000)
assert not ((L - V) * 10**8 < 330124 * S or (H - U) * 10**8 > 330128 * S), "subbanda"
out.append(f"Subbanda: [330124; 330128] / 10^8  (bruto [{(L-V)/S:.10f}, {(H-U)/S:.10f}])")
# control independiente en flotante
g = 0.5772156649015329
def Qf(c, A=5089/20000, B=221/600):
    return (9/80) * math.exp(g) / c * math.log(B * (c - A) / (A * (c - B)))
out.append(f"control float: {Qf(0.5)-Qf(0.51):.10f} {Qf(0.5)-Qf(0.55):.10f} {Qf(0.5,0.311,0.329)-Qf(0.51,0.311,0.329):.10f}")
out.append(f"gamma en [{gl/S:.15f}, {gh/S:.15f}]")
for line in out: print(line)
print("FIN: los tres intervalos de 74e1148 se reproducen.")
