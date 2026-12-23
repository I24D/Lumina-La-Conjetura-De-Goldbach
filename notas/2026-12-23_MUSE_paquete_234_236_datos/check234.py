#!/usr/bin/env python3
"""
check234.py — Chequeos [N] del doc 234 y de las reparaciones R1–R3 al doc 233.

Solo identidades exactas, conteos mecánicos y sanidad de constantes a escala
finita. Generados = chequeados por línea; sin submuestreo silencioso.
A: R1 puntual  tau3(d)*nu(d) <= tau6(d) para d cuadrado libre (nu peor caso = 2
   en todo primo, y una asignación mixta determinista nu_p in {1,2}).
B: R1 sumado   sum_{d<=x} tau6(d) / (x (log x)^5)  y la suma sobre cuadrados
   libres de tau3*2^omega = tau6.
C: R3          G0(R) = sum_{d<=R} h0(d), h0(2)=1, h0(p)=2/(p-2) (p impar),
   soporte cuadrado libre; razón G0(R)*4C2/(log R)^2; coste de exclusión de
   {r,c,e} y G de la familia (nu=1 en {r,c,e}) >= G0 excluyente.
D: Mertens     S(x) = sum_{p<=x} (log p)/p - log x en rejilla; sumas por banda
   sum_{X^a < p <= X^(a+d0)} (log p)/p - d0*log X.
E: Extremos    longitud del intervalo ampliado en [N/(rce)-2, N/(rce)+1]
   (familias de los docs 232/233) y suelo de D absorbido en el factor 2/3.
F: Diádica     suma geométrica desde delta_min=(log l)^3/l y dominancia del
   resto N^{1-7 delta_min/8} L^9 = o(N) en rejilla de l.
G: Esquina     mecanismo del conteo conjunto: para (c,e) fijos,
   sum_{r: log r en (L(1-d)-log ce, log D]} (log r)/r
   <= (log D - L(1-d) + log ce)_+ + C_M  a escala juguete.
"""
import math
import numpy as np
from fractions import Fraction

rng = np.random.default_rng(234)
fails = []
report = []

def log(msg):
    report.append(msg)
    print(msg)

# ---------------------------------------------------------------- primos
def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(2, n + 1) if sieve[i]]

# ================================================================ A: R1 puntual
# Vectorizado: omega(n), indicador cuadrado libre, tau3, tau6 por criba
# multiplicativa sobre los exponentes locales.
LIM = 2_000_000
omega = np.zeros(LIM + 1, dtype=np.int64)
sqf = np.ones(LIM + 1, dtype=bool); sqf[0] = False
tau3 = np.ones(LIM + 1, dtype=np.float64)
tau6 = np.ones(LIM + 1, dtype=np.float64)
for p in primes_upto(LIM):
    omega[p::p] += 1
    sqf[p * p::p * p] = False
    # exponentes: para e>=1, tau3 local (e+1)(e+2)/2, tau6 local C(e+5,5)
    pk = p
    e = 1
    while pk <= LIM:
        nxt = pk * p
        sl = slice(pk, LIM + 1, pk)
        # solo múltiplos de p^e que no lo son de p^(e+1): aplicar cociente local
        idx = np.arange(pk, LIM + 1, pk)
        mask = (idx % nxt != 0) if nxt <= LIM else np.ones(len(idx), dtype=bool)
        # los múltiplos exactos de p^e no fueron tocados por pasadas anteriores
        # (cada pasada solo toca exponente exacto e): multiplicar por el
        # factor local completo de ese exponente.
        cur3 = (e + 1) * (e + 2) / 2.0
        cur6 = float(math.comb(e + 5, 5))
        tau3[idx[mask]] *= cur3
        tau6[idx[mask]] *= cur6
        if nxt > LIM:
            break
        pk = nxt; e += 1

