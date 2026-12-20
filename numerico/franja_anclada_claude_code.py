# -*- coding: utf-8 -*-
"""
¿Qué proporción de la franja d en (sqrt N/log^B N, sqrt N] cubre Maynard III (módulos anclados)?
Agente: Claude Code (claude-opus-5-5), 2026-12-18. Parte de notas/2026-12-18_CLAUDE_memoria_compartida_y_mapa_demostracion.md (paso 1).
Modelo: los exponentes normalizados de los factores primos de un entero típico de tamaño X siguen Poisson-Dirichlet(1)
  (Billingsley); se escalan a suma 1/2 (d ~ sqrt N). Se descartan las piezas < CORTE (primos diminutos): es
  CONSERVADOR, porque solo facilitarían el anclaje. d está cubierto si existe una partición en 3 cajas de Maynard III
  (Teor. 1.2) con delta_M dado: cajas con producto N^(1/2+delta_M), así que el desperdicio admisible es delta_M.
  Decisión con las heurísticas certificadoras y la DP exacta de empaquetado_delta_claude_code.py (sin cambios).
  Medida: la de 1/d (enteros típicos). Los pesos c_d del detector no se incluyen (primera cuantificación).
Estado: [N] cálculo de modelo; no es un experimento con primos.
No se demuestra Goldbach.
Uso: uv run --system-certs --no-project python -I franja_anclada_claude_code.py [muestras] [semilla]
"""
import importlib.util, os, random, sys
from fractions import Fraction as F
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("D", os.path.join(here, "empaquetado_delta_claude_code.py"))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
E, U = D.E, D.U
CORTE = int(sys.argv[3]) if len(sys.argv) > 3 else 30   # piezas < CORTE/10^5 se descartan (conservador)

def muestra_pd(rng):
    """Exponentes (en unidades 1/U) de los primos de d ~ N^(1/2), Poisson-Dirichlet(1) por rotura de palo."""
    resto, ys = 1.0, []
    while True:
        u = rng.random()
        pieza = resto * u
        resto -= pieza
        y = int(round(pieza * 0.5 * U))
        if y >= CORTE:
            ys.append(y)
        if resto * 0.5 * U < CORTE:
            break
    ys.sort(reverse=True)
    return ys

def cubierto(ys, reg, L):
    if not ys:
        return False
    if D.heuristica(ys, L, reg):
        return True
    ok, _ = E.empaqueta(ys, L, reg)
    return ok

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    sem = int(sys.argv[2]) if len(sys.argv) > 2 else 20261218
    print(f"=== Franja d ~ N^(1/2): proporción cubierta por Maynard III (modelo PD(1), {n} muestras, semilla {sem}) ===")
    print(f"{'delta_M':>9} {'cubierta':>9} {'no cubierta':>12} {'de ellas P+ > N^0,388':>23}")
    for k in (99, 70, 50, 30):
        dM = F(k, U)
        reg = E.Region(dM, U)
        L = U // 2 + k                       # capacidad total N^(1/2+delta_M); sum(ys) <= U/2
        rng = random.Random(sem)
        cub = nocub = grande = 0
        for _ in range(n):
            ys = muestra_pd(rng)
            if sum(ys) >= L:                 # por redondeo; no debería pasar
                continue
            if cubierto(ys, reg, L):
                cub += 1
            else:
                nocub += 1
                if ys and ys[0] > int(0.388 * U):
                    grande += 1
        tot = cub + nocub
        print(f"{float(dM):>9.5f} {cub/tot:>9.3f} {nocub/tot:>12.3f} {grande/max(nocub,1):>23.3f}")
    # control analítico: proporción con P+(d) > d^(0,388/0,5), Dickman: 1 - rho(1/0,776) = log(1/0,776)
    import math
    print(f"control: proporción de d con P+(d) > N^0,388 (= d^0,776) según Dickman: {math.log(1/0.776):.3f}")
    print("No se demuestra Goldbach.")
