# -*- coding: utf-8 -*-
"""
D1, comprobación POST HOC (no pre-registrada; exploratoria) del fallo de la predicción M / J-absoluta:
¿se debe la media negativa de Ψ = 2^{r₄} − 2 + 2^{1−t} a los símbolos de Legendre fijos entre primos pequeños?
Agente: Claude Code (claude-opus-5-5), 2026-12-18.
Hipótesis (formulada después de ver el fallo): si todos los factores de n superan L, la media de Ψ por estrato t
se acerca a 0 al crecer L; y el sesgo de x = (q₁*/q₂) se concentra en pares (q₁, q₂) pequeños.
Uso: uv run --system-certs --no-project --with numpy python -I -u d1_redei_artefacto_primos_pequenos_claude_code.py [salida.txt]
"""
import sys, math
from array import array
import numpy as np

OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()
LMAX = 4_000_000
sp = np.zeros(LMAX + 1, dtype=np.int32)
for i in range(2, int(LMAX ** 0.5) + 1):
    if sp[i] == 0:
        v = sp[i * i::i]; v[v == 0] = i
z = sp == 0; sp[z] = np.arange(LMAX + 1, dtype=np.int32)[z]
spf = array("i"); spf.frombytes(sp.tobytes()); del sp, z
def factor(n):
    qs = []
    while n > 1:
        p = spf[n]; n //= p
        if n % p == 0: return qs, False
        qs.append(p)
    return qs, True
def symmat(qs):
    t = len(qs); st = [q if q % 4 == 1 else -q for q in qs]
    X = [[1] * t for _ in range(t)]
    for i in range(t):
        for j in range(t):
            if i != j:
                q = qs[j]; X[i][j] = 1 if pow(st[i] % q, (q - 1) // 2, q) == 1 else -1
    return X
def redei_count(X):
    t = len(X); c = 0
    for S in range(1 << t):
        ok = True
        for j in range(t):
            if not (S >> j) & 1:
                pr = 1
                for i in range(t):
                    if (S >> i) & 1: pr *= X[i][j]
                if pr != 1: ok = False; break
        if ok:
            for i in range(t):
                if (S >> i) & 1:
                    pr = 1
                    for j in range(t):
                        if not (S >> j) & 1: pr *= X[j][i]
                    if pr != 1: ok = False; break
        if ok: c += 1
    return c
data = []   # (t, minq, psi, x12 de los dos menores)
for n in range(1_000_003, 4_000_000, 4):
    qs, sq = factor(n)
    if not sq or len(qs) < 2: continue
    t = len(qs); X = symmat(qs); r4p = redei_count(X) / 2
    data.append((t, qs[0], r4p - 2 + 2 ** (1 - t), X[0][1], qs[1]))
say("n ≡ 3 (4) libre de cuadrados en [10⁶, 4·10⁶), t ≥ 2; media de Ψ por estrato según el menor factor > L")
for L in (2, 20, 100, 300):
    row = []
    for t in (2, 3, 4):
        v = [d[2] for d in data if d[0] == t and d[1] > L]
        if len(v) < 50: row.append(f"t={t}: —"); continue
        m = sum(v) / len(v); se = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v))
        row.append(f"t={t}: n={len(v):6d} Ψ̄={m:+.4f} (z={m / se:+.1f})")
    say(f"  L = {L:3d}: " + " | ".join(row))
say("sesgo de x = (q₁*/q₂) para los dos factores menores, por tamaño de q₂ (t = 3):")
for lo, hi in ((2, 20), (20, 100), (100, 1000), (1000, 10 ** 7)):
    v = [d[3] for d in data if d[0] == 3 and lo < d[4] <= hi]
    if len(v) > 50:
        m = sum(v) / len(v); say(f"  q₂ ∈ ({lo}, {hi}]: n = {len(v):6d}, media x = {m:+.4f} (z = {m / math.sqrt((1 - m * m) / len(v)):+.1f})")
if OUT: OUT.close()
