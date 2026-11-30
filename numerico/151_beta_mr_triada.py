#!/usr/bin/env python3
"""PRE-REGISTERED (notas/PREREG_20261130_151_beta_mr_triada.md, written BEFORE running):
per-conductor |M_r| scaling across the published triad docs 99/149/150, to decompose
the superlinear B_M growth of doc 150 sec. 3 into (i) per-conductor growth, (ii) support
thickening, (iii) composition change. One unified pipeline replicating the VALIDATED
logic of numerico/150_second_factor_z6_N182M.py (identity S_r = M_r + Delta_r, doc 98),
parametrized in (N, A), run at the three published configs:
  doc99 : N=1_000_000, A=3   (z=3, small=[])
  doc149: N=10_000_000, A=3  (z=4, small=[])
  doc150: N=182_000_006, A=3 (z=6, small=[5])
Gates per config (declared in the prereg): exact support counts, identity max_rel < 1e-6,
BM(kappa=1) within 5e-6 relative of published. Analysis: per-conductor LSQ exponent
beta_r of log|M_r| vs log X on the TRIPLE intersection of the high sets (fallback:
149/150 double intersection if triple < 10, declared in prereg); c_r=|M_r|/sqrt(X);
Spearman rank correlation of B_M shares between consecutive scales; Jaccard of top-20;
exact decomposition B_M = X * sum e_r, e_r = |M_r|^2/(phi(r) X).
Standard library + numpy only; no secrets; no network. Evidence, not proof.
"""
import itertools
import math
import time

import numpy as np

CONFIGS = [
    # (name, N, A, published rows, conductors, BM(kappa=1), n_high(kappa=1))
    ("doc99", 1_000_000, 3, 16, 33, 1.981992172e7, 29),
    ("doc149", 10_000_000, 3, 31, 63, 8.603268086e8, 59),
    ("doc150", 182_000_006, 3, 88, 179, 5.493253202e10, 171),
]
KAPPA1 = 1.0


def sieve_primes(n):
    a = np.ones(n + 1, dtype=bool)
    a[:2] = False
    for p in range(2, math.isqrt(n) + 1):
        if a[p]:
            a[p * p::p] = False
    return np.nonzero(a)[0]