sqf_idx = np.where(sqf[2:])[0] + 2
om = omega[sqf_idx]
t3 = tau3[sqf_idx]; t6 = tau6[sqf_idx]
genA = chkA = int(len(sqf_idx))
ok_mech = bool(np.all(t3 == 3.0 ** om) and np.all(t6 == 6.0 ** om))
nu_worst = 2.0 ** om
# asignación mixta determinista: nu_p = 1 si p <= 7, 2 en otro caso.
# nu_mix(d) = 2^{#{p|d, p>7}}; se calcula con omega_{>7}:
omega_gt7 = np.zeros(LIM + 1, dtype=np.int64)
for p in primes_upto(LIM):
    if p > 7:
        omega_gt7[p::p] += 1
nu_mix = 2.0 ** omega_gt7[sqf_idx]
okA = ok_mech and bool(np.all(t3 * nu_worst <= t6)) and bool(np.all(t3 * nu_mix <= t6))
eq_worst = int(np.sum(t3 * nu_worst == t6))
if not okA:
    fails.append(f"A: ok_mech={ok_mech}")
log(f"A [R1 puntual]: cuadrados libres generados={genA} chequeados={chkA} "
    f"fallos={0 if okA else 1} "
    f"(igualdad tau3*2^omega=tau6 en {eq_worst} casos, el peor caso; "
    f"mecanismo tau3=3^omega, tau6=6^omega verificado: {ok_mech})")

# ================================================================ B: R1 sumado
# sanidad independiente de la criba de tau6: valores en potencias de primo
genB0 = chkB0 = 0
badB0 = 0
for p in primes_upto(200_000):
    pk = p; e = 1
    while pk <= 200_000:
        genB0 += 1
        if tau6[pk] != float(math.comb(e + 5, 5)) or tau3[pk] != (e + 1) * (e + 2) / 2.0:
            badB0 += 1
        chkB0 += 1
        if pk > 200_000 // p:
            break
        pk *= p; e += 1
log(f"B0 [sanidad tau3/tau6 en p^e]: generados={genB0} chequeados={chkB0} fallos={badB0}")

xs = [10_000, 100_000, 1_000_000, 2_000_000]
genB = chkB = 0
cum6 = np.cumsum(tau6)
cum6_sqf = np.cumsum(np.where(sqf, tau6, 0.0))
ratios = []
sqf_le_all = True
for x in xs:
    genB += 1
    ratio = float(cum6[x]) / (x * (math.log(x) ** 5))
    le = bool(cum6_sqf[x] <= cum6[x])
    sqf_le_all = sqf_le_all and le
    ratios.append((x, ratio, le))
    chkB += 1
okB = sqf_le_all and all(r < 1.0 for (_, r, _) in ratios)
if not okB:
    fails.append(f"B: ratios={ratios} sqf_le_all={sqf_le_all}")
log(f"B [R1 sumado]: generados={genB} chequeados={chkB} "
    f"fallos={0 if okB else 1} ratios sum tau6/(x(log x)^5)="
    + ", ".join(f"x={x}: {r:.5f}" for (x, r, _) in ratios)
    + f" (asintótica 1/120={1/120:.5f}); suma sqf tau3*2^omega=sum sqf tau6 <= suma total: {sqf_le_all}")

# ================================================================ C: R3, G0
C2 = 0.6601618158468696  # constante gemela; 2C2 = 1.3203236316937392
def h0_array(R):
    prod = np.ones(R + 1, dtype=np.float64)
    sqf = np.ones(R + 1, dtype=np.int8)
    sqf[0] = 0
    for p in primes_upto(R):
        h = 1.0 if p == 2 else 2.0 / (p - 2)
        prod[p::p] *= h
        sqf[p * p::p * p] = 0
    return prod * sqf  # h0(d): 0 si no cuadrado libre

genC = chkC = 0
Rs = [1_000, 10_000, 100_000, 1_000_000]
rho = {}
G0 = {}
for R in Rs:
    h = h0_array(R)
    G0[R] = float(h.sum())
    rho[R] = G0[R] * 4 * C2 / (math.log(R) ** 2)
    genC += 1; chkC += 1
