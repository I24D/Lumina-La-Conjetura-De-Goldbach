# -*- coding: utf-8 -*-
"""
Prueba a fondo de la hipótesis del hueco H_hueco(delta): con delta pequeño, el lema de empaquetado de 3 cajas
(Maynard III, Teor. 1.2) vale en las fibras de Chen para todo t en [T, eta] salvo en G(delta) = [7/20 - 17d, 7/20 + 22d].
Agente: Claude Code (claude-opus-5-5), 2026-12-15.
Pre-registro: notas/PREREG_20261214_empaquetado_bv_maynard_claude_code.md, addendum 2 (escrito antes de ejecutar esto).
Método:
  - decisor exacto: la DP de empaquetado_bv_maynard_claude_code.py (sin cambios, sha256 3ff16cae...), cargada por ruta;
  - antes, heurísticas voraces que SOLO certifican factibilidad: dan una partición explícita y se comprueba con
    Region.needed en enteros exactos; si ninguna lo consigue, decide la DP;
  - muestreador nuevo: prefijo aleatorio de longitud aleatoria y compleción cerca del tope, que siempre alcanza
    eps0 <= delta y respeta cada condición impar de Rosser;
  - escalera extremal entera: compleción voraz al tope desde el principio (máximo permitido en cada paso);
  - búsqueda local: escalada sobre la holgura exacta desde la escalera, y paseo aleatorio barato con la heurística.
Estado: [N] evidencia; la ausencia de contraejemplos no es prueba.
Fuentes: J. Maynard, arXiv:2006.08250, Teor. 1.2; soporte de Rosser (beta = 2).
No se demuestra Goldbach. Parte de la sección 9.8 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I empaquetado_delta_claude_code.py K1,K2,... [muestras_por_t] [semilla]
     (delta = K/10^5)
"""
import importlib.util, os, random, sys, time
from fractions import Fraction as F

