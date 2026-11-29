#!/usr/bin/env python3
# 148_caracterizacion_capa.py  (Doc 148)
# Caracterizacion de la capa: derivar (H1) y (H2) del
# doc 145 desde el predicado efectivo (T0) del doc 147.
#  A. Monotonicidad de lambda bajo divisibilidad
#     (r | d => lam(r) <= lam(d)): exhaustiva en
#     z en {43, 53, 61}; muestral en z = 71.
#     Consecuencia: minlam[r] = lam(r) y la visibilidad
#     (C1) equivale a lam(r) < L.
#  B. Capa rapida por el predicado (con (C1) reducida)
#     validada contra build_level (maquinaria, 129a) y
#     contra el Frame del doc 147 (minlam por fuerza
#     bruta) en niveles nombrados.
#  C. Umbrales exactos de primer compuesto L*(z),
#     z en [7, 71]: aritmetica entera y fracciones
#     exactas para Pi.
#  D. Malla del doc 147 (13 508 niveles): barrido por
#     ventanas; convexidad de la parte prima, fallos
#     literales de (H2) sin (H1), primer compuesto por
#     z en la malla, violaciones de la region (H1).
#  E. Contraejemplo (79, 10000) a (H2) literal sin
#     (H1): verificacion elemento a elemento exacta.
import importlib.util
import math
import random
import sys
import time
from fractions import Fraction


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


d129 = load("d129a", "129a_descomposicion.py")
d147 = load("d147", "147_derivacion_H3_H4.py")
build_level = d129.build_level
lam_of_pf = d129.lam_of_pf


def primes_upto(n):
    if n < 2:
        return []
    bs = bytearray(b"\x01") * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i:n + 1:i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if bs[i]]


def allow_of(z):
    return [p for p in primes_upto(z - 1) if p > 2 and p != 3]


def enum_of(z):
    """Lista de (d, pf) libres de cuadrados sobre allow."""
    enum = [(1, ())]
    for p in allow_of(z):
        enum += [(d * p, tuple(sorted(pf + (p,), reverse=True)))
                 for (d, pf) in list(enum)]
    return enum


# ---------------------------------------------------------- A
def section_A(out):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    log("== A. Monotonicidad de lambda: r | d => "
        "lam(r) <= lam(d) ==")
    for z in (43, 53, 61):
        enum = enum_of(z)
        lam = {d: lam_of_pf(pf) for (d, pf) in enum}
        pairs = bad = 0
        for (d, pf) in enum:
            ld = lam[d]
            divs = [1]
            for p in pf:
                divs += [x * p for x in list(divs)]
            for r in divs:
                pairs += 1
                if lam[r] > ld:
                    bad += 1
        log("  z=%d: pares (r,d), r|d generados = "
            "chequeados: %d = %d | violaciones: %d"
            % (z, pairs, pairs, bad))
        assert bad == 0
    # Muestral en z = 71: pares (r, r*s) aleatorios
    z = 71
    enum = enum_of(z)
    lam = {d: lam_of_pf(pf) for (d, pf) in enum}
    allow = allow_of(z)
    rng = random.Random(14871)
    pairs = bad = 0
    for _ in range(20000):
        d, pf = enum[rng.randrange(len(enum))]
        pfs = set(pf)
        cand = [s for s in allow if s not in pfs]
        if not cand:
            continue
        s = cand[rng.randrange(len(cand))]
        d2 = d * s
        pairs += 1
        if lam[d] > lam[d2]:
            bad += 1
    log("  z=71 (muestral, semilla 14871): pares "
        "generados = chequeados: %d = %d | violaciones: %d"
        % (pairs, pairs, bad))
    assert bad == 0
    log("  => min{lam(d) : r | d} = lam(r) en lo chequeado;")
    log("     visibilidad (C1) sii lam(r) < L.")
    log("")


