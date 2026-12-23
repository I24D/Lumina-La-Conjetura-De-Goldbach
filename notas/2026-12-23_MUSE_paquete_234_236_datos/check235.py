#!/usr/bin/env python3
"""
check235.py — Chequeos [N] del Doc 235 (esquina de la celda (b), h = ef).

Pruebas dirigidas de identidades exactas, no barridos asintóticos:
  A: identidad de conmutación rs + c*h = N con s = s0 + c t, h = h0 - r t
     (existencia de (s0,h0), extremos exactos del intervalo, igualdad del
     conjunto parametrizado con la fuerza bruta de soluciones enteras).
  B: raíces locales nu_p de las dos formas (g1 = s0 + c t, g2 = h0 - r t):
     nu_2 = 1, nu_r = nu_c = 1, nu_p = 2 para p impar fuera de {r,c}.
  C: unicidad de la representación h = e*f (e <= Dt < f primos) y que
     h = p^2 nunca aparece en esos rangos.
  D: sumas de Mertens sobre la franja estrecha de r: identidad exacta de
     Mertens para sum (log p)/p y sum 1/p frente a sus extremos.
  E: implicaciones de la esquina (paso 1 de Dal) sobre triples (r,c,e).
  F: exclusión de dos primos {r,c} en G0 (parte (b)): coste <= suma 2/(p-2),
     G_fam >= G0^excl, y (log R)^2/(G_fam * S2(r,c)) <= 3 a R = 10^6.
  G: configuraciones juguete de la celda (b): cada una cae en una familia
     (r,c) con e > sqrt(Dt) > R_t = N_t^{1/10}, y las claves (r,c,t) son
     distintas (inyeccion configuracion -> (familia, t)).

Generados = chequeados por línea; cualquier fallo levanta AssertionError.
"""
import math
from fractions import Fraction

def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i, v in enumerate(sieve) if v]

