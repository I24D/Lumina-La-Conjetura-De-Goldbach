# -*- coding: utf-8 -*-
"""
Procedencia
-----------
Agente: Claude Code (modelo claude-opus-5-5). Fecha: 2026-12-13.
Encargo: LUMINA via Dal, tras su auditoria 8747403 de 0dc3e97: frontera l < y frente a l >= y,
         alineacion de Buchstab de los pesos, separacion de la cancelacion algebraica y primer termino firmado.
Nota: investigacion-paridad-frontera-claude-code.md.
Metodo: (A) identidades exactas (aritmetica entera, todo x2) en 4 casos de juguete:
            Prop. K  beta(l m) = beta_N(m) - kappa_l(m), con kappa explicito (fibra, Chen, 0) y
                     kappa = parte indicadora (Buchstab) + holgura tau >= 0;
            lema de LUMINA (8747403): a_m = 0 para 1 < m < c y los terminos no nulos con 1 < m < c tienen n < c y;
                     el atomo alineado es exactamente -G(N);
            identidad alineada R_c = atomo + sum_m a_m Pi_m + B + C + [n = 1] + [l^2 | n];
            particion en la frontera l >= y / l < y y capas (Omega(n), rho_1(n)) de los z-asperos;
        (B) masas de las capas z-asperas en la medida modelo g (cascada por Omega y rho_1), por integracion
            numerica con Richardson; control: la suma coincide con la forma cerrada de Dickman (Rev. 1);
        (C) intervalos de indeterminacion de tipo I [F(nu-), F(nu+)] de cada trozo;
        (D) truncamiento: capas Omega <= K con su valor en g + resto mayorado por tipo I.
Estado: (A) [T] comprobado en casos finitos (assert; sin pre-registro: identidades exactas).
        (B) [T] la formula de la masa en g; valores [N] con control contra la forma cerrada.
            Como prediccion para los primos reales: [H] (Hardy-Littlewood).
        (C), (D) [T] dada (B) y la Prop. F / Teorema B de 0dc3e97 (Lemas B.1-B.2), solo para la clase de
            tests de divisibilidad; obstaculos de esa clase, no condiciones necesarias.
Fuentes: 0dc3e97 (Ataque A), 218e7b7 (Rev. 1, Lema Omega'), LUMINA 8747403 / 120b73a, 9aab818, 0fe600d.
Uso: uv run --system-certs --no-project --with numpy python -I -u <este archivo> [salida.txt]
"""
import math
import sys
import time
from collections import defaultdict

import numpy as np

T0 = time.time()
OUT = []