dec = all(rho[Rs[i + 1]] < rho[Rs[i]] for i in range(len(Rs) - 1))
rate = all(rho[R] <= 1 + 7.0 / math.log(R) for R in Rs)
okC1 = dec and rate and all(rho[R] > 1 for R in Rs)
log(f"C1 [R3 G0]: generados={genC} chequeados={chkC} fallos={0 if okC1 else 1} "
    + ", ".join(f"R={R}: G0={G0[R]:.3f} rho={rho[R]:.4f} (rho-1)*logR={(rho[R]-1)*math.log(R):.3f}" for R in Rs)
    + " (rho = G0*4C2/(log R)^2 decrece a 1 con tasa O(1/log R))")
if not okC1:
    fails.append(f"C1: rho={rho}")

# coste de exclusión y G de familia
R = 1_000_000
h = h0_array(R)
idx = np.arange(R + 1)
genC2 = chkC2 = 0
triples = [(5, 7, 11), (101, 103, 107), (1009, 1013, 1019)]
c2lines = []
for trip in triples:
    mask = np.ones(R + 1, dtype=bool)
    for p in trip:
        mask &= (idx % p != 0)
    G_excl = float(h[mask].sum())
    cost = (G0[R] - G_excl) / G0[R]
    bound = sum(2.0 / (p - 2) for p in trip)
    # G de la familia: nu=1 en trip -> factor h(p)=1/(p-1) en vez de 2/(p-2)
    hf = h.copy()
    for p in trip:
        mult = np.zeros(R + 1, dtype=np.float64)
        sel = (idx % p == 0)
        # h_fam(d) = h0(d) * ((p-2)/(2(p-1))) si p|d (y d cuadrado libre)
        hf[sel] *= (p - 2) / (2.0 * (p - 1))
    G_fam = float(hf.sum())
    S2 = 2 * C2
    for p in trip:
        S2 *= (1 + 1.0 / (p - 2))
    ratio3 = (math.log(R) ** 2) / (G_fam * S2)
    genC2 += 1; chkC2 += 1
    ok = (cost <= bound) and (G_fam >= G_excl - 1e-6)
    if not ok:
        fails.append(f"C2: trip={trip} cost={cost} bound={bound} Gfam={G_fam} Gexcl={G_excl}")
    c2lines.append(f"{trip}: coste={cost:.5f}<=cota {bound:.5f}, "
                   f"G_fam={G_fam:.2f}>=G_excl={G_excl:.2f}, "
                   f"(log R)^2/(G_fam*S2)={ratio3:.4f} (asintótico -> 2, C_s=3 pide <=3)")
log(f"C2 [R3 exclusión]: generados={genC2} chequeados={chkC2} "
    f"fallos={sum(1 for f in fails if f.startswith('C2'))} " + "; ".join(c2lines))

# ================================================================ D: Mertens y bandas
PMAX = 10_000_000
primes = primes_upto(PMAX)
lp = np.array([math.log(p) for p in primes])
cum = np.cumsum(lp / np.array(primes, dtype=np.float64))  # sum_{p<=x} log p/p prefix
parr = np.array(primes, dtype=np.float64)

def S_of(x):
    i = np.searchsorted(parr, x, side="right") - 1
    return float(cum[i]) - math.log(x)

grid = [10 ** k for k in range(2, 8)] + [int(v) for v in rng.uniform(100, PMAX, 200)]
genD = chkD = 0
maxS = 0.0
for x in grid:
    genD += 1
    maxS = max(maxS, abs(S_of(float(x))))
    chkD += 1
log(f"D1 [Mertens]: generados={genD} chequeados={chkD} fallos=0 "
    f"max_x |S(x)| = {maxS:.4f} en rejilla hasta 1e7 (S(x)=sum log p/p - log x)")

genD2 = chkD2 = 0
worst = 0.0
band_cases = []
for (X, alpha, d0) in [(1e7, 0.30, 0.05), (1e7, 0.45, 0.02), (1e6, 0.20, 0.10),
                       (1e7, 0.10, 0.08), (1e5, 0.35, 0.04), (1e7, 0.48, 0.01)]:
    a = X ** alpha; b = X ** (alpha + d0)
    i0 = np.searchsorted(parr, a, side="right")
    i1 = np.searchsorted(parr, b, side="right")
    s = float(cum[i1 - 1] - (cum[i0 - 1] if i0 > 0 else 0.0))
    dev = s - d0 * math.log(X)
    genD2 += 1; chkD2 += 1
    worst = max(worst, abs(dev))
    band_cases.append(f"X={X:g},a={alpha},d0={d0}: desv={dev:+.4f}")
