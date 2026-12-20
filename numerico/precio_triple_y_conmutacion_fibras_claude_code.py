# -*- coding: utf-8 -*-
"""
(1) Precio CORRECTO de la triple factorizabilidad de la criba lineal en las fibras de Chen (corrige §9.5).
(2) Conmutación de Chen aplicada a las fibras BV: ¿mejora la cota superior? (idea natural; se descarta).
Agente: Claude Code (claude-opus-5-5), 2026-12-15.
Método:
  (1) Con pesos triplemente factorizables, el Teor. 1.2 de Maynard III daría nivel 1/2 + delta en TODA la banda
      [T, eta] (q cabe en la caja 1 mientras t <= c - (B2+B3) ~ 0,389). Ganancia = Q(1/2) - Q(1/2+delta) con la
      forma cerrada de 74e1148, en enteros exactos (reutiliza el port canje_74e1148_port_claude_code.py).
      Con Lichtman NO hay ganancia extra: en el módulo q*d el mayor primo es q, y su nivel es L1(t) < 0,509.
  (2) Por fibra q = x^t: cota sin conmutar  (N/(q log^2 N)) * 2/(c-t);
      conmutada (contar N - q m primo con m z-rugoso, criba superior de nivel c')  (N/(q log^2 N)) * 2 w(u)/(alpha c'),
      con u = (1-t)/alpha, alpha = 9/80 (de 74e1148). Una criba superior para primos no baja de 2/log D' (Brun-Titchmarsh:
      es la paridad), así que la conmutada es la MEJOR posible. Cociente = w(u)(c-t)/(alpha c').
      w(u) = e^{-gamma}(1 +- 1/4000) para u >= 5,3 (holgura certificada en la auditoría de LUMINA b75309e).
Estado: (1) [N] aritmética exacta de un precio condicional; (2) [N] en el modelo de §7.3 (las series singulares coinciden).
Fuentes: LUMINA 74e1148 (Q cerrado); b75309e (cota de w); Maynard arXiv:2006.08250 Teor. 1.2; §7.3 y §7.6 del informe.
No se demuestra Goldbach. Parte de la sección 9.7 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I precio_triple_y_conmutacion_fibras_claude_code.py
"""
import io, contextlib, runpy
from fractions import Fraction as F

# ---------- (1) ganancia exacta con el port entero de 74e1148 (se silencia su propia salida)
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path("canje_74e1148_port_claude_code.py")
Q, S = ns["Q"], ns["S"]
lo_half, hi_half = Q(1, 2)                      # banda por defecto [5089/20000, 221/600]
print("(1) Precio de la triple factorizabilidad, vía Maynard III (nivel 1/2 + delta en toda [T, eta])")
for a, b in [(50099, 100000), (50099999, 100000000)]:
    lo_c, hi_c = Q(a, b)
    g_lo, g_hi = (lo_half - hi_c) / S, (hi_half - lo_c) / S
    print(f"    c = {a}/{b}:  ganancia en m0 en [{g_lo:.8f}; {g_hi:.8f}]")
m0, K, Lam = 0.0026817, 1.5929, 0.0026817 - 0.001695 * 1.5929   # T1: s1 = (m0 - Lambda)/1,5929
lo_c, hi_c = Q(50099, 100000)
g = (lo_half - hi_c) / S
print(f"    m0: {m0:.7f} -> {m0+g:.7f}  (x{(m0+g)/m0:.3f});  s1: {(m0-Lam)/K:.6f} -> {(m0+g-Lam)/K:.6f}  [N]")
print("    Vía Lichtman Teor. 1.7: SIN ganancia en las fibras (el mayor primo del módulo es q; nivel L1(t) < 0,509).")
print("    => el 'x52,8 / s1 = 0,0888' de §9.5 era INCORRECTO.\n")

# ---------- (2) conmutación de las fibras
gl, gh = ns["gl"] / S, ns["gh"] / S              # gamma en [gl, gh]
import math
emg_lo, emg_hi = math.exp(-gh), math.exp(-gl)   # e^{-gamma}
alpha = F(9, 80)
T, eta = F(5089, 20000), F(221, 600)
print("(2) Conmutación de Chen en las fibras BV: cociente cota conmutada / cota sin conmutar")
print(f"    alpha = 9/80; u = (1-t)/alpha en [{float((1-eta)/alpha):.3f}; {float((1-T)/alpha):.3f}] >= 5,3: w(u) = e^-gamma (1 +- 1/4000)")
print(f"    {'t':>9} {'c=c_=1/2: cociente min':>24} {'c_ para empatar':>17}")
peor = None
for t in [T, F(27, 100), F(3, 10), F(33, 100), F(35, 100), eta]:
    w_lo = emg_lo * (1 - 1/4000)
    w_hi = emg_hi * (1 + 1/4000)
    c = F(1, 2)
    ratio_min = w_lo * float(c - t) / float(alpha * c)
    cprime_break = w_lo * float(c - t) / float(alpha)          # c' que iguala la cota sin conmutar (cota inferior)
    peor = ratio_min if peor is None else min(peor, ratio_min)
    print(f"    {float(t):>9.5f} {ratio_min:>24.4f} {cprime_break:>17.4f}")
print(f"    mínimo del cociente en la banda: {peor:.4f} > 1  => conmutar es PEOR en toda la banda a nivel 1/2.")
print("    Para empatar en el borde superior haría falta c_ >= 0,657 > 153/256 = 0,598 (ni siquiera Lichtman uniforme).")
print("    Motivo: la cota superior de primos en {N - q m} topa con el factor 2 de Brun-Titchmarsh, que es la paridad.\n")
print("FIN. No se demuestra Goldbach.")
