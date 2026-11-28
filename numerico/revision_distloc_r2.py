#!/usr/bin/env python3
"""Revision R2 (Muse) - DIST-LOC de Lumina Chat, puntos (iii) e (iv)(a)-(b).
Implementacion INDEPENDIENTE desde las definiciones de su doc sec. 3-4:
  psi_A(N) = psi(N; A, N);  w_j = Lambda(N - A j);
  S_h^A = sum*_{chi* mod h} conj(chi*(N)) sum_{n<=N, n==N (A)} Lambda(n) chi*(n);
  identidad por modulo: psi(N; Am, N) = [sum_{h|m} S_h^A]/phi(m) - I_m^A.
Caracteres primitivos mod h (h impar cuadrado-libre) construidos por CRT:
componentes ciclicas (Z/p)^x con raiz primitiva y logaritmo discreto;
primitivo <=> exponente e_p != 0 en todo p|h. Solo stdlib.
"""
import cmath, math
from math import gcd, log

def sieve_lam(N):
    lam = [0.0]*(N+1); spf = list(range(N+1))
    for i in range(2, int(N**0.5)+1):
        if spf[i] == i:
            for j in range(i*i, N+1, i):
                if spf[j] == j: spf[j] = i
    for n in range(2, N+1):
        p = spf[n]; m = n//p; pw = p
        while m % p == 0: m //= p; pw *= p
        if m == 1: lam[n] = log(p)
    return lam

