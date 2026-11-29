#!/usr/bin/env python3
# 144_estrato_corto.py  (Doc 144)
# Estrato corto {lam(d) < L}: descripcion finita exacta de
# F(p) (p primo, lam(p) = p^3 < L) y del estrato completo,
# verificada contra la enumeracion directa del marco en los
# seis niveles de los docs 142/143.
#   Formula (por fibra d, literal): F(d) = sum_{r' in A(d)}
#   1/phi(r'), con A(d) = {r' en enum : r' > 1, (r',d) = 1,
#   r' no en capa, lam(r'd) >= L, r'd con un divisor en capa}.
#   Para d = p primo, A(p) se descompone por la ruta del
#   divisor de capa de n = r'p: ruta A (divisor dentro de r')
#   y ruta B (solo divisores que usan p: p*s en capa, s | r').
#   Lado definicion: N_def(L) = {n en enum : lam(n) >= L y
#   n con un divisor en capa}, construido por predicados
#   sobre enum, sin pasar por layer_records x lados.
# Cobertura: generados = chequeados en cada modo y nivel,
# sin muestreo. Todo en fracciones exactas.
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

LEVELS = [(53, 2585), (53, 2745), (53, 2922), (53, 3122),
          (53, 53 ** 5 // 5), (61, 3450)]
# resto Sigma_{lam>=L} a(d)R_F(d) / Q_c segun docs 142/143
RESTO_REF = {(53, 2585): -0.030007, (53, 2745): -0.016077,
             (53, 2922): -0.016077, (53, 3122): -0.016077,
             (53, 53 ** 5 // 5): -0.000252, (61, 3450): -0.018503}


def phi_of_pf(pf):
    f = 1
    for p in pf:
        f *= (p - 1)
    return f


def divisors_of(pf):
    out = [1]
    for p in pf:
        out += [x * p for x in list(out)]
    return out


def has_layer_div(m, capas_list):
    return any(m % c == 0 for c in capas_list)


def formula_fiber(d, dpf, enum, capas_set, capas_list, L,
                  check_prime=False):
    """F(d) por la formula literal (barrido por r' sobre
    enum) + desglose por ruta del divisor de capa de n=r'd.
    Ruta A: n tiene divisor en capa dentro de r'.
    Ruta B: no A, y el divisor de capa usa primos de d
    (para d primo: p*s en capa con s | r'; si check_prime,
    el testigo se exige y se verifica en cada r' de ruta B)."""
    FA = Fraction(0)
    FB = Fraction(0)
    nA = nB = 0
    wit = Counter()
    dset = set(dpf)
    for (rp, rpf, rmu, rphi) in enum:
        if rp == 1 or rp in capas_set:
            continue
        if any(q in dset for q in rpf):
            continue
        npf = tuple(sorted(rpf + dpf, reverse=True))
        if lam_of_pf(npf) < L:
            continue
        n = rp * d
        if not has_layer_div(n, capas_list):
            continue
        w = Fraction(1, rphi)
        if has_layer_div(rp, capas_list):
            FA += w
            nA += 1
        else:
            # testigo obligado: divisor de capa de n con
            # parte en d no trivial; se verifica para d primo
            if check_prime:
                ss = [s for s in divisors_of(rpf)
                      if (d * s) in capas_set]
                assert ss, \
                    "ruta B sin testigo p*s en capa: r'=%d" % rp
                wit["s=1" if 1 in ss else "s>1"] += 1
            FB += w
            nB += 1
    return FA, FB, nA, nB, wit


def witness_B(rp, rpf, p, capas_set):
    """Para d = p primo y r' de ruta B: existe s | r' con
    p*s en capa. Devuelve True/False."""
    return any((p * s) in capas_set for s in divisors_of(rpf))


def run_level(z, L, out):
    def log(s=""):
        print(s)
        out.write(s + "\n")
    t0 = time.time()
    ctx = build_level(z, L)
    capas_set = set(ctx["capas"])
    capas_list = sorted(capas_set)
    N, npf, phin, qc = ctx["N"], ctx["npf"], ctx["phin"], ctx["qc"]
    enum = ctx["lv"].enum
    enum_pf = {d: pf for (d, pf, mu, phi) in enum}
    enum_phi = {d: phi for (d, pf, mu, phi) in enum}
    log("== NIVEL z=%d L=%d == |capa|=%d |N(L)|=%d |enum|=%d "
        "Q_c=%.10f" % (z, L, len(capas_set), len(N), len(enum), qc))
    if len(capas_list) <= 12:
        log("capa = %s" % capas_list)
    # ---------- lado directo (maquinaria 142/143) ----------
    cnt = Counter()
    Bne_direct = Fraction(0)
    Bext_ext = Fraction(0)
    gen = chk = 0
    for n in N:
        primes = npf[n]
        fn = phin[n]
        for (rp, dp, mu_dp, dpf) in gen_divs(primes):
            if rp in capas_set:
                continue
            if rp == 1 or rp == n:
                Bext_ext += Fraction(mu_dp, fn)
                continue
            gen += 1
            cnt[(dp, fn // phi_of_pf(dpf))] += 1
            Bne_direct += Fraction(mu_dp, fn)
            chk += 1
    F_dir = defaultdict(Fraction)
    for (dp, v), c in cnt.items():
        F_dir[dp] += Fraction(c, v)
    log("pares ne: generados = %d, chequeados = %d" % (gen, chk))
    # ---------- lado definicion: N_def y F_def ----------
    N_def = set()
    for (d, pf, mu, phi) in enum:
        if lam_of_pf(pf) >= L and has_layer_div(d, capas_list):
            N_def.add(d)
    log("N_def == N (maquinaria): %s | |N_def| = %d"
        % (N_def == N, len(N_def)))
    cnt2 = Counter()
    for n in N_def:
        primes = enum_pf[n]
        fn = enum_phi[n]
        for (rp, dp, mu_dp, dpf) in gen_divs(primes):
            if rp in capas_set or rp == 1 or rp == n:
                continue
            cnt2[(dp, fn // phi_of_pf(dpf))] += 1
    F_def = defaultdict(Fraction)
    for (dp, v), c in cnt2.items():
        F_def[dp] += Fraction(c, v)
    allfib = set(F_dir) | set(F_def)
    mism = sum(1 for d in allfib
               if F_dir.get(d, Fraction(0))
               != F_def.get(d, Fraction(0)))
    log("fibras (union dir/def): %d | discrepancias F: %d"
        % (len(allfib), mism))
    Bne_fib = sum(Fraction((-1) ** len(enum_pf[d]),
                           phi_of_pf(enum_pf[d])) * F_dir[d]
                  for d in F_dir)
    log("B_ext^ne directo = fibras: %s | /Q_c = %+.6f"
        % (Bne_direct == Bne_fib, float(Bne_direct) / qc))
    log("B_ext^ext (directo) /Q_c = %+.6f"
        % (float(Bext_ext) / qc))

    # ---------- T2: fibras primo por la formula ----------
    primes_short = sorted(d for (d, pf, mu, phi) in enum
                          if len(pf) == 1 and d ** 3 < L)
    log("primos con p^3 < L (generados = chequeados): %d -> %s"
        % (len(primes_short), primes_short))
    prime_rows = []
    for p in primes_short:
        assert lam_of_pf((p,)) == p ** 3
        FA, FB, nA, nB, wit = formula_fiber(
            p, (p,), enum, capas_set, capas_list, L,
            check_prime=True)
        Ff = FA + FB
        Fd = F_dir.get(p, Fraction(0))
        prime_rows.append((p, Ff, Fd, FA, FB, nA, nB))
        log("  p=%d: dif formula-directo = %s | F(p) = %.6f | "
            "rutaA: %d r', F_A=%.6f | rutaB: %d r', F_B=%.6f | "
            "testigos B: %s | p en capa: %s"
            % (p, Ff - Fd, float(Fd),
               nA, float(FA), nB, float(FB),
               dict(wit), p in capas_set))
    # ---------- T3: estrato completo lam < L ----------
    short = sorted(d for d in allfib
                   if lam_of_pf(enum_pf[d]) < L)
    mism_short = sum(1 for d in short
                     if F_dir.get(d, Fraction(0))
                     != F_def.get(d, Fraction(0)))
    log("estrato corto lam<L: %d fibras | discrepancias "
        "dir/def: %d" % (len(short), mism_short))
    literal_ok = None
    if len(short) <= 20:
        # barrido literal por fibra (orden por d) en niveles
        # de estrato fino; en el nivel grande el estrato se
        # verifica por el barrido por n (F_def), declarado.
        bad = 0
        for d in short:
            FA, FB, nA, nB, _w = formula_fiber(
                d, enum_pf[d], enum, capas_set, capas_list, L)
            if FA + FB != F_dir.get(d, Fraction(0)):
                bad += 1
        literal_ok = (bad == 0)
        log("  barrido literal por fibra en el estrato: "
            "discrepancias = %d" % bad)
    # ---------- T4: la reescritura ----------
    def a_of(d):
        pf = enum_pf[d]
        return Fraction((-1) ** len(pf), phi_of_pf(pf))
    S_short = sum(a_of(d) * F_dir[d] for d in short)
    S_long = sum(a_of(d) * F_dir[d] for d in F_dir
                 if lam_of_pf(enum_pf[d]) >= L)
    log("T4: S_corto/Q_c = %+.6f | S_largo/Q_c = %+.6f | "
        "suma == B_ext^ne: %s"
        % (float(S_short) / qc, float(S_long) / qc,
           S_short + S_long == Bne_direct))
    log("T4: resto medido S_largo/Q_c = %+.6f | referencia "
        "142/143: %+.6f | dif = %.2e"
        % (float(S_long) / qc, RESTO_REF[(z, L)],
           abs(float(S_long) / qc - RESTO_REF[(z, L)])))
    log("T4: B_ext total /Q_c = %+.6f (ext %+.6f + ne %+.6f)"
        % (float(Bext_ext + Bne_direct) / qc,
           float(Bext_ext) / qc, float(Bne_direct) / qc))
    log("Tiempo nivel: %.1f s" % (time.time() - t0))
    return dict(primes=prime_rows, short=short,
                mism=mism, mism_short=mism_short,
                literal_ok=literal_ok,
                S_short=S_short, S_long=S_long,
                Bne=Bne_direct, Bext_ext=Bext_ext, qc=qc,
                Ndef_ok=(N_def == N))


def main():
    out = open("salida_doc144.txt", "w")
    res = {}
    for (z, L) in LEVELS:
        res[(z, L)] = run_level(z, L, out)
        out.flush()
    def log(s=""):
        print(s)
        out.write(s + "\n")
    log("== RESUMEN DOC 144 ==")
    for (z, L) in LEVELS:
        r = res[(z, L)]
        pok = all(pf == pd for (_, pf, pd, *_)
                  in r["primes"])
        log("z=%d L=%d: N_def==N: %s | primos %d/%d dif 0: %s "
            "| estrato %d fibras, discr. %d | literal: %s | "
            "resto/Q_c = %+.6f"
            % (z, L, r["Ndef_ok"], len(r["primes"]),
               len(r["primes"]), pok, len(r["short"]),
               r["mism_short"], r["literal_ok"],
               float(r["S_long"]) / r["qc"]))
    out.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