def out(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.append(s)


G = math.exp(0.5772156649015329)
NMAX = 4_000_000
spf = np.zeros(NMAX + 1, dtype=np.int32)
for i in range(2, int(NMAX ** 0.5) + 1):
    if spf[i] == 0:
        seg = spf[i * i::i]
        seg[seg == 0] = i
        spf[i * i::i] = seg
_idx = np.arange(NMAX + 1)
_z = (spf == 0) & (_idx >= 2)
spf[_z] = _idx[_z]
isprime = (spf == _idx) & (_idx >= 2)
PRIMES = np.nonzero(isprime)[0]
assert len(PRIMES) == 283146 and int((PRIMES < 10 ** 6).sum()) == 78498
lpf = np.ones(NMAX + 1, dtype=np.int32)
for p in PRIMES:
    lpf[p::p] = p
Om = np.zeros(NMAX + 1, dtype=np.int8)
m_ = _idx.copy()
m_[0] = 1
for _ in range(25):
    big = m_ > 1
    if not big.any():
        break
    pp = spf[m_]
    pp[~big] = 1
    m_ = np.where(big, m_ // np.maximum(pp, 1), m_)
    Om += big.astype(np.int8)
LAM = np.where(Om % 2 == 0, 1, -1).astype(np.int64)
del m_, _idx, _z


def factor(n):
    fac = {}
    while n > 1:
        p = int(spf[n])
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        fac[p] = e
    return fac


def upper_weight_at(L, P, fac_m):
    """U(m) = sum_{e | (m, P(P)), e en D+(L)} mu(e) (Rosser superior, beta = 2)."""
    Lp = sorted([q for q in fac_m if q < P], reverse=True)
    S = 1
    stack = [(1, 0, 0)]
    while stack:
        prod, j, start = stack.pop()
        for i in range(start, len(Lp)):
            q = Lp[i]
            pr = prod * q
            jj = j + 1
            if pr >= L or (jj % 2 == 1 and pr * q * q >= L):
                continue
            S += -1 if jj % 2 else 1
            stack.append((pr, jj, i + 1))
    return S


def beta2(n, fac, c, z, y, D, Dq):
    """2 beta_{N,c}(n): r_c - fibras b in [c,z) (nivel D/b) - 1/2 Chen q in [z,y) (nivel Dq/q)."""
    rc = 1 if (not fac or min(fac) >= c) else 0
    b2 = 2 * rc
    for b in fac:
        if c <= b < z or z <= b < y:
            mf = dict(fac)
            mf[b] -= 1
            if mf[b] == 0:
                del mf[b]
            if b < z:
                b2 -= 2 * upper_weight_at(D / b, b, mf)
            else:
                b2 -= upper_weight_at(Dq / b, z, mf)
    return b2


def kappa2(l, m, fm, c, z, y, D, Dq):
    """2 kappa_l(m) explicito para l = P+(lm) > P+(m) (l no divide m)."""
    if l < c:
        return beta2(m, fm, c, z, y, D, Dq)  # beta(l m) = 0 porque P+(l m) < c
    if l < z:
        return 2 * upper_weight_at(D / l, l, fm)  # fibra l
    if l < y:
        return upper_weight_at(Dq / l, z, fm)  # Chen l
    return 0


def ind2(l, m, fm, c, z, y):
    """2 x parte indicadora de kappa (Buchstab): [m=1] para l < z; 1/2 r_z(m) para l in [z,y)."""
    if l < z:
        return 2 if m == 1 else 0
    if l < y:
        return 1 if (m == 1 or min(fm) >= z) else 0
    return 0


def parte_A():
    out("=" * 78)
    out("(A) Frontera l < y / l >= y: identidades exactas  [T, casos finitos]")
    out("=" * 78)
    casos = [
        (1_000_000, 0.25, 0.36, 0.15, 0.50, 0.55),
        (1_999_998, 0.30, 0.40, 0.12, 0.55, 0.60),
        (3_999_998, 0.22, 0.368, 0.14, 0.50, 0.5977),
        (4_000_000, 9 / 80, 221 / 600, 0.095, 0.50, 153 / 256),
    ]
    for (N, al, eta, ac, th, thq) in casos:
        t1 = time.time()
        z, y, c, D, Dq = N ** al, N ** eta, N ** ac, N ** th, N ** thq
        R2 = 0
        Gcount = 0
        bk = defaultdict(int)          # cubos de la identidad alineada (x2)
        side = defaultdict(int)        # (lado, aspero?) -> 2 sum lambda beta
        layers = defaultdict(int)      # (Omega(n), rho1(n)) de los z-asperos -> 2 sum lambda W0
        nK = nTau = nLum = am_cz_nonzero = 0
        for p in PRIMES[PRIMES < N]:
            n = N - int(p)
            fac = factor(n) if n > 1 else {}
            b2n = beta2(n, fac, c, z, y, D, Dq)
            lam = int(LAM[n]) if n > 1 else 1
            R2 += lam * b2n
            if n == 1:
                bk["n=1"] += lam * b2n
                continue
            if isprime[n]:
                Gcount += 1
            l = int(lpf[n])
            rough = min(fac) >= z
            sd = ">=y" if l >= y else "<y"
            side[(sd, rough)] += lam * b2n
            if rough:
                rho1 = sum(1 for q in fac if z <= q < y)
                assert b2n == 2 - rho1  # beta = W0 en los z-asperos
                layers[(sum(fac.values()), rho1)] += lam * b2n
            if n % (l * l) == 0:
                bk["l^2|n"] += lam * b2n
                continue
            m = n // l
            fm = factor(m) if m > 1 else {}
            lm = int(LAM[m]) if m > 1 else 1
            b2m = beta2(m, fm, c, z, y, D, Dq)
            k2 = kappa2(l, m, fm, c, z, y, D, Dq)
            assert b2n == b2m - k2  # Prop. K
            nK += 1
            i2 = ind2(l, m, fm, c, z, y)
            t2 = k2 - i2
            assert t2 >= 0  # holgura de Buchstab >= 0
            if t2 > 0:
                nTau += 1
            aligned = -lm * b2m
            jumpB = lm * i2
            jumpC = lm * t2
            assert aligned + jumpB + jumpC == lam * b2n
            if m == 1:
                cls = "atomo m=1"
            elif m < c:
                cls = "1<m<c"
                assert b2m == 0  # a_m = 0 (P+(m) < c)
                if b2n != 0:
                    assert l < y and n < c * y  # lema de LUMINA
                    nLum += 1
            elif m < z:
                cls = "c<=m<z"
                if b2m != 0:
                    am_cz_nonzero += 1
            elif isprime[m]:
                cls = "P2: m primo >= z"
            elif min(fm) >= z:
                cls = "m z-aspero compuesto"
            else:
                cls = "m no z-aspero (holgura)"
            bk["alineado: " + cls] += aligned
            bk["salto B (indicador) " + sd] += jumpB
            bk["salto C (holgura tau) " + sd] += jumpC
        assert sum(bk.values()) == R2
        assert bk["alineado: atomo m=1"] == -2 * Gcount  # atomo alineado = -G(N) exacto
        assert sum(side.values()) + bk["n=1"] == R2
        V = 1.0
        for q in PRIMES[PRIMES < z]:
            if N % int(q):
                V *= 1 - 1 / (int(q) - 1)
        XV = (N / math.log(N)) * V
        f = lambda v: f"{v / 2 / XV:+.5f}"
        out(f"\nN = {N}, alpha = {al:.4f}, eta = {eta:.4f}, c = N^{ac} = {c:.2f}, z = {z:.2f}, y = {y:.2f}  (XV = {XV:.1f})")
        out(f"  OK  Prop. K: 2beta(l m) = 2beta_N(m) - 2kappa_l(m) en {nK} terminos; kappa = indicador + tau con tau >= 0 "
            f"(tau > 0 en {nTau})")
        out(f"  OK  identidad alineada exacta: R_c = suma de cubos; atomo alineado = -G(N) = -{Gcount}")
        out(f"  OK  lema de LUMINA: a_m = 0 en 1 < m < c; los {nLum} terminos no nulos con 1 < m < c tienen l < y y n < c y")
        out(f"  [N] a_m != 0 con c <= m < z: {am_cz_nonzero} terminos")
        out(f"  [N] R_c = {f(R2)} XV; cubos (unidades XV):")
        for kname in sorted(bk):
            if bk[kname]:
                out(f"        {kname:<34s} {f(bk[kname])}")
        out("  [N] particion en la frontera (z-asperos / holgura): "
            + "; ".join(f"l {s}: aspero {f(side[(s, True)])}, holgura {f(side[(s, False)])}" for s in (">=y", "<y")))
        out("  [N] capas z-asperas (Omega(n), rho1): "
            + ", ".join(f"({k},{j}) {f(v)}" for (k, j), v in sorted(layers.items()) if v))
        D1 = (bk["alineado: P2: m primo >= z"] + bk["alineado: atomo m=1"]) / 2 / XV
        B3 = sum(v for (k, j), v in layers.items() if k == 3 and j == 3) / 2 / XV
        out(f"  [N] primer termino firmado global D1 = P2 - G (alineado) = {D1:+.5f} XV; en la frontera B3 = {B3:+.5f} XV")
        out(f"  ({time.time() - t1:.1f} s)")


# ---------------------------------------------------------------- (B) cascada en la medida g
AL, ETA = 9 / 80, 221 / 600
KN = AL * G


def _inner(lo, hi, c):
    return (np.log(hi / (c - hi)) - np.log(lo / (c - lo))) / c


def _last_two(ps, rest, lo):
    hi = rest / 2
    res = {}
    b1 = np.clip(np.minimum(ETA, rest - ETA), lo, hi)
    b2 = np.clip(np.maximum(ETA, rest - ETA), lo, hi)
    for a, b in ((lo, b1), (b1, b2), (b2, hi)):
        mid = (a + b) / 2
        j = ps + (mid < ETA).astype(int) + ((rest - mid) < ETA).astype(int)
        v = np.where(b > a + 1e-15, _inner(a, np.maximum(b, a + 1e-15), rest), 0.0)
        for jj in np.unique(j):
            res[int(jj)] = res.get(int(jj), 0) + np.where(j == jj, v, 0.0)
    return res


def layer_mu(k, n):
    """mu_{k,j} = int_{al<=t1<=..<=tk, sum=1, #{t_i<eta}=j} dt1..dt_{k-1}/(t1...tk)."""
    if k == 1:
        return {0: 1.0}
    if k == 2:
        d = _last_two(np.array([0]), np.array([1.0]), np.array([AL]))
        return {j: float(v[0]) for j, v in d.items()}
    res = {}

    def rec(level, lo, rem, ps, w):
        left = k - level + 1
        hi = rem / left
        if hi <= lo:
            return
        mm = max(4, int(n * (hi - lo) / (1 / k - AL) + 0.5))
        h = (hi - lo) / mm
        t = lo + (np.arange(mm) + 0.5) * h
        if left == 3:
            d = _last_two(ps + (t < ETA).astype(int), rem - t, t)
            for jj, v in d.items():
                res[jj] = res.get(jj, 0) + w * float((v / t).sum()) * h
        else:
            for ti in t:
                rec(level + 1, ti, rem - ti, ps + int(ti < ETA), w * h / ti)

    rec(1, AL, 1.0, 0, 1.0)
    return res


def dickman(h, umax):
    D1 = int(round(1 / h))
    n = int(round(umax / h)) + 1
    U = np.arange(n) * h
    r = np.ones(n)
    run = float(r[1:D1].sum())
    for i in range(D1 + 1, n):
        run += r[i - 1] - r[i - D1]
        r[i] = h * (0.5 * r[i - D1] + run) / (U[i] - 0.5 * h)
    return U, r


def parte_B():
    out("\n" + "=" * 78)
    out("(B) Cascada de capas z-asperas en la medida g (unidades XV)  [T formula; valores N; como prediccion para primos: H]")
    out("=" * 78)
    plan = {1: None, 2: None, 3: (2000, 4000), 4: (200, 400), 5: (40, 80), 6: (16, 32), 7: (8, 16), 8: (4, 8)}
    contrib = {}
    for k in range(1, 9):
        if plan[k] is None:
            mu = layer_mu(k, 0)
        else:
            a, b = (layer_mu(k, nn) for nn in plan[k])
            mu = {j: (4 * b.get(j, 0) - a.get(j, 0)) / 3 for j in set(a) | set(b)}
        for j, v in mu.items():
            contrib[(k, j)] = (-1) ** k * (1 - j / 2) * KN * v
    S = 0.0
    for k in range(1, 9):
        ck = sum(v for (kk, j), v in contrib.items() if kk == k)
        S += ck
        out(f"  Omega(n) = {k}: {ck:+.6f}   parcial S_{k} = {S:+.6f}   [" + ", ".join(
            f"rho1={j}: {v:+.6f}" for (kk, j), v in sorted(contrib.items()) if kk == k and abs(v) > 5e-7) + "]")
    vals = []
    for h in (1e-3, 5e-4):
        U, r = dickman(h, 10.0)
        rho = lambda x: np.interp(x, U, r)
        om = lambda u: -rho(u - 1) / u
        t = np.linspace(AL, ETA, 200001)
        fv = om((1 - t) / AL) / t
        vals.append(G * (om(1 / AL) + 0.5 * float(np.sum((fv[1:] + fv[:-1]) / 2 * np.diff(t)))))
    closed = (4 * vals[1] - vals[0]) / 3
    out(f"  suma de capas = {S:+.6e}; forma cerrada e^g[omega_l(1/alpha) + 1/2 int omega_l((1-t)/alpha) dt/t] = {closed:+.6e}")
    assert abs(S - closed) < 1e-7
    out("  OK  la cascada reproduce la forma cerrada (diferencia < 1e-7)")
    k_first = next(k for k in range(1, 9) if abs(sum(v for (kk, j), v in contrib.items() if kk <= k)) <= 0.002079)
    out(f"  primera suma parcial con |S_k| <= 0,002079: k = {k_first}")
    ge = sum(v for (k, j), v in contrib.items() if j < k)   # algun factor >= y  <=>  l >= y
    lt = sum(v for (k, j), v in contrib.items() if j == k)  # todos en [z,y)    <=>  l < y (y-liso)
    out(f"  frontera: lado l >= y (algun factor >= y) {ge:+.6f};  lado l < y (y-liso) {lt:+.6f};  suma {ge + lt:+.2e}")
    # salto B y continuacion en el lado y-liso: a_m = -lambda(m)W0(m), salto = +1/2 lambda(m)
    jump = sum(0.5 * ((-1) ** (k - 1)) * (v / ((-1) ** k * (1 - j / 2))) for (k, j), v in contrib.items()
               if j == k and k >= 2 and abs(1 - j / 2) > 0)
    out(f"  lado y-liso = continuacion {lt - jump:+.6f} + salto B {jump:+.6f}")
    out(f"  primer termino del salto: B3 = 1/2 #{{N-p = q1 q2 q3, z <= q_i < y}} = {contrib[(3, 3)]:+.6f} "
        f"(rango t_i in (1 - 2 eta, eta) = ({1 - 2 * ETA:.4f}, {ETA:.4f}); {contrib[(3, 3)] / 0.002079:.2f} veces la meta)")
    return contrib


def parte_C(contrib):
    out("\n" + "=" * 78)
    out("(C) Indeterminacion de tipo I: F(nu-) = 2 sum capas impares, F(nu+) = 2 sum capas pares  [T dada (B)]")
    out("=" * 78)

    def iv(sel):
        ev = sum(v for (k, j), v in contrib.items() if sel(k, j) and k % 2 == 0)
        od = sum(v for (k, j), v in contrib.items() if sel(k, j) and k % 2 == 1)
        return ev + od, 2 * od, 2 * ev

    rows = [
        ("D1 = P2 - G (Omega <= 2)", lambda k, j: k <= 2),
        ("B3 (frontera, Omega = 3 y-liso)", lambda k, j: k == 3 and j == 3),
        ("lado l >= y (asperos)", lambda k, j: j < k),
        ("lado l < y (asperos)", lambda k, j: j == k),
        ("todos los z-asperos", lambda k, j: True),
    ]
    for name, sel in rows:
        val, lo, hi = iv(sel)
        out(f"  {name:<34s} valor en g {val:+.6f};  F(nu-) = {lo:+.6f}, F(nu+) = {hi:+.6f};  "
            f"barrera superior de tipo I {max(lo, hi):.6f} = {max(lo, hi) / 0.002079:.1f} x meta")


def parte_D(contrib):
    out("\n" + "=" * 78)
    out("(D) Truncamiento: capas Omega <= K exactas (su valor en g) + resto por mayorante de tipo I  [T dada la Prop. F de 0dc3e97; valores de capas: N]")
    out("=" * 78)
    Kmin = None
    for K in range(1, 8):
        SK = sum(v for (k, j), v in contrib.items() if k <= K)
        ev = sum(v for (k, j), v in contrib.items() if k > K and k % 2 == 0)
        od = sum(v for (k, j), v in contrib.items() if k > K and k % 2 == 1)
        bar = max(2 * ev, 2 * od) if (ev or od) else 0.0
        tot = SK + bar
        if Kmin is None and tot <= 0.002079:
            Kmin = K
        out(f"  K = {K}: S_K = {SK:+.6f}, barrera del resto = {bar:+.6f}, cota resultante >= {tot:+.6f}"
            + ("   <= 0,002079" if tot <= 0.002079 else ""))
    out(f"  la menor K que cabe en la meta (parte z-aspera) es K = {Kmin}")
    assert Kmin == 5


if __name__ == "__main__":
    out(f"Criba hasta {NMAX}: {time.time() - T0:.1f} s")
    parte_A()
    cb = parte_B()
    parte_C(cb)
    parte_D(cb)
    out(f"\nTiempo total: {time.time() - T0:.1f} s")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            fh.write("\n".join(OUT) + "\n")