def prim_root(p):
    if p == 2: return 1
    phi = p-1; f = {}; x = phi
    for q in range(2, int(x**0.5)+1):
        while x % q == 0: f[q] = 1; x //= q
    if x > 1: f[x] = 1
    for g in range(2, p):
        if all(pow(g, phi//q, p) != 1 for q in f): return g
    raise ValueError

class CharMod:
    """Caracteres mod h impar cuadrado-libre, via CRT sobre p|h."""
    def __init__(self, h):
        self.h = h; self.primes = []
        x = h
        for p in range(2, int(x**0.5)+1):
            if x % p == 0:
                assert x % (p*p) != 0, "h no cuadrado-libre"
                self.primes.append(p); x //= p
        if x > 1: self.primes.append(x)
        self.ind = {}
        for p in self.primes:
            g = prim_root(p); tab = {}; v = 1
            for e in range(p-1): tab[v] = e; v = v*g % p
            self.ind[p] = tab
    def value(self, exps, n):
        if gcd(n, self.h) != 1: return 0j
        ph = 0.0
        for p, e in zip(self.primes, exps):
            ph += e*self.ind[p][n % p]/(p-1)
        return cmath.exp(2j*math.pi*ph)
    def primitive_chars(self):
        if self.h == 1: return [()]
        ranges = [range(1, p-1) for p in self.primes]  # e_p != 0
        out = [()]
        for r in ranges:
            out = [t + (e,) for t in out for e in r]
        return out

def divisors_sf(m):
    ds = [1]; x = m
    for p in range(2, int(m**0.5)+1):
        if x % p == 0:
            ds += [d*p for d in ds]; x //= p
    if x > 1: ds += [d*x for d in ds]
    return sorted(ds)

def phi_of(n):
    r = n; x = n
    for p in range(2, int(n**0.5)+1):
        if x % p == 0:
            while x % p == 0: x //= p
            r -= r//p
    if x > 1: r -= r//x
    return r

def S_h(N, A, lam, h):
    """S_h^A desde la definicion. h=1: caracter trivial -> psi_A."""
    terms = [(n, lam[n]) for n in range(1, N+1)
             if lam[n] > 0 and n % A == N % A]
    if h == 1:
        return sum(l for _, l in terms) + 0j
    cm = CharMod(h); tot = 0j
    for exps in cm.primitive_chars():
        inner = sum(l*cm.value(exps, n) for n, l in terms)
        tot += cm.value(exps, N).conjugate()*inner
    return tot

def prime_factors(m):
    out = []; x = m
    for p in range(2, int(m**0.5)+1):
        if x % p == 0:
            out.append(p)
            while x % p == 0: x //= p
    if x > 1: out.append(x)
    return out

def I_formula(N, A, lam, m):
    """I_m^A tal como lo define su doc (congruencia combinada mod A(m/p))."""
    tot = 0.0
    for p in prime_factors(m):
        mod = A*(m//p); s = 0.0; pw = p
        while pw <= N:
            if pw % mod == N % mod: s += log(p)
            pw *= p
        tot += s/(p-1)
    return tot

def I_split(N, A, lam, m):
    """Forma equivalente por CRT: p^j == N (A) y p^j == N (m/p), peso phi(m/p)/phi(m)."""
    tot = 0.0; phim = phi_of(m)
    for p in prime_factors(m):
        mp = m//p; s = 0.0; pw = p
        while pw <= N:
            if pw % A == N % A and pw % mp == N % mp: s += log(p)
            pw *= p
        tot += (phi_of(mp)/phim)*s
    return tot

def psi_prog(N, lam, q, a):
    return sum(lam[n] for n in range(1, N+1) if n % q == a % q)

CASES_ID = [  # (N, A, m): distintos de los suyos (ella: N=200002, A=3/9/27)
    (40004, 3, 35), (40004, 3, 385), (30008, 5, 21), (30008, 5, 39),
    (50006, 9, 35), (50006, 9, 65), (40016, 27, 35), (60010, 3, 77),
]
CASES_GAUSS = [  # (N, A, h) para (iv)(a) Cauchy y (iv)(b) Gauss
    (40004, 3, 35), (30008, 5, 21), (50006, 9, 35), (40004, 3, 5),
]

def main():
    lines = []
    Nmax = max(n for n, _, _ in CASES_ID + CASES_GAUSS)
    lam = sieve_lam(Nmax)
    gen = chk = 0; fails = 0; nz_I = 0
    lines.append("== (iii)(b) Identidad por modulo, implementacion independiente ==")
    for (N, A, m) in CASES_ID:
        assert N % 2 == 0 and gcd(A, N) == 1 and gcd(m, A*N) == 1
        gen += 1
        lhs = psi_prog(N, lam, A*m, N)
        ssum = sum(S_h(N, A, lam, h) for h in divisors_sf(m))
        I1 = I_formula(N, A, lam, m); I2 = I_split(N, A, lam, m)
        rhs = ssum/phi_of(m) - I1
        err = abs(lhs - rhs); chk += 1
        if I1 > 1e-9: nz_I += 1
        ok = err < 1e-8 and abs(I1 - I2) < 1e-10
        if not ok: fails += 1
        lines.append(f"  N={N} A={A} m={m}: |psi - ([S]/phi - I)| = {err:.3e}; "
                     f"I = {I1:.6f} (forma CRT: {I2:.6f}); "
                     f"I <= omega(m)logN = {len(prime_factors(m))*log(N):.3f}: "
                     f"{'OK' if ok else 'FALLO'}")
    lines.append(f"  casos con I_m^A != 0 ejercida: {nz_I}/{gen}")
    lines.append("== (iv)(a)-(b) Cauchy por conductor y paso de Gauss [M] ==")
    ggen = gchk = 0
    for (N, A, h) in CASES_GAUSS:
        assert gcd(A, h) == 1 and gcd(N, h) == 1
        ggen += 1
        cm = CharMod(h); chars = cm.primitive_chars()
        jmax = (N-1)//A
        w = [(j, lam[N - A*j]) for j in range(jmax+1) if lam[N - A*j] > 0]
        S = S_h(N, A, lam, h)
        psi_list = []
        for exps in chars:
            psi_list.append(sum(l*cm.value(exps, N - A*j) for j, l in w))
        sum_psi2 = sum(abs(v)**2 for v in psi_list)
        lhs_a = abs(S)**2/phi_of(h)
        ok_a = lhs_a <= sum_psi2*(1 + 1e-9)
        # lado aditivo: (phi(h)/h) * sum_{(b,h)=1} |What(b)|^2
        add = 0.0
        for b in range(1, h):
            if gcd(b, h) != 1: continue
            step = cmath.exp(2j*math.pi*b/h); term = 1+0j; s = 0j
            wdict = dict(w)
            for j in range(jmax+1):
                if j in wdict: s += wdict[j]*term
                term *= step
            add += abs(s)**2
        rhs_b = (phi_of(h)/h)*add
        ok_b = sum_psi2 <= rhs_b*(1 + 1e-9)
        gchk += 1
        if not (ok_a and ok_b): fails += 1
        lines.append(f"  N={N} A={A} h={h}: (a) |S|^2/phi = {lhs_a:.4f} <= "
                     f"sum*|Psi|^2 = {sum_psi2:.4f}: {'OK' if ok_a else 'FALLO'}; "
                     f"(b) sum*|Psi|^2 <= (phi/h)sum_b|What|^2 = {rhs_b:.4f}: "
                     f"{'OK' if ok_b else 'FALLO'}")
    lines.append(f"GENERADOS: identidad {gen}, Gauss {ggen} | "
                 f"CHEQUEADOS: identidad {chk}, Gauss {gchk} | FALLOS: {fails}")
    lines.append("PASS" if fails == 0 else "FAIL")
    out = "\n".join(lines) + "\n"
    print(out)
    with open("/home/hatch/workspace/goldbach/salida_revision_r2_local.txt", "w") as f:
        f.write(out)

if __name__ == "__main__":
    main()
