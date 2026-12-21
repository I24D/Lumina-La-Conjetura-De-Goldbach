"""Doc 224, analisis:
(0) contraste de la medicion nueva contra el doc 223 (peso (WL,WL) y marginales).
(1) Escalera de factores (pesos u=1/(N*Sfrak), poblacion alineada):
    M0 = P_app(WL)^2 ; f_marg = P_C(WL)^2/M0 ; f_tam = P_tam/P_C(WL)^2 ;
    f_res = P_C(WL,WL)/P_tam ; producto = enriquecimiento total.
    Escalera por etapas A/B/C: P(WL), P(WL,WL), cociente conjunto R.
(2) Residual por (N,p): r = wlwl_C/predC (razon de sumas con pesos u*cntC),
    agrupado por rasgos de S=N/p y contra el factor CRT de divisores
    compartidos C(S) = prod_{q<=B} f_q, f_q = 1/(1-1/q) si q|S,
    (1-2/q)/(1-1/q)^2 si q no|S (q impar); q=2: S par siempre -> f=2.
"""
import numpy as np
import pandas as pd
from fractions import Fraction

G = '/home/hatch/workspace/goldbach'
pr = pd.read_csv(f'{G}/g224/224_pairs.csv')
appb = pd.read_csv(f'{G}/g224/224_app_bin.csv')
app223 = pd.read_csv(f'{G}/g223/223_app_cell.csv')
mom = pd.read_csv(f'{G}/g222/222_momentos.csv')

def primes_upto(m):
    s = [True] * (m + 1); s[0:2] = [False, False]
    for i in range(2, int(m ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i, v in enumerate(s) if v]

SMALL = primes_upto(50)

def crt_factor(S, B):
    """Factor conjunto predicho para la rugosidad compartida, primos q<=B."""
    f = 1.0
    for q in SMALL:
        if q > B: break
        if q == 2:
            f *= 2.0 if S % 2 == 0 else 0.5   # S par en el diseno; rama por completitud
        elif S % q == 0:
            f *= 1.0 / (1 - 1.0 / q)
        else:
            f *= (1 - 2.0 / q) / (1 - 1.0 / q) ** 2
    return f

print("=== (0) Contraste medicion 224 vs doc 223 ===")
for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    a224 = appb[(appb.z == z) & (appb.p == p)]
    tot224 = a224.cnt.sum(); wl224 = a224[a224.cell == 1].cnt.sum()
    a223 = app223[(app223.z == z) & (app223.p == p)]
    tot223 = a223.cnt.sum(); wl223 = a223[a223.cell == 'WL'].cnt.sum()
    g = pr[(pr.z == z) & (pr.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    wC = (g.u * g.cntC).sum()
    p_wlwl_224 = (g.u * g.wlwl_C).sum() / wC
    print(f"({z},{p}): apariciones 224={tot224} vs 223={tot223}; frac WL 224={wl224/tot224:.4f} vs 223={wl223/tot223:.4f}; "
          f"peso u (WL,WL) etapa C = {p_wlwl_224:.4f}")

print("\n=== (1) Escalera de descomposicion (pesos u) ===")
resid = {}
for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    a223 = app223[(app223.z == z) & (app223.p == p)]
    Papp = a223[a223.cell == 'WL'].cnt.sum() / a223.cnt.sum()
    M0 = Papp ** 2
    g = pr[(pr.z == z) & (pr.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    print(f"\n-- (z={z},p={p}): P_app(WL)={Papp:.4f}, M0={M0:.4f}")
    stage = {}
    for st in 'ABC':
        w = (g.u * g[f'cnt{st}']).sum()
        P1 = (g.u * g[f'wlL_{st}']).sum() / w
        P2 = (g.u * g[f'wlwl_{st}']).sum() / w
        stage[st] = (P1, P2)
        print(f"   etapa {st}: P(WL)={P1:.4f}  P(WL,WL)={P2:.4f}  R=P2/P1^2={P2/P1**2:.3f}")
    P1C, P2C = stage['C']
    Ptam = (g.u * g.predC).sum() / (g.u * g.cntC).sum()
    f_marg = P1C ** 2 / M0; f_tam = Ptam / P1C ** 2; f_res = P2C / Ptam
    print(f"   P_tam (indep. condicionada por tamano, etapa C) = {Ptam:.4f}")
    print(f"   enriquecimiento total = {P2C/M0:.3f} = f_marg {f_marg:.3f} x f_tam {f_tam:.3f} x f_res {f_res:.3f}"
          f"  (producto {f_marg*f_tam*f_res:.3f})")
    print(f"   cociente conjunto tras marginales exactas: {P2C/P1C**2:.3f}; tras tamano: {f_res:.3f}")
    resid[(z, p)] = g

print("\n=== (2) Residual por (N,p) contra rasgos de S=N/p ===")
for (z, p), g in resid.items():
    g = g[g.predC > 0].copy()
    g['w'] = g.u * g.cntC
    g['r'] = g.wlwl_C / g.predC
    B = np.maximum(z, g.D / p)
    g['C_z'] = [crt_factor(int(s), z) for s in g.S]
    g['C_full'] = [crt_factor(int(s), float(b)) for s, b in zip(g.S, B)]
    def agg(mask):
        gg = g[mask]
        return (gg.w * gg.wlwl_C).sum() / (gg.w * gg.predC).sum(), len(gg)
    rtot, ntot = agg(np.ones(len(g), bool))
    print(f"\n-- (z={z},p={p}): {ntot} valores (N,p); residual global (razon de sumas) = {rtot:.3f}")
    print(f"   media u*cntC de C_z = {(g.w*g.C_z).sum()/g.w.sum():.3f}; de C_full = {(g.w*g.C_full).sum()/g.w.sum():.3f}")
    for q in [3, 5, 7, 11, 13]:
        if q <= z and q != p: pass
        m1 = (g.S % q == 0); 
        if m1.sum() < 30 or (~m1).sum() < 30: continue
        r1, n1 = agg(m1); r0, n0 = agg(~m1)
        pred = (q - 1.0) / (q - 2.0)
        print(f"   q={q}: r(q|S)={r1:.3f} (n={n1})  r(q no|S)={r0:.3f} (n={n0})  cociente={r1/r0:.3f}  (predicho CRT: {pred:.3f})")
    # residual por terciles de C_full
    qs = np.quantile(g.C_full, [1/3, 2/3])
    for i, (lo, hi) in enumerate([(-1e9, qs[0]), (qs[0], qs[1]), (qs[1], 1e9)]):
        m = (g.C_full > lo) & (g.C_full <= hi) if i else (g.C_full <= hi)
        rr, nn = agg(m)
        print(f"   tercil C_full {i+1}: r={rr:.3f} (n={nn}, Cmedio={(g[m].w*g[m].C_full).sum()/g[m].w.sum():.3f})")
    # residual por bloque D (ancho de ventana D/p)
    for Dv, gg in g.groupby('D'):
        if len(gg) < 40: continue
        rr = (gg.w * gg.wlwl_C).sum() / (gg.w * gg.predC).sum()
        print(f"   D={Dv} (D/p={Dv/p:.1f}): r={rr:.3f} (n={len(gg)})")
