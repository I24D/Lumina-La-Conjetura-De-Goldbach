#!/usr/bin/env python3
# 147_derivacion_H3_H4.py  (Doc 147)
# Derivacion de (H3) y (H4) del doc 145 desde la construccion
# efectiva de la capa (T0). Piezas:
#  A. Predicado rapido de capa, espejo exacto de la cadena
#     layer_records -> band_instances -> Level110 (docs
#     123b/120a/117b/110/109), con el lema nhat>=2 sii
#     r*s1(r)^3 < L. Validado contra build_level (129a) en
#     niveles muestra: conjuntos de capa identicos.
#  B. Hechos [T] chequeados: V = {d : lam(d) < L};
#     min_{d mult. de p} lam(d) = p^3 (primo visible sii
#     p^3 < L; primo de capa => estrato); lema nhat contra
#     Shat_of por fuerza bruta.
#  C. Caza densa de fallos de (H3) y (H4) en capas (H1)
#     no vacias, z en {43,53,61,71}.
#  D. Margenes de (H4) en los 17 niveles del doc 145:
#     distancia multiplicativa de los D(r') pequenos al
#     intervalo [L/maxC, L/minC).
import importlib.util
import math
import sys
import time
from fractions import Fraction


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


d129 = load("d129a", "129a_descomposicion.py")
d117 = load("d117b", "117b_banda_delta.py")
build_level = d129.build_level
lam_of_pf = d129.lam_of_pf
Shat_of = d117.Shat_of


def primes_upto(n):
    if n < 2:
        return []
    bs = bytearray(b"\x01") * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i:n + 1:i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if bs[i]]


class Frame:
    """Precomputos por z: enum, lam, Pi, min-lambda sobre
    multiplos, D de r' pequeno (j=0), s1(r)."""

    def __init__(self, z):
        self.z = z
        self.allow = [p for p in primes_upto(z - 1)
                      if p > 2 and 3 % p != 0 and p != 3]
        # allow: primos impares < z que no dividen a A=3
        self.allow = [p for p in primes_upto(z - 1)
                      if p > 2 and p != 3]
        self.lnz = math.log(z)
        enum = [(1, (), 1, 1)]
        for p in self.allow:
            enum += [(d * p, tuple(sorted(pf + (p,),
                                          reverse=True)),
                      -mu, phi * (p - 1))
                     for (d, pf, mu, phi) in list(enum)]
        self.enum = enum
        self.pf = {d: pf for (d, pf, mu, phi) in enum}
        self.lam = {d: lam_of_pf(pf) for (d, pf, mu, phi)
                    in enum}
        # Pi(r) = prod_{s en allow, s no en pf} (1 - 1/(s-1))
        self.Pi = {}
        for (d, pf, mu, phi) in enum:
            t = 1.0
            pfs = set(pf)
            for s in self.allow:
                if s not in pfs:
                    t *= (1.0 - 1.0 / (s - 1))
            self.Pi[d] = t
        # minlam_mult[r] = min{lam(d) : r | d, d en enum}
        INF = float("inf")
        self.minlam = {d: INF for (d, pf, mu, phi) in enum}
        for (d, pf, mu, phi) in enum:
            ld = self.lam[d]
            # divisores de d por recursion sobre pf
            divs = [1]
            for p in pf:
                divs += [x * p for x in list(divs)]
            for r in divs:
                if ld < self.minlam[r]:
                    self.minlam[r] = ld
        # s1(r): menor primo permitido que no divide a r
        self.s1 = {}
        for (d, pf, mu, phi) in enum:
            pfs = set(pf)
            self.s1[d] = next((s for s in self.allow
                               if s not in pfs), None)
        # D_small(r'): D de lam_decomp con j=0 (todos los
        # primos de r' pequenos): max(r', max_{h par}
        # s_h^2 * (s_1...s_h)) sobre pf decreciente.
        self.Dsmall = {}
        for (d, pf, mu, phi) in enum:
            D = d
            prod = 1
            for h, s in enumerate(pf, start=1):
                prod *= s
                if h % 2 == 0:
                    D = max(D, s * s * prod)
            self.Dsmall[d] = D

    def layer(self, L):
        """Capa C(z, L) por el predicado T0 (espejo de
        layer_records): r visible, r>1, 1<=u_r<3/2,
        Pi(r)<1/2, nhat(r)!=1 (via lema r*s1(r)^3<L)."""
        C = set()
        for (d, pf, mu, phi) in self.enum:
            if d == 1 or self.minlam[d] >= L:
                continue
            ur = math.log(L / d) / self.lnz
            if ur < 1.0 or ur >= 1.5:
                continue
            if self.Pi[d] >= 0.5:
                continue
            if self.s1[d] is None or \
                    d * self.s1[d] ** 3 >= L:
                continue
            C.add(d)
        return C


