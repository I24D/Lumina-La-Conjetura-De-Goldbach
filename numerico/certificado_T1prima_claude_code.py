# -*- coding: utf-8 -*-
"""
Certificado exacto del Teorema T1′: BV + Chen (m₀) + niveles de Lichtman en las cotas superiores de las fibras de un
primo (Prop. E.5 / Lema E.4(i)) + UNA desigualdad unilateral de Liouville  ⇒  G(N) ≥ (C − y_par·K)·XV.
Agente: Claude Code (claude-opus-5-5), 2026-12-20. Proyecto Goldbach — LUMINA (investigación privada).
Base: variante V2 de numerico/d1_niveles_lichtman_por_test_claude_code.py (ESTADO 43), pero con las filas de criba en
la forma rigurosa F(s)·Λ_k·XV (Λ_k = Π_t log(hi_t/lo_t)^{a_t}/a_t!), sin la holgura 10⁻³ relativa al modelo.

Partes:
  D  definiciones exactas: tipos racionales, tests (134 monomios con Σhi < 3/5), niveles de Lichtman exactos
     ϑ(t) = mín((1+t)/2, (1−(3/2−2θ)t)/(1+θ), 1−(θ+3t)/2) − 10⁻⁶, θ = 7/32, con barrera 2·hi < ϑ.
  R  F(s), f(s) y Λ_k con mpmath.iv (redondeo dirigido).
  L  LP en coma flotante: Ψ a partir del dual bilateral; umbral K* de la fila agregada; dual en K < K*.
  C  certificado: multiplicadores racionales; desigualdad puntual 1_primo(v) + Σ y_r a_r(v) ≥ 0 comprobada en
     fracciones exactas en las 1759 clases; vectores fuera de las clases (conjunto excepcional) con su déficit máximo;
     cota rigurosa G/XV ≥ C − y_par·K con redondeo dirigido.
  M  lectura en el modelo [N]: T_Ψ, S_Ψ, margen y tolerancia c* en la familia ν_c.
Reutiliza definiciones (clases, masas del modelo, tests) de d1_blanco_paridad_minimo_claude_code.py, con sha256 comprobado.
Uso: uv run --system-certs --no-project --with numpy --with scipy --with mpmath python -I -u certificado_T1prima_claude_code.py [salida]
"""
import sys, os, math, hashlib, time
from fractions import Fraction as Fr
AQUI = os.path.dirname(os.path.abspath(__file__))
DEP = os.path.join(AQUI, "d1_blanco_paridad_minimo_claude_code.py")
SHA_DEP = "9faf60e15f943ef18d3c727ae7c4cc5a3fd06950f5ef192eff3370f147987ffa"
src = open(DEP, "rb").read()
assert hashlib.sha256(src).hexdigest() == SHA_DEP, "la dependencia cambió"
OUTPATH = sys.argv[1] if len(sys.argv) > 1 else None
texto = src.decode("utf-8").replace("\r\n", "\n"); MARCA = 'LVL = 0.5\nsay("== (A)'
assert texto.count(MARCA) == 1
sys.argv = [sys.argv[0]]
exec(compile(texto.split(MARCA)[0], DEP, "exec"))
import numpy as np
from scipy.optimize import linprog
from mpmath import iv
import mpmath
OUT = open(OUTPATH, "w", encoding="utf-8") if OUTPATH else None
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
T0 = time.time(); iv.dps = 30