def factor_powers(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


def divisors_all(factors):
    out = [1]
    for p, e in factors:
        old = list(out)
        power = 1
        for _ in range(e):
            power *= p
            out += [x * power for x in old]
    return out


def phi(n):
    out = n
    for p, _ in factor_powers(n):
        out -= out // p
    return out


def mobius(n):
    f = factor_powers(n)
    if any(e > 1 for _, e in f):
        return 0
    return -1 if len(f) % 2 else 1


def primitive_root_odd_prime_power(p, e):
    m = p ** e
    ph = p ** (e - 1) * (p - 1)
    qfac = [q for q, _ in factor_powers(ph)]
    for g in range(2, m):
        if math.gcd(g, m) == 1 and all(pow(g, ph // q, m) != 1 for q in qfac):
            return g
    raise RuntimeError(f"primitive root not found for {m}")


def local_primitive_characters(p, e):
    m = p ** e
    if p == 2:
        if e == 1:
            return []
        if e == 2:
            return [("odd", lambda n: (1 + 0j) if n % 4 == 1 else (-1 + 0j))]
        order = 2 ** (e - 2)
        logs = {}
        x = 1
        for t in range(order):
            logs[x] = t
            x = x * 5 % m
        out = []
        for sign in (0, 1):
            for k in range(1, order, 2):
                def val(n, m=m, logs=logs, order=order, sign=sign, k=k):
                    n %= m
                    u = 0 if n % 4 == 1 else 1
                    x = n if u == 0 else (-n) % m
                    t = logs[x]
                    angle = 2 * math.pi * k * t / order
                    z = complex(math.cos(angle), math.sin(angle))
                    return (-1 if sign and u else 1) * z
                out.append(((sign, k), val))
        return out
    ph = p ** (e - 1) * (p - 1)
    g = primitive_root_odd_prime_power(p, e)
    logs = {}
    x = 1
    for t in range(ph):
        logs[x] = t
        x = x * g % m
    out = []
    for k in range(1, ph):
        if k % p == 0:
            continue
        def val(n, m=m, logs=logs, ph=ph, k=k):
            t = logs[n % m]
            angle = 2 * math.pi * k * t / ph
            return complex(math.cos(angle), math.sin(angle))
        out.append((k, val))
    return out


def primitive_characters(modulus):
    if modulus <= 1:
        return
    factors = factor_powers(modulus)
    local = [local_primitive_characters(p, e) for p, e in factors]
    if any(not x for x in local):
        return
    for choice in itertools.product(*local):
        funcs = tuple(item[1] for item in choice)
        def val(n, funcs=funcs):
            z = 1 + 0j
            for f in funcs:
                z *= f(n)
            return z
        yield None, val


def vplus(fs_desc, level):
    product = 1
    for j, p in enumerate(fs_desc, 1):
        product *= p
        if j % 2 == 1 and p * p * product >= level:
            return False
    return True


def squarefree_divisors(fs):
    out = [1]
    for p in fs:
        out += [x * p for x in out]
    return out


def delta_r(r, N):
    factors = factor_powers(r)
    delta = 0j
    for p, e in factors:
        q = r // p
        if e == 1 and q > 1:
            subtotal = 0j
            for _, chi in primitive_characters(q):
                pp = 0j
                x = p
                j = 1
                while x <= N:
                    pp += chi(p) ** j * math.log(p)
                    if x > N // p:
                        break
                    x *= p
                    j += 1
                subtotal += chi(N).conjugate() * pp
            delta += subtotal
    if len(factors) == 1 and factors[0][1] == 1:
        p = factors[0][0]
        x = p
        while x <= N:
            delta += math.log(p)
            if x > N // p:
                break
            x *= p
    return delta


def run_config(name, N, A, pub_rows, pub_conds, pub_BM, pub_high, t0):
    X = N // A
    D = math.isqrt(X)
    z = int(X ** 0.1)
    y = int(X ** (1 / 3))
    small_primes = [int(p) for p in sieve_primes(y - 1)]
    small = [p for p in small_primes if p < z and math.gcd(p, A * N) == 1]
    rows = []
    H = set()
    for s in small_primes:
        if not (z <= s < y) or math.gcd(s, A * N) != 1:
            continue
        L = D // s
        for mask in range(1 << len(small)):
            fs = [small[i] for i in range(len(small)) if (mask >> i) & 1]
            d = math.prod(fs)
            if d < L and vplus(sorted(fs, reverse=True), L):
                rows.append((s, d))
                H.update(squarefree_divisors([s] + fs))
    adivs = divisors_all(factor_powers(A))
    conductors = sorted({a * h for a in adivs for h in H
                         if math.gcd(a, h) == 1 and a * h > 1})
    print(f"[{name}] PARAMS N={N} A={A} X={X} D={D} z={z} y={y} small={small}")
    print(f"[{name}] SUPPORT rows={len(rows)} H={len(H)} conductors={len(conductors)}")
    gate_rows = (len(rows) == pub_rows)
    gate_conds = (len(conductors) == pub_conds)
    primes_all = sieve_primes(N)
    sq = math.isqrt(N)
    extra_vals, extra_bases = [], []
    for p in primes_all[primes_all <= sq]:
        p = int(p)
        x = p * p
        while x <= N:
            extra_vals.append(x)
            extra_bases.append(p)
            if x > N // p:
                break
            x *= p
    vals = np.concatenate([primes_all,
                           np.array(extra_vals, dtype=np.int64)])
    weights = np.concatenate([
        np.log(primes_all.astype(np.float64)),
        np.log(np.array(extra_bases, dtype=np.float64))])
    psi_total = float(weights.sum())
    divmap = {r: divisors_all(factor_powers(r)) for r in conductors}
    needed = sorted({d for ds in divmap.values() for d in ds})
    progress = {}
    for d in needed:
        target = N % d
        progress[d] = float(weights[(vals % d) == target].sum())
    direct, M, errors = {}, {}, {}
    for r in conductors:
        counts = np.bincount(vals % r, weights=weights, minlength=r)
        cop = [a for a in range(r) if math.gcd(a, r) == 1]
        wvals = counts[cop].tolist()
        Sr = 0j
        for _, chi in primitive_characters(r):
            psichi = 0j
            for a, w in zip(cop, wvals):
                psichi += w * chi(a)
            Sr += chi(N).conjugate() * psichi
        direct[r] = Sr
        mr = 0.0
        for d in divmap[r]:
            E = progress[d] - psi_total / phi(d)
            mr += mobius(r // d) * phi(d) * E
        M[r] = mr
        Delta = delta_r(r, N)
        errors[r] = abs(Sr - (mr + Delta))
    max_abs = max(errors.values())
    max_rel = max(errors[r] / max(1.0, abs(direct[r])) for r in conductors)
    print(f"[{name}] IDENTITY max_abs_error={max_abs:.6e} max_rel_error={max_rel:.6e}")
    gate_identity = max_rel < 1e-6
    R0 = math.log(N) ** KAPPA1
    high = [r for r in conductors if r > R0]
    BM = sum(abs(M[r]) ** 2 / phi(r) for r in high)
    rel_bm = abs(BM - pub_BM) / pub_BM
    gate_bm = rel_bm < 5e-6
    print(f"[{name}] KAPPA1 high={len(high)} (pub {pub_high}) BM={BM:.9e} "
          f"(pub {pub_BM:.6e}) rel_diff={rel_bm:.3e}")
    print(f"[{name}] GATE rows={'PASS' if gate_rows else 'FAIL'} "
          f"conductors={'PASS' if gate_conds else 'FAIL'} "
          f"identity={'PASS' if gate_identity else 'FAIL'} "
          f"BM={'PASS' if gate_bm else 'FAIL'} "
          f"ALL={'PASS' if all([gate_rows, gate_conds, gate_identity, gate_bm]) else 'FAIL'}")
    valid = all([gate_rows, gate_conds, gate_identity, gate_bm])
    shares = {}
    for r in high:
        shares[r] = abs(M[r]) ** 2 / phi(r) / BM
    print(f"[{name}] CONDTABLE " + ";".join(
        f"{r},{phi(r)},{M[r].real:.6e},{abs(M[r]):.6e},{shares[r]:.6e}"
        for r in high))
    print(f"[{name}] elapsed={time.time() - t0:.1f}s")
    return {"name": name, "N": N, "X": X, "valid": valid, "high": high,
            "M": M, "shares": shares, "BM": BM}


def rank_avg(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    ranks = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(xs, ys):
    if len(xs) < 3:
        return float("nan")
    rx, ry = rank_avg(xs), rank_avg(ys)
    mx = sum(rx) / len(rx)
    my = sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx)
                    * sum((b - my) ** 2 for b in ry))
    return num / den if den else float("nan")


def top20(res):
    return set(sorted(res["shares"], key=lambda r: -res["shares"][r])[:20])


def main():
    t0 = time.time()
    results = []
    for name, N, A, pr, pc, pb, ph in CONFIGS:
        results.append(run_config(name, N, A, pr, pc, pb, ph, t0))
    r99, r149, r150 = results
    all_valid = all(res["valid"] for res in results)
    print(f"OVERALL GATES {'ALL_PASS' if all_valid else 'SOME_FAIL'} "
          f"(run INVALID if any FAIL; no interpretation)")
    if not all_valid:
        print("RUN_INVALID=1")
        return
    # --- A/B: per-conductor exponent on the triple intersection of high sets
    inter3 = set(r99["high"]) & set(r149["high"]) & set(r150["high"])
    print(f"ANALYSIS triple_intersection={len(inter3)}")
    usable = [r for r in sorted(inter3)
              if abs(r99["M"][r]) > 1e-8 and abs(r149["M"][r]) > 1e-8
              and abs(r150["M"][r]) > 1e-8]
    if len(usable) < 10:
        inter2 = set(r149["high"]) & set(r150["high"])
        usable = [r for r in sorted(inter2)
                  if abs(r149["M"][r]) > 1e-8 and abs(r150["M"][r]) > 1e-8]
        print(f"ANALYSIS fallback_double_intersection={len(usable)}")
    betas = []
    ctab = {res["name"]: {} for res in results}
    for r in usable:
        pts = []
        for res in results:
            if r in res["M"] and abs(res["M"][r]) > 1e-8:
                pts.append((math.log(res["X"]),
                            math.log(abs(res["M"][r]))))
                ctab[res["name"]][r] = abs(res["M"][r]) / math.sqrt(res["X"])
        if len(pts) < 3:
            continue
        mx = sum(p[0] for p in pts) / len(pts)
        my = sum(p[1] for p in pts) / len(pts)
        num = sum((p[0] - mx) * (p[1] - my) for p in pts)
        den = sum((p[0] - mx) ** 2 for p in pts)
        betas.append(num / den)
    betas.sort()
    med = betas[len(betas) // 2]
    q1 = betas[len(betas) // 4]
    q3 = betas[(3 * len(betas)) // 4]
    print(f"ANALYSIS beta_fit n={len(betas)} median={med:.4f} "
          f"IQR=[{q1:.4f},{q3:.4f}] min={betas[0]:.4f} max={betas[-1]:.4f}")
    print(f"VERDICT H-G beta: "
          f"{'CONFIRMED_sqrt_band_[0.40,0.70]' if 0.40 <= med <= 0.70 else 'OUT_OF_BAND'}"
          f"{'_ANOMALOUS_GT_0.70' if med > 0.70 else ''}"
          f"{'_SUBSQRT_LT_0.40' if med < 0.40 else ''}")
    for res in results:
        cs = sorted(ctab[res["name"]].values())
        if not cs:
            continue
        print(f"ANALYSIS c_r {res['name']} n={len(cs)} median={cs[len(cs) // 2]:.6e} "
              f"min={cs[0]:.6e} max={cs[-1]:.6e}")
    first, last = results[0], results[-1]
    ratio = sorted(ctab[last["name"]][r] / ctab[first["name"]][r]
                   for r in usable
                   if ctab[last["name"]].get(r) and ctab[first["name"]].get(r))
    if not ratio:
        ratio = [float("nan")]
    print(f"ANALYSIS c_r ratio {last['name']}/{first['name']} on usable: "
          f"median={ratio[len(ratio) // 2]:.4f} "
          f"min={ratio[0]:.4f} max={ratio[-1]:.4f} "
          f"(H-G stability: median within factor 3)")
    # --- C: persistence between consecutive scales
    for ra, rb in ((r99, r149), (r149, r150)):
        inter = sorted(set(ra["shares"]) & set(rb["shares"]))
        rho = spearman([ra["shares"][r] for r in inter],
                       [rb["shares"][r] for r in inter])
        j = len(top20(ra) & top20(rb)) / len(top20(ra) | top20(rb))
        print(f"ANALYSIS persistence {ra['name']}->{rb['name']} "
              f"inter={len(inter)} spearman={rho:.4f} top20_jaccard={j:.4f} "
              f"(H-I: rho>=0.30 persistent)")
    # --- D: exact decomposition B_M = X * sum e_r on high sets
    for ra, rb in ((r99, r149), (r149, r150)):
        sa = sum(abs(ra["M"][r]) ** 2 / (phi(r) * ra["X"]) for r in ra["high"])
        sb = sum(abs(rb["M"][r]) ** 2 / (phi(r) * rb["X"]) for r in rb["high"])
        bm_ratio = rb["BM"] / ra["BM"]
        x_ratio = rb["X"] / ra["X"]
        e_ratio = sb / sa
        n_ratio = len(rb["high"]) / len(ra["high"])
        mean_e_ratio = e_ratio / n_ratio
        print(f"ANALYSIS decomp {ra['name']}->{rb['name']} "
              f"BM_ratio={bm_ratio:.4f} = X_ratio={x_ratio:.4f} * "
              f"sum_e_ratio={e_ratio:.4f}; sum_e_ratio = n_ratio={n_ratio:.4f} * "
              f"mean_e_ratio={mean_e_ratio:.4f}")
    print(f"RUN_EXIT=0 total_elapsed={time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
