# Procedencia: Claude Code (Opus 5.5), 2026-12-21. Hipótesis Puente III: contramodelo que respeta Chowla binaria de
# reflexión con módulos ≤ N^θ, los datos de tipo I y los momentos λ unilaterales, sin parejas de primos.
# Pre-registro: notas/PREREG_20261221_puente_III_contramodelo_claude_code.md. Código propio (numpy).
import numpy as np, math, sys, time
T0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000_000
TH = 0.25
isp = np.ones(N + 1, bool); isp[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if isp[i]: isp[i*i::i] = False
primos = np.nonzero(isp)[0]
Om = np.zeros(N + 1, np.int8)
for p in primos:
    pk = int(p)
    while pk <= N:
        Om[pk::pk] += 1; pk *= int(p)
lam = (1 - 2 * (Om % 2)).astype(np.int8)
def medio(th):
    Y1, Y2 = N ** th, N ** 0.5
    med = np.zeros(N + 1, bool)
    for p in primos[(primos > Y1) & (primos <= Y2)]: med[p::p] = True
    return med
n = np.arange(1, N); m = N - n
ln, lm = lam[n].astype(np.int32), lam[m].astype(np.int32); ll = ln * lm
med = medio(TH); nomed = ~med[n] & ~med[m]
P0 = nomed.mean(); c = P0 / (1 - P0)
phi = np.where(nomed, 1.0, -c)
a = 1 - ll * phi                     # contramodelo
aS = 1 - ll                          # contramodelo de Selberg
print(f"N = {N}, θ = {TH}: P₀ = {P0:.4f}, c = {c:.4f}, min a = {a.min():.4f} (≥ 0: {a.min() >= -1e-12})")
cen = (n > N / 3) & (n < 2 * N / 3); pp = isp[n] & isp[m] & cen
print(f"P1: parejas de primos en el tercio central: verdadero {int(pp.sum())}, contramodelo Σa = {a[pp].sum():.6f}")
def prueba(d, e, f):
    msk = (n % d == 0) & (m % e == 0); k = int(msk.sum())
    return k, float((f * msk).sum())
peq = [1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 6, 10, 15, 21, 35]
med_mod = [101, 997, 1009, 4999, 10007, 7919, 3001, 503]
res = {"llpeq": [], "tipoI": [], "uni": [], "selberg": []}
for d in peq:
    for e in peq:
        if math.gcd(d, e) and N % math.gcd(d, e) == 0 and d * e <= N ** (2 * TH) * 1.0001 and d <= N ** TH and e <= N ** TH:
            k, D = prueba(d, e, (a - 1) * ll); res["llpeq"].append((d, e, k, D))
            k, DS = prueba(d, e, (aS - 1) * ll); res["selberg"].append((d, e, k, DS))
for d in [1, 3, 7] + med_mod:
    for e in [1, 5, 11] + med_mod[:4]:
        if N % math.gcd(d, e) == 0:
            k, D = prueba(d, e, a - 1); res["tipoI"].append((d, e, k, D))
            k, D = prueba(d, e, (a - 1) * ln); res["uni"].append((d, e, k, D))
for nom, L in res.items():
    if nom == "selberg":
        r = [abs(D) / k for d, e, k, D in L if k]
        print(f"P3 {nom}: {len(L)} pruebas, |Δ|/cuenta mínimo {min(r):.3f}, mediana {sorted(r)[len(r)//2]:.3f}")
    else:
        z = [abs(D) / math.sqrt(k) for d, e, k, D in L if k]
        frac = sum(x <= 4 for x in z) / len(z)
        print(f"P2 {nom}: {len(L)} pruebas, |Δ|/√cuenta: mediana {sorted(z)[len(z)//2]:.2f}, máximo {max(z):.2f}, "
              f"fracción ≤ 4: {frac:.3f}")
print("P4: θ, P₀ empírico, (2θ)², error relativo")
cruce = None; prev = None
for th in [0.20, 0.25, 0.30, 0.33, 0.35, 0.37, 0.40, 0.45]:
    md = medio(th); p0 = float((~md[n] & ~md[m]).mean())
    print(f"   {th:.2f}  {p0:.4f}  {(2*th)**2:.4f}  {abs(p0 - (2*th)**2) / (2*th)**2:+.3f}")
    if prev and prev[1] <= 0.5 < p0: cruce = prev[0] + (0.5 - prev[1]) * (th - prev[0]) / (p0 - prev[1])
    prev = (th, p0)
print(f"P4: cruce P₀ = 1/2 en θ ≈ {cruce:.3f} (asintótico 1/(2√2) = {1/(2*math.sqrt(2)):.3f})" if cruce else "P4: sin cruce en la malla")
print(f"tiempo {time.time() - T0:.0f} s")
