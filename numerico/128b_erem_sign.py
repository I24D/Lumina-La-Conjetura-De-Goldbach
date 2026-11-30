#!/usr/bin/env python3
# 128b_erem_sign.py  (Doc 128b)
# La zona (EREM-SIGN): signo de E_Rem para L/r > 1331.
#   KA  aritmetica de fronteras: 1331 (solo V1), 9625 (V3),
#       27625 (V3 + Lema 5: q2 > q3^{3/2}), 2127125 (V5);
#       umbrales de z por aritmetica entera exacta.
#   KB  nitidez: instancia abstracta (r, d', L) = (19, 1105,
#       524876) con L/r = 27625 + 1/19: d' en Rem(r) dentro
#       del sistema de desigualdades; contraste con in_Vplus
#       de la serie (doc 109).
#   KC  caza dirigida: marcos A, z en {127,...,151} (primera
#       ventana con L/r > 1331 alcanzable), niveles de la
#       serie (frame_levels del doc 120a); conductores
#       visibles por el Lema 1 (r en V+(L)) con L/r en
#       (1331, z^{3/2}) — superconjunto de la rebanada de
#       capa (sin el filtro Pi < 0.5 de band_instances) — y
#       rebanada de control L/r en (343, 1331]. Rem exacto
#       por DFS local sobre la fibra modelo.
# Solo stdlib; importa la maquinaria de los docs 109/120a
# sin tocarla.
import importlib.util
import math
import sys
import time
from fractions import Fraction


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


d120 = load("d120", "120a_banda_delta_hi.py")
m109 = load("m109", "109_ataque_h2_gram.py")

frame_levels = d120.frame_levels
allowed_primes = m109.allowed_primes
in_Vplus = m109.in_Vplus
primes_upto = m109.primes_upto

TOL = Fraction(0)


def phi_of(pf):
    f = 1
    for p in pf:
        f *= (p - 1)
    return f


# ------------------------------------------------------------------ KA
def check_KA():
    print("KA aritmetica de fronteras (primos permitidos >= 5):")
    ok = True
    pr = [p for p in primes_upto(300) if p >= 5]
    triples = [(a, b, c) for i, a in enumerate(pr)
               for j, b in enumerate(pr) if j < i
               for c in pr if c < b]
    m_v1 = min(a ** 3 for (a, b, c) in triples)
    m_v3 = min(a * b * c ** 3 for (a, b, c) in triples)
    arg_v3 = min(triples, key=lambda t: t[0] * t[1] * t[2] ** 3)
    adm = [t for t in triples if t[1] ** 2 > t[2] ** 3]
    m_l5 = min(a * b * c ** 3 for (a, b, c) in adm)
    arg_l5 = min(adm, key=lambda t: t[0] * t[1] * t[2] ** 3)
    print("  min q1^3 = %d | min q1*q2*q3^3 = %d en %s"
          " | con q2^2>q3^3: min = %d en %s"
          % (m_v1, m_v3, arg_v3, m_l5, arg_l5))
    ok &= m_v1 == 1331 and m_v3 == 9625 and arg_v3 == (11, 7, 5)
    ok &= m_l5 == 27625 and arg_l5 == (17, 13, 5)
    quints = []
    for i1, a in enumerate(pr):
        for i2, b in enumerate(pr):
            if b >= a:
                continue
            for i3, c in enumerate(pr):
                if c >= b:
                    continue
                for i4, d in enumerate(pr):
                    if d >= c:
                        continue
                    for e in pr:
                        if e < d:
                            quints.append((a, b, c, d, e))
    m_v5 = min(e * e * a * b * c * d * e for (a, b, c, d, e)
               in quints)
    arg_v5 = min(quints, key=lambda t: t[4] ** 2
                 * t[0] * t[1] * t[2] * t[3] * t[4])
    print("  min q5^2*Q5 (omega>=5) = %d en %s" % (m_v5, arg_v5))
    ok &= m_v5 == 2127125 and arg_v5 == (17, 13, 11, 7, 5)
    print("  385: q2^2 = 49 < 125 = q3^3 (viola Lema 5: %s) |"
          " phi(385) = %d | phi(1105) = %d"
          % (7 ** 2 < 5 ** 3, phi_of((11, 7, 5)),
             phi_of((17, 13, 5))))
    ok &= phi_of((11, 7, 5)) == 240 and phi_of((17, 13, 5)) == 768
    for B in (1331, 9625, 27625):
        zmin = next(z for z in primes_upto(2000)
                    if z ** 3 > B * B)
        print("  L/r > %d alcanzable en capa solo si z >= %d"
              " (z^3 > B^2 exacto)" % (B, zmin))
        ok &= (B, zmin) in ((1331, 127), (9625, 457),
                            (27625, 919))
    print("  => %s" % ("PASS" if ok else "FAIL"))
    return ok


