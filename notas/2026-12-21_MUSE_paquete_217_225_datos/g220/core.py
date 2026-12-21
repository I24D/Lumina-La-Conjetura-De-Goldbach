"""Nucleo doc 220: reconstruccion del kernel T de los docs 197-200 / 218-219.

Definiciones (doc 218 sec.1, doc 219 sec.1):
  T(n) = rho_z(n) * U_D(n),  U_D(n) = Lambda(n) - sum_{d|n, d<=D} mu(d) log(n/d)
  D = floor(sqrt(N)/2)  (regimen finito de la campana)
  J = (N/3, 2N/3)
  Lado clasificado: libre de cuadrados con m(n) = prod_{p|n, p<=D} p <= D.
  S_J = sum_{n in J} T(n)T(N-n);  S_0 = idem con T_cl (T anulado fuera de clasificados).
  A_mix = masa de productos >0 sobre pares mixtos; B_mix = -masa de productos <0.
  Par mixto: NO ambos lados clasificados (los productos con un lado T=0 son 0 y no
  afectan a las masas; los pares ambos-clasificados tienen producto >= 0 [T, doc 218 4.1]).
  D_def(N) = B_mix - A_mix = S_0 - S_J.
  Sfrak(N) = 2*C2 * prod_{p|N, p>2} (p-1)/(p-2),  2*C2 = 1.3203236316937392.
"""
import numpy as np

NMAX_GLOBAL = 200000
_primes = None
_mu = None
_lam = None
_sf = None
TWO_C2 = 1.3203236316937392


def _init_global(nmax=NMAX_GLOBAL):
    global _primes, _mu, _lam, _sf
    if _primes is not None and len(_mu) > nmax:
        return
    n = nmax
    is_p = np.ones(n + 1, dtype=bool)
    is_p[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i::i] = False
    _primes = np.flatnonzero(is_p)
    mu = np.ones(n + 1, dtype=np.int64)
    mu[0] = 0
    # mu por criba lineal simplificada: mu(n) = 0 si p^2|n; si no (-1)^omega
    omega = np.zeros(n + 1, dtype=np.int64)
    sqfree = np.ones(n + 1, dtype=bool)
    sqfree[0] = False
    for p in _primes:
        p = int(p)
        omega[p::p] += 1
        if p * p <= n:
            sqfree[p * p::p * p] = False
    mu = np.where(sqfree, (-1) ** omega, 0)
    mu[0] = 0
    _mu = mu
    _sf = sqfree
    lam = np.zeros(n + 1)
    for p in _primes:
        p = int(p)
        pk = p
        while pk <= n:
            lam[pk] = np.log(p)
            if pk > n // p:
                break
            pk *= p
    _lam = lam


def primes_upto(m):
    _init_global()
    return _primes[_primes <= m]


def build_T(z, D, nmax):
    """Devuelve (T, T_cl, classified) para n en [0, nmax], umbral D, rugosidad z."""
    _init_global(max(nmax, D))
    mu = _mu
    M = np.zeros(nmax + 1)
    L = np.zeros(nmax + 1)
    logd = np.log(np.arange(1, D + 1))
    for d in range(1, D + 1):
        m = mu[d]
        if m != 0:
            M[d::d] += m
            L[d::d] += m * (logd[d - 1] if d > 1 else 0.0)
    logn = np.zeros(nmax + 1)
    logn[1:] = np.log(np.arange(1, nmax + 1))
    U = _lam[:nmax + 1] - (logn * M - L)
    U[0] = 0.0
    rho = np.ones(nmax + 1, dtype=bool)
    rho[0] = False
    for p in _primes[_primes <= z]:
        rho[int(p)::int(p)] = False
    T = np.where(rho, U, 0.0)
    # clasificacion: m_D(n) = prod_{p|n, p<=D} p, capado en D+1
    mD = np.ones(nmax + 1)
    for p in _primes[_primes <= D]:
        p = int(p)
        idx = np.arange(p, nmax + 1, p)
        mD[idx] = np.minimum(mD[idx] * p, D + 1)
    classified = _sf[:nmax + 1] & (mD <= D)
    classified[0] = False
    T_cl = np.where(classified, T, 0.0)
    return T, T_cl, classified


def sfrak(N):
    _init_global()
    r = TWO_C2
    m = N
    for p in _primes[_primes <= int(N ** 0.5) + 1]:
        p = int(p)
        if m % p == 0:
            if p > 2:
                r *= (p - 1.0) / (p - 2.0)
            while m % p == 0:
                m //= p
    if m > 2:
        r *= (m - 1.0) / (m - 2.0)
    return r


def J_range(N):
    lo = N // 3 + 1
    hi = (2 * N + 2) // 3  # exclusivo: n < 2N/3
    return lo, hi


def sums_for_N(T, T_cl, N):
    """S_J, S_0, A_tot, B_tot sobre J para un N dado (arrays ya construidos)."""
    lo, hi = J_range(N)
    a = T[lo:hi]
    b = T[N - hi + 1:N - lo + 1][::-1]
    prod = a * b
    S_J = prod.sum()
    acl = T_cl[lo:hi]
    bcl = T_cl[N - hi + 1:N - lo + 1][::-1]
    S_0 = float((acl * bcl).sum())
    A_tot = float(prod[prod > 0].sum())
    B_tot = float(-prod[prod < 0].sum())
    return float(S_J), S_0, A_tot, B_tot


def mixed_masses(T, classified, N, p_mult=None):
    """A_mix, B_mix sobre J; si p_mult dado, solo pares con p_mult | n."""
    lo, hi = J_range(N)
    if p_mult is None:
        idx = np.arange(lo, hi)
    else:
        start = ((lo + p_mult - 1) // p_mult) * p_mult
        idx = np.arange(start, hi, p_mult)
    if idx.size == 0:
        return 0.0, 0.0
    a = T[idx]
    b = T[N - idx]
    prod = a * b
    both_cl = classified[idx] & classified[N - idx]
    mix = ~both_cl
    pm = prod[mix]
    A = float(pm[pm > 0].sum())
    B = float(-pm[pm < 0].sum())
    return A, B
