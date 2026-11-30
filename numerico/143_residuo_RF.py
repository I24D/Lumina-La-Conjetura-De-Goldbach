#!/usr/bin/env python3
# 142_residuo_RF.py  (Doc 142)
# Primera medicion exacta de R_F(d) = F(d) - K_inf*h(d)*l(d)
# en UN nivel del marco del 130b: z = 53, L = 2585 (el nivel
# del doc 132, donde la correccion Wt se verifico con
# diferencia racional cero).
#   F(d)  : fibra completa exacta (C1)-(C3) del doc 130a §1,
#           sumada en fracciones via conteos enteros por
#           (d, phi(r')).
#   a(d)  : mu(d)/phi(d) exacto.  h(d) exacto (fraccion).
#   lam(d): lam_of_pf del doc 113 (via 129a).
#   K_inf : prod_p (1 + 1/(p(p-1))) (normalizacion de la
#           serie, doc 136 §1), producto sobre p <= 10^6 con
#           cota de cola; contraste zeta(2)zeta(3)/zeta(6).
#   l0(d) : max(0, ln(L/lam(d))); variante l1: l0 si
#           lam(d) < L, ln z si lam(d) >= L (borde del marco,
#           doc 136 §1(ii)/§3).
# Cobertura: TODOS los pares (n, r') externos no extremos
# del nivel; generados = chequeados, sin muestreo.
# Chequeo exacto: sum_d a(d)F(d) == B_ext^ne directo.
import importlib.util
import math
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "d129a", "129a_descomposicion.py")
d129 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d129)
build_level = d129.build_level
lam_of_pf = d129.lam_of_pf
gen_divs = d129.gen_divs

Z = int(sys.argv[1]); L = int(sys.argv[2]); TAG = sys.argv[3]
D = Z * Z  # corte del doc 141 §4


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i, v in enumerate(sieve) if v]


def k_infty():
    """K_inf = prod_p (1 + 1/(p(p-1))) con cola acotada:
    log cola <= sum_{p>1e6} 1/(p(p-1)) + O(p^-3)
    <= int_{1e6}^inf dt/(t^2 ln t) * (1+eps)."""
    pr = primes_upto(10 ** 6)
    lp = 0.0
    for p in pr:
        lp += math.log1p(1.0 / (p * (p - 1)))
    tail = 1.0 / (10 ** 6 * math.log(10 ** 6)) * 1.1
    return math.exp(lp), tail, len(pr)


def h_frac(pf):
    h = Fraction(1)
    for p in pf:
        h *= Fraction(p * (p - 1), p * (p - 1) + 1)
    return h


