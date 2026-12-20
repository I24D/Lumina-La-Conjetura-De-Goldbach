# -*- coding: utf-8 -*-
"""
Lema de empaquetado para el Teor. 1.2 de Maynard III en las fibras de Chen, con la relajación de Bombieri-Vinogradov.
Agente: Claude Code (claude-opus-5-5), 2026-12-14.
Método: decisor exacto en enteros (unidades de 1/U en exponentes de x). Para cada partición de los primos de d en 3 cajas, la existencia de (B2,B3) en la región de Maynard es un LP de 2 variables que se resuelve en forma cerrada; la programación dinámica sobre pares (s2,s3) es completa (la poda solo quita pares que ya exceden los topes, y las sumas solo crecen).
Clave: solo hacen falta las d con q*d > x^{1/2}, es decir eps0 = L - sum(y) <= delta; las demás las cubre BV, uniforme en el residuo. Las tres capacidades suman exactamente L, así que eps0 es el desperdicio total admisible.
Estado: el decisor y la ventana de necesidad son exactos [T/N]; la ausencia de contraejemplos en la búsqueda es [N] evidencia, no prueba.
Fuentes: J. Maynard, arXiv:2006.08250, Teor. 1.2 (verbatim, ar5iv, 2026-12-14); soporte de la criba lineal de Rosser (beta=2), Friedlander-Iwaniec, Opera de Cribro, §11.2.
Pre-registro: notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md
No se demuestra Goldbach. Parte de la sección 9 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I empaquetado_bv_maynard_claude_code.py [escaleras|azar|todo] [semilla]
"""
from fractions import Fraction as F
import random, sys

# ---------------------------------------------------------------- region de Maynard, Teor. 1.2
# En exponentes de x:  B2 in (40d, 1/20 - 7d),  B3 in (1/10 + 12d - B2, 1/10 - 4d - (3/5)B2),  B1 = c - B2 - B3.
# q (exponente t) va siempre en la caja 1: en la banda de fibras t > 43,5 d, no cabe en las otras.
# Capacidad para d en la caja 1: L - B2 - B3.  Factible <=> (B2 - s2) + (B3 - s3) <= eps0.
class Region:
    """Todo en unidades enteras de 1/U. xi = margen para las desigualdades estrictas."""
    def __init__(self, delta, U, xi=1):
        self.U, self.xi, self.delta = U, xi, delta
        d = delta * U
        assert d == int(d), "delta*U debe ser entero"
        self.d = int(d)
        assert U % 20 == 0
        self.B2min = 40 * self.d + 5 * xi          # de (c): 0,4 B2 >= 16d + 2xi
        self.B2max = U // 20 - 7 * self.d - xi
        self.K23 = U // 10 + 12 * self.d + xi      # de (d): s2 + s3 + eps0 >= K23
        self.K3 = U // 10 - 4 * self.d - xi        # B3 <= K3 - (3/5) B2
        self.s3max = (5 * self.K3 - 3 * self.B2min) // 5
        assert self.B2min <= self.B2max

    def needed(self, s2, s3):
        """Mínimo eps0 (en unidades) con el que el par (s2,s3) es factible; None si lo es para ningún eps0."""
        lo2 = s2 if s2 > self.B2min else self.B2min
        if lo2 > self.B2max:
            return None
        if 3 * lo2 > 5 * (self.K3 - s3):           # lo2 <= (5/3)(K3 - s3)
            return None
        return max(0, self.K23 - s2 - s3, self.B2min - s2)

LIMITE_FILAS = 300_000

