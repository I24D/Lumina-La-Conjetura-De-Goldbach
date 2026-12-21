# -*- coding: utf-8 -*-
"""
Puente IV — Liouville reflejado contra formas bilineales (experimento pre-registrado).

Claude Code (Opus 5.5), 2026-12-21. Proyecto Goldbach — LUMINA.
Pre-registro: notas/PREREG_20261221_puente_IV_caja_bilineal_claude_code.md
(sha256 afa7c7663607ccc9338b3efe89ac12433b5a49bb11da0d54f12d791c2cc9274c), escrito antes que este script.

Matriz A_N[u, v] = h(N − uv)·(máscara), u ∈ [U, 2U), v ∈ [V, 2V), con UV ≤ N/8.
Modelos de h:
  ver      h(k) = λ(k)
  azar     h(k) = ±1 independientes por k
  falso    h(k) = λ(N − k), así que A = λ(u)λ(v), de rango uno
  falso_e  h(k) = λ(N − k) con probabilidad 1/log N, si no el valor de azar
Estadísticos: s1 = σ₁/‖A‖_F, E_off (caja fuera de la diagonal), c_avg, c_max y z de cuatro familias bilineales.

Uso:
  python -I puente_IV_caja_bilineal_claude_code.py N forma variante   (forma: cuadrada|tercio|cuarto; variante: puro|rugoso)
  python -I puente_IV_caja_bilineal_claude_code.py resumen f1 f2 ...  (evalúa Q1–Q5 sobre las líneas JSON)
Es evidencia numérica [N], no una prueba. No demuestra Goldbach.
"""
import json
import math
import sys
import time

import numpy as np

FORMAS = {"cuadrada": 0, "tercio": 1, "cuarto": 2}
VARIANTES = {"puro": 0, "rugoso": 1}
MODELOS = ("ver", "azar", "falso", "falso_e")
FAMILIAS = ("1,1", "mu,1", "lam,lam", "P,P")


def iroot(n, k):
    r = int(round(n ** (1.0 / k)))
    while r ** k > n:
        r -= 1
    while (r + 1) ** k <= n:
        r += 1
    return r


def primos_hasta(m):
    s = np.ones(m + 1, dtype=bool)
    s[:2] = False
    for p in range(2, math.isqrt(m) + 1):
        if s[p]:
            s[p * p::p] = False
    return np.nonzero(s)[0]


def omega_ventana(L, R, primos):
    """Ω(k) para k en [L, R), R ≤ 2^32: criba segmentada con potencias de primos p, p² < R.
    El cofactor restante, si es > 1, es un único primo ≥ √R; se detecta por logaritmos (margen ≥ log √R > 0,5)."""
    W = R - L
    om = np.zeros(W, dtype=np.int8)
    ls = np.zeros(W, dtype=np.float32)
    for p in primos:
        p = int(p)
        if p * p >= R:
            break
        lp = np.float32(math.log(p))
        pk = p
        while pk < R:
            s = (-L) % pk
            om[s::pk] += 1
            ls[s::pk] += lp
            pk *= p
    resto = np.log(np.arange(L, R, dtype=np.float64)).astype(np.float32)
    resto -= ls
    del ls
    om += (resto > 0.5).astype(np.int8)
    return om


def omega_lento(k):
    c, d = 0, 2
    while d * d <= k:
        while k % d == 0:
            k //= d
            c += 1
        d += 1
    return c + (1 if k > 1 else 0)