# ================================================================== D. definiciones exactas
ALf = Fr(9, 80); ETAf = Fr(221, 600)
CA = [Fr(13, 100), Fr(3, 20), Fr(17, 100), Fr(19, 100), Fr(21, 100), Fr(47, 200), 1 - 2 * ETAf, Fr(3, 10), Fr(67, 200)]
CB = [Fr(19, 50), Fr(39, 100)]
TYX = []
pts = [ALf] + CA + [ETAf]
for i in range(len(pts) - 1): TYX.append((pts[i], pts[i + 1], 1))
pts = [ETAf] + CB + [Fr(2, 5)]
for i in range(len(pts) - 1): TYX.append((pts[i], pts[i + 1], 0))
TYX.append((Fr(2, 5), Fr(1), 0))
assert len(TYX) == len(Ty) and all(abs(float(a) - b) < 1e-12 and abs(float(c) - d) < 1e-12 for (a, c, _), (b, d, _) in zip(TYX, Ty))
TS = TestSet(monomials(Ty, 0.6, 8, True))
NTT = len(TS.tests)
hiX = [sum((TYX[t][1] for t in mon), Fr(0)) for mon in TS.tests]
assert all(h < Fr(3, 5) for h in hiX)
TH = Fr(7, 32); EPS = Fr(1, 10 ** 6)
def vth(t):
    return min((1 + t) / 2, (1 - (Fr(3, 2) - 2 * TH) * t) / (1 + TH), 1 - (TH + 3 * t) / 2)
def nivel_sup(mon):
    """V2: nivel de Lichtman solo en filas superiores de tests de UN primo de tipo A, con 2·hi < ϑ; si no, 1/2."""
    if len(mon) != 1: return Fr(1, 2)
    lo, hi, isA = TYX[mon[0]]
    if not isA: return Fr(1, 2)
    v = min(vth(lo), vth(hi)) - EPS          # ϑ es cóncava por tramos lineales: el mínimo en [lo, hi] está en un extremo
    if v <= Fr(1, 2) or not (2 * hi < v): return Fr(1, 2)
    return v
LVF = [nivel_sup(m) for m in TS.tests]; LVf = [Fr(1, 2)] * NTT
sF = [(LVF[k] - hiX[k]) / ALf for k in range(NTT)]; sf = [(LVf[k] - hiX[k]) / ALf for k in range(NTT)]
say("== (D) Definiciones exactas")
say(f"  {NTT} tests (monomios de tipos no-S con Σhi < 3/5); niveles de Lichtman (θ = 7/32, −10⁻⁶) en filas superiores:")
for k, m in enumerate(TS.tests):
    if LVF[k] > Fr(1, 2): say(f"     test {tdesc(m)}: nivel {LVF[k]} ≈ {float(LVF[k]):.6f}, s = {float(sF[k]):.6f}")

# ================================================================== R. constantes rigurosas
EG = iv.exp(iv.euler); PI2_12 = iv.pi ** 2 / 12
def ivq(fr): return iv.mpf(fr.numerator) / fr.denominator
def li2(x):
    s = iv.mpf(0); xk = iv.mpf(1); K = 160
    for kk in range(1, K + 1):
        xk = xk * x; s = s + xk / (kk * kk)
    tail = x ** (K + 1) / ((K + 1) ** 2 * (1 - x))
    return s + iv.mpf([0, tail.b])
def Iint(y): return iv.log(y) ** 2 / 2 + li2(1 / y) - PI2_12
def Fsieve(sfr):
    assert 0 < sfr <= 5
    s = ivq(sfr)
    return 2 * EG / s if sfr <= 3 else 2 * EG / s * (1 + Iint(s - 1))
def fsieve(sfr):
    if sfr <= 2: return iv.mpf(0)
    s = ivq(sfr)
    if sfr <= 4: return 2 * EG * iv.log(s - 1) / s
    assert sfr == Fr(40, 9)
    a0, a1, NCJ = Fr(3), Fr(31, 9), 1500
    Jlo = iv.mpf(0); Jhi = iv.mpf(0); Ip = Iint(ivq(a0 - 1))
    for i in range(NCJ):
        a = a0 + (a1 - a0) * i / NCJ; b = a0 + (a1 - a0) * (i + 1) / NCJ
        In = Iint(ivq(b - 1)); lg = iv.log(ivq(b) / ivq(a))
        Jlo += iv.mpf((Ip * lg).a); Jhi += iv.mpf((In * lg).b); Ip = In
    return 2 * EG / s * (iv.log(s - 1) + iv.mpf([Jlo.a, Jhi.b]))