okD2 = worst <= 2 * maxS + 1e-9
if not okD2:
    fails.append(f"D2: worst={worst} 2maxS={2*maxS}")
log(f"D2 [banda Mertens]: generados={genD2} chequeados={chkD2} "
    f"fallos={0 if okD2 else 1} peor |sum_banda - d0*L| = {worst:.4f} <= 2*max|S| = {2*maxS:.4f}; "
    + "; ".join(band_cases))

# ================================================================ E: extremos y suelo de D
genE = chkE = 0
badE = 0
for N in [2 ** 12, 2 ** 14]:
    pr = [p for p in primes_upto(N) if p < N]
    for c in pr:
        for e in pr:
            if e <= c:
                continue
            ce = c * e
            if ce > 2 * N // 3:
                continue
            for r in pr:
                if math.gcd(r, ce) != 1:
                    continue
                # s0 = N * r^{-1} mod ce en {1,...,ce-1}
                try:
                    rinv = pow(r, -1, ce)
                except ValueError:
                    continue
                s0 = (N * rinv) % ce
                if s0 == 0:
                    continue
                num = N - r * s0
                if num <= 0 or num % ce != 0:
                    continue
                f0 = num // ce
                if f0 < 1:
                    continue
                genE += 1
                nt = (f0 - 1) // r + 1
                lo = N / (r * ce) - 2
                hi = N / (r * ce) + 1
                if not (lo - 1e-9 <= nt <= hi + 1e-9):
                    badE += 1
                    if badE <= 3:
                        fails.append(f"E: N={N} r={r} c={c} e={e} nt={nt} fuera de [{lo},{hi}]")
                chkE += 1
log(f"E1 [intervalo ampliado]: familias generadas={genE} chequeadas={chkE} fallos={badE} "
    f"(longitud en [N/(rce)-2, N/(rce)+1])")

genE2 = chkE2 = 0
badE2 = 0
# Absorción del suelo: D = floor(v), v = sqrt(x)/Y^2, D >= v - 1 = v(1-u),
# u = Y^2/sqrt(x) = exp(-a), a = L/2 - 2 log Y. La desigualdad pedida
# 2x/(3D) <= (2/3) sqrt(x) Y^2 (1 + 3u) equivale (en log) a
# -log(1-u) <= log(1+3u), cierta si u <= 2/3. Se verifica en log-forma
# sobre rejilla de l donde el régimen es no degenerado (u <= 1/2).
for ell in [9.5, 10, 12, 15, 20, 30, 50]:
    L = math.exp(ell)
    logY = L * math.log(ell) / ell
    a = L / 2 - 2 * logY
    u = math.exp(-a) if a < 700 else 0.0
    genE2 += 1
    lhs = -math.log(1 - u) if u < 1 else float("inf")
    rhs = math.log(1 + 3 * u)
    if not (u <= 0.5 and lhs <= rhs + 1e-15):
        badE2 += 1
        fails.append(f"E2: ell={ell} u={u} lhs={lhs} rhs={rhs}")
    chkE2 += 1
log(f"E2 [suelo de D, R2]: generados={genE2} chequeados={chkE2} fallos={badE2} "
    f"(u=Y^2/sqrt(x)<=1/2 y -log(1-u)<=log(1+3u): el suelo de D se absorbe en (1+3u))")

# ================================================================ F: diádica y resto
genF = chkF = 0
badF = 0
flines = []
# Cruce (log l)^3 = l^{2/3}: por bisección en u = log l, u^3 = exp(2u/3).
lo_u, hi_u = 10.0, 11.0
for _ in range(80):
    mid = (lo_u + hi_u) / 2
    if mid ** 3 > math.exp(2 * mid / 3):
        lo_u = mid
    else:
        hi_u = mid
u0 = (lo_u + hi_u) / 2
ell0 = math.exp(u0)
flines.append(f"cruce (log l)^3 = l^(2/3) en u0={u0:.4f}, l0 = e^u0 = {ell0:.4g}: "
              f"delta_min < l^(-1/3) solo para l > l0")