def correr(N, forma, variante):
    t0 = time.time()
    if forma == "cuadrada":
        U = V = math.isqrt(N // 8)
    elif forma == "tercio":
        U = iroot(N, 3)
        V = N // (8 * U)
    else:
        U = iroot(N, 4)
        V = N // (8 * U)
    assert 8 * U * V <= N
    u = np.arange(U, 2 * U, dtype=np.int64)
    v = np.arange(V, 2 * V, dtype=np.int64)
    L, R = N // 2, N
    W = R - L
    primos = primos_hasta(math.isqrt(N) + 2)

    # λ en la ventana (N/2, N) y autocomprobación por división de prueba
    om = omega_ventana(L, R, primos)
    lam_w = (1 - 2 * (om & 1)).astype(np.int8)
    del om
    chk = np.random.default_rng(7).integers(L + 1, R, 150)
    for k in chk:
        k = int(k)
        assert lam_w[k - L] == (-1) ** omega_lento(k), k

    # funciones en [1, M] para u y v
    M = 2 * max(U, V) + 1
    om_s = omega_ventana(1, M + 1, primos_hasta(math.isqrt(M) + 2))
    om_s = np.concatenate([np.zeros(1, dtype=np.int8), om_s])  # índice = n
    lam_s = (1 - 2 * (om_s & 1)).astype(np.int8)
    sqf = np.ones(M + 1, dtype=bool)
    for p in primos_hasta(math.isqrt(M) + 2):
        p = int(p)
        sqf[p * p::p * p] = False
    mu_s = np.where(sqf, lam_s, 0).astype(np.int8)
    mu_s[0] = 0
    pr_s = (om_s == 1)
    for n in (1, 2, 3, 4, 6, 12, 30, 97, 360):
        if n <= M:
            assert lam_s[n] == (-1) ** omega_lento(n)

    # índices y máscara
    K = N - np.multiply.outer(u, v)
    assert K.min() > L and K.max() < R
    idx = K - L
    z = N ** (9 / 80)
    pz = [int(p) for p in primos if p < z]
    if variante == "rugoso":
        mask = np.ones(K.shape, dtype=bool)
        for p in pz:
            mask &= (K % p) != 0
    else:
        mask = np.ones(K.shape, dtype=bool)
    del K
    m8 = mask.astype(np.int8)

    # modelos
    rng = np.random.default_rng([20261221, N, FORMAS[forma], VARIANTES[variante]])
    rnd_w = (rng.integers(0, 2, size=W, dtype=np.int8) * 2 - 1).astype(np.int8)
    eps = 1.0 / math.log(N)
    bern_w = rng.random(W, dtype=np.float32) < eps
    fal = np.multiply.outer(lam_s[u], lam_s[v]).astype(np.int8)
    az = rnd_w[idx]
    mats = {
        "ver": lam_w[idx] * m8,
        "azar": az * m8,
        "falso": fal * m8,
        "falso_e": np.where(bern_w[idx], fal, az) * m8,
    }
    del rnd_w, bern_w, lam_w, az

    # varianza nula exacta de cada familia: Σ_k c_k², c_k = Σ_{uv=N−k} α_u β_v·máscara
    orden = np.argsort(idx, axis=None, kind="stable")
    ks = idx.ravel()[orden]
    inicios = np.concatenate([[0], np.nonzero(np.diff(ks))[0] + 1])
    fams = {
        "1,1": (np.ones(U), np.ones(V)),
        "mu,1": (mu_s[u].astype(np.float64), np.ones(V)),
        "lam,lam": (lam_s[u].astype(np.float64), lam_s[v].astype(np.float64)),
        "P,P": (pr_s[u].astype(np.float64), pr_s[v].astype(np.float64)),
    }
    var = {}
    for nom, (a, b) in fams.items():
        w = (np.multiply.outer(a, b) * mask).ravel()[orden]
        c = np.add.reduceat(w, inicios)
        var[nom] = float(np.sum(c * c))
    del orden, ks, inicios, idx

    salida = []
    for mod in MODELOS:
        A8 = mats[mod]
        A = A8.astype(np.float32)
        F2 = float(np.count_nonzero(A8))
        G = A @ A.T
        top = float(np.linalg.eigvalsh(G)[-1])
        s1 = math.sqrt(max(top, 0.0) / F2)
        Gd = G.astype(np.float64)
        del G
        d = np.diag(Gd).copy()
        E_off = float(np.sum(Gd * Gd) - np.sum(d * d))
        act = d > 0
        Ga = Gd[np.ix_(act, act)]
        da = d[act]
        n = len(da)
        np.fill_diagonal(Ga, 0.0)
        c_avg = float(np.abs(Ga).sum() / (n * (n - 1)) / da.mean())
        c_max = float(np.max(np.abs(Ga) / np.sqrt(np.outer(da, da))))
        P = n * (n - 1) // 2
        A64 = A.astype(np.float64)
        zs = {}
        for nom, (a, b) in fams.items():
            S = float(a @ A64 @ b)
            zs[nom] = S / math.sqrt(var[nom]) if var[nom] > 0 else float("nan")
        salida.append({
            "N": N, "forma": forma, "variante": variante, "modelo": mod,
            "U": U, "V": V, "z_criba": round(z, 4), "primos_mascara": pz if variante == "rugoso" else [],
            "eps": eps, "F2": F2, "s1": s1, "E_off": E_off, "c_avg": c_avg, "c_max": c_max,
            "P": P, "z": zs,
        })
        del A, A64, Gd, Ga
    t = time.time() - t0
    for s in salida:
        s["seg"] = round(t, 1)
        print(json.dumps(s, ensure_ascii=False))


def resumen(archivos):
    filas = []
    for f in archivos:
        with open(f, encoding="utf-8") as fh:
            for lin in fh:
                lin = lin.strip()
                if lin.startswith("{"):
                    filas.append(json.loads(lin))
    grupos = {}
    for r in filas:
        grupos.setdefault((r["N"], r["forma"], r["variante"]), {})[r["modelo"]] = r
    claves = sorted(grupos, key=lambda c: (c[0], FORMAS[c[1]], VARIANTES[c[2]]))
    ok = {q: True for q in ("Q1", "Q2", "Q3", "Q4", "Q5")}
    print("N | forma | variante | U×V | s1 ver/azar | s1 falso/azar | s1 falso_e/azar | E_off ver/azar (tol) | c_avg ver/azar (tol) | c_max ver/azar | z ver (1,1; μ,1; λλ; PP) | z falso (λλ)")
    for c in claves:
        g = grupos[c]
        ve, az, fa, fe = g["ver"], g["azar"], g["falso"], g["falso_e"]
        r1 = ve["s1"] / az["s1"]
        r2 = fa["s1"] / az["s1"]
        r3 = fe["s1"] / az["s1"]
        P = ve["P"]
        rE = ve["E_off"] / az["E_off"]
        tE = 0.03 + 8 / math.sqrt(P)
        rc = ve["c_avg"] / az["c_avg"]
        tc = 0.03 + 6 / math.sqrt(P)
        rm = ve["c_max"] / az["c_max"]
        zv = [ve["z"][f] for f in FAMILIAS]
        q1 = abs(r1 - 1) <= 0.08
        q2 = r2 >= 2.5
        q4 = abs(rE - 1) <= tE and abs(rc - 1) <= tc and 0.7 <= rm <= 1.4
        q5 = all(abs(x) <= 4 for x in zv)
        ok["Q1"] &= q1
        ok["Q2"] &= q2
        ok["Q4"] &= q4
        ok["Q5"] &= q5
        if c[0] == 10 ** 8 and c[2] == "puro":
            ok["Q3"] &= (r3 >= 1.05 and ve["s1"] < fe["s1"])
        print(f"{c[0]} | {c[1]} | {c[2]} | {ve['U']}×{ve['V']} | {r1:.4f}{'' if q1 else ' ✗'} | {r2:.2f} | {r3:.4f} | "
              f"{rE:.4f} ({tE:.3f}){'' if abs(rE - 1) <= tE else ' ✗'} | {rc:.4f} ({tc:.3f}){'' if abs(rc - 1) <= tc else ' ✗'} | "
              f"{rm:.3f} | {', '.join(f'{x:+.2f}' for x in zv)}{'' if q5 else ' ✗'} | {fa['z']['lam,lam']:+.1f}")
    print("Corridas:", len(claves), "(esperadas 22)")
    for q in ("Q1", "Q2", "Q3", "Q4", "Q5"):
        print(q, "PASA" if ok[q] else "FALLA")


if __name__ == "__main__":
    if sys.argv[1] == "resumen":
        resumen(sys.argv[2:])
    else:
        correr(int(sys.argv[1]), sys.argv[2], sys.argv[3])