# ------------------------------------------------------------------ KB
def check_KB():
    print("KB nitidez: instancia abstracta (19, 1105, 524876):")
    ok = True
    r, L = 19, 524876
    dpf = (17, 13, 5)          # d' = 1105, orden decreciente
    dp = 17 * 13 * 5
    conds = []
    conds.append(("(d',r)=1", math.gcd(dp, r) == 1))
    conds.append(("r*d' < L", r * dp < L))
    conds.append(("r*q1^3 < L", r * 17 ** 3 < L))
    v3 = r * 5 ** 2 * dp
    conds.append(("r*q3^2*Q3 = %d < L (margen %d)"
                  % (v3, L - v3), v3 < L))
    merged = (19, 17, 13, 5)
    prod, fail = 1, None
    for i, p in enumerate(merged):
        prod *= p
        m = i + 1
        if m % 2 == 1 and p * p * prod >= L:
            fail = (m, p, p * p * prod)
            break
    j = sum(1 for q in merged[:fail[0]] if q in dpf)
    conds.append(("fallo fusionado en m=3 con j=2: %s"
                  % (fail,), fail[0] == 3 and j == 2))
    conds.append(("m=1 no falla: 19^3 < L", 19 ** 3 < L))
    conds.append(("r en V+(L) [in_Vplus serie]",
                  in_Vplus((19,), L)))
    conds.append(("r*d' no en V+(L) [in_Vplus serie]",
                  not in_Vplus(merged, L)))
    conds.append(("d' en V+(27626) [in_Vplus serie]",
                  in_Vplus(dpf, 27626)))
    conds.append(("d' no en V+(27625) [in_Vplus serie]",
                  not in_Vplus(dpf, 27625)))
    for (name, v) in conds:
        print("    %s: %s" % (name, v))
        ok &= bool(v)
    print("  L/r = 27625 + 1/19 = %.4f | contribucion de d'"
          " a E_Rem: +1/%d" % (L / r, phi_of(dpf)))
    print("  => %s" % ("PASS" if ok else "FAIL"))
    return ok


# ------------------------------------------------------------------ KC
def enum_Vhat(r, rpf, L, allow):
    """Fibra modelo V^(r) por DFS con poda (forma entera del
    doc 125b sec. 1): d' libre de cuadrados, (d',r)=1,
    r*d' < L y r*q_i^2*Q_i < L en i impar. Devuelve lista
    de (d', pf_desc)."""
    rset = set(rpf)
    avail = sorted((p for p in allow if p not in rset),
                   reverse=True)
    out = [(1, ())]

    def rec(start, chosen, prod):
        for k in range(start, len(avail)):
            p = avail[k]
            nprod = prod * p
            if r * nprod >= L:
                continue
            nch = chosen + (p,)
            i = len(nch)
            if i % 2 == 1 and r * p * p * nprod >= L:
                continue
            out.append((nprod, nch))
            rec(k + 1, nch, nprod)
    rec(0, (), 1)
    return out


def sqfree_in_window(allow, lo, hi):
    """Libres de cuadrados sobre allow con lo < d < hi:
    lista de (d, pf_desc)."""
    out = []

    def rec(start, cur, pf):
        if lo < cur < hi and cur >= 5:
            out.append((cur, tuple(sorted(pf, reverse=True))))
        for k in range(start, len(allow)):
            p = allow[k]
            if cur * p >= hi:
                break
            rec(k + 1, cur * p, pf + (p,))
    rec(0, 1, ())
    return out


