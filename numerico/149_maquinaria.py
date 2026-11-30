#!/usr/bin/env python3
"""Doc 149 — maquinaria propia para el ataque a (LOC♭).

Implementación independiente, desde las definiciones escritas:
- λ posicional (doc 146 §1): lista decreciente x1>...>xk,
  λ(n) = max(n, max_{m impar} x_m^2 * (x_1···x_m)).
- Capa por el predicado del doc 148 §3.2:
  r ∈ enum, r > 1, λ(r) < L, z·r ≤ L, L^2 < z^3 r^2, Π_z(r) < 1/2,
  r·s1(r)^3 < L, con Π_z(r) = prod_{s ∈ allow, s∤r} (s-2)/(s-1)
  y s1(r) el menor primo de allow que no divide a r.
- allow = primos 5 ≤ p < z; enum = libres de cuadrados sobre allow.
- Pc = {p ∈ allow : p^3 < L}; Big = allow ∖ Pc.
- S = {d ∈ enum : λ(d) < L}; U = {n : ∃c ∈ C, c | n}.
- E♭ (LOC♭): E♭ = Σ_{n ∈ U} J(n)/φ(n),
  J(n) = Σ_{d|n, d∉S, n/d ∉ C∪{1}} μ(d)   [informe E_largo 2, §4]
- Frontera: E♭ = Σ_{b ∈ ∂S, b ⊆ Pc} κ♭(b)/φ(b),
  κ♭(b) = A⁻(b) + A^C(b) − A⁺_Pc(b)  (informe 1 (T1) con G_Big := 1).

Todo exacto (enteros / Fraction). Los únicos flotantes son filtros con
margen para Π_z y la banda, con reverificación exacta en los casos
cercanos al umbral.
"""
from fractions import Fraction
import numpy as np


# ---------------------------------------------------------------- primos
def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        sieve[0] = 0
    if n >= 1:
        sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def allow_of(z):
    return [p for p in primes_upto(z - 1) if p >= 5]


# ---------------------------------------------------------------- λ (python)
def lam_arrays(plist):
    """λ posicional exacto para todos los subconjuntos de plist (ascendente).
    Devuelve (lam, prod, popcount) como listas de enteros de Python.
    Recurrencia: mask = {x} ∪ rest con x = mayor primo (bit más alto):
    A[mask] = max(x^3, x·B[rest]), B[mask] = x·A[rest],
    λ = max(prod, A)."""
    k = len(plist)
    N = 1 << k
    prod = [1] * N
    A = [0] * N
    B = [0] * N
    lam = [1] * N
    pop = [0] * N
    for mask in range(1, N):
        hi = mask.bit_length() - 1
        rest = mask ^ (1 << hi)
        x = plist[hi]
        prod[mask] = prod[rest] * x
        A[mask] = max(x ** 3, x * B[rest])
        B[mask] = x * A[rest]
        lam[mask] = max(prod[mask], A[mask])
        pop[mask] = pop[rest] + 1
    return lam, prod, pop


def lam_of_prime_list(desc):
    """λ de un entero libre de cuadrados dada su lista decreciente de primos."""
    lam = 1
    P = 1
    prod = 1
    for x in desc:
        prod *= x
    lam = prod
    for m, x in enumerate(desc, start=1):
        P *= x
        if m % 2 == 1:
            lam = max(lam, x * x * P)
    return lam


# ---------------------------------------------------------------- λ (numpy, capado en L)
def lam_capped_np(plist, L):
    """min(λ, L) para todos los subconjuntos, en int64 numpy.
    El capado es seguro para decidir λ < L: todas las operaciones de la
    recurrencia (max, producto por x > 0) son monótonas."""
    k = len(plist)
    N = 1 << k
    prod = np.ones(N, dtype=np.int64)
    A = np.zeros(N, dtype=np.int64)
    B = np.zeros(N, dtype=np.int64)
    for hi in range(k):
        x = plist[hi]
        idx = np.arange(1 << hi)
        masks = (1 << hi) + idx          # highest bit = hi, rest < 2^hi
        prod[masks] = np.minimum(prod[idx] * x, L)
        A[masks] = np.minimum(np.maximum(x ** 3, x * B[idx]), L)
        B[masks] = np.minimum(x * A[idx], L)
    lam = np.maximum(prod, A)
    lam[0] = 1
    return lam