from collections import Counter as _C
def Lam(mon):
    r = iv.mpf(1)
    for t, a in _C(mon).items():
        lo, hi, _ = TYX[t]
        r = r * iv.log(ivq(hi) / ivq(lo)) ** a / math.factorial(a)
    return r
LAM = [Lam(m) for m in TS.tests]
FV = [Fsieve(s) if s > 0 else None for s in sF]
fV = [fsieve(s) for s in sf]
def mid(x): return float(x.mid)
say("== (R) Constantes rigurosas")
say(f"  F(40/9) ∈ [{float(FV[0].a):.12f}, {float(FV[0].b):.12f}];  f(40/9) ∈ [{float(fV[0].a):.12f}, {float(fV[0].b):.12f}]")

# ================================================================== L. LP en coma flotante
M0f = Fr(26817, 10 ** 7)
def filas(Kpar=None, Psi=None, s_bil=None):
    rows, rhs, tags = [], [], []
    for k in range(NTT):
        if FV[k] is not None:
            rows.append(TS.Mt[k]); rhs.append(mid(FV[k]) * mid(LAM[k])); tags.append(("F", k))
        if mid(fV[k]) > 0:
            rows.append(-TS.Mt[k]); rhs.append(-mid(fV[k]) * mid(LAM[k])); tags.append(("f", k))
    rows.append(-(W0 - Pc)); rhs.append(-float(M0f)); tags.append(("Chen", -1))
    if s_bil is not None:
        for k in range(NTT):
            if TS.S[k] <= 1e-12: continue
            for sg in (1, -1):
                rows.append(sg * TS.Mt[k] * lam); rhs.append(sg * TS.T[k] + s_bil * TS.S[k]); tags.append(("par", k, sg))
    if Psi is not None:
        rows.append(Psi * lam); rhs.append(Kpar); tags.append(("agg", -1))
    return rows, rhs, tags
def lp(rows, rhs):
    Ab = np.array(rows); bb = np.array(rhs); sc = np.maximum(np.abs(Ab).max(axis=1), 1e-30)
    res = linprog(prime, A_ub=Ab / sc[:, None], b_ub=bb / sc, bounds=[(0, None)] * nC, method="highs", options={"time_limit": 60.0})
    if res.status != 0:
        res = linprog(prime, A_ub=Ab / sc[:, None], b_ub=bb / sc, bounds=[(0, None)] * nC, method="highs-ipm", options={"time_limit": 60.0})
    return (float(res.fun), res, sc) if res.status == 0 else (None, None, None)
say("== (L) LP (coma flotante) con filas de criba rigurosas F·Λ")
g0 = lp(*filas()[:2])[0]
sbil = thr(lambda s: lp(*filas(s_bil=s)[:2])[0], 0, 0.2, it=24)
say(f"  sin paridad G₀ = {g0};  H_λ(s) bilateral en {NTT} tests: s* = {sbil:.5f}")
r_, b_, t_ = filas(s_bil=sbil / 2); val, res, sc = lp(r_, b_)
y = -np.asarray(res.ineqlin.marginals) / sc
cn = np.zeros(NTT)
for i, t in enumerate(t_):
    if t[0] == "par" and y[i] > 1e-9: cn[t[1]] += t[2] * y[i]
# Ψ racional (redondeo a 1/10⁴, renormalizado con la constante = 1)
cq = [Fr(round(c / cn[0] * 10 ** 4), 10 ** 4) for c in cn]
Psi_np = np.array([float(c) for c in cq]) @ TS.Mt
TPsi = float(np.array([float(c) for c in cq]) @ TS.T); SPsi = float(np.array([float(c) for c in cq]) @ TS.S)
Kstar_f = thr(lambda K: lp(*filas(Kpar=K, Psi=Psi_np)[:2])[0], -1.0, 1.0, it=40) if False else None
# umbral K* por bisección directa
lo_, hi_ = TPsi - 0.5, TPsi + 0.5
for _ in range(50):
    mK = (lo_ + hi_) / 2; v = lp(*filas(Kpar=mK, Psi=Psi_np)[:2])[0]
    if v is not None and v > 1e-9: lo_ = mK
    else: hi_ = mK
