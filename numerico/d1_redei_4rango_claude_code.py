# -*- coding: utf-8 -*-
"""
D1: 4-rango de Cl(Q(sqrt(-(N-p)))) y símbolos de Rédei, con control de fuga, modelo nulo y N reservados.
Agente: Claude Code (claude-opus-5-5), 2026-12-18.
Pre-registro: notas/PREREG_20261218_D1_redei_4rango_claude_code.md (escrito antes de ejecutar T y J).

Partes:
  Q  dominio de Q2.1 en cuadrados: A(k²) = (1 − λ(k))/2; con corte simétrico, (1 + λ(m))·A_sym(m) = 1_□(m).
  V  Rédei contra el grupo de clases calculado por composición de formas (independiente); Lema R4 término a término.
  M  modelo sin condicionar: E[2^{r₄} | t] frente a 2 − 2^{1−t}.
  D  desarrollo, N = 10⁶ (no cuenta en la decisión).
  T, J  N reservados: estratos t = ω(n), lado de los primos contra el nulo; símbolo (q₁*/q₂) en t = 2; Ψ.
Uso: uv run --system-certs --no-project --with numpy python -I -u d1_redei_4rango_claude_code.py [salida.txt]
"""
import sys, math, random, time
from array import array
from fractions import Fraction as Fr
import numpy as np

OUT = open(sys.argv[1], "w", encoding="utf-8") if len(sys.argv) > 1 else None
def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    if OUT: OUT.write(s + "\n"); OUT.flush()

T0 = time.time()
LMAX = 5_000_000
sp = np.zeros(LMAX + 1, dtype=np.int32)
for i in range(2, int(LMAX ** 0.5) + 1):
    if sp[i] == 0:
        v = sp[i * i::i]; v[v == 0] = i
z = sp == 0; sp[z] = np.arange(LMAX + 1, dtype=np.int32)[z]
spf = array("i"); spf.frombytes(sp.tobytes()); del sp, z

def factor(n):
    """primos distintos de n y si n es libre de cuadrados"""
    qs = []
    while n > 1:
        p = spf[n]; n //= p
        if n % p == 0: return qs, False
        qs.append(p)
    return qs, True

def Omega(n):
    k = 0
    while n > 1: n //= spf[n]; k += 1
    return k

# ---------------------------------------------------------------- Q
say("== (Q) Dominio de Q2.1 en cuadrados")
def divisors_from(fac):
    ds = [1]
    for p, e in fac:
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return ds
def fac_of(n):
    out = {}
    while n > 1:
        p = spf[n]; n //= p; out[p] = out.get(p, 0) + 1
    return sorted(out.items())
lam = lambda n: (-1) ** Omega(n)
bad = 0; nsq = 0
for k in range(1, 1001):
    m = k * k
    fac = [(p, 2 * e) for p, e in fac_of(k)]
    ds = divisors_from(fac)
    A = sum(lam(e) for e in ds if e < k)
    Asym = Fr(A) + Fr(lam(k), 2)
    nsq += 1
    if A != (1 - lam(k)) // 2 or (1 + lam(m)) * A != 1 - lam(k) or (1 + lam(m)) * Asym != 1: bad += 1
A4 = sum(lam(e) for e in (1, 2, 4) if e < 2)
say(f"  m = k², k ≤ 1000: {nsq} cuadrados, fallos {bad};  m = 4: A = {A4}, (1+λ(4))·A = {(1 + lam(4)) * A4}")
assert bad == 0 and (1 + lam(4)) * A4 == 2

