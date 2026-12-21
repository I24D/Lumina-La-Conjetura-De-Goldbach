# -*- coding: utf-8 -*-
"""
Puente IV-b — la variante rugosa a la escala de la paridad: matriz enmascarada y torsiones de criba.

Claude Code (Opus 5.5), 2026-12-21. Proyecto Goldbach — LUMINA.
Pre-registro: notas/PREREG_20261221_puente_IVb_variante_rugosa_torsiones_claude_code.md
(sha256 6c7a910433ebbc79dcf474132df2e6e61946cd9b035e7f932b40ead27fbdceb0), sellado a las 06:37:44, antes que este script.

Filas u ∈ [U, 2U) y columnas v ∈ [V, 2V), coprimas con P_N = ∏_{p<z, p|N} p, con z = N^{9/80}.
  (a) M[u, v] = h(N − uv)·1[ningún primo de P′ divide a N − uv], con P′ = ∏_{p<z, p∤N} p.
  (b) Bloques A_{d,a}: u ≡ a, v ≡ N·ā (mod d), para d | P′ y a ∈ (ℤ/d)^*, sin máscara.
Modelos h: ver λ(k) · azar ±1 · falso λ(N − k) = λ(u)λ(v) · falso_e (Bernoulli ε = 1/log N por k).

Uso:
  python -I puente_IVb_rugosa_torsiones_claude_code.py N forma        (forma: cuadrada|tercio|cuarto)
  python -I puente_IVb_rugosa_torsiones_claude_code.py resumen f1 f2 ...
Es evidencia numérica [N], no una prueba. No demuestra Goldbach.
"""
import json
import math
import sys
import time

import numpy as np
from scipy.linalg import eigh

FORMAS = {"cuadrada": 0, "tercio": 1, "cuarto": 2}
MODELOS = ("ver", "azar", "falso", "falso_e")
FAMILIAS = ("1,1", "mu,1", "lam,lam", "P,P")
MIN_DEG = 30
SEG = 1 << 23


def iroot(n, k):
    r = int(round(n ** (1.0 / k)))
    while r ** k > n:
        r -= 1
    while (r + 1) ** k <= n:
        r += 1
    return r