def eps_necesario(ys, reg):
    """Mínimo eps0 que hace empaquetable la configuración ys (lista de enteros). None si ninguno.
    DP exacta con mapas de bits: filas[s2] tiene el bit j puesto si s3 = j es alcanzable con ese s2.
    Completa: cada primo va a una de las tres cajas y las sumas solo crecen, así que podar por los
    topes máximos (B2max, s3max) no quita ninguna partición factible."""
    tope3 = (1 << (reg.s3max + 1)) - 1
    filas = {0: 1}
    for y in ys:
        nuevas = dict(filas)
        for s2, bm in filas.items():
            if s2 + y <= reg.B2max:                            # caja 2
                nuevas[s2 + y] = nuevas.get(s2 + y, 0) | bm
            sh = (bm << y) & tope3                             # caja 3
            if sh:
                nuevas[s2] = nuevas.get(s2, 0) | sh
        filas = nuevas                                         # caja 1: quedarse como está
        if len(filas) > LIMITE_FILAS:
            raise RuntimeError("DP desbordada")
    mejor = None
    for s2, bm in filas.items():
        lo2 = s2 if s2 > reg.B2min else reg.B2min
        if lo2 > reg.B2max:
            continue
        cap3 = reg.K3 - -(-3 * lo2 // 5)                       # s3 <= K3 - ceil(3 lo2 / 5)
        if cap3 < 0:
            continue
        m = bm & ((1 << (cap3 + 1)) - 1)
        if not m:
            continue
        s3 = m.bit_length() - 1                                # el mayor s3 admisible: minimiza needed
        n = max(0, reg.K23 - s2 - s3, reg.B2min - s2)
        if mejor is None or n < mejor:
            mejor = n
            if mejor == 0:
                break
    return mejor

def empaqueta(ys, L, reg):
    """(factible, holgura) con holgura = eps0 - eps_necesario (>= 0 si factible)."""
    eps0 = L - sum(ys)
    assert eps0 > 0, "eps0 > 0 siempre en el soporte"
    n = eps_necesario(ys, reg)
    if n is None:
        return False, None
    return n <= eps0, eps0 - n

# ---------------------------------------------------------------- soporte de Rosser (beta = 2)
def en_soporte(ys, L):
    """y1 >= y2 >= ... y, para m impar, y1+...+y_{m-1} + 3 y_m < L."""
    if any(ys[i] < ys[i + 1] for i in range(len(ys) - 1)):
        return False
    s = 0
    for m, y in enumerate(ys, start=1):
        if m % 2 == 1 and s + 3 * y >= L:
            return False
        s += y
    return s <= L

def escalera(L, delta, U, rho_den=10**6):
    """Familia extremal: pares (L/3, L/3, L/9, L/9, ...) escalados por 1 - 1/rho_den para que las
    condiciones impares sean estrictas; truncada en cuanto eps0 <= delta."""
    lam = F(rho_den - 1, rho_den)
    ys, k = [], 1
    while True:
        y = int(lam * L / 3**k)
        if y <= 0:
            return None
        ys += [y, y]
        if L - sum(ys) <= delta * U:
            return ys
        k += 1
        if k > 40:
            return None

def muestra_soporte(L, dmax, rng, rmax=26):
    """Muestra secuencial del soporte con eps0 <= dmax (enteros). Devuelve None si no llega."""
    ys, s = [], 0
    for m in range(1, rmax + 1):
        tope = (L - s - 1) // 3 if m % 2 == 1 else L - s - 1
        if ys:
            tope = min(tope, ys[-1])
        if tope < 1:
            return None
        # sesgo hacia el tope (las configuraciones ajustadas son las interesantes)
        u = rng.random() ** rng.choice([0.08, 0.25, 1.0, 3.0])
        y = max(1, int(tope * u))
        ys.append(y)
        s += y
        if L - s <= dmax:
            return ys if en_soporte(ys, L) else None
    return None

def vecinos(ys, L, rng):
    """Perturbaciones que conservan el soporte y eps0 <= delta (para la escalada)."""
    out = []
    for i in range(len(ys)):
        for paso in (1, 2, 5, 13, 40, 125, 400):
            for sg in (1, -1):
                z = list(ys)
                z[i] += sg * paso
                if z[i] < 1:
                    continue
                z.sort(reverse=True)
                out.append(z)
    rng.shuffle(out)
    return out

# ---------------------------------------------------------------- ventana de necesidad
def ventana(delta):
    """(t_min, t_max) de la ventana de necesidad: con la escalera extremal, un primo ~L/3 tiene que
    caber en la caja 3 (t > 1/5 + 85d) y otro en la caja 1 (t < 7/20 - 17d)."""
    return F(1, 5) + 85 * delta, F(7, 20) - 17 * delta

# ---------------------------------------------------------------- ejecuciones
def cabecera(delta, U):
    tmin, tmax = ventana(delta)
    print(f"delta = {delta} = {float(delta):.5f}   c = {float(F(1,2)+delta):.5f}   U = {U}")
    print(f"ventana de necesidad: t in ({float(tmin):.5f}, {float(tmax):.5f})   "
          f"banda de fibras [T, eta] = [0,25445; 0,368333]")
    print(f"region (en delta): B2 in (40; {float((F(1,20)-7*delta)/delta):.3f}), "
          f"B2+B3 > {float((F(1,10)+12*delta)/delta):.3f}, "
          f"0,6 B2 + B3 < {float((F(1,10)-4*delta)/delta):.3f}")

def corre_escaleras(delta, U):
    reg = Region(delta, U)
    c = F(1, 2) + delta
    print("\n--- (B) familia extremal de Rosser, pares L/3^k (decisor exacto) ---")
    print(f"{'t':>8} {'L/delta':>9} {'r':>3} {'eps0/delta':>11} {'holgura/delta':>14}  veredicto")
    ts = ["0.25445", "0.26", "0.27", "0.28", "0.2840", "0.2841", "0.2842", "0.2845", "0.285",
          "0.29", "0.30", "0.31", "0.32", "0.33", "0.3330", "0.3332", "0.3333", "0.34", "0.368333"]
    filas = []
    for ts_ in ts:
        t = F(ts_)
        L = int((c - t) * U)
        ys = escalera(L, delta, U)
        if ys is None:
            continue
        assert en_soporte(ys, L), f"escalera fuera del soporte en t={ts_}"
        ok, hol = empaqueta(ys, L, reg)
        dU = delta * U
        print(f"{float(t):>8.5f} {L/dU:>9.3f} {len(ys):>3} {(L-sum(ys))/dU:>11.4f} "
              f"{'   ---' if hol is None else f'{hol/dU:>14.4f}'}  {'EMPAQUETA' if ok else 'NO EMPAQUETA'}")
        filas.append((t, ok))
    return filas

def corre_azar(delta, U, semilla, por_t=4000):
    reg = Region(delta, U)
    c = F(1, 2) + delta
    rng = random.Random(semilla)
    print(f"\n--- (C) búsqueda aleatoria en el soporte con eps0 <= delta (semilla {semilla}) ---")
    print(f"{'t':>8} {'muestras':>9} {'no empaquetan':>14} {'peor holgura/delta':>19}  ejemplo")
    tmin, tmax = ventana(delta)
    ts = [F(1, 5) + 85 * delta + F(i, 1000) for i in range(0, 50, 4)]
    ts = [t for t in ts if t < tmax] + [tmax - F(1, 10000)]
    peores = {}
    for t in ts:
        L = int((c - t) * U)
        dmax = int(delta * U)
        n = malos = 0
        peor, ejemplo = None, None
        intentos = 0
        while n < por_t and intentos < por_t * 60:
            intentos += 1
            ys = muestra_soporte(L, dmax, rng)
            if ys is None:
                continue
            n += 1
            ok, hol = empaqueta(ys, L, reg)
            if not ok:
                malos += 1
            h = float('-inf') if hol is None else hol / dmax
            if peor is None or h < peor:
                peor, ejemplo = h, ys
        print(f"{float(t):>8.5f} {n:>9} {malos:>14} {peor:>19.4f}  "
              f"{[round(y/dmax, 3) for y in ejemplo[:8]] if ejemplo else ''}")
        peores[t] = (peor, ejemplo, L)
    return reg, peores

def corre_escalada(reg, peores, delta, U, semilla):
    """Escalada: desde la peor configuración de cada t, intenta hacerla no empaquetable."""
    rng = random.Random(semilla + 1)
    print(f"\n--- (C2) escalada desde las peores configuraciones ---")
    print(f"{'t':>8} {'holgura inicial':>16} {'holgura final':>14}  veredicto")
    dmax = int(delta * U)
    for t, (peor, ys, L) in sorted(peores.items()):
        if ys is None:
            continue
        mejor_ys, mejor_h = ys, peor
        for _ in range(60):
            avance = False
            for z in vecinos(mejor_ys, L, rng)[:120]:
                if sum(z) > L or L - sum(z) > dmax or not en_soporte(z, L):
                    continue
                ok, hol = empaqueta(z, L, reg)
                h = float('-inf') if hol is None else hol / dmax
                if h < mejor_h:
                    mejor_ys, mejor_h, avance = z, h, True
                    if not ok:
                        break
            if not avance or mejor_h < 0:
                break
        ok = mejor_h >= 0
        print(f"{float(t):>8.5f} {peor:>16.4f} {mejor_h:>14.4f}  "
              f"{'empaqueta' if ok else 'CONTRAEJEMPLO ' + str([round(y/dmax,4) for y in mejor_ys])}")

if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "todo"
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 20261214
    delta = F(99, 100000)
    cabecera(delta, 10**6)
    if modo in ("escaleras", "todo"):
        corre_escaleras(delta, 10**6)
    if modo in ("azar", "todo"):
        reg, peores = corre_azar(delta, 10**5, semilla)   # rejilla 10^-5 = delta/99: DP acotada
        corre_escalada(reg, peores, delta, 10**5, semilla)
    print("\nFIN. La ausencia de contraejemplos es [N] evidencia, no prueba. No se demuestra Goldbach.")
