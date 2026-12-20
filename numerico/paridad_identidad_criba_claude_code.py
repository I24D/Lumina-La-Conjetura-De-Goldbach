"""
paridad_identidad_criba_claude_code.py

Procedencia: Claude Code (claude-opus-5-5), 2026-12-12. Solo numpy.
Comprobacion numerica (control de errores algebraicos, NO prueba) del Teorema A de
investigacion-paridad-P-T-claude-code.md:
    s F(s) = 2 e^g * sum_{k impar} J_k(s),     s f(s) = 2 e^g * sum_{k par} J_k(s),
donde F, f son las funciones de la criba lineal (sistema con retardo de Jurkat-Richert/Iwaniec)
y J_k(s) es la densidad de Buchstab de la capa P_k: n <= x con k factores primos, todos >= x^{1/s},
en unidades de x/log x. Se usa J_1 = 1 (s >= 1) y J_k(s) = int_{k-1}^{s-1} J_{k-1}(v) dv / v,
que es el cambio de variable exacto v = (1-t)/t en la integral sobre el simplex.
Criterio fijado antes de correr: max |diferencia| < 1e-4 en s en [1, 9] (rejilla h = 1e-3), y
F + f = 2 e^g omega con omega(s) -> e^{-g} (|2 e^g omega(9) - 2| < 1e-3).
"""

import math
import sys

import numpy as np

G = math.exp(0.5772156649015329)
H = 1e-3
S = np.round(np.arange(0.0, 9.0 + H / 2, H), 10)
n = len(S)
D = int(round(1 / H))  # retardo de 1 en pasos


def idx(s):
    return int(round(s / H))


# --- criba lineal: sF y sf por pasos (trapecio) ---
sF = np.zeros(n)
sf = np.zeros(n)
Fv = np.zeros(n)
fv = np.zeros(n)
for i in range(1, n):
    s = S[i]
    if s <= 3 + 1e-12:
        sF[i] = 2 * G
    else:
        sF[i] = sF[i - 1] + 0.5 * H * (fv[i - 1 - D] + fv[i - D])
    if s <= 2 + 1e-12:
        sf[i] = 0.0
    else:
        sf[i] = sf[i - 1] + 0.5 * H * (Fv[i - 1 - D] + Fv[i - D])
    Fv[i] = sF[i] / s
    fv[i] = sf[i] / s

# --- capas de Buchstab ---
K = 9
J = np.zeros((K + 1, n))
J[1, S >= 1 - 1e-12] = 1.0
for k in range(2, K + 1):
    a = idx(k)
    for i in range(a + 1, n):
        # J_k(s) = J_k(s-h) + int_{s-1-h}^{s-1} J_{k-1}(v)/v dv
        j0, j1 = i - 1 - D, i - D
        J[k, i] = J[k, i - 1] + 0.5 * H * (J[k - 1, j0] / S[j0] + J[k - 1, j1] / S[j1])

odd = J[1::2].sum(axis=0)
even = J[2::2].sum(axis=0)
m = S >= 1.0
errF = np.abs(sF[m] - 2 * G * odd[m]).max()
m2 = S >= 2.0
errf = np.abs(sf[m2] - 2 * G * even[m2]).max()
omega9 = (odd[-1] + even[-1]) / S[-1]
print(f"max |sF - 2e^g sum_impar J_k| en [1,9] = {errF:.2e}")
print(f"max |sf - 2e^g sum_par J_k|   en [2,9] = {errf:.2e}")
for s in (3.0, 4.0, 5.0, 6.0, 8.0):
    i = idx(s)
    print(f"s={s}: F={Fv[i]:.6f} f={fv[i]:.6f}  F+f={Fv[i] + fv[i]:.6f}  2e^g*omega={2 * G * (odd[i] + even[i]) / s:.6f}")
print(f"2 e^g omega(9) = {2 * G * omega9:.6f}  (limite 2)")
ok = errF < 1e-4 and errf < 1e-4 and abs(2 * G * omega9 - 2) < 1e-3
print("VEREDICTO:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