def rem_exact(r, rpf, L, allow):
    """(Vhat, Rem, E_Rem) exactos: Rem = d' en Vhat con
    r*d' fuera de V+(L) (in_Vplus de la serie)."""
    vhat = enum_Vhat(r, rpf, L, allow)
    rem = []
    erem = Fraction(0)
    for (dp, dpf) in vhat:
        if dp == 1:
            continue
        merged = tuple(sorted(set(rpf) | set(dpf),
                              reverse=True))
        if not in_Vplus(merged, L):
            rem.append((dp, dpf))
            mu = -1 if len(dpf) % 2 == 1 else 1
            erem -= Fraction(mu, phi_of(dpf))
    return vhat, rem, erem


def check_KC():
    print("KC caza dirigida (marcos A, z=127..151, niveles de"
          " la serie):")
    ok = True
    for z in (127, 131, 137, 139, 149, 151):
        t0 = time.time()
        allow = allowed_primes(z, 3, ())
        levels = sorted(set(frame_levels(
            z, z ** 5, int(z ** (10.0 / 3.0)))))
        nt = nc = nt_rem = nc_rem = 0
        pos_t = pos_c = 0
        w3_vhat = w3_rem = 0
        maxw_rem = 0
        worst = Fraction(0)
        rem_shapes = {}
        examples = []
        for L in levels:
            z32 = z ** 3
            lo_t = int(L / (z ** 1.5)) - 1
            hi_t = L // 1331 + 2
            cand = sqfree_in_window(allow, lo_t, hi_t)
            tgt = [(r, pf) for (r, pf) in cand
                   if L > 1331 * r and L * L < r * r * z32
                   and in_Vplus(pf, L)]
            lo_c = int(L / (z ** 1.5)) - 1
            hi_c = L // 343 + 2
            candc = sqfree_in_window(allow, lo_c, hi_c)
            ctl = [(r, pf) for (r, pf) in candc
                   if L <= 1331 * r and L > 343 * r
                   and L >= z * r and L * L < r * r * z32
                   and in_Vplus(pf, L)]
            if len(ctl) > 40:
                ctl = ctl[::len(ctl) // 40 + 1]
            for (kind, lst) in (("t", tgt), ("c", ctl)):
                for (r, pf) in lst:
                    vhat, rem, erem = rem_exact(r, pf, L, allow)
                    if len(vhat) < 2:
                        continue          # degenerado
                    if kind == "t":
                        nt += 1
                        for (dp, dpf) in vhat:
                            if len(dpf) == 3:
                                w3_vhat += 1
                        if rem:
                            nt_rem += 1
                    else:
                        nc += 1
                        if rem:
                            nc_rem += 1
                    for (dp, dpf) in rem:
                        if len(dpf) == 3:
                            w3_rem += 1
                        maxw_rem = max(maxw_rem, len(dpf))
                        rem_shapes[dp] = \
                            rem_shapes.get(dp, 0) + 1
                    if erem > worst:
                        worst = erem
                    if erem > TOL:
                        if kind == "t":
                            pos_t += 1
                        else:
                            pos_c += 1
                        examples.append((z, L, r, erem, rem))
        print("  z=%d (%d niveles): objetivo L/r>1331: %d"
              " instancias (%d con Rem) | control: %d (%d con"
              " Rem) | E_Rem>0: obj %d, ctl %d | omega=3 en"
              " Vhat(obj): %d, en Rem: %d | max omega Rem: %d"
              " | formas Rem: %s | %.1f s"
              % (z, len(levels), nt, nt_rem, nc, nc_rem, pos_t,
                 pos_c, w3_vhat, w3_rem, maxw_rem,
                 dict(sorted(rem_shapes.items())[:6]),
                 time.time() - t0))
        for e in examples[:3]:
            print("    E_Rem>0 !! z=%d L=%d r=%d E_Rem=%s Rem=%s"
                  % e)
        ok &= pos_t == 0 and pos_c == 0 and w3_vhat == 0 \
            and w3_rem == 0
    print("  => %s" % ("PASS" if ok else "FAIL"))
    return ok


def main():
    t0 = time.time()
    ok = True
    for chk in (check_KA, check_KB, check_KC):
        try:
            ok &= chk()
        except Exception as e:
            ok = False
            print("  EXCEPCION en %s: %r" % (chk.__name__, e))
    print("Tiempo total: %.1f s" % (time.time() - t0))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