# ---------------------------------------------------------- B
class FastFrame:
    """Predicado T0 con (C1) reducida a lam(r) < L
    (seccion A) y (C2) en enteros exactos:
    L >= z*r y L^2 < z^3 * r^2."""

    def __init__(self, z):
        self.z = z
        self.allow = allow_of(z)
        self.enum = enum_of(z)
        self.lam = {}
        self.Pi = {}
        self.s1 = {}
        pfull = 1.0
        for s in self.allow:
            pfull *= (1.0 - 1.0 / (s - 1))
        for (d, pf) in self.enum:
            self.lam[d] = lam_of_pf(pf)
            t = pfull
            pfs = set(pf)
            for s in pf:
                t /= (1.0 - 1.0 / (s - 1))
            self.Pi[d] = t
            self.s1[d] = next((s for s in self.allow
                               if s not in pfs), None)

    def layer(self, L):
        z = self.z
        C = set()
        for (d, pf) in self.enum:
            if d == 1 or self.lam[d] >= L:
                continue
            if L < z * d or L * L >= z ** 3 * d * d:
                continue
            if self.Pi[d] >= 0.5:
                continue
            if self.s1[d] is None or \
                    d * self.s1[d] ** 3 >= L:
                continue
            C.add(d)
        return C


FAST = {}


def fastframe(z):
    if z not in FAST:
        FAST[z] = FastFrame(z)
    return FAST[z]


def section_B(out):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    log("== B. Capa rapida vs maquinaria (build_level) "
        "y vs Frame-147 ==")
    levels = [(53, 2585), (53, 9625), (53, 9626),
              (53, 10000), (53, 20000), (43, 14875),
              (43, 14876), (61, 3450), (61, 9000),
              (71, 10000), (71, 10001), (53, 1350)]
    gen = chk = 0
    for (z, L) in levels:
        real = set(build_level(z, L)["capas"])
        mine = fastframe(z).layer(L)
        gen += 1
        chk += 1
        ok = (real == mine)
        log("  z=%d L=%d: |C| maquinaria=%d rapida=%d "
            "identicos=%s C=%s"
            % (z, L, len(real), len(mine), ok,
               sorted(real)[:8]))
        assert ok, "rapida != maquinaria en %s" % ((z, L),)
    log("  niveles generados = chequeados: %d = %d, "
        "0 discrepancias" % (gen, chk))
    for (z, L) in [(43, 2500), (53, 2585), (53, 10000),
                   (61, 3450), (61, 9000)]:
        fr147 = d147.frame(z)
        a = fr147.layer(L)
        b = fastframe(z).layer(L)
        log("  z=%d L=%d: Frame-147 == rapida: %s"
            % (z, L, a == b))
        assert a == b
    log("")


# ---------------------------------------------------------- C
def composite_windows(z):
    """Para cada compuesto r de enum_z con Pi_z(r) < 1/2
    (fracciones exactas): ventana de entrada
    [L_lo, L_hi] con
    L_lo = max(z*r, lam(r)+1, r*s1(r)^3+1),
    L_hi = isqrt(z^3 r^2 - 1)  (de L^2 < z^3 r^2).
    Devuelve lista de (L_lo, r, L_hi, termino_ligante)."""
    allow = allow_of(z)
    pfull = Fraction(1, 1)
    for s in allow:
        pfull *= Fraction(s - 2, s - 1)
    res = []
    for (d, pf) in enum_of(z):
        if len(pf) < 2:
            continue
        pi = pfull
        for s in pf:
            pi /= Fraction(s - 2, s - 1)
        if pi >= Fraction(1, 2):
            continue
        pfs = set(pf)
        s1 = next((s for s in allow if s not in pfs), None)
        if s1 is None:
            continue
        terms = {"banda(zr)": z * d,
                 "visib(lam+1)": lam_of_pf(pf) + 1,
                 "(C4)": d * s1 ** 3 + 1}
        lo = max(terms.values())
        hi = math.isqrt(z ** 3 * d * d - 1)
        if lo <= hi:
            bind = max(terms, key=lambda k: terms[k])
            res.append((lo, d, hi, bind))
    return res


