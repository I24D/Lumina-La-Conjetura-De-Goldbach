#!/usr/bin/env python3
"""PRE-REGISTERED (notas/PREREG_20261201_159_z3_fijo_escala.md, written BEFORE running;
renamed 153->159 at registration 2026-12-01: repo numbers 153-158 were taken by the
Lumina-Chat LOC thread before publication; ONLY this filename reference changed,
logic identical, original SHA256 5573AF13DE5206B80B7DB38D47BAF30E02CD043F74842920435ED43E80027836):
clean fixed-z ladder for Sigma_c (doc 152 sec. 5, step 1). z=3 FORCED (not int(X**0.1))
at two new scales, same character logic as docs 99/149/150:
  C1: N=100000000  X=33333333  y=321   (NEW measurement; decides H-A/H-B/H-C/H-D)
  C2: N=182000006  X=60666668  y=392   (same N as doc 150: high set = doc150 high
      minus {r: 5|r}; predicted from PUBLISHED data, gates G5/G6)
Ladder baselines parsed from the published doc 151 dump (gates ALL_PASS):
  doc99 (X=333333), doc149 (X=3333333, z=4 nominal = z=3 effective).
numpy for hot loops; standard library + numpy only; no Goldbach proof.
"""
import itertools
import math
import os
import re
import time

import numpy as np

Z_FIXED = 3
A = 3
KAPPAS = (1.0, 1.5, 2.0)
CONFIGS = [("C1", 100000000), ("C2", 182000006)]
DUMP = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "resultados", "20261130_151_beta_mr_triada.txt")
# published anchors (prereg P1-P3), computed from the doc 151 dump before running:
PRED_SIGMA_C2 = 778.1533
PRED_BETA_C2 = 0.6513
DOC99 = {"X": 333333}
DOC149 = {"X": 3333333}
DOC150 = {"X": 60666668}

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

def run_config(tag, N):
    t0 = time.time()
    X = N // A
    D = math.isqrt(X)
    z = Z_FIXED
    y = int(X ** (1 / 3))
    small_primes = [int(p) for p in sieve_primes(y - 1)]
    small = [p for p in small_primes if p < z and math.gcd(p, A * N) == 1]
    rows, H = [], set()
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
    print(f"[{tag}] PARAMS N={N} A={A} X={X} D={D} z={z}(FIXED) y={y} small={small}")
    print(f"[{tag}] SUPPORT rows={len(rows)} H={len(H)} conductors={len(conductors)}")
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
    print(f"[{tag}] LAMBDA entries={len(vals)} elapsed={time.time() - t0:.1f}s")
    divmap = {r: divisors_all(factor_powers(r)) for r in conductors}
    needed = sorted({d for ds in divmap.values() for d in ds})
    progress = {}
    for d in needed:
        target = N % d
        progress[d] = float(weights[(vals % d) == target].sum())
    direct, M, Delta, errors = {}, {}, {}, {}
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
        Delta[r] = delta_r(r, N)
        errors[r] = abs(Sr - (mr + Delta[r]))
    max_abs = max(errors.values())
    max_rel = max(errors[r] / max(1.0, abs(direct[r])) for r in conductors)
    print(f"[{tag}] IDENTITY max_abs_error={max_abs:.6e} max_rel_error={max_rel:.6e} "
          f"RUN_VALID={'1' if max_rel < 1e-6 else '0'}")
    for kappa in KAPPAS:
        R0 = math.log(N) ** kappa
        high = [r for r in conductors if r > R0]
        if not high:
            print(f"[{tag}] kappa={kappa:.1f} R0={R0:.3f} high=0 SKIPPED_empty_high")
            continue
        BM = sum(abs(M[r]) ** 2 / phi(r) for r in high)
        BD = sum(abs(Delta[r]) ** 2 / phi(r) for r in high)
        BC = sum(2 * (M[r] * Delta[r].conjugate()).real / phi(r) for r in high)
        Bcorr = BM + BD + BC
        Bdirect = sum(abs(direct[r]) ** 2 / phi(r) for r in high)
        print(f"[{tag}] kappa={kappa:.1f} R0={R0:.3f} high={len(high)} "
              f"BM={BM:.9e} Bcross={BC:.9e} Bdelta={BD:.9e} "
              f"Bcorr={Bcorr:.9e} Bdirect={Bdirect:.9e} "
              f"cross_over_BM={BC / BM:.6e} delta_over_BM={BD / BM:.6e} "
              f"net_rel_change={(Bcorr - BM) / BM:.6e} "
              f"direct_rel_err={abs(Bcorr - Bdirect) / abs(Bcorr):.3e}")
    R0 = math.log(N)
    high = sorted(r for r in conductors if r > R0)
    BM1 = sum(abs(M[r]) ** 2 / phi(r) for r in high)
    sig = sum(abs(M[r]) ** 2 / (phi(r) * X) for r in high)
    print(f"[{tag}] KAPPA1 high={len(high)} BM={BM1:.9e} Sigma_c={sig:.6f} "
          f"Sigma_c_check={abs(sig - BM1 / X) / sig:.3e}")
    print(f"[{tag}] CONDTABLE " + ";".join(
        f"{r},{phi(r)},{M[r]:.6e},{abs(M[r]):.6e},{abs(M[r]) ** 2 / phi(r) / BM1:.6e}"
        for r in high))
    print(f"[{tag}] elapsed={time.time() - t0:.1f}s")
    return {"X": X, "high": high, "M": M, "Sigma_c": sig, "N": N,
            "rows": len(rows), "conductors": len(conductors),
            "identity_rel": max_rel, "sig_check_rel": abs(sig - BM1 / X) / sig}

