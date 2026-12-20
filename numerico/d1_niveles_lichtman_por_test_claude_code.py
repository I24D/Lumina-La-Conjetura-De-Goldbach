# -*- coding: utf-8 -*-
"""
LP de clases de T2 con un nivel PROBADO por test: niveles de Lichtman (arXiv:2309.08522, Prop. 6.6), uniformes en el
residuo a = N, que dependen del mayor primo N^t del módulo. ¿Cuánta paridad hace falta entonces?
Agente: Claude Code (claude-opus-5-5), 2026-12-20. Proyecto Goldbach — LUMINA (investigación privada).
Pre-registro: notas/PREREG_20261220_niveles_lichtman_por_test_claude_code.md (sha256 0f8cf098…).

[N] Coma flotante. Reutiliza las definiciones (tipos, clases, masas, filas, LP) de
numerico/d1_blanco_paridad_minimo_claude_code.py, cargadas por exec y con su sha256 comprobado.
[L-pend] Que cada término de criba de los tests tenga la forma exacta de la Prop. 6.6 (b = p₁ en su rango, d = bc,
c | P(p₁), pesos bien factorizables de Iwaniec) no está verificado línea a línea (ver investigacion-goldbach-liouville §7.2).
Uso: uv run --system-certs --no-project --with numpy --with scipy python -I -u d1_niveles_lichtman_por_test_claude_code.py [salida.txt] [ks|rp|ambas] [V1|V2|V3]
"""
import sys, os, math, hashlib, time
AQUI = os.path.dirname(os.path.abspath(__file__))
DEP = os.path.join(AQUI, "d1_blanco_paridad_minimo_claude_code.py")
SHA_DEP = "9faf60e15f943ef18d3c727ae7c4cc5a3fd06950f5ef192eff3370f147987ffa"
src = open(DEP, "rb").read()
assert hashlib.sha256(src).hexdigest() == SHA_DEP, "la dependencia cambió: revisar antes de usar"
OUTPATH = sys.argv[1] if len(sys.argv) > 1 else None
VARIANTE = sys.argv[2] if len(sys.argv) > 2 else "ambas"     # "ks" (θ = 7/32), "rp" (θ = 0) o "ambas"
MODO_ARG = sys.argv[3] if len(sys.argv) > 3 else "V1"
texto = src.decode("utf-8").replace("\r\n", "\n")      # el script de origen puede tener CRLF (Windows)
MARCA = 'LVL = 0.5\nsay("== (A)'
assert texto.count(MARCA) == 1, "no se encuentra el corte entre definiciones y cálculos"
defs = texto.split(MARCA)[0]
sys.argv = [sys.argv[0]]
exec(compile(defs, DEP, "exec"))
import numpy as np
from scipy.optimize import linprog
OUT = open(OUTPATH, "w", encoding="utf-8") if OUTPATH else None
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time()

def vartheta1(t, th):
    mu1 = (1 - th) / 4
    return (1 + t) / 2 if t <= mu1 else 1 - (th + 3 * t) / 2
MODO = "V1"
def level_of_test(mon, th, kind=None):
    """kind: 'F' (cota superior) o 'f' (inferior). MODO:
       V1 = nivel de Lichtman en todo test con mayor primo de tipo A;
       V2 = solo el alcance de la Prop. E.5 (fibras de UN primo, solo cota superior, con Q² < N^θ);
       V3 = V1 con soporte conservador: Q_max² < N^θ y Q·Q_max < N^θ (si no, 1/2)."""
    if not mon: return 0.5
    if MODO == "V2" and (len(mon) != 1 or kind == "f"): return 0.5
    tmax = max(mon, key=lambda t: Ty[t][1])
    lo, hi, isA = Ty[tmax]
    if not isA: return 0.5
    ts = np.linspace(lo, hi, 2001)[:-1]                 # peor caso dentro del tipo [lo, hi)
    v = min(vartheta1(float(t), th) for t in ts)
    v = min(v, vartheta1(hi - 1e-12, th))
    v = max(0.5, v)
    if v > 0.5 and MODO in ("V2", "V3"):
        his = sorted(Ty[t][1] for t in mon)
        qmax = his[-1]
        if not (2 * qmax < v): return 0.5                          # barrera de soporte Q² < N^θ (LUMINA)
        if MODO == "V3" and not (sum(his) + qmax < v): return 0.5  # condición de buena factorización conservadora
    return v
def sieve_rows_var(TS, levels):
    rows, rhs, tags = [], [], []
    for k in range(len(TS.tests)):
        lvF, lvf = levels[k] if isinstance(levels[k], tuple) else (levels[k], levels[k])
        up = Fl((lvF - TS.theta[k]) / A) * TS.S[k] * (1 + HOLG); lo = fl((lvf - TS.theta[k]) / A) * TS.S[k] * (1 - HOLG)
        if math.isfinite(up): rows.append(TS.Mt[k]); rhs.append(up); tags.append(("F", k))
        if lo > 0: rows.append(-TS.Mt[k]); rhs.append(-lo); tags.append(("f", k))
    rows.append(-(W0 - Pc)); rhs.append(-M0); tags.append(("Chen", -1))
    return rows, rhs, tags