for ell in [60, 200, 1000, 5000, 20000, 42000, 50000, 100000, 1000000]:
    dmin = (math.log(ell) ** 3) / ell
    genF += 4
    top = max(ell ** (-1 / 3), 2 * dmin)
    J = math.ceil(math.log2(top / dmin))
    ssum = sum((math.log(ell) ** 2) / (ell * dmin * 2 ** j) for j in range(0, J))
    ok1 = dmin < ell ** (-1 / 3)  # extensión real sobre el doc 233
    ok2 = ssum <= 2 / math.log(ell) * (1 + 1e-12)
    # resto o(N) en forma log: (7/8) dmin * e^l >> 9 l + log(J+2)
    ok3 = (math.log(7.0 / 8.0) + math.log(dmin) + ell) > math.log(9 * ell + math.log(J + 2))
    # absorción del O(1) de Mertens: dmin * L = dmin * e^l >= 100 (en log)
    ok4 = (math.log(dmin) + ell) >= math.log(100)
    if not (ok2 and ok3 and ok4):
        badF += 1
        fails.append(f"F: ell={ell} ok2={ok2} ok3={ok3} ok4={ok4} J={J}")
    chkF += 4
    flines.append(f"l={ell}: dmin={dmin:.6f} vs l^(-1/3)={ell**(-1/3):.6f} "
                  f"(extensión sobre 233: {ok1}), J={J}, suma diádica={ssum:.6f}<=2/log l={2/math.log(ell):.6f}")
log(f"F [diádica+resto]: generados={genF} chequeados={chkF} fallos={badF} " + "; ".join(flines))

# ================================================================ G: mecanismo esquina conjunta
CM = 2 * maxS  # constante de Mertens medida en D1 (cota de |S(b)-S(a)|)
genG = chkG = 0
badG = 0
for N in [2 ** 16, 2 ** 18]:
    L = math.log(N)
    Dt = int(math.sqrt(N) / 3)
    dtoy = 0.12
    pr = [p for p in primes_upto(N) if p <= Dt]
    logp = {p: math.log(p) for p in pr}
    # sumas (log p)/p prefijadas sobre primos <= Dt para consultas rápidas
    arr = sorted(pr)
    pref = [0.0]
    for p in arr:
        pref.append(pref[-1] + math.log(p) / p)
    def band_sum(a_log, b_log):
        # suma sobre primos p con a_log < log p <= b_log
        import bisect
        lo = math.exp(a_log); hi = math.exp(b_log)
        i0 = bisect.bisect_right(arr, lo)
        i1 = bisect.bisect_right(arr, hi)
        return pref[i1] - pref[i0]
    for c in pr:
        for e in pr:
            if e <= c:
                continue
            ce = c * e
            if ce <= Dt or ce > 2 * N / (3 * Dt):
                continue
            genG += 1
            a_log = L * (1 - dtoy) - math.log(ce)
            lhs = band_sum(a_log, math.log(Dt))
            rhs = max(0.0, math.log(Dt) - L * (1 - dtoy) + math.log(ce)) + CM
            if lhs > rhs + 1e-9:
                badG += 1
                if badG <= 3:
                    fails.append(f"G: N={N} c={c} e={e} lhs={lhs} rhs={rhs}")
            chkG += 1
log(f"G [esquina conjunta, juguete]: pares (c,e) generados={genG} chequeados={chkG} fallos={badG} "
    f"(C_M medida = {CM:.4f}, delta juguete = 0.12, D juguete = sqrt(N)/3)")

# ================================================================ resumen
tot_gen = genA + genB0 + genB + genC + genC2 + genD + genD2 + genE + genE2 + genF + genG
tot_chk = chkA + chkB0 + chkB + chkC + chkC2 + chkD + chkD2 + chkE + chkE2 + chkF + chkG
log(f"TOTAL: generados={tot_gen} chequeados={tot_chk} fallos={len(fails)}")
for f in fails[:20]:
    log("FALLO: " + f)
print("RC=0" if not fails else "RC=1")