def section_C(out):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    log("== C. Umbral exacto de primer compuesto "
        "L*(z), z en [7, 71] ==")
    table = {}
    for z in range(7, 72):
        w = composite_windows(z)
        if w:
            lo, r, hi, bind = min(w)
            table[z] = (lo, r, bind)
        else:
            table[z] = None
    none_z = [z for z in range(7, 72) if table[z] is None]
    log("  z sin ningun compuesto posible: %s" % none_z)
    for z in (26, 29, 31, 37, 41, 43, 47, 48, 53, 61, 71):
        t = table[z]
        if t:
            log("  z=%d: L*=%d r*=%d ligante=%s"
                % (z, t[0], t[1], t[2]))
        else:
            log("  z=%d: sin compuestos" % z)
    vals = [(t[0], z, t[1]) for z, t in table.items() if t]
    gmin = min(vals)
    first_z = min(z for (lo, z, r) in vals if lo == gmin[0])
    log("  minimo global de L*: %d, alcanzado primero "
        "en z=%d con r=%d" % (gmin[0], first_z, gmin[2]))
    binders = {}
    for z, t in table.items():
        if t:
            binders.setdefault(t[2], []).append(z)
    log("  terminos ligantes por z: %s"
        % {k: (min(v), max(v), len(v))
           for k, v in binders.items()})
    log("")
    return table


# ---------------------------------------------------------- D
def windows_of(z):
    """Ventanas [L_lo, L_hi] equivalentes a FastFrame.layer
    para L entero, para todo r con Pi < 1/2."""
    fr = fastframe(z)
    ws = []
    for (d, pf) in fr.enum:
        if d == 1 or fr.Pi[d] >= 0.5 or fr.s1[d] is None:
            continue
        lo = max(z * d, fr.lam[d] + 1, d * fr.s1[d] ** 3 + 1)
        hi = math.isqrt(z ** 3 * d * d - 1)
        if lo <= hi:
            ws.append((lo, hi, d, len(pf) == 1))
    ws.sort()
    return ws


def section_D(out, table):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    log("== D. Malla del doc 147: barrido por ventanas ==")
    plans = [(53, 626, 4000, 1), (53, 4005, 20000, 5),
             (43, 626, 12000, 5), (61, 626, 12000, 5),
             (71, 626, 12000, 5),
             (43, 1332, 1375, 1), (61, 1332, 1375, 1),
             (71, 1332, 1375, 1)]
    levels_by_z = {}
    for (z, a, b, step) in plans:
        levels_by_z.setdefault(z, set()).update(
            range(a, b + 1, step))
    tot = chk = nonempty = primeonly = withcomp = 0
    convex_bad = []
    h2lit = []
    first_comp = {}
    region_viol = []
    for z in sorted(levels_by_z):
        allow = allow_of(z)
        allow_set = set(allow)
        ws = windows_of(z)
        wi = 0
        active = []
        for L in sorted(levels_by_z[z]):
            while wi < len(ws) and ws[wi][0] <= L:
                active.append(ws[wi])
                wi += 1
            active = [w for w in active if w[1] >= L]
            tot += 1
            chk += 1
            if not active:
                continue
            nonempty += 1
            C = sorted(w[2] for w in active)
            primes_in = sorted(w[2] for w in active if w[3])
            has_comp = any(not w[3] for w in active)
            if has_comp:
                withcomp += 1
                if z not in first_comp:
                    first_comp[z] = L
                if table[z] and L < table[z][0]:
                    region_viol.append((z, L))
            else:
                primeonly += 1
            if primes_in:
                idx = [allow.index(p) for p in primes_in]
                if idx != list(range(min(idx), max(idx) + 1)):
                    convex_bad.append((z, L, C))
            minC, maxC = C[0], C[-1]
            inC = set(C)
            missing = [q for q in allow
                       if minC < q < maxC and q not in inC]
            if missing:
                h2lit.append((z, L, tuple(C), tuple(missing)))
    log("  niveles generados = chequeados: %d = %d"
        % (tot, chk))
    log("  con capa no vacia: %d | solo primos: %d | "
        "con compuestos: %d" % (nonempty, primeonly,
                                withcomp))
    log("  fallos de convexidad de la parte prima: %d %s"
        % (len(convex_bad), convex_bad[:3]))
    log("  violaciones de la region (H1) (compuesto con "
        "L < L*(z)): %d %s" % (len(region_viol),
                               region_viol[:3]))
    log("  primer compuesto en la malla por z: %s"
        % first_comp)
    log("  fallos literales de (H2) sin (H1): %d"
        % len(h2lit))
    for f in sorted(h2lit, key=lambda f: (f[1], f[0]))[:6]:
        log("    z=%d L=%d C=%s primos ausentes entre "
            "min y max: %s" % f)
    if h2lit:
        f0 = min(h2lit, key=lambda f: (f[1], f[0]))
        log("  minimo por (L, z): z=%d L=%d C=%s "
            "ausentes=%s" % f0)
    log("")