def dims(N, forma):
    if forma == "cuadrada":
        U = V = math.isqrt(N // 8)
    elif forma == "tercio":
        U = iroot(N, 3)
        V = N // (8 * U)
    else:
        U = iroot(N, 4)
        V = N // (8 * U)
    assert 8 * U * V <= N
    return U, V


def primos_hasta(m):
    s = np.ones(m + 1, dtype=bool)
    s[:2] = False
    for p in range(2, math.isqrt(m) + 1):
        if s[p]:
            s[p * p::p] = False
    return np.nonzero(s)[0]


def lam_ventana(L, R, primos):
    """λ(k) para k en [L, R): criba segmentada de Ω con potencias de primos p, p² < R.
    El cofactor restante, si es > 1, es un único primo ≥ √R; se detecta por logaritmos (margen ≥ log √R)."""
    out = np.empty(R - L, dtype=np.int8)
    ps = [int(p) for p in primos if int(p) * int(p) < R]
    lps = [np.float32(math.log(p)) for p in ps]
    for a in range(L, R, SEG):
        b = min(a + SEG, R)
        W = b - a
        om = np.zeros(W, dtype=np.int8)
        ls = np.zeros(W, dtype=np.float32)
        for p, lp in zip(ps, lps):
            pk = p
            while pk < b:
                s = (-a) % pk
                if s < W:
                    om[s::pk] += 1
                    ls[s::pk] += lp
                pk *= p
        resto = np.log(np.arange(a, b, dtype=np.float64)).astype(np.float32)
        resto -= ls
        om += (resto > 0.5).astype(np.int8)
        out[a - L:b - L] = 1 - 2 * (om & 1)
    return out


def omega_lento(k):
    c, d = 0, 2
    while d * d <= k:
        while k % d == 0:
            k //= d
            c += 1
        d += 1 if d == 2 else 2
    return c + (1 if k > 1 else 0)


def top_sv2(X):
    """σ₁² exacto: autovalor máximo de la Gram del lado corto, en doble precisión."""
    X = X.astype(np.float64)
    G = X @ X.T if X.shape[0] <= X.shape[1] else X.T @ X
    n = G.shape[0]
    return float(eigh(G, eigvals_only=True, subset_by_index=[n - 1, n - 1])[0])


def correr(N, forma):
    t0 = time.time()
    U, V = dims(N, forma)
    z = N ** (9 / 80)
    pz = [int(p) for p in primos_hasta(int(z) + 2) if p < z]
    PN = [p for p in pz if N % p == 0]
    Pp = [p for p in pz if N % p != 0]
    u = np.arange(U, 2 * U, dtype=np.int64)
    v = np.arange(V, 2 * V, dtype=np.int64)
    for p in PN:
        u = u[u % p != 0]
        v = v[v % p != 0]
    n, m = len(u), len(v)
    eps = 1.0 / math.log(N)

    # λ en la ventana de los k usados, con autocomprobación
    L = int(N - u[-1] * v[-1])
    R = int(N - u[0] * v[0]) + 1
    lam_w = lam_ventana(L, R, primos_hasta(math.isqrt(R) + 2))
    chk = np.random.default_rng(11).integers(L, R, 200)
    for k in chk:
        k = int(k)
        assert lam_w[k - L] == (-1) ** omega_lento(k), k
    t_lam = time.time() - t0

    # funciones aritméticas en [1, Mx] para las familias y el modelo falso
    Mx = int(max(u[-1], v[-1])) + 1
    pr_s = primos_hasta(math.isqrt(Mx) + 2)
    lam_s = np.concatenate([np.zeros(1, dtype=np.int8), lam_ventana(1, Mx + 1, pr_s)])
    sqf = np.ones(Mx + 1, dtype=bool)
    for p in pr_s:
        p = int(p)
        sqf[p * p::p * p] = False
    mu_s = np.where(sqf, lam_s, 0).astype(np.int8)
    mu_s[0] = 0
    esprimo = np.zeros(Mx + 1, dtype=bool)
    esprimo[primos_hasta(Mx)] = True
    for t in (1, 2, 3, 4, 6, 12, 30, 97, 360):
        if t <= Mx:
            assert lam_s[t] == (-1) ** omega_lento(t)

    # k = N − uv, valores distintos y modelos (un valor por k)
    K = N - np.multiply.outer(u, v)
    uniq, inv = np.unique(K, return_inverse=True)
    inv = inv.reshape(K.shape)
    rng = np.random.default_rng([20261221, 2, N, FORMAS[forma]])
    az_k = (rng.integers(0, 2, size=len(uniq), dtype=np.int8) * 2 - 1).astype(np.int8)
    be_k = rng.random(len(uniq)) < eps
    ver_k = lam_w[uniq - L]
    del lam_w
    fal = np.multiply.outer(lam_s[u], lam_s[v]).astype(np.int8)
    H = {
        "ver": ver_k[inv],
        "azar": az_k[inv],
        "falso": fal,
        "falso_e": np.where(be_k[inv], fal, az_k[inv]).astype(np.int8),
    }
    # control del modelo falso: λ(N − k) en k = N − uv es λ(uv) = λ(u)λ(v)
    for (i, j) in ((0, 0), (n - 1, m - 1), (n // 2, m // 3)):
        assert fal[i, j] == (-1) ** omega_lento(int(u[i] * v[j]))

    # máscara de P′ y divisores de P′
    divs = [1]
    for p in Pp:
        divs += [d * p for d in divs]
    divs.sort()
    div_mask = {d: (K % d == 0) for d in divs}
    mask = np.ones(K.shape, dtype=bool)
    for p in Pp:
        mask &= ~div_mask[p]
    del K

    # (a) matriz enmascarada M
    fams = {
        "1,1": (np.ones(n), np.ones(m)),
        "mu,1": (mu_s[u].astype(np.float64), np.ones(m)),
        "lam,lam": (lam_s[u].astype(np.float64), lam_s[v].astype(np.float64)),
        "P,P": (esprimo[u].astype(np.float64), esprimo[v].astype(np.float64)),
    }
    var = {}
    invr = inv.ravel()
    for nom, (a, b) in fams.items():
        w = (np.multiply.outer(a, b) * mask).ravel()
        c = np.bincount(invr, weights=w, minlength=len(uniq))
        var[nom] = float(np.sum(c * c))
    del invr

    salida = []
    s1M = {}
    for mod in MODELOS:
        A8 = H[mod] * mask.astype(np.int8)
        # identidad exacta de la inclusión–exclusión
        rec = np.zeros(A8.shape, dtype=np.int8)
        for d in divs:
            mu_d = (-1) ** sum(1 for p in Pp if d % p == 0)
            rec += (mu_d * (H[mod] * div_mask[d])).astype(np.int8)
        assert np.array_equal(rec, A8), ("inclusión–exclusión", mod)
        del rec
        F2 = float(np.count_nonzero(A8))
        A = A8.astype(np.float64)
        G = A @ A.T if n <= m else A.T @ A
        k_ = G.shape[0]
        top = float(eigh(G, eigvals_only=True, subset_by_index=[k_ - 1, k_ - 1])[0])
        s1 = math.sqrt(max(top, 0.0) / F2)
        s1M[mod] = math.sqrt(max(top, 0.0))
        if n > m:
            G = A @ A.T  # E_off y c_avg siempre del lado de las filas (pendientes u), como en (59)
        dg = np.diag(G).copy()
        E_off = float(np.sum(G * G) - np.sum(dg * dg))
        act = dg > 0
        Ga = G[np.ix_(act, act)]
        da = dg[act]
        na = len(da)
        np.fill_diagonal(Ga, 0.0)
        c_avg = float(np.abs(Ga).sum() / (na * (na - 1)) / da.mean())
        c_max = float(np.max(np.abs(Ga) / np.sqrt(np.outer(da, da))))
        P = na * (na - 1) // 2
        del G, Ga
        zs = {}
        for nom, (a, b) in fams.items():
            S = float(a @ A @ b)
            zs[nom] = S / math.sqrt(var[nom]) if var[nom] > 0 else float("nan")
        del A
        salida.append({
            "tipo": "M", "N": N, "forma": forma, "modelo": mod, "U": U, "V": V, "filas": n, "cols": m,
            "z_criba": round(z, 4), "P_N": PN, "P'": Pp, "eps": eps, "dens": float(mask.mean()),
            "F2": F2, "s1": s1, "E_off": E_off, "c_avg": c_avg, "c_max": c_max, "P": P, "z": zs,
        })

    # (b) bloques torcidos
    bloques = []
    maxsv = {d: {mod: 0.0 for mod in MODELOS} for d in divs}
    for d in divs:
        for a in range(d):
            if math.gcd(a, d) != 1:
                continue
            b = (N * pow(a, -1, d)) % d if d > 1 else 0
            ri = np.nonzero(u % d == a)[0]
            ci = np.nonzero(v % d == b)[0]
            nb, mb = len(ri), len(ci)
            fila = {"tipo": "bloque", "N": N, "forma": forma, "d": d, "a": a, "b": b, "n": nb, "m": mb,
                    "degenerado": min(nb, mb) < MIN_DEG, "s1": {}}
            for mod in MODELOS:
                if nb == 0 or mb == 0:
                    fila["s1"][mod] = float("nan")
                    continue
                X = H[mod][np.ix_(ri, ci)]
                sv = math.sqrt(max(top_sv2(X), 0.0))
                maxsv[d][mod] = max(maxsv[d][mod], sv)
                fila["s1"][mod] = sv / math.sqrt(nb * mb)
            bloques.append(fila)

    t4 = {mod: (s1M[mod], sum(maxsv[d][mod] for d in divs)) for mod in MODELOS}
    t = time.time() - t0
    meta = {"tipo": "meta", "N": N, "forma": forma, "U": U, "V": V, "filas": n, "cols": m, "P_N": PN, "P'": Pp,
            "divisores": divs, "k_distintos": int(len(uniq)), "ventana": [L, R], "seg_lambda": round(t_lam, 1),
            "seg": round(t, 1), "T4": {mod: {"sigma1_M": x, "cota": y, "ok": x <= y * (1 + 1e-12)} for mod, (x, y) in t4.items()}}
    print(json.dumps(meta, ensure_ascii=False))
    for s in salida:
        print(json.dumps(s, ensure_ascii=False))
    for s in bloques:
        print(json.dumps(s, ensure_ascii=False))


# --- evaluación de las predicciones pre-registradas ---

def pred_bbp(n, m, eps, dens=1.0):
    a, b = min(n, m), max(n, m)
    c = a / b
    t = eps * math.sqrt(dens) * math.sqrt(a) / math.sqrt(1 - eps * eps)
    if t <= c ** 0.25:
        return 1.0
    return math.sqrt((1 + t * t) * (c + t * t)) / t / (1 + math.sqrt(c))


def sd_tw(n, m):
    return math.sqrt(2) * 0.635 * (n ** -0.5 + m ** -0.5) ** (1 / 3) / (math.sqrt(n) + math.sqrt(m))


R3_CASOS = {(10 ** 9, "cuadrada"), (10 ** 9, "tercio"), (10 ** 9 + 2, "cuadrada"), (10 ** 9 + 2, "tercio")}


def resumen(archivos):
    filas = []
    for f in archivos:
        with open(f, encoding="utf-8") as fh:
            for lin in fh:
                lin = lin.strip()
                if lin.startswith("{"):
                    filas.append(json.loads(lin))
    meta = {(r["N"], r["forma"]): r for r in filas if r["tipo"] == "meta"}
    Ms = {}
    for r in filas:
        if r["tipo"] == "M":
            Ms.setdefault((r["N"], r["forma"]), {})[r["modelo"]] = r
    bl = {}
    for r in filas:
        if r["tipo"] == "bloque":
            bl.setdefault((r["N"], r["forma"]), []).append(r)
    claves = sorted(meta, key=lambda c: (c[0], FORMAS[c[1]]))
    ok = {q: True for q in ("R1", "R2", "R3", "R4", "R5", "T1", "T2", "T3", "T4")}
    nz = 0
    print("(a) Matriz enmascarada M (variante rugosa)")
    print("N | forma | filas×cols | dens | s1 ver/azar | falso/azar | falso_e/azar (pred) | E_off (tol) | c_avg (tol) | c_max | z ver (1,1; μ,1; λλ; PP) | seg")
    for c in claves:
        g = Ms[c]
        ve, az, fa, fe = g["ver"], g["azar"], g["falso"], g["falso_e"]
        r1 = ve["s1"] / az["s1"]
        r2 = fa["s1"] / az["s1"]
        r3 = fe["s1"] / az["s1"]
        pr = pred_bbp(ve["filas"], ve["cols"], ve["eps"], ve["dens"])
        P = ve["P"]
        rE = ve["E_off"] / az["E_off"]
        tE = 0.03 + 8 / math.sqrt(P)
        rc = ve["c_avg"] / az["c_avg"]
        tc = 0.03 + 6 / math.sqrt(P)
        rm = ve["c_max"] / az["c_max"]
        zv = [ve["z"][f] for f in FAMILIAS]
        nz += len(zv)
        q1 = abs(r1 - 1) <= 0.08
        q2 = r2 >= 2.5
        q4 = abs(rE - 1) <= tE and abs(rc - 1) <= tc and 0.7 <= rm <= 1.4
        q5 = all(abs(x) <= 4 for x in zv)
        ok["R1"] &= q1
        ok["R2"] &= q2
        ok["R4"] &= q4
        ok["R5"] &= q5
        m3 = ""
        if c in R3_CASOS:
            q3 = r3 >= 1 + (pr - 1) / 2 and ve["s1"] < fe["s1"]
            ok["R3"] &= q3
            m3 = " [R3 ✓]" if q3 else " [R3 ✗]"
        print(f"{c[0]} | {c[1]} | {ve['filas']}×{ve['cols']} | {ve['dens']:.4f} | {r1:.4f}{'' if q1 else ' ✗'} | {r2:.2f}{'' if q2 else ' ✗'} | "
              f"{r3:.4f} ({pr:.4f}){m3} | {rE:.4f} ({tE:.3f}) | {rc:.4f} ({tc:.3f}) | {rm:.3f}{'' if q4 else ' ✗'} | "
              f"{', '.join(f'{x:+.2f}' for x in zv)}{'' if q5 else ' ✗'} | {meta[c]['seg']}")
        for mod, t4 in meta[c]["T4"].items():
            ok["T4"] &= bool(t4["ok"])
    print("Corridas:", len(claves), "(esperadas 12); valores z:", nz, "(esperados 48)")
    print()
    print("(b) Bloques torcidos A_{d,a} (no degenerados: mín(n, m) ≥ 30)")
    print("N | forma | d | bloques (no deg.) | tamaño | media ver/azar | peor |ver/azar − 1| (tol) | falso≥0,999 y falso/azar≥2 | media falso_e/azar (pred) | ver<falso_e")
    for c in claves:
        eps = Ms[c]["ver"]["eps"]
        por_d = {}
        for r in bl[c]:
            por_d.setdefault(r["d"], []).append(r)
        for d in sorted(por_d):
            todos = por_d[d]
            nd = [r for r in todos if not r["degenerado"]]
            if not nd:
                print(f"{c[0]} | {c[1]} | {d} | {len(todos)} (0) | mín {min(min(r['n'], r['m']) for r in todos)} | degenerado")
                continue
            rat = [r["s1"]["ver"] / r["s1"]["azar"] for r in nd]
            media = sum(rat) / len(rat)
            peor, tolp, okb = 0.0, 0.0, True
            for r, x in zip(nd, rat):
                tol = max(0.08, 6 * sd_tw(r["n"], r["m"]))
                if abs(x - 1) > peor:
                    peor, tolp = abs(x - 1), tol
                okb &= abs(x - 1) <= tol
            q1 = 0.95 <= media <= 1.05 and okb
            ok["T1"] &= q1
            q2 = all(r["s1"]["falso"] >= 0.999 and r["s1"]["falso"] / r["s1"]["azar"] >= 2 for r in nd)
            ok["T2"] &= q2
            fe = sum(r["s1"]["falso_e"] / r["s1"]["azar"] for r in nd) / len(nd)
            prs = [pred_bbp(r["n"], r["m"], eps) for r in nd]
            pr = sum(prs) / len(prs)
            mv = sum(r["s1"]["ver"] for r in nd) / len(nd)
            mf = sum(r["s1"]["falso_e"] for r in nd) / len(nd)
            m3 = ""
            if pr >= 1.10:
                q3 = abs(fe - pr) <= max(0.04, 0.25 * (pr - 1)) and mv < mf
                ok["T3"] &= q3
                m3 = " [T3 ✓]" if q3 else " [T3 ✗]"
            print(f"{c[0]} | {c[1]} | {d} | {len(todos)} ({len(nd)}) | {nd[0]['n']}×{nd[0]['m']} | {media:.4f}{'' if q1 else ' ✗'} | "
                  f"{peor:.4f} ({tolp:.3f}) | {'sí' if q2 else 'NO'} | {fe:.4f} ({pr:.4f}){m3} | {'sí' if mv < mf else 'no'}")
    print()
    for q in ("R1", "R2", "R3", "R4", "R5", "T1", "T2", "T3", "T4"):
        print(q, "PASA" if ok[q] else "FALLA")


if __name__ == "__main__":
    if sys.argv[1] == "resumen":
        resumen(sys.argv[2:])
    else:
        correr(int(sys.argv[1]), sys.argv[2])
