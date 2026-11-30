#!/usr/bin/env python3
# 145_identidad_B.py  (Doc 145)
# (B-ID): en capa prima fina, los conjuntos de ruta B de los
# primos de capa del estrato (p^3 < L) son identicos y F_B es
# un mismo racional. Este script:
#  - verifica (H1) capa subset primos, (H2) sin primos
#    permitidos estrictamente entre min y max de la capa,
#    (H3) (primer primo > max capa)^3 >= L, (H4) ningun r'
#    "pequeno" con D(r') en [L/maxC, L/minC);
#  - verifica la identidad de descomposicion de lambda al
#    insertar p: lam(r'p) = max(A, p*D, [j par] p^3*Lam);
#  - calcula B(p) por la definicion directa (testigo p*s en
#    capa) para todo primo de capa y compara conjuntos y F_B;
#  - explora la frontera: primos de capa fuera del estrato
#    (p^3 >= L) y niveles con L grande ((H3) falla).
# Todo en fracciones exactas; generados = chequeados.
import importlib.util
import sys
import time
from collections import Counter
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "d144", "144_estrato_corto.py")
d144 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d144)
build_level = d144.build_level
lam_of_pf = d144.lam_of_pf
divisors_of = d144.divisors_of


def B_set(p, enum, capas_set, capas_list, L):
    """Ruta B de la fibra de p por la definicion directa:
    r' > 1, r' no en capa, p no | r', lam(r'p) >= L, ningun
    divisor de r' en capa, y existe s | r' con p*s en capa."""
    B = set()
    FB = Fraction(0)
    wit = Counter()
    for (rp, rpf, rmu, rphi) in enum:
        if rp == 1 or rp in capas_set:
            continue
        if p in rpf:
            continue
        if any(rp % c == 0 for c in capas_list):
            continue
        npf = tuple(sorted(rpf + (p,), reverse=True))
        if lam_of_pf(npf) < L:
            continue
        ss = [s for s in divisors_of(rpf)
              if (p * s) in capas_set]
        if not ss:
            continue
        B.add(rp)
        FB += Fraction(1, rphi)
        wit["s=1" if 1 in ss else "s>1"] += 1
    return B, FB, wit


def lam_decomp(rpf, minC, maxC):
    """Descomposicion de lam al insertar p en capa: primos de
    r' grandes (> maxC) l_1>...>l_j y pequenos (< minC).
    Devuelve (A, D, Lam, j) con
    lam(r'p) = max(A, p*D, p^3*Lam si j par)."""
    large = [q for q in rpf if q > maxC]
    small = [q for q in rpf if q < minC]
    assert len(large) + len(small) == len(rpf), \
        "primo de r' en [minC, maxC] fuera de capa: %s" % (rpf,)
    j = len(large)
    Lam = 1
    for q in large:
        Lam *= q
    A = 0
    prod = 1
    for i, q in enumerate(large):
        prod *= q
        if (i + 1) % 2 == 1:
            A = max(A, q * q * prod)
    rprime = Lam
    for q in small:
        rprime *= q
    D = rprime
    prods = 1
    for h, s in enumerate(small, start=1):
        prods *= s
        if (j + 1 + h) % 2 == 1:
            D = max(D, s * s * Lam * prods)
    return A, D, Lam, j


def lam_pred(rpf, p, minC, maxC):
    A, D, Lam, j = lam_decomp(rpf, minC, maxC)
    cand = max(A, p * D)
    if j % 2 == 0:
        cand = max(cand, p ** 3 * Lam)
    return cand