# ---------------------------------------------------------- E
def section_E(out):
    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()
    log("== E. (79, 10000): (H2) literal sin (H1), "
        "elemento a elemento ==")
    z, L = 79, 10000
    allow = allow_of(z)
    enum = enum_of(z)
    small = sorted(d for (d, pf) in enum if d < 17)
    log("  elementos de enum_79 menores que 17: %s "
        "(sin compuestos: el menor es 5*7=35)" % small)
    pfull = Fraction(1, 1)
    for s in allow:
        pfull *= Fraction(s - 2, s - 1)
    pfmap = dict(enum)

    def minlam_mult(r):
        best = None
        for (d, pf) in enum:
            if d % r == 0:
                ld = lam_of_pf(pf)
                if best is None or ld < best:
                    best = ld
        return best

    def predicate(r):
        pf = pfmap[r]
        vis = minlam_mult(r) < L
        band = (L >= z * r) and (L * L < z ** 3 * r * r)
        pi = pfull
        for s in pf:
            pi /= Fraction(s - 2, s - 1)
        pfs = set(pf)
        s1 = next((s for s in allow if s not in pfs), None)
        c4 = s1 is not None and r * s1 ** 3 < L
        return vis and band and pi < Fraction(1, 2) and c4

    for r in (5, 7, 11, 13):
        band = (L >= z * r) and (L * L < z ** 3 * r * r)
        log("  r=%d: banda=%s (L^2=%d vs z^3 r^2=%d) "
            "=> fuera de C" % (r, band, L * L,
                                z ** 3 * r * r))
        assert not band
    for r in (17, 19, 23, 77):
        ml = minlam_mult(r)
        res = predicate(r)
        log("  r=%d: minlam=%d visible=%s predicado "
            "completo=%s" % (r, ml, ml < L, res))
        if r in (17, 19, 77):
            assert res, "%d deberia estar en C" % r
        else:
            assert not res, "23 no deberia estar en C"
    log("  => min C(79,10000) = 17, 23 permitido con "
        "17 < 23 < 77 en C y 23 fuera de C:")
    log("     (H2) literal es FALSA sin (H1) en "
        "(79, 10000).")
    log("")


def table_for(zs):
    t = {}
    for z in zs:
        w = composite_windows(z)
        t[z] = min(w)[:3] + (min(w)[3],) if w else None
        if w:
            lo, r, hi, bind = min(w)
            t[z] = (lo, r, bind)
    return t


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    t0 = time.time()
    if which in ("all", "valid"):
        with open("salida_doc148_validacion.txt", "w") as f:
            section_A(f)
            section_B(f)
    table = None
    if which in ("all", "umbrales", "malla"):
        table = table_for(range(7, 72)) \
            if which != "malla" else \
            table_for((43, 53, 61, 71))
    if which in ("all", "umbrales"):
        with open("salida_doc148_umbrales.txt", "w") as f:
            section_C(f)
    if which in ("all", "malla"):
        with open("salida_doc148_malla.txt", "w") as f:
            section_D(f, table)
    if which in ("all", "z79"):
        with open("salida_doc148_z79.txt", "w") as f:
            section_E(f)
    print("Tiempo total: %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