Kstar_f = lo_
say(f"  Ψ = Σ c_k m_k (c₀ = 1): {sum(1 for c in cq if c != 0)} coeficientes no nulos; principales: " +
    "; ".join(f"{tdesc(TS.tests[k])}: {cq[k]}" for k in np.argsort(-np.abs(np.array([float(c) for c in cq])))[:8] if cq[k] != 0))
say(f"  fila agregada λΨ ≤ K: umbral (coma flotante) K* = {Kstar_f:.7f};  modelo T_Ψ = {TPsi:.3e}, S_Ψ = Σc_kS_k = {SPsi:.5f}")

# ================================================================== C. certificado exacto
say("== (C) Certificado exacto")
Kuse = Kstar_f - 0.02 * (Kstar_f - TPsi)                  # un poco por debajo del umbral, para un dual estable
r_, b_, t_ = filas(Kpar=Kuse, Psi=Psi_np); val, res, sc = lp(r_, b_)
y = -np.asarray(res.ineqlin.marginals) / sc
yq = [Fr(round(max(v, 0.0) * 10 ** 10), 10 ** 10) for v in y]
setV = set(V)
def a_row(tag, v, mk):
    if tag[0] == "F": return Fr(mk[tag[1]])
    if tag[0] == "f": return Fr(-mk[tag[1]])
    if tag[0] == "Chen":
        Om_ = sum(v); rho_ = sum(v[t] for t in range(len(TYX)) if TYX[t][2])
        return -((1 - Fr(rho_, 2)) - (1 if (Om_ == 3 and rho_ == 1) else 0))
    if tag[0] == "agg":
        lamv = (-1) ** sum(v)
        return lamv * sum((cq[k] * mk[k] for k in range(NTT) if cq[k] != 0), Fr(0))
    raise ValueError
def evalv(v, yq_):
    mk = [mcount(m, v) if m else 1 for m in TS.tests]
    tot = Fr(1 if sum(v) == 1 else 0)
    for i, t in enumerate(t_):
        if yq_[i]: tot += yq_[i] * a_row(t, v, mk)
    return tot
# todos los vectores con Σ v·lo ≤ 1 (exacto), como en el certificado de D1
ALLX = []
def _rec(t, v, lo):
    if t == len(TYX):
        ALLX.append(tuple(v)); return
    c = 0
    while lo + c * TYX[t][0] <= 1:
        _rec(t + 1, v + [c], lo + c * TYX[t][0]); c += 1
_rec(0, [], Fr(0))
def hiS(v): return sum((c * TYX[t][1] for t, c in enumerate(v)), Fr(0))
CLASES = [v for v in ALLX if sum(v) > 0 and hiS(v) >= 1]
assert len(CLASES) == 1759 and set(CLASES) == setV
vals = {v: evalv(v, yq) for v in CLASES}
mn = min(vals.values())
iF0 = next(i for i, t in enumerate(t_) if t == ("F", 0))
if mn < 0:
    yq[iF0] += -mn                                        # la fila superior de la constante vale 1 en toda clase
    vals = {v: evalv(v, yq) for v in CLASES}