def check_level(z, L, out, full=True):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    t0 = time.time()
    ctx = build_level(z, L)
    capas_set = set(ctx["capas"])
    capas_list = sorted(capas_set)
    enum = ctx["lv"].enum
    enum_pf = {d: pf for (d, pf, mu, phi) in enum}
    allowed_primes = sorted(d for (d, pf, mu, phi) in enum
                            if len(pf) == 1)
    capa_primes = sorted(c for c in capas_set
                         if len(enum_pf[c]) == 1)
    H1 = (len(capa_primes) == len(capas_set))
    log("== NIVEL z=%d L=%d == |capa|=%d |enum|=%d"
        % (z, L, len(capas_set), len(enum)))
    log("(H1) capa subset primos: %s (primos en capa: %s)"
        % (H1, capa_primes))
    if not H1:
        # capa gruesa: solo medir B de dos primos del estrato
        strat = [p for p in allowed_primes if p ** 3 < L][:4]
        rows = {}
        for p in strat:
            B, FB, wit = B_set(p, enum, capas_set,
                               capas_list, L)
            rows[p] = (B, FB)
            log("  gruesa p=%d: |B|=%d F_B=%.6f testigos=%s"
                % (p, len(B), float(FB), dict(wit)))
        ps = sorted(rows)
        if len(ps) >= 2:
            B1, B2 = rows[ps[0]][0], rows[ps[1]][0]
            log("  gruesa: |B(%d) Delta B(%d)| = %d"
                % (ps[0], ps[1], len(B1 ^ B2)))
        log("Tiempo nivel: %.1f s" % (time.time() - t0))
        return dict(H1=False)
    if not capa_primes:
        log("capa sin primos (vacia o gruesa sin primos): "
            "no hay (B-ID) que contrastar")
        log("Tiempo nivel: %.1f s" % (time.time() - t0))
        return dict(H1=H1, empty=True)
    minC, maxC = capa_primes[0], capa_primes[-1]
    H2 = all(q < minC or q > maxC
             for q in allowed_primes if q not in capas_set)
    above = [q for q in allowed_primes if q > maxC]
    qplus = above[0] if above else None
    H3 = (qplus is not None and qplus ** 3 >= L)
    log("(H2) sin primos permitidos entre %d y %d fuera de "
        "capa: %s" % (minC, maxC, H2))
    log("(H3) primer primo > maxC: %s, su cubo >= L: %s"
        % (qplus, H3))
    # (H4): r' pequenos (todo primo < minC), D fuera del
    # intervalo [L/maxC, L/minC)
    lo, hi = Fraction(L, maxC), Fraction(L, minC)
    badH4 = []
    nsmall = 0
    for (rp, rpf, rmu, rphi) in enum:
        if rp == 1 or any(q >= minC for q in rpf):
            continue
        nsmall += 1
        A, D, Lam, j = lam_decomp(rpf, minC, maxC)
        assert j == 0
        if lo <= D < hi:
            badH4.append((rp, D))
    log("(H4) r' pequenos generados = chequeados: %d | "
        "con D en [L/%d, L/%d): %d %s"
        % (nsmall, maxC, minC, len(badH4), badH4[:5]))
    # identidad de descomposicion de lambda sobre Adm x capa
    nchk = 0
    nbad = 0
    for (rp, rpf, rmu, rphi) in enum:
        if rp == 1 or any(q in capas_set for q in rpf):
            continue
        for p in capa_primes:
            pred = lam_pred(rpf, p, minC, maxC)
            real = lam_of_pf(tuple(sorted(rpf + (p,),
                                          reverse=True)))
            nchk += 1
            if pred != real:
                nbad += 1
    log("identidad lam(r'p)=max(A,pD,[j par]p^3Lam): "
        "chequeos=%d fallos=%d" % (nchk, nbad))
    # conjuntos B de todo primo de capa + dos de fuera
    strat = [p for p in capa_primes if p ** 3 < L]
    out_strat = [p for p in capa_primes if p ** 3 >= L]
    log("primos de capa: en estrato %s | fuera %s"
        % (strat, out_strat))
    rows = {}
    test_ps = list(capa_primes)
    for q in (5, 7):
        if q not in capas_set and q in enum_pf:
            test_ps.append(q)
    for p in test_ps:
        B, FB, wit = B_set(p, enum, capas_set, capas_list, L)
        rows[p] = (B, FB)
        tag = "capa" if p in capas_set else "fuera"
        log("  p=%d (%s): |B|=%d F_B=%s (~%.6f) testigos=%s"
            % (p, tag, len(B), FB, float(FB), dict(wit)))
    gen = chk = len(strat)
    eq = all(rows[p][0] == rows[strat[0]][0] for p in strat)
    feq = all(rows[p][1] == rows[strat[0]][1] for p in strat)
    log("(B-ID) en estrato: primos generados = chequeados "
        "= %d | conjuntos iguales: %s | F_B comun: %s"
        % (gen, eq, feq))
    if not eq:
        base = rows[strat[0]][0]
        for p in strat[1:]:
            dif = base ^ rows[p][0]
            log("  contraejemplo: B(%d) Delta B(%d) = %s"
                % (strat[0], p, sorted(dif)[:10]))
            for r in sorted(dif)[:3]:
                A, D, Lam, j = lam_decomp(enum_pf[r],
                                          minC, maxC)
                log("    r'=%d pf=%s j=%d A=%d D=%d Lam=%d "
                    "lam(r'*%d)=%d lam(r'*%d)=%d"
                    % (r, enum_pf[r], j, A, D, Lam,
                       strat[0],
                       lam_of_pf(tuple(sorted(
                           enum_pf[r] + (strat[0],),
                           reverse=True))),
                       p,
                       lam_of_pf(tuple(sorted(
                           enum_pf[r] + (p,),
                           reverse=True)))))
    for p in out_strat:
        dif = rows[p][0] ^ rows[strat[0]][0] if strat else set()
        log("  fuera de estrato p=%d: |B|=%d, dif. simetrica "
            "con B(%d): %d, ej. %s"
            % (p, len(rows[p][0]), strat[0] if strat else -1,
               len(dif), sorted(dif)[:6]))
    log("Tiempo nivel: %.1f s" % (time.time() - t0))
    return dict(H1=H1, H2=H2, H3=H3, H4=(len(badH4) == 0),
                eq=eq, feq=feq, strat=strat)


LEVELS_MAIN = [(53, 2585), (53, 2745), (53, 2922),
               (53, 3122), (53, 53 ** 5 // 5), (61, 3450),
               (43, 2500), (61, 2745)]
LEVELS_BOUND = [(53, 1500), (53, 1800), (53, 2000),
                (53, 2200)]
LEVELS_HUNT = [(53, 4000), (53, 6000), (53, 10000),
               (53, 20000)]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "main"
    levels = {"main": LEVELS_MAIN, "bound": LEVELS_BOUND,
              "hunt": LEVELS_HUNT}[mode]
    out = open("salida_doc145_%s.txt" % mode, "w")
    for (z, L) in levels:
        check_level(z, L, out)
        out.flush()
    out.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