FRAMES = {}


def frame(z):
    if z not in FRAMES:
        FRAMES[z] = Frame(z)
    return FRAMES[z]


# ---------------------------------------------------------- A+B
def validate(out):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    log("== A. Validacion del predicado contra build_level "
        "(conjuntos de capa) ==")
    levels = [(53, 1500), (53, 1800), (53, 2000), (53, 2200),
              (53, 2585), (53, 2745), (53, 2922), (53, 3122),
              (53, 4000), (53, 6000), (53, 7000), (43, 2500),
              (61, 2745), (61, 3450), (61, 5000), (61, 7000),
              (61, 9000),
              (53, 1332), (53, 1350), (53, 1375), (53, 1376),
              (53, 1400), (53, 10000), (53, 20000)]
    gen = chk = 0
    for (z, L) in levels:
        ctx = build_level(z, L)
        real = set(ctx["capas"])
        mine = frame(z).layer(L)
        gen += 1
        chk += 1
        ok = (real == mine)
        log("  z=%d L=%d: |C| real=%d predicado=%d "
            "identicos=%s %s"
            % (z, L, len(real), len(mine), ok,
               "" if ok else ("real=%s pred=%s"
                              % (sorted(real)[:8],
                                 sorted(mine)[:8]))))
        assert ok, "predicado != maquinaria en %s" % ((z, L),)
    log("  niveles generados = chequeados: %d = %d, "
        "0 discrepancias" % (gen, chk))
    log("")
    log("== B. Hechos [T]: V={lam<L}; minlam(p)=p^3; "
        "lema nhat ==")
    for (z, L) in [(53, 2585), (61, 3450), (53, 1350)]:
        fr = frame(z)
        ctx = build_level(z, L)
        lv = ctx["lv"]
        vset = {d for (d, pf, mu, phi) in fr.enum
                if fr.lam[d] < L}
        log("  z=%d L=%d: V(maquinaria) == {lam<L}: %s "
            "(|V|=%d)" % (z, L, vset == lv.Vset, len(vset)))
        badp = [p for p in fr.allow if fr.minlam[p] != p ** 3]
        log("    minlam_mult(p) == p^3 para todo primo "
            "permitido: %s (%d primos)"
            % (not badp, len(fr.allow)))
        # nhat por fuerza bruta (Shat_of) vs lema, sobre
        # todo r visible con r>1
        vis = [d for (d, pf, mu, phi) in fr.enum
               if d > 1 and fr.minlam[d] < L]
        agree = 0
        for r in vis:
            sh, nhat = Shat_of(lv, r)
            lemma_ge2 = (fr.s1[r] is not None
                         and r * fr.s1[r] ** 3 < L)
            if (nhat >= 2) == lemma_ge2 and (nhat == 1) \
                    == (not lemma_ge2):
                agree += 1
        log("    nhat: bruta vs lema en %d visibles: "
            "acuerdo %d" % (len(vis), agree))
        assert agree == len(vis)
    log("")


# ---------------------------------------------------------- C
def hunt(out):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    log("== C. Caza densa de fallos (H3)/(H4) en capas "
        "(H1) no vacias ==")
    plans = [(53, 626, 4000, 1), (53, 4005, 20000, 5),
             (43, 626, 12000, 5), (61, 626, 12000, 5),
             (71, 626, 12000, 5),
             (43, 1332, 1375, 1), (61, 1332, 1375, 1),
             (71, 1332, 1375, 1)]
    tot_levels = 0
    thin = 0
    h3fail = []
    h4fail = []
    strat_bad = []
    seen = set()
    for (z, a, b, step) in plans:
        fr = frame(z)
        for L in range(a, b + 1, step):
            if (z, L) in seen:
                continue
            seen.add((z, L))
            C = fr.layer(L)
            tot_levels += 1
            if not C:
                continue
            pf = fr.pf
            if any(len(pf[c]) != 1 for c in C):
                continue  # no (H1)
            thin += 1
            Cpr = sorted(C)
            minC, maxC = Cpr[0], Cpr[-1]
            for p in Cpr:
                if p ** 3 >= L:
                    strat_bad.append((z, L, p))
            above = [q for q in fr.allow if q > maxC]
            qp = above[0] if above else None
            if qp is not None and qp ** 3 < L:
                h3fail.append((z, L, tuple(Cpr), qp))
            lo = Fraction(L, maxC)
            hi = Fraction(L, minC)
            for (d, dpf, mu, phi) in fr.enum:
                if d == 1 or not dpf or max(dpf) >= minC:
                    continue
                D = fr.Dsmall[d]
                if lo <= D < hi:
                    h4fail.append((z, L, tuple(Cpr), d, D))
    log("  niveles (z,L) generados = chequeados: %d | con "
        "capa (H1) no vacia: %d" % (tot_levels, thin))
    log("  primos de capa fuera del estrato (p^3>=L): %d %s"
        % (len(strat_bad), strat_bad[:5]))
    log("  fallos (H3) [capa prima fina, q+^3 < L]: %d"
        % len(h3fail))
    from collections import defaultdict
    groups = defaultdict(list)
    for f in h3fail:
        groups[(f[0], f[2], f[3])].append(f[1])
    for k in sorted(groups):
        Ls = sorted(groups[k])
        log("    z=%d C=%s q+=%d: %d niveles, L en "
            "[%d, %d]" % (k[0], k[1], k[2], len(Ls),
                          Ls[0], Ls[-1]))
    log("  fallos (H3) con |C|>=2: %d"
        % sum(1 for f in h3fail if len(f[2]) >= 2))
    log("  fallos (H4): %d %s" % (len(h4fail), h4fail[:5]))
    log("")