mn2 = min(vals.values())
assert mn2 >= 0
nt = sum(1 for v in CLASES if vals[v] == 0)
say(f"  multiplicadores racionales (denominador 10¹⁰): {sum(1 for q in yq if q)} filas activas; ajuste de redondeo en la constante: {float(-mn) if mn < 0 else 0:.3e}")
say(f"  desigualdad puntual 1_primo(v) + Σ y_r a_r(v) ≥ 0 en las 1759 clases: SE CUMPLE (fracciones exactas); mínimo {mn2}, igualdades {nt}")
# conjunto excepcional
fuera = [v for v in ALLX if v not in setV]
deficits = [(-evalv(v, yq), v) for v in fuera]
malos = [(d, v) for d, v in deficits if d > 0]
dmax = max((d for d, _ in malos), default=Fr(0))
say(f"  vectores fuera de las clases (Σhi < 1 o v = 0): {len(fuera)}; con déficit: {len(malos)}; déficit máximo {float(dmax):.6f}"
    f" ⇒ coste ≤ {float(dmax):.4f}·#{{p : N − p < N^(599/600)}} = o(XV)")
# cota rigurosa
Ciu = iv.mpf(0); ypar = None
for i, t in enumerate(t_):
    if not yq[i]: continue
    Y = ivq(yq[i])
    if t[0] == "F": Ciu -= Y * FV[t[1]] * LAM[t[1]]
    elif t[0] == "f": Ciu += Y * fV[t[1]] * LAM[t[1]]
    elif t[0] == "Chen": Ciu += Y * ivq(M0f)
    elif t[0] == "agg": ypar = yq[i]
assert ypar and ypar > 0
Clow = Ciu.a
Kstar = iv.mpf(Clow) / ivq(ypar)
say(f"  G(N)/XV ≥ C − y_par·K − o(1), con C ≥ {float(Clow):.10f} (redondeo hacia abajo), y_par = {ypar} ≈ {float(ypar):.6f}")
say(f"  ⇒ G(N) > 0 para N ≥ N₀ si Σ_p r_z(N−p)λ(N−p)Ψ(N−p) ≤ K·XV con K < K* = C/y_par, K* ≥ {math.floor(float(Kstar.a) * 10**9) / 10**9:.9f} (redondeo hacia abajo; corregido el 21-12, antes .8f redondeaba al más cercano)")
import json
cert = {"agente": "Claude Code (claude-opus-5-5)", "fecha": "2026-12-20",
        "descripcion": "Certificado exacto de T1′: multiplicadores racionales y,  coeficientes racionales de Ψ, filas (tipo, test)",
        "tests": [tdesc(m) for m in TS.tests],
        "Psi": {tdesc(TS.tests[k]): str(cq[k]) for k in range(NTT) if cq[k] != 0},
        "filas_activas": [{"fila": list(map(str, t)), "test": (tdesc(TS.tests[t[1]]) if t[0] in ("F", "f") else None),
                           "y": str(yq[i]),
                           "b": (f"F({sF[t[1]]})·Λ" if t[0] == "F" else f"f({sf[t[1]]})·Λ" if t[0] == "f" else ("m0=" + str(M0f) if t[0] == "Chen" else "K"))}
                          for i, t in enumerate(t_) if yq[i]],
        "C_cota_inferior": f"{float(Clow):.12f}", "y_par": str(ypar), "K_estrella_cota_inferior": f"{float(Kstar.a):.10f}"}
json.dump(cert, open(os.path.join(AQUI, "resultados", "20261220_certificado_T1prima_multiplicadores.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
say("  multiplicadores y Ψ guardados en resultados/20261220_certificado_T1prima_multiplicadores.json")

# ================================================================== M. lectura en el modelo
say("== (M) Lectura en el modelo [N]")
marg = float(Kstar.a) - TPsi
say(f"  modelo: T_Ψ = Σ c_k T_k ≈ {TPsi:.3e}; margen K* − T_Ψ ≈ {marg:.6f} XV; S_Ψ ≈ {SPsi:.5f};"
    f" tolerancia en ν_c: c ≤ {marg / SPsi:.4f}")
say(f"  (referencias: T1 con BV solo c ≤ 0,0066; V2 en coma flotante con holgura 10⁻³ c ≤ 0,0702)")
say(f"  tiempo {time.time() - T0:.0f} s")
say("FIN")
if OUT: OUT.close()
