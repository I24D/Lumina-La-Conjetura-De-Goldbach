"""Doc 225, validacion: reproduce desde g224/224_pairs2.csv los numeros del
doc 224 que este experimento usa como base:
- firma CRT de primos activos (etapa A): cociente r(q|S)/r(q no|S) para
  q=3,5,7 (prediccion (q-1)/(q-2)); tolerancia 2%.
- R_A y Cbar por celda y R_A/Cbar = 1,020 / 1,016 / 1,120.
- A_bar de la cola (etapa A, q inactivos en la practica, metodo analyze224d).
"""
import numpy as np
import pandas as pd

G = '/home/hatch/workspace/goldbach'
pr = pd.read_csv(f'{G}/g224/224_pairs2.csv')

def primes_upto(m_):
    s = [True] * (m_ + 1); s[0:2] = [False, False]
    for i in range(2, int(m_ ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i, v in enumerate(s) if v]
SMALL = primes_upto(50)

def crt_factor(S, B):
    f = 1.0
    for q in SMALL:
        if q > B: break
        if q == 2: f *= 2.0 if S % 2 == 0 else 0.5
        elif S % q == 0: f *= 1.0 / (1 - 1.0 / q)
        else: f *= (1 - 2.0 / q) / (1 - 1.0 / q) ** 2
    return f

DOC_SIG = {(5, 13): {3: 2.002, 5: 1.333, 7: 1.190},
           (5, 7): {3: 2.004, 5: 1.330, 7: 1.199},
           (11, 13): {3: 2.009, 5: 1.330, 7: 1.180}}
DOC_R = {(5, 13): (1.808, 1.773, 1.020), (5, 7): (1.803, 1.775, 1.016),
         (11, 13): (1.979, 1.767, 1.120)}
DOC_A = {(5, 13): 1.3, (5, 7): 3.5, (11, 13): 5.2}

ok = True
for (z, p) in [(5, 13), (5, 7), (11, 13)]:
    g = pr[(pr.z == z) & (pr.p == p)].copy()
    g['u'] = 1.0 / (g.N * g.Sfrak)
    g['B'] = np.maximum(z, g.D / p)
    g['Cf'] = [crt_factor(int(s), float(b)) for s, b in zip(g.S, g.B)]
    g['wA'] = g.u * g.cntA
    g['pmA'] = g.cntA * (g.wlL_A / g.cntA) ** 2
    print(f"\n===== (z={z},p={p}) =====")
    # firma activa q=3,5,7 (filas con B>=q), etapa A
    for q in [3, 5, 7]:
        sel = g.B >= q
        m1 = sel & (g.S % q == 0); m0 = sel & (g.S % q != 0)
        r1 = (g.wA[m1] * g.wlwl_A[m1]).sum() / (g.wA[m1] * g.pmA[m1]).sum()
        r0 = (g.wA[m0] * g.wlwl_A[m0]).sum() / (g.wA[m0] * g.pmA[m0]).sum()
        coc = r1 / r0
        pred = (q - 1.0) / (q - 2.0)
        docv = DOC_SIG[(z, p)][q]
        dev_doc = abs(coc - docv) / docv
        dev_pred = abs(coc - pred) / pred
        flag = 'OK' if (dev_doc < 0.01 and dev_pred < 0.02) else 'FALLO'
        if flag == 'FALLO': ok = False
        print(f"  q={q}: cociente={coc:.3f}  doc224={docv:.3f} (dev {dev_doc:.3%})  "
              f"pred CRT={pred:.3f} (dev {dev_pred:.3%})  [{flag}]")
    # R_A y Cbar
    w = (g.u * g.cntA).sum()
    P1 = (g.u * g.wlL_A).sum() / w
    P2 = (g.u * g.wlwl_A).sum() / w
    RA = P2 / P1 ** 2
    Cbar = (g.wA * g.Cf).sum() / g.wA.sum()
    dR, dC, dRC = DOC_R[(z, p)]
    print(f"  R_A={RA:.3f} (doc {dR})  Cbar={Cbar:.3f} (doc {dC})  "
          f"R_A/Cbar={RA/Cbar:.3f} (doc {dRC})")
    if abs(RA - dR) > 0.01 or abs(Cbar - dC) > 0.01 or abs(RA / Cbar - dRC) > 0.01:
        ok = False; print("  [FALLO en R_A/Cbar]")
    # A_bar cola (metodo analyze224d: q en 13..47, q!=p, sin filtro de actividad)
    Aq = []
    for q in [13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        if q == p: continue
        m1 = g.S % q == 0
        if m1.sum() < 20: continue
        r1 = (g.wA[m1] * g.wlwl_A[m1]).sum() / (g.wA[m1] * g.pmA[m1]).sum()
        r0 = (g.wA[~m1] * g.wlwl_A[~m1]).sum() / (g.wA[~m1] * g.pmA[~m1]).sum()
        Aq.append((q, r1 / r0, (r1 / r0 - 1) * (q - 2)))
    Abar = np.mean([a for _, _, a in Aq])
    print("  cola: " + "  ".join(f"q={q}:{c:.3f}" for q, c, _ in Aq))
    print(f"  A_bar={Abar:.2f} (doc ~{DOC_A[(z, p)]})")
    if abs(Abar - DOC_A[(z, p)]) > 0.35:
        ok = False; print("  [FALLO en A_bar]")

print("\nVALIDACION:", "PASA" if ok else "FALLA")
