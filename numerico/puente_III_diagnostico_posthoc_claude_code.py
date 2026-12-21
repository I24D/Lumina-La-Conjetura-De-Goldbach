# Procedencia: Claude Code (Opus 5.5), 2026-12-21. DIAGNÓSTICO POST HOC (NO pre-registrado) del fallo de P2 en
# numerico/puente_III_contramodelo_claude_code.py. Identidad clave: en el contramodelo a = 1 − λλ·φ,
# la prueba λλ vale Σ_AP (a−1)·λλ = −Σ_AP φ: es determinista, no ruido. Se mide si el sesgo de φ en
# progresiones d | n es estructural (depende de τ = log d / log N) o de tamaño finito, y se prueba una
# reparación con c por celdas del tamaño de la parte N^θ-lisa de n y de N − n. Código propio (numpy).
import numpy as np, math, sys, time
T0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3_000_000
TH = 0.25; D = N ** TH; NB = int(sys.argv[2]) if len(sys.argv) > 2 else 12
isp = np.ones(N + 1, bool); isp[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if isp[i]: isp[i*i::i] = False
primos = np.nonzero(isp)[0]
Om = np.zeros(N + 1, np.int8); s = np.ones(N + 1, np.int64)
for p in primos:
    pk = int(p)
    while pk <= N:
        Om[pk::pk] += 1
        if p <= D: s[pk::pk] *= int(p)
        pk *= int(p)
lam = (1 - 2 * (Om % 2)).astype(np.int8)
med = np.zeros(N + 1, bool)
for p in primos[(primos > D) & (primos <= N ** 0.5)]: med[p::p] = True
n = np.arange(1, N); m = N - n
ll = lam[n].astype(np.int32) * lam[m]; ln = lam[n].astype(np.int32)
nomed = ~med[n] & ~med[m]; P0 = nomed.mean(); c = P0 / (1 - P0)
phi = np.where(nomed, 1.0, -c)
print(f"N = {N}, θ = {TH}, N^θ = {D:.2f}: P₀ = {P0:.4f}, c = {c:.4f}")
def ap(d, e):                     # índices (n−1) con d | n y e | N − n
    idx = np.arange(d, N, d) - 1
    return idx[(N - (idx + 1)) % e == 0] if e > 1 else idx
print("A. Sesgo de φ en d | n (e = 1). media(φ) = −Δ/cuenta de la prueba λλ; P(sin medio | d|n) frente a P₀ global")
print("    d      τ=log d/log N   cuenta     P(sin medio)   media φ    |Δ|/√cuenta")
for d in sorted({2, 3, 4, 6, 8, 12, 16, 24, 32, 36} | {int(2 ** k) for k in range(1, 30) if 2 ** k <= D}):
    if d > D: continue
    I = ap(d, 1); k = I.size
    print(f"  {d:5d}     {math.log(d)/math.log(N):.3f}        {k:8d}    {nomed[I].mean():.4f}       {phi[I].mean():+.4f}    {abs(phi[I].sum())/math.sqrt(k):7.2f}")
sig = lambda x: np.where(x == 1, 0, 1 + np.minimum((np.log(x) / math.log(N) * NB).astype(int), NB - 1))
bn, bm = sig(s[n]), sig(s[m]); cel = bn * (NB + 1) + bm
tot = np.bincount(cel, minlength=(NB + 1) ** 2); sm = np.bincount(cel, weights=nomed, minlength=(NB + 1) ** 2)
P0c = np.divide(sm, tot, out=np.zeros_like(sm), where=tot > 0)
malas = (P0c > 0.5) & (tot > 0)
print(f"B. Reparación por celdas (tamaño de la parte {D:.0f}-lisa de n y de N − n, {NB} cubetas + s = 1):")
print(f"   celdas no vacías {int((tot > 0).sum())}; P₀ máximo por celda {P0c[tot > 0].max():.4f}; celdas con P₀ > 1/2: "
      f"{int(malas.sum())}, con fracción de pares {tot[malas].sum() / tot.sum():.5f}")
print(f"   P₀ en la celda (s(n) = 1, s(N−n) = 1): {P0c[0]:.4f}")
cc = np.minimum(np.divide(P0c, 1 - P0c, out=np.ones_like(P0c), where=P0c < 1), 1.0)
phiR = np.where(nomed, 1.0, -cc[cel]); aR = 1 - ll * phiR
phiC = np.where(malas[cel], 0.0, phiR); aC = 1 - ll * phiC   # variante C: φ = 0 (a = 1) en las celdas con P₀ > 1/2
cen = (n > N / 3) & (n < 2 * N / 3); pp = isp[n] & isp[m] & cen
print(f"   P1: parejas de primos del tercio central {int(pp.sum())}, Σa reparado = {aR[pp].sum():.6f}, Σa variante C = {aC[pp].sum():.6f}; min a = {aR.min():.4f}, {aC.min():.4f}")
peq = [1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 6, 10, 15, 21, 35]
med_mod = [101, 997, 1009, 4999, 10007, 7919, 3001, 503]
for nombre, F in (("original", phi), ("reparado", phiR), ("variante C", phiC)):
    L = []
    for d in peq:
        for e in peq:
            if N % math.gcd(d, e) == 0 and d <= D and e <= D:
                I = ap(d, e); L.append((I.size, -F[I].sum()))
    z = sorted(abs(x) / math.sqrt(k) for k, x in L if k); r = sorted(abs(x) / k for k, x in L if k)
    print(f"   λλ módulos ≤ N^θ, {nombre}: {len(L)} pruebas; |Δ|/√cuenta mediana {z[len(z)//2]:.2f}, máximo {z[-1]:.2f}, "
          f"fracción ≤ 4: {sum(x <= 4 for x in z)/len(z):.3f}; |Δ|/cuenta mediana {r[len(r)//2]:.4f}, máximo {r[-1]:.4f}")
for nombre, F in (("tipo I, reparado", ll * phiR), ("unilateral, reparado", ll * phiR * ln),
                  ("tipo I, variante C", ll * phiC), ("unilateral, variante C", ll * phiC * ln)):
    L = []; P = []
    for d in [1, 3, 7] + med_mod:
        for e in [1, 5, 11] + med_mod[:4]:
            if N % math.gcd(d, e) == 0:
                I = ap(d, e); L.append((I.size, -F[I].sum())); P.append((d, e))
    malos = [(d_, e_, k, round(x / math.sqrt(k), 2), round(x / k, 4)) for (k, x), (d_, e_) in zip(L, P) if k and abs(x) > 4 * math.sqrt(k)]
    z = sorted(abs(x) / math.sqrt(k) for k, x in L if k)
    print(f"   {nombre}: {len(L)} pruebas; |Δ|/√cuenta mediana {z[len(z)//2]:.2f}, máximo {z[-1]:.2f}, "
          f"fracción ≤ 4: {sum(x <= 4 for x in z)/len(z):.3f}")
    print(f"      por encima de 4 (d, e, cuenta, Δ/√cuenta, Δ/cuenta): {malos}")
print(f"tiempo {time.time() - T0:.0f} s")