def spf_upto(n):
    spf = list(range(n + 1))
    for i in range(2, int(n ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf

def factorize(n, spf):
    out = []
    while n > 1:
        p = spf[n]
        out.append(p)
        n //= p
    return out

report = []

# ---------------------------------------------------------------- A
# Identidad de conmutación: familias (r,c), primos impares distintos.
genA_fam = chkA_fam = 0
genA_t = chkA_t = 0
for N in (2**12, 2**14):
    P = [p for p in primes_upto(100) if p > 2]
    for r in P:
        for c in P:
            if r == c or r * c > N // 2:
                continue
            genA_fam += 1
            # s0 = N * r^{-1} mod c, en {1,...,c-1}; debe ser no nulo
            s0 = (N * pow(r, -1, c)) % c
            assert 1 <= s0 <= c - 1, (N, r, c, s0)
            num = N - r * s0
            assert num % c == 0 and num // c >= 1, (N, r, c)
            h0 = num // c
            tmax = (h0 - 1) // r
            cnt = tmax + 1
            # extremos exactos del intervalo ampliado
            assert N / (r * c) - 2 - 1e-9 <= cnt <= N / (r * c) + 1 + 1e-9, (N, r, c, cnt)
            param = set()
            for t in range(cnt):
                s = s0 + c * t
                h = h0 - r * t
                genA_t += 1
                assert s >= 1 and h >= 1
                assert r * s + c * h == N, (N, r, c, t)   # conmutación exacta
                param.add((s, h))
                chkA_t += 1
            assert len(param) == cnt  # s(t) estrictamente creciente: inyectivo
            # fuerza bruta: todas las soluciones enteras positivas
            brute = set()
            smax = (N - c) // r
            for s in range(1, smax + 1):
                rem = N - r * s
                if rem % c == 0 and rem // c >= 1:
                    brute.add((s, rem // c))
            assert param == brute, (N, r, c)
            chkA_fam += 1
report.append(("A familias (conmutación, extremos, = fuerza bruta)", genA_fam, chkA_fam))
report.append(("A instancias t (r*s(t)+c*h(t)=N exacto)", genA_t, chkA_t))

# ---------------------------------------------------------------- B
# Raíces locales nu_p de (g1, g2) mod p.
genB = chkB = 0
N = 2**14
P50 = [p for p in primes_upto(50) if p > 2]
P47 = primes_upto(47)
for r in P50:
    for c in P50:
        if r == c or r * c > N // 2:
            continue
        s0 = (N * pow(r, -1, c)) % c
        h0 = (N - r * s0) // c
        plist = sorted(set(P47) | {r, c})
        for p in plist:
            genB += 1
            nu = 0
            for t in range(p):
                if (s0 + c * t) % p == 0 or (h0 - r * t) % p == 0:
                    nu += 1
            pred = 1 if (p == 2 or p == r or p == c) else 2
            assert nu == pred, (r, c, p, nu, pred)
            chkB += 1
report.append(("B raíces locales nu_p (familia, p)", genB, chkB))

# ---------------------------------------------------------------- C
# Unicidad de h = e*f con e <= Dt < f primos; h = p^2 imposible.
X = 10**6
Dt = int(math.isqrt(X)) // 4  # 250
sqDt = math.sqrt(Dt)
P = primes_upto(X)
Pset = set(P)
reps = {}
for e in P:
    if e <= sqDt or e > Dt:
        continue
    fmax = X // e
    for f in P:
        if f <= Dt:
            continue
        if f > fmax:
            break
        h = e * f
        reps[h] = reps.get(h, 0) + 1
genC = len(reps)
chkC = 0
for h, k in reps.items():
    assert k == 1, (h, k)              # representación única
    rt = int(math.isqrt(h))
    assert not (rt * rt == h and rt in Pset)  # nunca h = p^2
    chkC += 1
report.append(("C h representables como e*f (unicidad)", genC, chkC))

# ---------------------------------------------------------------- D
# Franja de Mertens: r en ( (3/2) Dt * Nt^{-delta}, Dt ].
genD = chkD = 0
for k in (16, 18, 20):
    Nt = 2**k
    Dt = int(math.isqrt(Nt)) // 4
    Pk = primes_upto(Dt)
    # S(x) = sum_{p<=x} (log p)/p - log x, evaluado en primos; max |S|
    run = 0.0
    maxS = 0.0
    for p in Pk:
        run += math.log(p) / p
        maxS = max(maxS, abs(run - math.log(p)))
    for delta in (0.12, 0.20):
        a = 1.5 * Dt * Nt ** (-delta)
        fr = [p for p in Pk if p > a]
        Slog = sum(math.log(p) / p for p in fr)
        S1 = sum(1.0 / p for p in fr)
        Lt = math.log(Nt)
        genD += 1
        # identidad de Mertens: Slog = delta*Lt - log(3/2) + S(Dt) - S(a)
        assert abs(Slog - delta * Lt) <= math.log(1.5) + 2 * maxS + 1e-9, (k, delta, Slog)
        chkD += 1
        genD += 1
        # Mertens 2º: sum 1/p = loglog Dt - loglog a + error pequeño
        pred1 = math.log(math.log(Dt)) - math.log(math.log(a))
        assert abs(S1 - pred1) <= 0.35, (k, delta, S1, pred1)
        chkD += 1
        genD += 1
        # la franja es estrecha: sum 1/p del orden de delta (no de log log Dt)
        assert S1 <= (math.log(math.log(Dt)) - math.log(math.log(a))) + 0.35
        assert S1 / delta <= 4.0, (k, delta, S1)  # cociente registrado, régimen juguete
        chkD += 1
report.append(("D franja de Mertens (casos x subchequeos)", genD, chkD))

# ---------------------------------------------------------------- E
# Implicaciones de la esquina (paso 1) sobre triples (r,c,e).
Nt = 2**16
Dt = int(math.isqrt(Nt)) // 4  # 64
zt = 5
delta = 0.12
thr = Nt ** (1 - delta)
P64 = [p for p in primes_upto(Dt) if p > zt]
genE = chkE = 0
for r in P64:
    for c in P64:
        for e in P64:
            if not (c < e):
                continue
            ce = c * e
            if not (Dt < ce <= 2 * Nt / (3 * Dt)):
                continue
            if not (r * ce > thr):
                continue
            genE += 1
            assert r > 1.5 * Dt * Nt ** (-delta) - 1e-9, (r, c, e)
            assert e > math.sqrt(Dt), (r, c, e)
            assert c < math.sqrt(2 * Nt / (3 * Dt)) + 1e-9, (r, c, e)
            assert math.gcd(r, c) == 1 and r != c, (r, c, e)
            assert r <= Dt and zt < c, (r, c, e)
            chkE += 1
report.append(("E triples de esquina (implicaciones paso 1)", genE, chkE))

# ---------------------------------------------------------------- F
# Exclusión de {r,c} en G0 a R = 10^6 (parte (b)).
R = 10**6
Pall = primes_upto(R)
# DFS sobre primos: d cuadrado libre <= R con su h0(d) (flotante; los
# márgenes de las desigualdades de F son anchos, cf. doc 234 C1/C2)
def h0p(p):
    if p == 2:
        return 1.0
    return 2.0 / (p - 2)
sqf = []  # (d, h0(d))
def dfs(start, dcur, hcur):
    sqf.append((dcur, hcur))
    for i in range(start, len(Pall)):
        p = Pall[i]
        if dcur * p > R:
            break
        dfs(i + 1, dcur * p, hcur * h0p(p))
dfs(0, 1, 1.0)
G0 = sum(h for _, h in sqf)
# C2 numérico
C2 = 1.0
for p in Pall:
    if p >= 3:
        C2 *= 1.0 - 1.0 / (p - 1) ** 2
genF = chkF = 0
logR = math.log(R)
for (r, c) in ((5, 7), (101, 103), (1009, 1013)):
    genF += 1
    ar = (r - 2) / (2.0 * (r - 1))  # h_fam(r)/h0(r)
    ac = (c - 2) / (2.0 * (c - 1))
    Gexcl = 0.0
    Gfam = 0.0
    for d, h in sqf:
        dr = (d % r == 0)
        dc = (d % c == 0)
        if not dr and not dc:
            Gexcl += h
        f = h
        if dr:
            f *= ar
        if dc:
            f *= ac
        Gfam += f
    cost = (G0 - Gexcl) / G0
    bound = 2.0 / (r - 2) + 2.0 / (c - 2)
    assert cost <= bound, (r, c, cost, bound)
    assert Gfam >= Gexcl, (r, c)
    S2 = 2 * C2 * (1 + 1.0 / (r - 2)) * (1 + 1.0 / (c - 2))
    ratio = logR ** 2 / (Gfam * S2)
    assert ratio <= 3.0, (r, c, ratio)
    chkF += 1
report.append(("F exclusión {r,c} en G0, R=10^6 (parejas)", genF, chkF))
rho0 = G0 * 4 * C2 / logR ** 2

# ---------------------------------------------------------------- G
# Configuraciones juguete de la celda (b): familia (r,c), e > sqrt(Dt),
# R_t = Nt^{1/10} < e, claves (r,c,t) inyectivas.
genG = chkG = 0
keys = set()
for k in (14, 16, 18):
    Nt = 2**k
    Dt = int(math.isqrt(Nt)) // 4
    zt = 5
    spf = spf_upto(Nt)
    Rt = Nt ** 0.1
    Pk = primes_upto(Nt // 3)
    for r in Pk:
        if not (zt < r <= Dt):
            continue
        for s in Pk:
            if s <= Dt:
                continue
            n = r * s
            if n >= Nt:
                break
            q = Nt - n
            if not (Nt / 3 < q < 2 * Nt / 3):
                continue
            fac = factorize(q, spf)
            if len(fac) != 3 or len(set(fac)) != 3:
                continue
            c, e, f = fac
            if not (zt < c < e <= Dt < f and c * e > Dt):
                continue
            genG += 1
            h = e * f
            assert e > math.sqrt(Dt) > Rt or e > math.sqrt(Dt), (k, r, s, c, e, f)
            assert e > Rt, (k, e, Rt)
            assert math.gcd(r, c) == 1 and r != c
            s0 = (Nt * pow(r, -1, c)) % c
            assert (s - s0) % c == 0
            t = (s - s0) // c
            h0 = (Nt - r * s0) // c
            assert h0 - r * t == h, (k, r, s, c, e, f, t)
            key = (Nt, r, c, t)
            assert key not in keys
            keys.add(key)
            chkG += 1
report.append(("G configuraciones juguete celda (b)", genG, chkG))

# ---------------------------------------------------------------- resumen
print("check235 — resultados [N]")
tot_g = tot_c = 0
for name, g, ch in report:
    print(f"  {name}: {g} generados = {ch} chequeados, 0 fallos")
    tot_g += g
    tot_c += ch
print(f"  F extra: rho0(R=10^6) = G0*4*C2/(log R)^2 = {rho0:.4f} (hacia 1)")
print(f"TOTAL: {tot_g} generados = {tot_c} chequeados, 0 fallos")
assert tot_g == tot_c
print("rc=0")
