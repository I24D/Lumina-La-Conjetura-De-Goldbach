# -*- coding: utf-8 -*-
"""
Obstrucciones en forma cerrada al empaquetado de 3 cajas (Maynard III, Teor. 1.2) en las fibras de Chen, y ganancia
en la banda buena. Comprueba con el decisor exacto las configuraciones explícitas de G4 y G2.
Agente: Claude Code (claude-opus-5-5), 2026-12-15.
Método: beta2 = 1/20 - 7d (tope de la caja 2); kappa = L - 1/10 - 12d (cota de la capacidad de la caja 1 para d).
  G2 = (7/20 - 17d, 7/20 + 22d): dos primos y en (max(beta2, kappa), L/3);
  G4 = (1/4 - 29d, 1/4 + 36d): cuatro primos y en (max(beta2, kappa/3), L/5).
  Se construyen con compleción voraz al tope y se deciden con la DP exacta (sin cambios, sha256 3ff16cae...).
  Ganancia: Q(1/2;.) - Q(1/2+d;.) sobre [T, eta] menos G2 y G4, en enteros exactos con el port de 74e1148.
Estado: obstrucciones [T] (argumento de conteo, §9.8) y comprobadas [N]; ganancia [N dado P(d)].
Fuentes: Maynard arXiv:2006.08250, Teor. 1.2; LUMINA 74e1148 (Q cerrado).
No se demuestra Goldbach. Parte de la sección 9.8 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I obstrucciones_g2_g4_claude_code.py
"""
import importlib.util, os, random, io, contextlib, runpy
from fractions import Fraction as F
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("D", os.path.join(here, "empaquetado_delta_claude_code.py"))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
E, U = D.E, D.U
T, ETA = F(5089, 20000), F(221, 600)

print("(1) Configuraciones explícitas: k primos iguales de tamaño y, y compleción voraz al tope")
for k in (10, 20, 30, 50):
    d = F(k, U); c = F(1, 2) + d; reg = E.Region(d, U)
    g4hi, g2lo, g2hi = F(1, 4) + 36 * d, F(7, 20) - 17 * d, F(7, 20) + 22 * d
    pruebas = [(4, T), (4, g4hi - d), (4, g4hi + d), (2, g2lo + d), (2, (g2lo + g2hi) / 2), (2, g2hi - d),
               (2, g2lo - d), (2, g2hi + d)]
    for kk, t in pruebas:
        if not (T <= t <= ETA):
            continue
        L = int((c - t) * U)
        y = (L - 1) // 5 if kk == 4 else (L - 1) // 3
        ys = D.compleccion([y] * kk, kk * y, L, k, random.Random(1), 90, 0, True)
        if ys is None or not E.en_soporte(ys, L):
            print(f"   d={k}e-5 k={kk} t={float(t):.5f}: no construible"); continue
        ok, _ = E.empaqueta(ys, L, reg)
        dentro = (g2lo < t < g2hi) if kk == 2 else (t < g4hi)
        print(f"   d={k}e-5 k={kk} t={float(t):.5f} {'DENTRO' if dentro else 'fuera '} y={y/U:.5f} "
              f"beta2={reg.B2max/U:.5f} -> {'EMPAQUETA' if ok else 'NO EMPAQUETA'}"
              f"{'' if ok != dentro else '   <<< DISCREPA con la fórmula'}")

print("\n(2) Ganancia exacta en la banda buena [T, eta] menos G2 y G4")
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(os.path.join(here, "canje_74e1148_port_claude_code.py"))
Q, S = ns["Q"], ns["S"]
def gq(a, b, A, B):
    return Q(a, b, A.numerator, A.denominator, B.numerator, B.denominator)
m0, K = 0.0026817, 1.5929
Lam = m0 - 0.001695 * K
for k in [5, 8, 10, 12, 15, 20, 30, 50]:
    d = F(k, 100000); c = F(1, 2) + d
    g4 = (F(1, 4) - 29 * d, F(1, 4) + 36 * d); g2 = (F(7, 20) - 17 * d, F(7, 20) + 22 * d)
    trozos = [(max(T, g4[1]), g2[0]), (g2[1], ETA)]
    lo = hi = 0
    for A, B in trozos:
        if B > A:
            l12, h12 = gq(1, 2, A, B); lc, hc = gq(c.numerator, c.denominator, A, B)
            lo += l12 - hc; hi += h12 - lc
    banda = " U ".join(f"[{float(A):.5f}, {float(B):.5f}]" for A, B in trozos if B > A)
    print(f"   d={float(d):.5f}: banda {banda}; ganancia en [{lo/S:.8f}; {hi/S:.8f}]; "
          f"m0 x{(m0+lo/S)/m0:.3f}; s1 = {(m0+lo/S-Lam)/K:.5f}")
print("\nFIN. No se demuestra Goldbach.")
