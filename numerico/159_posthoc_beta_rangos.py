#!/usr/bin/env python3
"""POST-HOC analysis (NOT pre-registered; written and run 2026-12-01 AFTER the
pre-registered experiment 159/153 z3_fijo_escala completed with gates ALL PASS).
Purpose: sharpen the interpretation of the two REFUTADA verdicts (H-A, H-D) using
only ALREADY-PUBLISHED tables plus the new dump. Every number here is exploratory.

Computes:
  A. beta_c(99), beta_c(149), beta_c(150) from the published doc-151 dump
     (same family r in {s, 3s} as the prereg): the X-drift sequence of the
     published ladder points.
  B. Range-restricted beta_c for C1 vs C2 on the COMMON s-range [23, 317]
     (both restricted identically): real X-drift vs range composition.
  C. Fixed-conductor drift c_r(C2)/c_r(C1) over the common high family
     conductors (c_r = |M_r|/sqrt(X)): median, quartiles, fraction < 1.
  D. Global ladder fit p_global(99->C2) and the X/z decomposition of the
     published 149->150 growth (X-part at z=3, z-part at fixed X).

Stdlib only; no secrets; no Goldbach proof.
"""
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PUB_DUMP = os.path.join(HERE, "resultados", "20261130_151_beta_mr_triada.txt")
NEW_DUMP = os.path.join(HERE, "resultados", "20261201_159_z3_fijo_escala.txt")
X99, X149, X150 = 333333, 3333333, 60666668
XC1, XC2 = 33333333, 60666668


def parse_dump(path):
    tables = {}
    text = None
    for enc in ("utf-8", "utf-16"):
        try:
            with open(path, encoding=enc) as fh:
                text = fh.read()
            break
        except (UnicodeDecodeError, UnicodeError):
            continue
    if text is None:
        raise RuntimeError(f"cannot decode {path}")
    for ln in text.splitlines():
            m = re.match(r"\[(\w+)\] CONDTABLE (.*)", ln.strip())
            if not m:
                continue
            rows = {}
            for part in m.group(2).split(";"):
                f = part.strip().split(",")
                if len(f) >= 4:
                    rows[int(f[0])] = (int(f[1]), float(f[3]))
            tables[m.group(1)] = rows
    return tables


def is_prime(n):
    if n < 2:
        return False
    for p in range(2, math.isqrt(n) + 1):
        if n % p == 0:
            return False
    return True


def family_s(r):
    """s if r in the switching family {s, 3s} with s prime, else None."""
    if is_prime(r):
        return r
    if r % 3 == 0 and is_prime(r // 3):
        return r // 3
    return None


def ols(points):
    n = len(points)
    sx = sum(x for x, _ in points)
    sy = sum(y for _, y in points)
    sxx = sum(x * x for x, _ in points)
    sxy = sum(x * y for x, y in points)
    return (n * sxy - sx * sy) / (n * sxx - sx * sx), n


def beta_c(rows, X, smin=0, smax=10**9):
    pts = []
    for r, (ph, mr) in rows.items():
        s = family_s(r)
        if s is None or not (smin <= s <= smax):
            continue
        pts.append((math.log(s), math.log(mr / math.sqrt(X))))
    return ols(pts)


def sigma_c(rows, X):
    return sum(mr * mr / (ph * X) for ph, mr in rows.values())


def main():
    pub = parse_dump(PUB_DUMP)
    new = parse_dump(NEW_DUMP)
    d99, d149, d150 = pub["doc99"], pub["doc149"], pub["doc150"]
    c1, c2 = new["C1"], new["C2"]

    print("POSTHOC-A beta_c drift sequence (published points, same family def)")
    for tag, rows, x in (("99", d99, X99), ("149", d149, X149),
                         ("150(5|r out)", {r: v for r, v in d150.items() if r % 5}, X150),
                         ("C1", c1, XC1), ("C2", c2, XC2)):
        b, n = beta_c(rows, x)
        smax = max(family_s(r) or 0 for r in rows)
        print(f"  beta_c({tag})={b:.4f} n={n} s_max={smax}")

    print("POSTHOC-B restricted common s-range [23,317] (same range both configs)")
    for tag, rows, x in (("C1", c1, XC1), ("C2", c2, XC2)):
        b, n = beta_c(rows, x, smin=23, smax=317)
        print(f"  beta_c({tag}|s in [23,317])={b:.4f} n={n}")
    for tag, rows, x in (("C1", c1, XC1), ("C2", c2, XC2)):
        b_lo, n_lo = beta_c(rows, x, smin=23, smax=101)
        b_hi, n_hi = beta_c(rows, x, smin=101, smax=317)
        print(f"  {tag} halves: beta_lo(s<=101)={b_lo:.4f} n={n_lo}  "
              f"beta_hi(101<s<=317)={b_hi:.4f} n={n_hi}")

    print("POSTHOC-C fixed-conductor c_r drift C1->C2 (common family, both high)")
    ratios = []
    for r in sorted(set(c1) & set(c2)):
        s = family_s(r)
        if s is None:
            continue
        ratios.append((s, c2[r][1] / c1[r][1] * math.sqrt(XC1 / XC2)))
    ratios.sort()
    vals = sorted(v for _, v in ratios)
    n = len(vals)
    med = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
    q1 = vals[n // 4]
    q3 = vals[3 * n // 4]
    print(f"  n={n} median c2/c1={med:.4f} Q1={q1:.4f} Q3={q3:.4f} "
          f"frac<1={sum(1 for v in vals if v < 1) / n:.3f}")
    print(f"  extremes by s: s={ratios[0][0]} ratio={ratios[0][1]:.4f} ... "
          f"s={ratios[-1][0]} ratio={ratios[-1][1]:.4f}")
    big = sorted(ratios, key=lambda t: -t[1])[:3]
    print("  top-3 gainers: " + "; ".join(f"s={s} {v:.3f}" for s, v in big))
    # aggregate stability of the SAME conductors vs individual noise
    e_c1 = sum(c1[r][1] ** 2 / c1[r][0] / XC1 for r in set(c1) & set(c2))
    e_c2 = sum(c2[r][1] ** 2 / c2[r][0] / XC2 for r in set(c1) & set(c2))
    n_all = len(set(c1) & set(c2))
    print(f"  aggregate over the {n_all} common high conductors: "
          f"Sigma_c(C1 commons)={e_c1:.4f} Sigma_c(C2 commons)={e_c2:.4f} "
          f"ratio={e_c2 / e_c1:.4f} (X grew x{XC2 / XC1:.2f})")

    print("POSTHOC-D global fit and X/z decomposition")
    sig99 = sigma_c(d99, X99)
    sig149 = sigma_c(d149, X149)
    sigc1 = sigma_c(c1, XC1)
    sigc2 = sigma_c(c2, XC2)
    sig150 = sigma_c(d150, X150)
    lnX99, lnX149 = math.log(X99), math.log(X149)
    lnXc1, lnXc2 = math.log(XC1), math.log(XC2)
    p_glob = math.log(sigc2 / sig99) / math.log(lnXc2 / lnX99)
    x_part = sigc2 / sig149
    z_part = sig150 / sigc2
    total = sig150 / sig149
    print(f"  p_global(99->C2, 4 pts, lnX ratio {lnXc2 / lnX99:.4f}) = {p_glob:.4f}")
    print(f"  149->150 decomposition: X_part(149->C2, z=3)={x_part:.4f} "
          f"z_part(C2->150, same X)={z_part:.4f} product={x_part * z_part:.4f} "
          f"published_total={total:.4f}")
    print("RUN_EXIT=0")


if __name__ == "__main__":
    main()