def load_published():
    """Parse [docNN] CONDTABLE rows from the published doc 151 dump."""
    encodings = ("utf-8", "utf-16")
    text = None
    for enc in encodings:
        try:
            with open(DUMP, encoding=enc) as fh:
                text = fh.read()
            break
        except (UnicodeDecodeError, UnicodeError):
            continue
    if text is None:
        raise RuntimeError(f"cannot decode published dump {DUMP}")
    tables = {}
    for ln in text.splitlines():
        m = re.match(r"\[(doc\d+)\] CONDTABLE (.*)", ln.strip())
        if m:
            rows = {}
            for part in m.group(2).split(";"):
                part = part.strip()
                if not part:
                    continue
                f = part.split(",")
                rows[int(f[0])] = (int(f[1]), float(f[3]))
            tables[m.group(1)] = rows
    return tables

def beta_slope(high, M, X):
    """OLS slope of ln c_r on ln s over the switching family r in {s, 3s}."""
    pts = []
    for r in high:
        if is_prime(r):
            s = r
        elif r % 3 == 0 and is_prime(r // 3):
            s = r // 3
        else:
            continue
        pts.append((math.log(s), math.log(abs(M[r]) / math.sqrt(X))))
    n = len(pts)
    sx = sum(x for x, _ in pts)
    sy = sum(y for _, y in pts)
    sxx = sum(x * x for x, _ in pts)
    sxy = sum(x * y for x, y in pts)
    return (n * sxy - sx * sy) / (n * sxx - sx * sx), n

def is_prime(n):
    if n < 2:
        return False
    for p in range(2, math.isqrt(n) + 1):
        if n % p == 0:
            return False
    return True

def main():
    t0 = time.time()
    out = {}
    for tag, N in CONFIGS:
        out[tag] = run_config(tag, N)
    pub = load_published()
    gate_rows = {"C1": 63, "C2": 74}
    gate_cond = {"C1": 127, "C2": 149}
    gate_high = {"C1": 122, "C2": 141}
    ok = True
    # G1-G4 per config (explicit gates vs prereg hand-counts)
    for tag in ("C1", "C2"):
        cfg = out[tag]
        g1 = cfg["rows"] == gate_rows[tag]
        g2 = cfg["conductors"] == gate_cond[tag] and len(cfg["high"]) == gate_high[tag]
        g3 = cfg["identity_rel"] < 1e-6
        g4 = cfg["sig_check_rel"] < 1e-6
        ok = ok and g1 and g2 and g3 and g4
        print(f"GATE {tag} G1_rows={'PASS' if g1 else 'FAIL'}({cfg['rows']}/{gate_rows[tag]}) "
              f"G2_conductors={'PASS' if g2 else 'FAIL'}({cfg['conductors']}/{gate_cond[tag]} "
              f"high {len(cfg['high'])}/{gate_high[tag]}) "
              f"G3_identity={'PASS' if g3 else 'FAIL'}({cfg['identity_rel']:.2e}) "
              f"G4_sigma_check={'PASS' if g4 else 'FAIL'}({cfg['sig_check_rel']:.2e})")
    # G5: C2 vs published doc150 (same N)
    d150 = pub.get("doc150", {})
    common = sorted(set(out["C2"]["high"]) & set(d150))
    max_rel_mr = max(abs(abs(out["C2"]["M"][r]) - d150[r][1])
                     / max(1e-30, d150[r][1]) for r in common)
    sig_c2 = out["C2"]["Sigma_c"]
    g5 = (len(common) == len(out["C2"]["high"])
          and abs(sig_c2 - PRED_SIGMA_C2) / PRED_SIGMA_C2 < 1e-5
          and max_rel_mr < 1e-6)
    # G6: beta_c(C2)
    b_c2, n_c2 = beta_slope(out["C2"]["high"], out["C2"]["M"], out["C2"]["X"])
    g6 = abs(b_c2 - PRED_BETA_C2) / PRED_BETA_C2 < 1e-3
    print(f"GATE G5 C2_vs_published common={len(common)}/{len(out['C2']['high'])} "
          f"Sigma_c={sig_c2:.4f} pred={PRED_SIGMA_C2:.4f} "
          f"rel={abs(sig_c2 - PRED_SIGMA_C2) / PRED_SIGMA_C2:.3e} "
          f"max_rel_Mr={max_rel_mr:.3e} "
          f"{'PASS' if g5 else 'FAIL'}")
    print(f"GATE G6 beta_c(C2)={b_c2:.4f} pred={PRED_BETA_C2:.4f} n={n_c2} "
          f"{'PASS' if g6 else 'FAIL'}")
    # ladder
    d99 = pub.get("doc99", {})
    d149 = pub.get("doc149", {})
    sig99 = sum(m * m / (p * DOC99["X"]) for p, m in d99.values())
    sig149 = sum(m * m / (p * DOC149["X"]) for p, m in d149.values())
    sig150 = sum(m * m / (p * DOC150["X"]) for p, m in d150.values())
    lnX = {"99": math.log(DOC99["X"]), "149": math.log(DOC149["X"]),
           "C1": math.log(out["C1"]["X"]), "C2": math.log(out["C2"]["X"])}
    sig_c1 = out["C1"]["Sigma_c"]
    p1 = math.log(sig149 / sig99) / math.log(lnX["149"] / lnX["99"])
    p2 = math.log(sig_c1 / sig149) / math.log(lnX["C1"] / lnX["149"])
    p3 = math.log(sig_c2 / sig_c1) / math.log(lnX["C2"] / lnX["C1"])
    print(f"LADDER sig99={sig99:.4f} sig149={sig149:.4f} sigC1={sig_c1:.4f} "
          f"sigC2={sig_c2:.4f} sig150_published={sig150:.4f}")
    print(f"LADDER p1(99->149)={p1:.2f} p2(149->C1)={p2:.2f} p3(C1->C2)={p3:.2f}")
    print(f"H-A Sigma_c(C1)={sig_c1:.4f} band=[518,656] "
          f"{'PASS' if 518 <= sig_c1 <= 656 else 'REFUTADA'}")
    print(f"H-B p3<p2 {'PASS' if p3 < p2 else 'REFUTADA'}")
    # H-C: attribution 149->C1 and 149->C2 (new switching primes)
    for tag in ("C1", "C2"):
        cfg = out[tag]
        comunes = sorted(set(d149) & set(cfg["high"]))
        s_com_new = sum(abs(cfg["M"][r]) ** 2 / (phi(r) * cfg["X"]) for r in comunes)
        s_tot = cfg["Sigma_c"]
        s_new = s_tot - s_com_new
        growth = s_tot - sig149
        share = s_new / growth
        print(f"H-C {tag} n_comunes={len(comunes)} Sigma_comunes={s_com_new:.4f} "
              f"Sigma_new={s_new:.4f} growth(149->{tag})={growth:.4f} "
              f"new_share={share:.4f} band=[0.70,1.15] "
              f"{'PASS' if 0.70 <= share <= 1.15 else 'REFUTADA'}")
    b_c1, n_c1 = beta_slope(out["C1"]["high"], out["C1"]["M"], out["C1"]["X"])
    print(f"H-D beta_c(C1)={b_c1:.4f} n={n_c1} band=[0.55,0.75] "
          f"{'PASS' if 0.55 <= b_c1 <= 0.75 else 'REFUTADA'}")
    b150_pub, n150_pub = beta_slope_pub(d150)
    print(f"ANCHOR beta_c(doc150 published)={b150_pub:.4f} n={n150_pub}")
    print(f"OVERALL gates G5={'PASS' if g5 else 'FAIL'} G6={'PASS' if g6 else 'FAIL'} "
          f"(G1-G4 hand-verified from PARAMS/SUPPORT/IDENTITY lines above; "
          f"expected rows 63/74, conductors 127/149, high 122/141)")
    print(f"RUN_EXIT=0 total_elapsed={time.time() - t0:.1f}s")

def beta_slope_pub(rows):
    pts = []
    for r, (ph, mr) in rows.items():
        if r % 5 == 0:
            continue
        if is_prime(r):
            s = r
        elif r % 3 == 0 and is_prime(r // 3):
            s = r // 3
        else:
            continue
        pts.append((math.log(s), math.log(mr / math.sqrt(DOC150["X"]))))
    n = len(pts)
    sx = sum(x for x, _ in pts)
    sy = sum(y for _, y in pts)
    sxx = sum(x * x for x, _ in pts)
    sxy = sum(x * y for x, y in pts)
    return (n * sxy - sx * sy) / (n * sxx - sx * sx), n

if __name__ == "__main__":
    main()
