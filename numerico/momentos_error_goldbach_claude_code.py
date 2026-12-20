"""Momentos 2 y 4 del error de Goldbach por bloques diadicos (barrera de Bessel).

Procedencia: Claude Code (claude-opus-5-5), 2026-12-12. PROPUESTA.
Pre-registro: notas/PREREG_20261212_momentos_error_goldbach_claude_code.md
(escrito antes de correr este script).

G(N) = sum_{p+q=N} log p log q (pares ordenados de primos, incluye p=q).
S2(N) = 2*C2*prod_{l|N, l>2} (l-1)/(l-2).   err(N) = G(N) - N*S2(N), N par.
M_{2j}(k) = sum_{N par en (2^k, 2^{k+1}]} |err(N)|^{2j},  j = 1, 2.

Uso:  uv run --no-project --with numpy python numerico/momentos_error_goldbach_claude_code.py [kmax]
Solo numpy. Sin red, sin secretos. Salida por stdout (LF).
"""
import math
import random
import sys
import time

import numpy as np


def criba(n):
    es = np.ones(n + 1, dtype=bool)
    es[:2] = False
    es[4::2] = False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if es[i]:
            es[i * i::2 * i] = False
    return es


def main():
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 23
    kmin = 14
    t0 = time.time()
    Nmax = 2 ** (kmax + 1)
    es = criba(Nmax)
    primos = np.nonzero(es)[0]
    w = np.zeros(Nmax + 1, dtype=np.float64)
    w[primos] = np.log(primos.astype(np.float64))

    # G por FFT (convolucion lineal de w consigo mismo)
    L = 1 << int(math.ceil(math.log2(2 * (Nmax + 1))))
    F = np.fft.rfft(w, L)
    G = np.fft.irfft(F * F, L)[: Nmax + 1]
    del F

    # C2 y factor singular por criba multiplicativa sobre primos impares
    C2 = 1.0
    for l in primos[1:]:
        C2 *= 1.0 - 1.0 / (float(l) - 1.0) ** 2
    # cola l > Nmax: prod(1-1/(l-1)^2) ~ exp(-sum 1/l^2) ~ 1 - 1/(Nmax log Nmax): despreciable
    fac = np.ones(Nmax + 1, dtype=np.float64)
    for l in primos[1:]:
        l = int(l)
        fac[l::l] *= (l - 1.0) / (l - 2.0)
    S2 = 2.0 * C2 * fac

    # Controles: suma directa en 200 N al azar
    rnd = random.Random(20261212)
    peor = 0.0
    peor_s2 = 0.0
    es_list = es
    for _ in range(200):
        N = 2 * rnd.randrange(2, Nmax // 2 + 1)
        ps = primos[primos <= N - 2]
        qs = N - ps
        m = es_list[qs]
        gd = float(np.sum(np.log(ps[m].astype(np.float64)) * np.log(qs[m].astype(np.float64))))
        peor = max(peor, abs(gd - G[N]) / N)
        # S2 directo
        n, f, l = N, 1.0, 3
        while n % 2 == 0:
            n //= 2
        while l * l <= n:
            if n % l == 0:
                f *= (l - 1.0) / (l - 2.0)
                while n % l == 0:
                    n //= l
            l += 2
        if n > 1:
            f *= (n - 1.0) / (n - 2.0)
        peor_s2 = max(peor_s2, abs(2.0 * C2 * f - S2[N]))
    print(f"PARAMS kmin={kmin} kmax={kmax} Nmax={Nmax} C2={C2:.12f} fft_len={L}")
    print(f"CONTROL fft_vs_directo max|dG|/N={peor:.3e} (criterio <=1e-3) {'PASS' if peor <= 1e-3 else 'FAIL'}")
    print(f"CONTROL S2_vs_factorizacion max|dS2|={peor_s2:.3e} {'PASS' if peor_s2 <= 1e-9 else 'FAIL'}")
    pares = np.arange(4, Nmax + 1, 2)
    # umbral 0.25: la menor representacion posible es 2+2, con peso (ln 2)^2 = 0.48
    ceros = int(np.sum(G[pares] < 0.25))
    print(f"CONTROL N_par_con_G=0 en [4,{Nmax}]: {ceros} {'PASS' if ceros == 0 else 'FAIL'}")

    print("k  X=2^k  M2/(X^2 ln^2X)  e2  M4/X^4[c=1/2]  e4  max|err|/(sqrtN lnN)  min G/(N S2)  #(G<0.49 N S2)")
    prev2 = prev4 = None
    filas = []
    for k in range(kmin, kmax + 1):
        a, b = 2 ** k, 2 ** (k + 1)
        Ns = np.arange(a + 2, b + 1, 2)  # N par en (2^k, 2^{k+1}]
        err = G[Ns] - Ns * S2[Ns]
        M2 = float(np.sum(err ** 2))
        M4 = float(np.sum(err ** 4))
        X = float(a)
        lx = math.log(X)
        q2 = M2 / (X * X * lx * lx)
        q4 = M4 / (0.5 * X * 1.32) ** 4
        e2 = math.log2(M2 / prev2) if prev2 else float("nan")
        e4 = math.log2(M4 / prev4) if prev4 else float("nan")
        pt = float(np.max(np.abs(err) / (np.sqrt(Ns) * np.log(Ns))))
        ratio = G[Ns] / (Ns * S2[Ns])
        bajos = int(np.sum(ratio < 0.49))
        filas.append((k, q2, e2, q4, e4, pt))
        print(f"{k:2d} {a:9d} {q2:12.4f} {e2:6.3f} {q4:12.4e} {e4:6.3f} {pt:10.3f} {float(ratio.min()):8.4f} {bajos:6d}")
        prev2, prev4 = M2, M4

    q2s = [f[1] for f in filas]
    h1 = all(0.05 <= q <= 20 for q in q2s) and max(q2s) / min(q2s) <= 10
    e4s = [(f[0], f[4]) for f in filas if f[0] >= 16]
    h2_fuera = [(k, round(e, 3)) for k, e in e4s if not (2.7 <= e <= 3.5)]
    q4s = [(f[0], f[3]) for f in filas]
    k0 = next((k for k, q in q4s if q < 1 and all(qq < 1 for kk, qq in q4s if kk >= k)), None)
    dec = all(q4s[i + 1][1] < q4s[i][1] for i in range(len(q4s) - 1) if q4s[i][0] >= (k0 or 99))
    h3 = k0 is not None and k0 <= 18 and dec
    h4 = all(f[5] <= 10 for f in filas)
    print(f"H1 {'PASS' if h1 else 'REFUTADA'} (M2/(X^2 ln^2 X) en [{min(q2s):.3f},{max(q2s):.3f}], razon {max(q2s)/min(q2s):.2f})")
    print(f"H2 {'PASS' if not h2_fuera else 'REFUTADA en ' + str(h2_fuera)}")
    print(f"H3 {'PASS' if h3 else 'REFUTADA'} (k0={k0}, decreciente desde k0: {dec})")
    print(f"H4 {'PASS' if h4 else 'REFUTADA'} (max {max(f[5] for f in filas):.3f})")
    print(f"ELAPSED {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
