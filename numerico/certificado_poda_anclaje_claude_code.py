# -*- coding: utf-8 -*-
"""
Certificado de ganancia NETA en las fibras de Chen: mayorante de Rosser con nivel 1/2 + delta solo bajo prefijos
anclados (Maynard III, Teor. 1.2) y nivel BV en el resto (poda en el primer prefijo impar prohibido por el nivel BV).
Agente: Claude Code (claude-opus-5-5), 2026-12-15. Encargo de Dal (§9.9 del informe).
Método (aritmética racional EXACTA, Fraction):
  - familia certificada: prefijos e = p1 p2 con p1 en la caja 3 y p2 en la caja 2 de Maynard (con reserva mu), e en R_{D'}
    (3 y1 < L'), y s = (L - y1 - y2)/y2 <= 3, donde F(s) = 2e^gamma/s es explícita;
  - ganancia del subárbol bajo e: g(e) V(p2) [F(s') - F(s)], que en unidades de m0 (factor 1/2 de Chen y dt/t) da el integrando
        e^gamma * alpha * delta / ( t * y1 * y2 * (L - y1 - y2) * (L' - y1 - y2) ),   L = 1/2 + delta - t,  L' = 1/2 - t;
  - cota inferior: rejilla de cajas en (t, y1, y2); solo cuentan las cajas ENTERAMENTE dentro del poliedro (cada
    restricción lineal se comprueba en su esquina extrema) y en cada caja se usa el mínimo del integrando
    (t, y1, y2 en el extremo superior; L - y1 - y2 y L' - y1 - y2 en el máximo); e^gamma por su cota inferior certificada
    (port entero de 74e1148).
Estado: [T] la cota inferior de la integral (aritmética exacta). La validez del mayorante descansa en los lemas de §9.9
  (identidad de poda, evaluación con BV + Maynard III, anclaje, asintótica del subárbol), que audita LUMINA.
Fuentes: Maynard arXiv:2006.08250, Teor. 1.2; Jurkat–Richert / Iwaniec (F, f de la criba lineal); LUMINA 74e1148.
No se demuestra Goldbach. Esta ganancia NO es una ruptura de paridad: es nivel de distribución.
Uso: uv run --system-certs --no-project python -I certificado_poda_anclaje_claude_code.py [n_t] [n_y]
"""
import io, contextlib, os, runpy, sys, time
from fractions import Fraction as Fr

here = os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()):
    port = runpy.run_path(os.path.join(here, "canje_74e1148_port_claude_code.py"))
EG_LO = Fr(port["el"], port["S"])                      # cota inferior certificada de e^gamma
EG_HI = Fr(port["eh"], port["S"])

# ---------------- parámetros (reservas estrictas explícitas)
ALPHA = Fr(9, 80)              # z = N^alpha (forma cerrada de 74e1148)
DELTA = Fr(1, 2000)            # nivel de la criba: c = 1/2 + delta
RHO = Fr(1, 500000)            # reserva: Maynard se aplica con delta_M = delta + rho (< 1/1000)
DM = DELTA + RHO
MU = Fr(1, 100000)             # reserva: margen dentro de la región de Maynard
T_A, T_B = Fr(67, 250), Fr(159, 500)          # banda [0,268; 0,318], fuera de G2 y G4 (delta = 0,0005)
B2LO, B2HI = 40 * DM + MU, Fr(1, 20) - 7 * DM - MU
K23 = Fr(1, 10) + 12 * DM + MU                 # y1 > K23 - y2
K3 = Fr(1, 10) - 4 * DM - MU                   # y1 < K3 - (3/5) y2

# restricciones lineales  a_t*t + a1*y1 + a2*y2 + a0 > 0  (estrictas)
RESTR = [
    ("orden y1 > y2",            (0, 1, -1, 0)),
    ("R_D': 3 y1 < 1/2 - t",     (-1, -3, 0, Fr(1, 2))),
    ("caja 2: y2 > B2lo",        (0, 0, 1, -B2LO)),
    ("caja 2: y2 < B2hi",        (0, 0, -1, B2HI)),
    ("caja 3: y1 + y2 > K23",    (0, 1, 1, -K23)),
    ("caja 3: y1 + 3/5 y2 < K3", (0, -1, Fr(-3, 5), K3)),
    ("s <= 3: y1 + 4 y2 >= L",   (1, 1, 4, -(Fr(1, 2) + DELTA))),
    ("L' - y1 - y2 > 0",         (-1, -1, -1, Fr(1, 2))),
]

