# Procedencia: Claude Code (Opus 5.5), 2026-12-21. Prueba PRE-REGISTRADA de la variante C del contramodelo de Puente III.
# Pre-registro: notas/PREREG_20261221_puente_III_varianteC_claude_code.md (escrito y sellado antes de este script).
# Uso: python -I puente_III_varianteC_prereg_claude_code.py N θ.  Código propio (numpy).
import numpy as np, math, sys, time
T0 = time.time()
N = int(sys.argv[1]); TH = float(sys.argv[2]); D = N ** TH; NB = 12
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
ll = lam[n].astype(np.int32) * lam[m]; lm = lam[m].astype(np.int32)
nomed = ~med[n] & ~med[m]
P0 = nomed.mean(); phiO = np.where(nomed, 1.0, -P0 / (1 - P0))          # control: contramodelo original
sig = lambda x: np.where(x == 1, 0, 1 + np.minimum((np.log(x) / math.log(N) * NB).astype(int), NB - 1))
cel = sig(s[n]) * (NB + 1) + sig(s[m])
tot = np.bincount(cel, minlength=(NB + 1) ** 2); sm = np.bincount(cel, weights=nomed, minlength=(NB + 1) ** 2)
P0c = np.divide(sm, tot, out=np.zeros_like(sm), where=tot > 0)
u = 1 / TH
uw = 1 + math.log(u - 1) if u <= 3 else None
print(f"N = {N}, θ = {TH}, D = N^θ = {D:.2f}: P₀ global = {P0:.4f}; P₀ celda áspera = {P0c[0]:.4f} (masa {tot[0] / tot.sum():.4f})")
if P0c[0] > 0.5:
    print("C1: NO CONSTRUIBLE (P₀ de la celda áspera > 1/2)"); print(f"tiempo {time.time() - T0:.0f} s"); sys.exit(0)
malas = (P0c > 0.5) & (tot > 0); malas[0] = False
cc = np.divide(P0c, 1 - P0c, out=np.zeros_like(P0c), where=P0c < 1)
phiC = np.where(malas[cel], 0.0, np.where(nomed, 1.0, -cc[cel]))
a = 1 - ll * phiC
print(f"   celdas con P₀ > 1/2 (a = 1): {int(malas.sum())}, fracción de pares {tot[malas].sum() / tot.sum():.4f}; min a = {a.min():.4f}")
cen = (n > N / 3) & (n < 2 * N / 3); pp = isp[n] & isp[m] & cen
print(f"C2: parejas de primos del tercio central {int(pp.sum())}; Σa = {a[pp].sum():.6f}")
def ap(d, e):
    idx = np.arange(d, N, d) - 1
    return idx[(N - (idx + 1)) % e == 0] if e > 1 else idx
mods = [d for d in [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 16, 24, 27, 32, 48, 64, 81, 96, 125, 128, 243, 256, 343, 384] if d <= D]
pmax = int(primos[primos <= D].max()); mods = sorted(set(mods + [pmax]))
zC, zO = [], []
for d in mods:
    for e in mods:
        if N % math.gcd(d, e): continue
        I = ap(d, e); k = I.size
        if k < 100: continue
        zC.append(abs(phiC[I].sum()) / math.sqrt(k)); zO.append(abs(phiO[I].sum()) / math.sqrt(k))
fC = sum(z <= 4 for z in zC) / len(zC); fO = sum(z <= 4 for z in zO) / len(zO)
print(f"C3: λλ, {len(zC)} pruebas (módulos hasta {pmax}): variante C fracción ≤ 4σ = {fC:.3f} (mediana {sorted(zC)[len(zC)//2]:.2f}, "
      f"máximo {max(zC):.2f}); control original {fO:.3f} (mediana {sorted(zO)[len(zO)//2]:.2f})")
peq = [1, 3, 7, 9, 11, 13, 21]
rI = rU = 0.0; peorI = peorU = None
for d in peq:
    for e in peq:
        if math.gcd(d, e) != 1: continue
        I = ap(d, e); k = I.size
        xI = abs((ll[I] * phiC[I]).sum()) / k; xU = abs((lm[I] * phiC[I]).sum()) / k
        if xI > rI: rI, peorI = xI, (d, e, k)
        if xU > rU: rU, peorU = xU, (d, e, k)
print(f"C4: lista pequeña, máximo |Δ|/cuenta: tipo I {rI:.5f} en {peorI}; unilateral {rU:.5f} en {peorU}")
zm = []
for d in [101, 997, 1009, 4999, 10007]:
    for e in [1, 103, 1013]:
        I = ap(d, e); k = I.size
        if k < 100: continue
        zm += [abs((ll[I] * phiC[I]).sum()) / math.sqrt(k), abs((lm[I] * phiC[I]).sum()) / math.sqrt(k)]
print(f"C4: módulos medios, {len(zm)} pruebas (tipo I y unilateral): fracción ≤ 4σ = {sum(z <= 4 for z in zm) / len(zm):.3f}, máximo {max(zm):.2f}")
print(f"tiempo {time.time() - T0:.0f} s")