# ---------------------------------------------------------- D
def margins(out):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    log("== D. Margenes de (H4) en los 17 niveles del "
        "doc 145 ==")
    levels = [(53, 1500), (53, 1800), (53, 2000), (53, 2200),
              (53, 2585), (53, 2745), (53, 2922), (53, 3122),
              (53, 4000), (53, 6000), (53, 7000), (43, 2500),
              (61, 2745), (61, 3450), (61, 5000), (61, 7000),
              (61, 9000)]
    worst_below = None
    worst_above = None
    for (z, L) in levels:
        fr = frame(z)
        C = sorted(fr.layer(L))
        minC, maxC = C[0], C[-1]
        lo = Fraction(L, maxC)
        hi = Fraction(L, minC)
        Ds = sorted({fr.Dsmall[d]
                     for (d, dpf, mu, phi) in fr.enum
                     if d > 1 and dpf and max(dpf) < minC})
        below = [D for D in Ds if D < lo]
        above = [D for D in Ds if D >= hi]
        mb = (float(lo) / below[-1]) if below else None
        ma = (above[0] / float(hi)) if above else None
        if mb is not None and (worst_below is None
                               or mb < worst_below[0]):
            worst_below = (mb, z, L)
        if ma is not None and (worst_above is None
                               or ma < worst_above[0]):
            worst_above = (ma, z, L)
        dang = [D for D in Ds
                if z <= D < z * math.sqrt(z)]
        log("  z=%d L=%d C=%s: intervalo [%.2f, %.2f) | "
            "#r' pequenos=%d | margen abajo=%s arriba=%s | "
            "D en [z, z^1.5): %d"
            % (z, L, C, float(lo), float(hi), len(Ds),
               ("%.3f" % mb) if mb else "n/a",
               ("%.3f" % ma) if ma else "n/a", len(dang)))
    log("  peor margen abajo: %s | peor margen arriba: %s"
        % (worst_below, worst_above))
    log("")
    log("== D2. Ventana peligrosa [z, z^1.5) sin valores "
        "D (z<=91) ==")
    for z in (43, 53, 61, 71, 91):
        fr = frame(z) if z <= 71 else None
        if fr is not None:
            dall = {fr.Dsmall[d] for (d, dpf, mu, phi)
                    in fr.enum if d > 1}
            big = [D for D in dall if D >= 875]
            mid = sorted(D for D in dall if z <= D < 875)
            log("  z=%d: D minimos con omega>=2: %d | "
                "valores D en [z, z^1.5=%.1f): %s | "
                "875 > z^1.5: %s"
                % (z, min(big) if big else -1,
                   z * math.sqrt(z),
                   [D for D in mid
                    if D < z * math.sqrt(z)],
                   875 > z * math.sqrt(z)))
        else:
            log("  z=%d: z^1.5 = %.1f < 875: %s (solo "
                "aritmetica; enum no construido)"
                % (z, z * math.sqrt(z),
                   z * math.sqrt(z) < 875))


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    t0 = time.time()
    if which in ("all", "valid"):
        with open("salida_doc147_validacion.txt", "w") as f:
            validate(f)
    if which in ("all", "hunt"):
        with open("salida_doc147_scan.txt", "w") as f:
            hunt(f)
    if which in ("all", "marg"):
        with open("salida_doc147_margenes.txt", "w") as f:
            margins(f)
    print("Tiempo total: %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