def main():
    t0 = time.time()
    ctx = build_level(Z, L)
    capas, N, npf, phin, qc = (ctx["capas"], ctx["N"],
                               ctx["npf"], ctx["phin"],
                               ctx["qc"])
    print("== DOC 143: R_F en z=%d, L=%d (tag %s) ==" % (Z, L, TAG))
    print("Q_c = %.10f | |capa| = %d | |N(L)| = %d"
          % (qc, len(capas), len(N)))
    # ---- enumeracion completa de pares ne y fibras ----
    cnt = Counter()          # (d, phi(r')) -> nº de pares
    dpf_of = {}              # d -> tupla de primos (desc)
    Bne_direct = Fraction(0)
    gen_pairs = chk_pairs = 0
    for n in N:
        primes = npf[n]
        fn = phin[n]
        for (rp, dp, mu_dp, dpf) in gen_divs(primes):
            if rp == 1 or rp == n or rp in capas:
                continue
            gen_pairs += 1
            phi_rp = fn // (phi_of_pf(dpf))
            cnt[(dp, phi_rp)] += 1
            if dp not in dpf_of:
                dpf_of[dp] = dpf
            Bne_direct += Fraction(mu_dp, fn)
            chk_pairs += 1
    print("pares ne: generados = %d, chequeados = %d"
          % (gen_pairs, chk_pairs))
    # ---- F(d) exacto por fibra ----
    F = defaultdict(Fraction)
    for (dp, v), c in cnt.items():
        F[dp] += Fraction(c, v)
    fibers = sorted(F)
    print("fibras d>=2 con F(d)>0: %d (min d=%d, max d=%d)"
          % (len(fibers), fibers[0], fibers[-1]))
    # chequeo exacto de la reagrupacion (130a K2)
    Bne_fib = Fraction(0)
    for d in fibers:
        pf = dpf_of[d]
        mu = (-1) ** len(pf)
        Bne_fib += Fraction(mu, phi_of_pf(pf)) * F[d]
    print("B_ext^ne directo = %s" % Bne_direct)
    print("B_ext^ne fibras  = %s" % Bne_fib)
    print("diferencia racional: %s | B_ext^ne/Q_c = %.6f"
          % (Bne_fib - Bne_direct, float(Bne_direct) / qc))
    assert Bne_fib == Bne_direct
    # ---- K_inf ----
    Kinf, tail, npr = k_infty()
    print("K_inf = %.10f (primos <= 1e6: %d; cola log <= %.2e)"
          % (Kinf, npr, tail))
    # ---- R_F por fibra, dos variantes de l ----
    rows = []
    for d in fibers:
        pf = dpf_of[d]
        mu = (-1) ** len(pf)
        phi_d = phi_of_pf(pf)
        a = Fraction(mu, phi_d)
        lam = lam_of_pf(pf)
        h = h_frac(pf)
        Fd = F[d]
        l0 = max(0.0, math.log(L / lam)) if lam > 0 else 0.0
        l1 = l0 if lam < L else math.log(Z)
        m0 = Kinf * float(h) * l0
        m1 = Kinf * float(h) * l1
        rows.append(dict(d=d, pf=pf, mu=mu, om=len(pf),
                         phi=phi_d, lam=lam, a=a, h=h, F=Fd,
                         l0=l0, l1=l1,
                         RF0=float(Fd) - m0,
                         RF1=float(Fd) - m1, m0=m0))
    out = open("salida_doc143_%s.txt" % TAG, "w")
    def log(s=""):
        print(s)
        out.write(s + "\n")
    for var in ("RF0", "RF1"):
        S = sum(float(r["a"]) * r[var] for r in rows)
        S_le = sum(float(r["a"]) * r[var] for r in rows
                   if r["d"] <= D)
        S_gt = S - S_le
        log("Σ a(d)R_F(d) [%s] = %+.8f | /Q_c = %+.6f | "
            "d<=D: %+.6f Q_c | d>D: %+.6f Q_c"
            % (var, S, S / qc, S_le / qc, S_gt / qc))
    # modelo total (variante 0) contra B_ext^ne
    mod = sum(float(r["a"]) * r["m0"] for r in rows)
    log("Σ a(d)K_inf h l0 = %+.8f | /Q_c = %+.6f "
        "(B_ext^ne/Q_c = %+.6f)"
        % (mod, mod / qc, float(Bne_direct) / qc))
    # ---- distribucion de signos de a(d)R_F(d) (var 0) ----
    for var in ("RF0", "RF1"):
        pos = [r for r in rows if float(r["a"]) * r[var] > 0]
        neg = [r for r in rows if float(r["a"]) * r[var] < 0]
        zer = [r for r in rows if float(r["a"]) * r[var] == 0]
        mp = sum(float(r["a"]) * r[var] for r in pos)
        mn = sum(float(r["a"]) * r[var] for r in neg)
        log("[%s] a*R_F: + : %d fibras, masa %+.6f Q_c | "
            "- : %d fibras, masa %+.6f Q_c | 0 : %d fibras"
            % (var, len(pos), mp / qc, len(neg), mn / qc,
               len(zer)))
    # ---- error relativo por fibra (modelo > 0) ----
    rel = [(abs(r["RF0"]) / r["m0"], r) for r in rows
           if r["m0"] > 0]
    rel.sort(reverse=True)
    log("fibras con modelo l0 > 0: %d de %d"
        % (len(rel), len(rows)))
    log("max |R_F|/(K h l0) = %.4f en d=%d (F=%.6f, mod=%.6f,"
        " lam=%d, omega=%d)"
        % (rel[0][0], rel[0][1]["d"], float(rel[0][1]["F"]),
           rel[0][1]["m0"], rel[0][1]["lam"], rel[0][1]["om"]))
    med = rel[len(rel) // 2][0]
    log("mediana |R_F|/(K h l0) = %.4f" % med)
    # ---- estratos: signo de R_F por omega y por lam vs L --
    for key, name in ((lambda r: r["om"], "omega"),
                      (lambda r: 0 if r["lam"] < L else 1,
                       "lam<L / lam>=L")):
        agg = defaultdict(lambda: [0, 0.0, 0.0])
        for r in rows:
            k = key(r)
            agg[k][0] += 1
            agg[k][1] += float(r["a"]) * r["RF0"]
            agg[k][2] += r["RF0"]
        for k in sorted(agg):
            c, s, sr = agg[k]
            log("estrato %s=%s: %d fibras | ΣaR_F = %+.6f Q_c"
                " | Σ R_F = %+.4f" % (name, k, c, s / qc, sr))
    # ---- detalle fibras cortas lam < L (doc 143) ----
    short = [r for r in rows if r["lam"] < L]
    rest = [r for r in rows if r["lam"] >= L]
    ss0 = sum(float(r["a"]) * r["RF0"] for r in short)
    ss1 = sum(float(r["a"]) * r["RF1"] for r in short)
    sr0 = sum(float(r["a"]) * r["RF0"] for r in rest)
    log("FIBRAS CORTAS lam<L: %d | ΣaR_F[l0] = %+.6f Q_c | "
        "ΣaR_F[l1] = %+.6f Q_c" % (len(short), ss0 / qc, ss1 / qc))
    log("RESTO lam>=L: %d fibras | ΣaR_F[l0] = %+.6f Q_c"
        % (len(rest), sr0 / qc))
    top = sorted(short, key=lambda r: -abs(float(r["a"]) * r["RF0"]))
    for r in top[:8]:
        log("  corta d=%d om=%d lam=%d F=%.6f mod=%.6f "
            "aR_F/Q_c=%+.6f" % (r["d"], r["om"], r["lam"],
            float(r["F"]), r["m0"],
            float(r["a"]) * r["RF0"] / qc))
    for dd in (5, 7):
        rr = [r for r in rows if r["d"] == dd]
        if rr:
            r = rr[0]
            log("  d=%d presente: lam=%d, aR_F[l0]/Q_c=%+.6f"
                % (dd, r["lam"], float(r["a"]) * r["RF0"] / qc))
        else:
            log("  d=%d ausente en este nivel" % dd)
    # correlacion signo(R_F) vs mu(d)
    tab = Counter()
    for r in rows:
        s = (r["RF0"] > 0) - (r["RF0"] < 0)
        tab[(r["mu"], s)] += 1
    log("signo(R_F) x mu(d): " +
        " | ".join("mu=%+d,sgn=%+d: %d" % (k[0], k[1], v)
                   for k, v in sorted(tab.items())))
    # extremos de R_F
    by_rf = sorted(rows, key=lambda r: -abs(r["RF0"]))
    log("mayores |R_F| (var 0):")
    for r in by_rf[:8]:
        log("  d=%d om=%d lam=%d F=%.6f mod=%.6f R_F=%+.6f "
            "a*R_F/Q_c=%+.6f"
            % (r["d"], r["om"], r["lam"], float(r["F"]),
               r["m0"], r["RF0"],
               float(r["a"]) * r["RF0"] / qc))
    log("fibras con lam >= L: %d de %d"
        % (sum(1 for r in rows if r["lam"] >= L), len(rows)))
    log("Tiempo: %.1f s" % (time.time() - t0))
    out.close()
    return 0


def phi_of_pf(pf):
    f = 1
    for p in pf:
        f *= (p - 1)
    return f


if __name__ == "__main__":
    sys.exit(main())