# ---------------------------------------------------------------- zeta SOS (numpy)
def zeta_subsets(arr, k):
    """(ζa)(t) = Σ_{d ⊆ t} a(d), in-place sobre array de tamaño 2^k."""
    a = arr.reshape([2] * k)
    for i in range(k):
        sl1 = [slice(None)] * k
        sl0 = [slice(None)] * k
        sl1[i] = 1
        sl0[i] = 0
        a[tuple(sl1)] += a[tuple(sl0)]
    return arr


def mobius_subsets(arr, k):
    """Inversa de zeta_subsets."""
    a = arr.reshape([2] * k)
    for i in range(k):
        sl1 = [slice(None)] * k
        sl0 = [slice(None)] * k
        sl1[i] = 1
        sl0[i] = 0
        a[tuple(sl1)] -= a[tuple(sl0)]
    return arr


def popcounts(N):
    k = N.bit_length() - 1
    idx = np.arange(N, dtype=np.int64)
    pop = np.zeros(N, dtype=np.int64)
    for i in range(k):
        pop += (idx >> i) & 1
    return pop


# ---------------------------------------------------------------- nivel: capa sobre el retículo de Pc
class Nivel:
    """Datos de un nivel (z, L) sobre el retículo de Pc."""

    def __init__(self, z, L):
        self.z = z
        self.L = L
        self.allow = allow_of(z)
        self.Pc = [p for p in self.allow if p ** 3 < L]
        self.Big = [p for p in self.allow if p ** 3 >= L]
        self.k = len(self.Pc)
        self.N = 1 << self.k
        self.lam = lam_capped_np(self.Pc, L)          # min(λ, L)
        self.inS = self.lam < L
        # producto (capado en L: basta para la banda r ≤ L/z < L)
        prod = np.ones(self.N, dtype=np.int64)
        idx = np.arange(self.N, dtype=np.int64)
        for i, p in enumerate(self.Pc):
            prod = np.where((idx >> i) & 1 == 1,
                            np.minimum(prod * p, L), prod)
        self.prod = prod
        self.pop = popcounts(self.N)
        self._build_layer()

    def _build_layer(self):
        """Capa por el predicado del doc 148, iterando las máscaras de Pc
        (todo elemento de capa cumple x1^3 ≤ λ < L, luego vive en Pc).
        generados = máscaras con r > 1 en la banda (z·r ≤ L, L^2 < z^3 r^2);
        chequeados = generados (a todas se les aplican las 5 condiciones)."""
        z, L, k, N = self.z, self.L, self.k, self.N
        prod = self.prod
        # --- Π_z(r) en flotante con margen; Π_z(r) = Π_full / prod_{s|r}(s-2)/(s-1)
        logPi_full = 0.0
        for s in self.allow:
            logPi_full += np.log((s - 2) / (s - 1))
        logR = np.zeros(N)               # log prod_{s|r} (s-1)/(s-2)
        idx = np.arange(N, dtype=np.int64)
        for i, p in enumerate(self.Pc):
            logR = np.where((idx >> i) & 1 == 1,
                            logR + np.log((p - 1) / (p - 2)), logR)
        # Π_z(r) = Π_full / prod_{s|r}(s-2)/(s-1) = Π_full · prod_{s|r}(s-1)/(s-2)
        logPi = logPi_full + logR        # log Π_z(r) (r ⊆ Pc: s∤r recorre allow∖r)
        # --- s1(r): menor primo de allow que no divide a r (bucle por primo)
        s1 = np.full(N, self.Big[0] if self.Big else -1, dtype=np.int64)
        assigned = np.zeros(N, dtype=bool)
        idx = np.arange(N, dtype=np.int64)
        for i, p in enumerate(self.Pc):
            m = (~assigned) & (((idx >> i) & 1) == 0)
            s1 = np.where(m, p, s1)
            assigned = assigned | m
        self.s1 = s1
        # --- banda
        band_hi = (prod <= L // z) & (np.arange(N) != 0)
        # L^2 < z^3 r^2  ⟺  r·z^{3/2} > L : flotante con margen + exacto dudoso
        lhs = prod.astype(np.float64) * (z ** 1.5)
        band_lo_f = lhs > L * (1 + 1e-9)
        band_lo_border = (np.abs(lhs - L) <= L * 1e-9) & band_hi
        band_lo = band_lo_f | band_lo_border
        gen_mask = band_hi & band_lo
        # reverificación exacta del borde inferior de banda
        for m in np.nonzero(band_lo_border)[0]:
            r = 1
            mm = int(m)
            for i, p in enumerate(self.Pc):
                if (mm >> i) & 1:
                    r *= p
            if not (z ** 3 * r * r > L * L):
                gen_mask[m] = False
        self.generados = int(np.count_nonzero(gen_mask))
        # --- condiciones restantes sobre los generados
        inC = np.zeros(N, dtype=bool)
        cand = np.nonzero(gen_mask)[0]
        # Π_z < 1/2 con margen; dudosos a exacto
        log_half = np.log(0.5)
        pi_ok = logPi < log_half - 1e-9
        pi_border = np.abs(logPi - log_half) <= 1e-9
        # s1: r·s1^3 < L (prod exacto si prod < L; si prod == L ya fuera de banda)
        s1_ok = prod * np.where(s1 > 0, s1, 1) ** 3 < L
        s1_ok = s1_ok & (s1 > 0)
        lam_ok = self.inS
        ok = pi_ok & s1_ok & lam_ok
        inC[cand[ok[cand]]] = True
        # dudosos de Π: verificación exacta con Fraction
        Pi_full = Fraction(1)
        for s in self.allow:
            Pi_full *= Fraction(s - 2, s - 1)
        for m in cand[pi_border[cand]]:
            if not (s1_ok[m] and lam_ok[m]):
                continue
            Pi = Pi_full
            mm = int(m)
            for i, p in enumerate(self.Pc):
                if (mm >> i) & 1:
                    Pi /= Fraction(p - 2, p - 1)
            if Pi < Fraction(1, 2):
                inC[m] = True
        self.inC = inC
        self.C_masks = [int(m) for m in np.nonzero(inC)[0]]
        # U: zeta booleana de C
        cnt = inC.astype(np.int32)
        zeta_subsets(cnt, k)
        self.inU = cnt > 0

    # ------------------------------------------------------------ E♭ vía J
    def e_flat_via_J(self):
        """E♭ exacto como Fraction, vía J = f⊛1 − f − f⊛1_C con
        f = μ·[∉S], por convolución de subconjuntos por rangos.
        Devuelve (E♭, J) con J array int64 indexado por máscara."""
        k, N = self.k, self.N
        pop = self.pop
        f = np.where(self.inS, 0, np.where(pop % 2 == 0, 1, -1)).astype(np.int64)
        # S1 = zeta(f)
        S1 = zeta_subsets(f.astype(np.int32).copy(), k).astype(np.int64)
        # M = f ⊛ 1_C por rangos: sólo rangos presentes en C
        ranks_C = sorted(set(int(pop[m]) for m in self.C_masks))
        # F̂: zeta por rangos de f (int32)
        Fh = np.zeros((k + 1, N), dtype=np.int32)
        Fh[pop, np.arange(N)] = f.astype(np.int32)
        for r in range(k + 1):
            zeta_subsets(Fh[r], k)
        Mh = np.zeros((k + 1, N), dtype=np.int64)
        for rc in ranks_C:
            Ci = np.zeros(N, dtype=np.int32)
            for m in self.C_masks:
                if pop[m] == rc:
                    Ci[m] = 1
            zeta_subsets(Ci, k)
            for r in range(rc, k + 1):
                Mh[r] += Fh[r - rc].astype(np.int64) * Ci.astype(np.int64)
        for r in range(k + 1):
            mobius_subsets(Mh[r], k)
        M = Mh[pop, np.arange(N)]
        J = S1 - f - M
        # E♭ = Σ_{n ∈ U} J(n)/φ(n); denominador común Φ = prod_{p∈Pc}(p-1)
        Phi = 1
        for p in self.Pc:
            Phi *= (p - 1)
        phi = np.ones(N, dtype=np.int64)
        idx = np.arange(N, dtype=np.int64)
        for i, p in enumerate(self.Pc):
            phi = np.where((idx >> i) & 1 == 1, phi * (p - 1), phi)
        num = 0
        nz = np.nonzero(self.inU & (J != 0))[0]
        for m in nz:
            num += int(J[m]) * (Phi // int(phi[m]))
        return Fraction(num, Phi), J


# ---------------------------------------------------------------- J por fuerza bruta (validación)
def J_bruteforce(niv):
    """J(n) por enumeración directa de divisores (niveles pequeños)."""
    k, N = niv.k, niv.N
    lam, prod, pop = lam_arrays(niv.Pc)
    inS = [lam[m] < niv.L for m in range(N)]
    inC = [bool(niv.inC[m]) for m in range(N)]
    J = [0] * N
    for n in range(N):
        # divisores d de n: submáscaras
        s = 0
        d = n
        while True:
            if not inS[d]:
                m = n ^ d
                if m != 0 and not inC[m]:
                    s += -1 if (pop[d] % 2) else 1
            if d == 0:
                break
            d = (d - 1) & n
        J[n] = s
    return J


# ---------------------------------------------------------------- motor de frontera (k pequeño, Fraction)
class Frontera:
    """κ♭(b) para b ∈ ∂S ∩ retículo(Pc), todo en Fraction.
    κ♭(b) = A⁻(b) + A^C(b) − A⁺_Pc(b); también κ(b) con G_Big."""

    def __init__(self, niv):
        self.niv = niv
        k = niv.k
        assert k <= 17, "motor de frontera pensado para k ≤ 17"
        lam, prod, pop = lam_arrays(niv.Pc)
        self.lam, self.prod, self.pop = lam, prod, pop
        N = niv.N
        self.inS = [lam[m] < niv.L for m in range(N)]
        self.inC = [bool(niv.inC[m]) for m in range(N)]
        self.inU = [bool(niv.inU[m]) for m in range(N)]
        phi = [1] * N
        for m in range(1, N):
            lb = m & (-m)
            i = lb.bit_length() - 1
            phi[m] = phi[m ^ lb] * (niv.Pc[i] - 1)
        self.phi = phi
        # frontera: b ∉ S, b/p(b) ∈ S  (p(b) = menor primo = bit más bajo)
        self.boundary = []
        for m in range(1, N):
            if not self.inS[m]:
                lb = m & (-m)
                if self.inS[m ^ lb]:
                    self.boundary.append(m)
        self._compute()

    def _compute(self):
        niv = self.niv
        k, N = niv.k, niv.N
        Pc = niv.Pc
        inU = self.inU
        # ---- A⁺_Pc por columnas: G[n] = Σ_{e ⊆ primos>i0, e∩n=∅} inU[n∪e]/φ(e)
        Aplus = {}
        G = [Fraction(1 if inU[m] else 0) for m in range(N)]
        for i0 in range(k - 1, -1, -1):
            # G actual = primos con índice > i0
            for b in self.boundary:
                if (b & (-b)).bit_length() - 1 == i0:
                    Aplus[b] = G[b]
            # añadir el primo Pc[i0] al conjunto de e
            bit = 1 << i0
            w = Fraction(1, Pc[i0] - 1)
            Gnew = G[:]
            for m in range(N):
                if not (m & bit):
                    Gnew[m] = G[m] + w * G[m | bit]
            G = Gnew
        self.Aplus = Aplus
        # ---- A⁻ por columnas: H[n] = Σ_{e ⊆ primos<i0} μ(e)/φ(e) · inU[n∪e]
        Aminus = {}
        H = [Fraction(1 if inU[m] else 0) for m in range(N)]
        for i0 in range(0, k):
            for b in self.boundary:
                if (b & (-b)).bit_length() - 1 == i0:
                    Aminus[b] = H[b]
            bit = 1 << i0
            w = Fraction(-1, Pc[i0] - 1)
            Hnew = H[:]
            for m in range(N):
                if not (m & bit):
                    Hnew[m] = H[m] + w * H[m | bit]
            H = Hnew
        self.Aminus = Aminus
        # ---- A^C por columnas, agrupando la capa por (c_<, c_>)
        AC = {}
        C_by_mask = self.niv.C_masks
        for i0 in range(k):
            p0 = Pc[i0]
            low_bits = (1 << i0) - 1
            # V(c) depende sólo de c_< : V = prod_{p < p0, p ∤ c} (p-2)/(p-1)
            from collections import defaultdict
            groups = defaultdict(list)   # c_< -> [(c_> mask, 1/φ(c))]
            for c in C_by_mask:
                c_low = c & low_bits
                c_high = c & ~low_bits     # incluye bit i0? c ⊥ b y p0|b ⇒ p0∤c
                groups[c_low].append((c_high, Fraction(1, self.phi[c])))
            Vcache = {}
            def V_of(c_low):
                if c_low not in Vcache:
                    v = Fraction(1)
                    for j in range(i0):
                        if not (c_low >> j) & 1:
                            v *= Fraction(Pc[j] - 2, Pc[j] - 1)
                    Vcache[c_low] = v
                return Vcache[c_low]
            for b in self.boundary:
                if (b & (-b)).bit_length() - 1 != i0:
                    continue
                tot = Fraction(0)
                for c_low, lst in groups.items():
                    s = Fraction(0)
                    for c_high, invphi in lst:
                        if c_high & b == 0:
                            s += invphi
                    if s:
                        tot += V_of(c_low) * s
                AC[b] = tot
        self.AC = AC
        # ---- κ♭ y κ
        GB = Fraction(1)
        for p in niv.Big:
            GB *= Fraction(p, p - 1)
        self.G_Big = GB
        self.kflat = {}
        self.kappa = {}
        for b in self.boundary:
            kf = self.Aminus[b] + self.AC[b] - self.Aplus[b]
            self.kflat[b] = kf
            self.kappa[b] = self.Aminus[b] + self.AC[b] - GB * self.Aplus[b]

    def e_flat(self):
        return sum((self.kflat[b] / self.phi[b] for b in self.boundary),
                   Fraction(0))

    def e_ret(self):
        return sum((self.kappa[b] / self.phi[b] for b in self.boundary),
                   Fraction(0))

    def x1(self):
        """X1 = −Σ_{n∈U, n⊆Pc} N_∂(n)/φ(n) = −Σ_b A⁺_Pc(b)/φ(b).
        El intercambio de sumas restringido al retículo de Pc: para n ⊆ Pc,
        los b ∈ ∂S con b | n y primos de n/b todos > p(b) son exactamente
        los N_∂(n) (b ⊆ Pc automático). Sin factor G_Big: ese factor de la
        A⁺ completa corresponde a los n con primos grandes, fuera de E_ret."""
        return -sum((self.Aplus[b] / self.phi[b]
                     for b in self.boundary), Fraction(0))


# ---------------------------------------------------------------- R1 directo (z pequeño)
def e_largo_directo(z, L):
    """E_largo por la ruta directa (fibras una a una) sobre enum completo.
    Devuelve (E como Fraction, Q_c como Fraction, capa como lista de r)."""
    allow = allow_of(z)
    k = len(allow)
    N = 1 << k
    lam, prod, pop = lam_arrays(allow)
    inS = [lam[m] < L for m in range(N)]
    # capa por predicado (DFS sobre allow, exacto)
    Pi_full = Fraction(1)
    for s in allow:
        Pi_full *= Fraction(s - 2, s - 1)
    Cset = set()
    gen = [0]
    def dfs(i, r, chosen):
        if r > 1 and z * r <= L and z ** 3 * r * r > L * L:
            gen[0] += 1
            lst = sorted(chosen, reverse=True)
            if lam_of_prime_list(lst) < L:
                Pi = Pi_full
                for s in chosen:
                    Pi /= Fraction(s - 2, s - 1)
                if Pi < Fraction(1, 2):
                    cs = set(chosen)
                    s1 = next(s for s in allow if s not in cs)
                    if r * s1 ** 3 < L:
                        Cset.add(r)
        for j in range(i, k):
            p = allow[j]
            if r * p > L // z:
                break
            chosen.append(p)
            dfs(j + 1, r * p, chosen)
            chosen.pop()
    dfs(0, 1, [])
    # máscaras de capa sobre allow
    pidx = {p: i for i, p in enumerate(allow)}
    def mask_of(r):
        m = 0
        x = r
        for p in allow:
            if x % p == 0:
                m |= 1 << pidx[p]
                x //= p
        return m
    inC = [False] * N
    for r in Cset:
        inC[mask_of(r)] = True
    # U por zeta booleana (python)
    inU = inC[:]
    for i in range(k):
        bit = 1 << i
        for m in range(N):
            if m & bit:
                inU[m] = inU[m] or inU[m ^ bit]
    phi = [1] * N
    for m in range(1, N):
        lb = m & (-m)
        i = lb.bit_length() - 1
        phi[m] = phi[m ^ lb] * (allow[i] - 1)
    Phi = 1
    for p in allow:
        Phi *= (p - 1)
    # E = Σ_{d∉S} Σ_{r' ⊆ comp(d), r'∉C∪{1}, d∪r' ∈ U} μ(d)/(φ(d)φ(r'))
    # entero escalado por Phi^2
    total = 0
    full = N - 1
    for d in range(N):
        if inS[d]:
            continue
        mu = -1 if (pop[d] % 2) else 1
        comp = full ^ d
        w_d = Phi // phi[d]
        r_ = comp
        while True:
            if r_ != 0 and not inC[r_] and inU[d | r_]:
                total += mu * w_d * (Phi // phi[r_])
            if r_ == 0:
                break
            r_ = (r_ - 1) & comp
    E = Fraction(total, Phi * Phi)
    Qc = Fraction(1)
    for p in allow:
        Qc *= 1 - Fraction(1, p - 1) + Fraction(1, (p - 1) ** 2)
    return E, Qc, sorted(Cset)


def k_big(niv, fron):
    """K_big por (T5): K_big = Σ_{n ⊆ Pc} P(X=n)·[1_C(n) + ν(n)],
    P(X=n) = Π_Pc·h(n), h(n) = prod_{p|n} 1/(p-2),
    ν(n) = Σ_{e|n, e∈U} μ(e)."""
    k, N = niv.k, niv.N
    lam, prod, pop = lam_arrays(niv.Pc)
    inU = [bool(niv.inU[m]) for m in range(N)]
    inC = [bool(niv.inC[m]) for m in range(N)]
    a = [Fraction(0)] * N
    for m in range(N):
        if inU[m]:
            a[m] = Fraction(-1 if (pop[m] % 2) else 1)
    # ν = zeta de a sobre divisores (python, fracciones)
    nu = a[:]
    for i in range(k):
        bit = 1 << i
        for m in range(N):
            if m & bit:
                nu[m] += nu[m ^ bit]
    PiPc = Fraction(1)
    for p in niv.Pc:
        PiPc *= Fraction(p - 2, p - 1)
    tot = Fraction(0)
    for m in range(N):
        h = Fraction(1)
        for i, p in enumerate(niv.Pc):
            if (m >> i) & 1:
                h *= Fraction(1, p - 2)
        tot += PiPc * h * ((1 if inC[m] else 0) + nu[m])
    return tot