def solve_var(obj, TS, levels, extra=([], [], []), dual=False):
    r0, b0, t0 = sieve_rows_var(TS, levels)
    Ab = np.array(r0 + list(extra[0])); bb = np.array(b0 + list(extra[1])); tags = t0 + list(extra[2])
    sc = np.maximum(np.abs(Ab).max(axis=1), 1e-30)
    res = linprog(obj, A_ub=Ab / sc[:, None], b_ub=bb / sc, bounds=[(0, None)] * nC, method="highs",
                  options={"time_limit": 60.0})
    if res.status != 0:
        res = linprog(obj, A_ub=Ab / sc[:, None], b_ub=bb / sc, bounds=[(0, None)] * nC, method="highs-ipm",
                      options={"time_limit": 120.0})
    if res.status != 0: return (None, None) if dual else None
    if dual: return float(res.fun), (res, tags, sc)
    return float(res.fun)

MODO = MODO_ARG
TS = TestSet(monomials(Ty, 0.6, 8, True))
say(f"== Tests: todos los monomios con Σhi < 0,6: {len(TS.tests)}")
VARS = [(7 / 32, "θ = 7/32 (Kim–Sarnak, probado)", "ks"), (0.0, "θ = 0 (Ramanujan–Petersson, condicional)", "rp")]
for th, nm, cod in VARS:
    if VARIANTE not in ("ambas", cod): continue
    lv = [(level_of_test(m, th, "F"), level_of_test(m, th, "f")) for m in TS.tests]
    say(f"== {nm}, modo {MODO}: nivel máximo usado {max(max(l) for l in lv):.4f}; tests con nivel > 1/2: superior {sum(l[0] > 0.5 + 1e-12 for l in lv)}, inferior {sum(l[1] > 0.5 + 1e-12 for l in lv)}")
    for t in range(10):
        say(f"     mayor primo en {NAMES[t]} = [{Ty[t][0]:.4f}, {Ty[t][1]:.4f}): nivel {level_of_test((t,), th):.4f}")
    g00 = solve_var(prime, TS, lv)
    g0 = solve_var(prime, TS, lv, parity_rows(TS, 0.0))
    se = thr(lambda s: solve_var(prime, TS, lv, parity_rows(TS, s)), 0, 0.2, it=18) if (g0 or 0) > 1e-7 else 0.0
    say(f"   sin paridad: G₀ = {g00};  con H_λ(0): G₀ = {g0:.6f} = {g0 / Gg:.4f}·G^g;  s* = {se:.5f}")
    if se > 0:
        val, (res, tags, sc) = solve_var(prime, TS, lv, parity_rows(TS, se / 2), dual=True)
        y = -np.asarray(res.ineqlin.marginals) / sc
        fa = [(y[i], tags[i]) for i in range(len(tags)) if y[i] > 1e-6 and tags[i][0] in ("f", "F")]
        fa.sort(key=lambda z: -z[0])
        say("   filas de criba activas en s*/2 (test, tipo de cota, nivel, s, multiplicador):")
        for yy, t in fa[:14]:
            k = t[1]
            lvk = lv[k][0] if t[0] == "F" else lv[k][1]
            say(f"     {t[0]} {tdesc(TS.tests[k]):14s} nivel {lvk:.4f}  s = {(lvk - TS.theta[k]) / A:.3f}  y = {yy:.4f}")
        npar = sum(1 for i in range(len(tags)) if y[i] > 1e-6 and tags[i][0] == "par")
        say(f"   filas de paridad activas: {npar}")
        # UNA fila agregada unilateral con los multiplicadores de paridad en s*/2
        cn = np.zeros(len(TS.tests)); ca = np.zeros(len(TS.tests))
        for i in range(len(tags)):
            if y[i] > 1e-9 and tags[i][0] == "par": cn[tags[i][1]] += tags[i][2] * y[i]; ca[tags[i][1]] += y[i]
        Psi = (cn @ TS.Mt) * lam; TPsi = float(cn @ TS.T); SabsPsi = float(ca @ TS.S); SPsi = float(cn @ TS.S)
        fa_ = lambda s: solve_var(prime, TS, lv, ([Psi], [TPsi + s * SabsPsi], [("agg",)]))
        sa = thr(fa_, 0, 0.5, it=18)
        say(f"   UNA fila agregada Σμλ·Ψ ≤ T_Ψ + s·Σ|c|S: G₀ = {fa_(0.0):.6f}; s*_agg = {sa:.5f} (norma Σ|c|S = {SabsPsi:.4f});"
            f" holgura {sa * SabsPsi:.6f} XV; en ν_c excluye c > {sa * SabsPsi / SPsi:.4f} (Σc·S = {SPsi:+.4f})")
        top = np.argsort(-np.abs(cn))[:10]
        say("   pesos principales de Ψ: " + "; ".join(f"{tdesc(TS.tests[k])}: {cn[k]:+.4f}" for k in top if abs(cn[k]) > 1e-9))
say("   referencias (mismo LP, nivel uniforme): ϑ = 1/2 → s* = 0,0017; ϑ = 0,55 → 0,0018; ϑ = 0,6 (EH, no probado) → 0,0257")
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