_aqui = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("E", os.path.join(_aqui, "empaquetado_bv_maynard_claude_code.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

U = 10**5
T_BAJO, ETA = F(5089, 20000), F(221, 600)

def hueco(delta):
    return F(7, 20) - 17 * delta, F(7, 20) + 22 * delta

def compleccion(ys, s, L, dmax, rng, rmax, prefijo, agresivo):
    """Extiende ys (suma s) respetando el soporte hasta eps0 <= dmax. prefijo: pasos aleatorios iniciales."""
    for m in range(len(ys) + 1, rmax + 1):
        tope = (L - s - 1) // 3 if m % 2 == 1 else L - s - 1
        if ys:
            tope = min(tope, ys[-1])
        if tope < 1:
            return None
        if m <= prefijo:
            u = rng.random() ** rng.choice([0.05, 0.2, 0.5, 1.0, 2.0])
        else:
            u = 1.0 if agresivo else 1.0 - rng.random() * rng.choice([0.0, 0.0, 0.02, 0.1, 0.3])
        y = max(1, int(tope * u))
        ys.append(y)
        s += y
        if L - s <= dmax:
            return ys
    return None

def escalera_entera(L, dmax):
    return compleccion([], 0, L, dmax, random.Random(0), 80, 0, True)

def muestra(L, dmax, rng):
    ys = compleccion([], 0, L, dmax, rng, 80, rng.randint(0, 14), False)
    return ys if ys is not None and E.en_soporte(ys, L) else None

def _voraz(ys, objetivo, prohibidos):
    s, usados = 0, set()
    for i, y in enumerate(ys):
        if i not in prohibidos and s + y <= objetivo:
            s += y
            usados.add(i)
    return s, usados

def heuristica(ys, L, reg, n_obj=12):
    """True si encuentra una partición factible (comprobada en exacto); None si no la encuentra."""
    eps0 = L - sum(ys)
    paso = max(1, (reg.B2max - reg.B2min) // (n_obj - 1))
    for A2 in range(reg.B2max, reg.B2min - 1, -paso):
        A3 = reg.K3 - -(-3 * max(A2, reg.B2min) // 5)
        # orden 1: caja 2, luego caja 3
        s2, u2 = _voraz(ys, A2, set())
        lo2 = max(s2, reg.B2min)
        s3, _ = _voraz(ys, reg.K3 - -(-3 * lo2 // 5), u2)
        n = reg.needed(s2, s3)
        if n is not None and n <= eps0:
            return True
        # orden 2: caja 3, luego caja 2
        s3, u3 = _voraz(ys, A3, set())
        s2, _ = _voraz(ys, A2, u3)
        n = reg.needed(s2, s3)
        if n is not None and n <= eps0:
            return True
    return None

def decide(ys, L, reg):
    """(factible, metodo)."""
    if heuristica(ys, L, reg):
        return True, "heur"
    ok, _ = E.empaqueta(ys, L, reg)
    return ok, "DP"

def holgura(ys, L, reg, dmax):
    n = E.eps_necesario(ys, reg)
    return float('-inf') if n is None else (L - sum(ys) - n) / dmax

def vecinos(ys, rng):
    out = []
    for i in range(len(ys)):
        for paso in (1, 2, 5, 13, 40, 125, 400):
            for sg in (1, -1):
                z = list(ys)
                z[i] += sg * paso
                if z[i] >= 1:
                    z.sort(reverse=True)
                    out.append(z)
    rng.shuffle(out)
    return out

def valido(z, L, dmax):
    return sum(z) <= L and L - sum(z) <= dmax and E.en_soporte(z, L)

def barrido(k, n_muestras, semilla):
    delta = F(k, U)
    reg = E.Region(delta, U)
    c = F(1, 2) + delta
    rng = random.Random(semilla * 1000 + k)
    g0, g1 = hueco(delta)
    ts = sorted(set([T_BAJO + (ETA - T_BAJO) * F(i, 40) for i in range(41)]
                    + [g0 - 2 * delta, g0 + 2 * delta, g1 - 2 * delta, g1 + 2 * delta]))
    filas = []
    for t in ts:
        L = int((c - t) * U)
        dentro = g0 <= t <= g1
        esc = escalera_entera(L, k)
        v_esc = "--"
        if esc is not None and E.en_soporte(esc, L):
            v_esc = "ok" if decide(esc, L, reg)[0] else "FALLA"
        n = malos = dp = 0
        ejemplo = None
        intentos = 0
        while n < n_muestras and intentos < 50 * n_muestras:
            intentos += 1
            z = muestra(L, k, rng)
            if z is None:
                continue
            n += 1
            ok, met = decide(z, L, reg)
            dp += met == "DP"
            if not ok:
                malos += 1
                ejemplo = ejemplo or z
        # escalada sobre la holgura exacta desde la escalera (si empaqueta)
        h_min = None
        if esc is not None and v_esc == "ok":
            mejor = esc
            h_min = holgura(mejor, L, reg, k)
            evals = 0
            while evals < 40:
                avance = False
                for z in vecinos(mejor, rng)[:20]:
                    if not valido(z, L, k):
                        continue
                    evals += 1
                    h = holgura(z, L, reg, k)
                    if h < h_min:
                        mejor, h_min, avance = z, h, True
                        if h < 0:
                            malos += 1
                            ejemplo = ejemplo or z
                        break
                    if evals >= 40:
                        break
                if not avance or h_min < 0:
                    break
        # paseo aleatorio barato (heurística primero) desde muestras
        for _ in range(4):
            z = muestra(L, k, rng)
            if z is None:
                continue
            for _ in range(60):
                cand = vecinos(z, rng)[:5]
                cand = [w for w in cand if valido(w, L, k)]
                if not cand:
                    break
                z = cand[0]
                if not heuristica(z, L, reg):
                    ok, _ = E.empaqueta(z, L, reg)
                    dp += 1
                    if not ok:
                        malos += 1
                        ejemplo = ejemplo or z
                        break
        filas.append((t, dentro, v_esc, n, malos, dp, h_min, ejemplo))
    return delta, (g0, g1), filas

if __name__ == "__main__":
    ks = [int(v) for v in sys.argv[1].split(",")]
    n_m = int(sys.argv[2]) if len(sys.argv) > 2 else 800
    sem = int(sys.argv[3]) if len(sys.argv) > 3 else 20261215
    print(f"=== H_hueco: empaquetado de 3 cajas fuera de G(delta) = [7/20-17d, 7/20+22d]; U = 10^5; "
          f"{n_m} muestras por t; semilla {sem} ===")
    for k in ks:
        t0 = time.time()
        delta, (g0, g1), filas = barrido(k, n_m, sem)
        fuera_malos = sum(f[4] for f in filas if not f[1])
        fuera_n = sum(f[3] for f in filas if not f[1])
        dentro_esc = [f[2] for f in filas if f[1]]
        print(f"\ndelta = {k}/10^5 = {float(delta):.5f}   G = [{float(g0):.5f}; {float(g1):.5f}]   "
              f"({time.time()-t0:.0f} s)")
        print(f"   FUERA de G: {fuera_n} muestras, {fuera_malos} no empaquetan   |   "
              f"escalera DENTRO de G: {dentro_esc}")
        print(f"   {'t':>8} {'G?':>3} {'escalera':>9} {'muestras':>9} {'malas':>6} {'DP':>5} {'holgura min (esc.)':>19}")
        for t, dentro, v_esc, n, malos, dp, h_min, ej in filas:
            hm = f"{h_min:>19.4f}" if h_min is not None else f"{'--':>19}"
            print(f"   {float(t):>8.5f} {'si' if dentro else '':>3} {v_esc:>9} {n:>9} {malos:>6} {dp:>5} {hm}"
                  + (f"   ej: {[round(y/k, 3) for y in ej]}" if ej and not dentro else ""))
    print("\nFIN. La ausencia de contraejemplos es [N] evidencia, no prueba. No se demuestra Goldbach.")