def caja_dentro(t0, t1, a0, a1, b0, b1):
    for _, (ct, c1, c2, c0) in RESTR:
        m = c0 + (ct * (t0 if ct > 0 else t1)) + (c1 * (a0 if c1 > 0 else a1)) + (c2 * (b0 if c2 > 0 else b1))
        if m <= 0:
            return False
    return True

def certificado(n_t, n_y):
    Y1LO = K23 - B2HI                      # y1 > K23 - y2 >= K23 - B2hi
    Y1HI = (Fr(1, 2) - T_A) / 3
    ht, h1, h2 = (T_B - T_A) / n_t, (Y1HI - Y1LO) / n_y, (B2HI - B2LO) / n_y
    vol = ht * h1 * h2
    ESC = 10**40                              # cada término se redondea HACIA ABAJO a múltiplos de 10^-40
    total = 0
    dentro = 0
    for i in range(n_t):
        t0 = T_A + i * ht; t1 = t0 + ht
        L0, Lp0 = Fr(1, 2) + DELTA - t0, Fr(1, 2) - t0
        for j in range(n_y):
            a0 = Y1LO + j * h1; a1 = a0 + h1
            for k in range(n_y):
                b0 = B2LO + k * h2; b1 = b0 + h2
                if not caja_dentro(t0, t1, a0, a1, b0, b1):
                    continue
                dentro += 1
                S0 = a0 + b0
                den = t1 * a1 * b1 * (L0 - S0) * (Lp0 - S0)        # > 0 dentro de la caja
                total += (ESC * den.denominator) // den.numerator   # floor(ESC / den): cota inferior
    return EG_LO * ALPHA * DELTA * vol * Fr(total, ESC), dentro

if __name__ == "__main__":
    n_t = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    n_y = int(sys.argv[2]) if len(sys.argv) > 2 else 48
    t0 = time.time()
    cota, dentro = certificado(n_t, n_y)
    m0 = Fr(26817, 10**7)
    print("=== Certificado de ganancia neta (familia de anclas de dos primos, s <= 3) ===")
    print(f"delta = {DELTA} ; delta_M = delta + rho = {DM} (rho = {RHO}) ; mu = {MU} ; alpha = {ALPHA}")
    print(f"banda t en [{T_A}, {T_B}] = [{float(T_A):.4f}, {float(T_B):.4f}] ; rejilla {n_t} x {n_y} x {n_y} ; cajas dentro: {dentro}")
    print(f"e^gamma en [{float(EG_LO):.15f}, {float(EG_HI):.15f}]")
    print(f"COTA INFERIOR CERTIFICADA de la ganancia neta (unidades de m0): {float(cota):.10e}")
    print(f"   fracción exacta: numerador de {cota.numerator.bit_length()} bits / denominador de {cota.denominator.bit_length()} bits")
    print(f"   > 0: {cota > 0} ; relativa a m0 = 0,0026817: +{float(cota / m0):.4%}")
    # desglose: ganancia de nivel exacta en la banda (port de 74e1148) y coste de poda = nivel - retenida
    Q, S = port["Q"], port["S"]
    c = Fr(1, 2) + DELTA
    l12, h12 = Q(1, 2, T_A.numerator, T_A.denominator, T_B.numerator, T_B.denominator)
    lc, hc = Q(c.numerator, c.denominator, T_A.numerator, T_A.denominator, T_B.numerator, T_B.denominator)
    g_lo, g_hi = Fr(l12 - hc, S), Fr(h12 - lc, S)
    print("--- desglose en la banda (unidades de m0) ---")
    print(f"   ganancia de nivel 1/2 -> 1/2 + delta (todas las fibras de la banda): [{float(g_lo):.8e}; {float(g_hi):.8e}]")
    print(f"   coste de poda = nivel - retenida  <=  {float(g_hi - cota):.8e}   "
          f"(subárboles no anclados por dos primos con s <= 3: revierten a nivel BV)")
    print(f"   NETA = retenida >= {float(cota):.8e} > 0   ({float(cota / g_hi):.2%} de la ganancia de nivel)")
    print(f"({time.time() - t0:.0f} s). No se demuestra Goldbach. No es ruptura de paridad.")
