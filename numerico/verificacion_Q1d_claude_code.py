# Procedencia: Claude Code (claude-opus-5-5), 2026-12-18. Comprobaciones N1–N4 del pre-registro
# notas/PREREG_20261218_Q1d_LemaA1_fase_multiplicada_claude_code.md (sha256 d125a8b7…).
# Independiente de los scripts de LUMINA (no se ejecutan). Evidencia numérica, no prueba.
import math, random
from math import gcd
from fractions import Fraction as Fr

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

def cd_of(u, v):
    c = (-pow(v, -1, u)) % u            # ud - vc = 1, 0 <= c < u
    d = (1 + v * c) // u
    assert u * d - v * c == 1
    return c, d

# ---------- N1: primitividad y coordenadas ----------
fails = checks = 0
for u in range(2, 40):
    for v in range(2, 35):
        if gcd(u, v) != 1: continue
        c, d = cd_of(u, v)
        for H in range(2, 61):
            f, rint = divmod(H * c, u)
            for k in (-4, -3, -1, 1, 2, 5):
                for hp in (-3, 1, 2, 5, 7):
                    j = hp - f * k
                    Q1, Q2 = u * j + H * k * c, v * j + H * k * d
                    ok_coord = (Q1 == u * hp + k * rint) and (u * Q2 - v * Q1 == H * k)
                    prim = gcd(Q1, Q2) == 1
                    rule = gcd(hp, k) == 1 and gcd(hp - f * k, H) == 1
                    checks += 1
                    if not ok_coord or prim != rule: fails += 1
print(f"N1 primitividad/coordenadas: {checks} casos, {fails} fallos")

# ---------- N2: fase {Hc/u} y f mod m con H muy compuesto ----------
def n2(H, A=150, B=400, m=6, bins=10):
    cnt = [[0] * m for _ in range(bins)]
    tot = degen = bigg = 0
    for u in range(A, 16 * A + 1):
        g = gcd(H, u)
        for v in range(B, 2 * B + 1):
            if gcd(u, v) != 1: continue
            c, _ = cd_of(u, v)
            f, rint = divmod(H * c, u)
            tot += 1
            if u % (u // g) == 0 and g == u: degen += 1      # u | H -> r = 0
            if g * g >= A: bigg += 1
            cnt[min(bins - 1, rint * bins // u)][f % m] += 1
    exp = tot / (bins * m)
    dev = max(abs(x - exp) / exp for row in cnt for x in row)
    return tot, dev, degen / tot, bigg / tot

for H in (30030, 2**10 * 3**5):
    tot, dev, fdeg, fbig = n2(H)
    print(f"N2 H={H}: P={tot}, desviación máx. relativa={dev:.4f}, frac(u|H)={fdeg:.5f}, frac(gcd(H,u)>=sqrt(A))={fbig:.4f}")

# ---------- N3: anulación semiprima T_F + W_0 = 0 ----------
def Fcut(x):
    return 0.0 if x <= 0.25 else 1.0 if x >= 1/3 else (x - 0.25) * 12
N = 10**12; L = math.log(N); delta = 0.05
lo_p, hi_p = N ** delta, N ** (0.5 - delta)
random.seed(20261218)
P = primes_upto(2_000_000)
P_band = [p for p in P if lo_p < p <= hi_p]
def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
fails = done = 0
while done < 3000:
    p = random.choice(P_band)
    r0 = random.randint(N // (3 * p) + 1, (2 * N) // (3 * p) - 1)
    r = r0
    while not is_prime(r): r += 1
    n = p * r
    if not (N / 3 < n < 2 * N / 3) or r <= p: continue
    # T_F(n) = sum_{d|n} mu(d) log(n/d) F(log d / L), divisores 1, p, r, pr
    TF = (math.log(n) * Fcut(0.0) - math.log(r) * Fcut(math.log(p) / L)
          - math.log(p) * Fcut(math.log(r) / L) + 0.0)
    # W_0(n): marcas p' in P_band con p'|n -> solo p (r > N^(1/2-delta)); a | n/p = r con K(log a/L) != 0 -> solo a = 1
    assert r > hi_p
    W0 = math.log(p) + Fcut(math.log(p) / L) * math.log(n / p)
    done += 1
    if abs(TF + W0) > 1e-9: fails += 1
print(f"N3 anulación semiprima: {done} semiprimos reales en la banda, {fails} fallos")

# ---------- N4: identidad de Euler de BIL ----------
PR = primes_upto(200)
fails = 0
for _ in range(2000):
    z = random.randint(2, 60)
    Nset = {2} | {p for p in PR[1:] if random.random() < 0.3}
    Z = Fr(1); C = Fr(1); tail = Fr(1); S = Fr(1); corr = Fr(1)
    for s in PR:
        if s <= z: Z *= (1 - Fr(1 if s in Nset else 2, s))
        if s <= z or s in Nset: C *= Fr(s, s - 1)
        if s > z and s not in Nset: tail *= (1 - Fr(1, (s - 1) ** 2))
        S *= Fr(s, s - 1) if s in Nset else (1 - Fr(1, (s - 1) ** 2))
        if s > z and s in Nset: corr *= Fr(s, s - 1)
    if Z * C * C * tail != S * corr: fails += 1
print(f"N4 identidad de Euler BIL: 2000 casos (primos <= 200), {fails} fallos")