# ---------------------------------------------------------------- utilidades de Rédei
def symmat(qs):
    t = len(qs); st = [q if q % 4 == 1 else -q for q in qs]
    X = [[1] * t for _ in range(t)]
    for i in range(t):
        for j in range(t):
            if i != j:
                q = qs[j]
                X[i][j] = 1 if pow(st[i] % q, (q - 1) // 2, q) == 1 else -1
    return X
def redei_count(X):
    """# de S ⊆ [t] con (D_S/q_j) = 1 ∀ j ∉ S y (D_{S^c}/q_i) = 1 ∀ i ∈ S  (= 2^{r₄+1})"""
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
def expansion(X):
    """Σ_S Σ_{T⊆S^c} Σ_{U⊆S} Π_{j∈T}(D_S/q_j)·Π_{i∈U}(D_{S^c}/q_i); devuelve (total, ok_término_recíproco)"""
    t = len(X); full = (1 << t) - 1; tot = 0; recip_ok = True
    for S in range(1 << t):
        Sc = full ^ S
        colS = [1] * t   # (D_S/q_j)
        rowSc = [1] * t  # (D_{S^c}/q_i)
        for j in range(t):
            if (Sc >> j) & 1:
                pr = 1
                for i in range(t):
                    if (S >> i) & 1: pr *= X[i][j]
                colS[j] = pr
        for i in range(t):
            if (S >> i) & 1:
                pr = 1
                for j in range(t):
                    if (Sc >> j) & 1: pr *= X[j][i]
                rowSc[i] = pr
        T = Sc
        while True:
            pT = 1
            for j in range(t):
                if (T >> j) & 1: pT *= colS[j]
            U = S
            while True:
                pU = 1
                for i in range(t):
                    if (U >> i) & 1: pU *= rowSc[i]
                tot += pT * pU
                if T == Sc and U == S and 0 < S < full and pT * pU != 1: recip_ok = False
                if U == 0: break
                U = (U - 1) & S
            if T == 0: break
            T = (T - 1) & Sc
    return tot, recip_ok

# ---------------------------------------------------------------- V
say("== (V) Rédei contra el grupo de clases (composición de formas), n ≡ 3 (4) libre de cuadrados, n ≤ 12000")
def norm_b(a, b): return b + 2 * ((a - b) // (2 * a)) * a
def reduce_f(a, b, D):
    b = norm_b(a, b); c = (b * b - D) // (4 * a)
    while a > c:
        a, b, c = c, -b, a
        b = norm_b(a, b); c = (b * b - D) // (4 * a)
    if a == c and b < 0: b = -b
    return (a, b, c)
def egcd(a, b):
    x0, x1, y0, y1 = 1, 0, 0, 1
    while b:
        q = a // b; a, b = b, a - q * b; x0, x1 = x1, x0 - q * x1; y0, y1 = y1, y0 - q * y1
    if a < 0: a, x0, y0 = -a, -x0, -y0
    return x0, y0, a
def compose(f1, f2, D):
    """Cohen, Algoritmo 5.4.7"""
    a1, b1, c1 = f1; a2, b2, c2 = f2
    if a1 > a2: a1, b1, c1, a2, b2, c2 = a2, b2, c2, a1, b1, c1
    s = (b1 + b2) // 2; nn = b2 - s
    if a2 % a1 == 0: y1, d = 0, a1
    else:
        u, v, d = egcd(a2, a1); y1 = u
    if s % d == 0: y2, x2, d1 = -1, 0, d
    else:
        u, v, d1 = egcd(s, d); x2, y2 = u, -v
    v1, v2 = a1 // d1, a2 // d1
    r = (y1 * y2 * nn - x2 * c2) % v1
    b3 = b2 + 2 * v2 * r; a3 = v1 * v2
    assert (b3 * b3 - D) % (4 * a3) == 0
    return reduce_f(a3, b3, D)
def forms(n):
    D = -n; out = []; a = 1
    while 3 * a * a <= n:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a) == 0:
                c = (b * b - D) // (4 * a)
                if c < a or (a == c and b < 0) or math.gcd(math.gcd(a, b), c) != 1: continue
                out.append((a, b, c))
        a += 1
    return out
nV = 0; badV = 0; badE = 0; badG = 0; dist = {}
for n in range(3, 12001, 4):
    qs, sq = factor(n)
    if not sq: continue
    D = -n; t = len(qs)
    Fm = forms(n); h = len(Fm); I = (1, 1, (1 + n) // 4)
    assert I in Fm
    c2 = c4 = 0
    for f in Fm:
        g2 = compose(f, f, D); g4 = compose(g2, g2, D)
        c2 += g2 == I; c4 += g4 == I
    # comprobaciones de grupo
    f = Fm[-1]
    if compose(f, I, D) != f or compose(f, (f[0], -f[1], f[2]), D) != I: badG += 1
    g = I
    for _ in range(h): g = compose(g, f, D)
    if g != I: badG += 1
    if c2 != 2 ** (t - 1): badG += 1
    r4pow = Fr(c4, c2)
    X = symmat(qs); c = redei_count(X)
    if Fr(c, 2) != r4pow: badV += 1
    if t <= 5:
        tot, rok = expansion(X)
        Osc = tot - (2 * 2 ** t + 2 * (2 ** t - 2))
        if tot != 2 ** t * c or not rok or r4pow != 2 - Fr(2, 2 ** t) + Fr(Osc, 2 ** (t + 1)): badE += 1
    nV += 1; dist[(t, int(r4pow))] = dist.get((t, int(r4pow)), 0) + 1
say(f"  casos {nV}; fallos: grupo (identidad, inversos, f^h, |Cl[2]| = 2^(t−1)) {badG}; Rédei ≠ |Cl[4]|/|Cl[2]| {badV};"
    f" desarrollo R4 (t ≤ 5, término recíproco = 1) {badE}")
say("  distribución (t, 2^r₄):", dict(sorted(dist.items())))
assert badG == 0 and badV == 0 and badE == 0

def feats(n):
    qs, sq = factor(n)
    if not sq: return None
    t = len(qs); X = symmat(qs); c = redei_count(X)
    assert c >= 2 and c & (c - 1) == 0
    x2 = X[0][1] if t == 2 else 0
    return t, c / 2, x2

def mstats(v):
    k = len(v)
    if k == 0: return 0, 0.0, 0.0
    m = sum(v) / k
    var = sum((x - m) ** 2 for x in v) / (k - 1) if k > 1 else 0.0
    return k, m, var

# ---------------------------------------------------------------- M
say("== (M) Modelo sin condicionar: n ≡ 3 (4) libre de cuadrados en [10⁶, 2·10⁶)")
byt = {}
for n in range(1_000_003, 2_000_000, 4):
    f = feats(n)
    if f: byt.setdefault(min(f[0], 6), []).append(f[1])
okM = True
for t in sorted(byt):
    k, m, var = mstats(byt[t]); pred = 2 - 2 ** (1 - t)
    se = math.sqrt(var / k) if k > 1 else 0.0
    zz = (m - pred) / se if se > 0 else 0.0
    flag = "" if (k < 500 or abs(zz) <= 3 or se == 0) else "  <-- FALLA"
    if flag: okM = False
    say(f"  t = {t}{'+' if t == 6 else ' '}: casos {k:7d}, media 2^r₄ = {m:.5f}, predicho {pred:.5f}, z = {zz:+.2f}{flag}")
say(f"  M: {'se cumple' if okM else 'FALLA'} (t = 6+ agrupa t ≥ 6; la predicción usa t = 6 en ese estrato)")
say(f"  tiempo {time.time() - T0:.0f} s")

# ---------------------------------------------------------------- T, J
def run_N(N, tag):
    rows_P = []
    for p in range(51, N // 2 + 1):
        if spf[p] != p or N % p == 0: continue
        n = N - p
        if n % 4 != 3: continue
        f = feats(n)
        if f: rows_P.append(f)
    cand = [m for m in range(51, N // 2 + 1, 2)
            if spf[m] != m and spf[m] > 50 and math.gcd(m, N) == 1 and (N - m) % 4 == 3]
    rng = random.Random(N); rng.shuffle(cand)
    rows_0 = []
    for m in cand:
        f = feats(N - m)
        if f: rows_0.append(f)
        if len(rows_0) >= len(rows_P): break
    say(f"  [{tag}] N = {N}: lado de los primos {len(rows_P)}, nulo {len(rows_0)}")
    res = dict(ok=True)
    num = 0.0; den = 0.0
    wtot = len(rows_P)
    for t in range(1, 7):
        sel = lambda R: [r[1] for r in R if min(r[0], 6) == t]
        kP, mP, vP = mstats(sel(rows_P)); k0, m0, v0 = mstats(sel(rows_0))
        if kP < 100 or k0 < 2:
            say(f"     t = {t}: casos {kP}/{k0} (sin prueba)"); continue
        se = math.sqrt(vP / kP + v0 / k0)
        d = mP - m0; zt = d / se if se > 0 else 0.0
        if se > 0:
            w = kP / wtot; num += (-1) ** t * w * d; den += (w * se) ** 2
        fl = "" if abs(zt) < 3.5 else "  <-- FALLA"
        if fl: res["ok"] = False
        say(f"     t = {t}{'+' if t == 6 else ' '}: n {kP:6d}/{k0:6d}  2^r₄: primos {mP:.4f}, nulo {m0:.4f}, Δ = {d:+.4f}, z = {zt:+.2f}{fl}")
    Zl = num / math.sqrt(den) if den > 0 else 0.0
    if abs(Zl) >= 3: res["ok"] = False
    say(f"     Z_λ = {Zl:+.2f} {'' if abs(Zl) < 3 else '<-- FALLA'}")
    # J
    xP = [r[2] for r in rows_P if r[0] == 2]; x0 = [r[2] for r in rows_0 if r[0] == 2]
    kP, mP, vP = mstats(xP); k0, m0, v0 = mstats(x0)
    sex = math.sqrt(vP / kP + v0 / k0); zx = (mP - m0) / sex
    psi = lambda R: [r[1] - 2 + 2 ** (1 - r[0]) for r in R]
    kP2, pP, vpP = mstats(psi(rows_P)); k02, p0, vp0 = mstats(psi(rows_0))
    zP = pP / math.sqrt(vpP / kP2); z0 = p0 / math.sqrt(vp0 / k02)
    okJ = abs(zx) < 3 and abs(zP) < 3 and abs(z0) < 3
    if not okJ: res["ok"] = False
    say(f"     J: t = 2, (q₁*/q₂): primos {mP:+.4f}, nulo {m0:+.4f}, z = {zx:+.2f};  media Ψ: primos {pP:+.5f} (z = {zP:+.2f}),"
        f" nulo {p0:+.5f} (z = {z0:+.2f}) {'' if okJ else '<-- FALLA'}")
    # fuga: correlación bruta con λ = (−1)^t
    def corr(R, f):
        xs = [f(r) for r in R]; ys = [(-1) ** r[0] for r in R]
        mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
        cov = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
        return cov / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
    say(f"     fuga (lado de los primos, sin estratificar): corr(2^r₄, λ) = {corr(rows_P, lambda r: r[1]):+.3f};"
        f" corr(Ψ, λ) = {corr(rows_P, lambda r: r[1] - 2 + 2 ** (1 - r[0])):+.3f}")
    say(f"     veredicto pre-registrado para N = {N}: {'T y J se cumplen' if res['ok'] else 'ALGUNA PREDICCIÓN FALLA'}")
    return res

say("== (D) Desarrollo (no cuenta en la decisión)")
run_N(1_000_000, "desarrollo")
say(f"  tiempo {time.time() - T0:.0f} s")
say("== (T, J) N reservados")
allok = True
for N in (2_162_160, 3_000_002, 4_084_080, 4_194_304, 4_999_994):
    r = run_N(N, "reservado"); allok &= r["ok"]
    say(f"  tiempo {time.time() - T0:.0f} s")
say(f"DECISIÓN PRE-REGISTRADA: {'T y J se cumplen en todos los N reservados → D1 equivalente a la paridad (sin señal fuera de la fuga)' if allok else 'al menos una predicción falla en un N reservado → fenómeno CANDIDATO; replicar y revisar artefactos antes de afirmar nada'}")
say("FIN")
if OUT: OUT.close()
