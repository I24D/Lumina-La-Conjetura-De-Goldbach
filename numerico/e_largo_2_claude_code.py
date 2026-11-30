#!/usr/bin/env python3
# e_largo_2_claude_code.py  (Claude Code, 2026-11-30)
# Segunda tanda sobre E_largo: (NEG-noU) refutada, el lema corregido
# (LOC-flat) y la reduccion que lo hace suficiente.
#
# Usa el motor exacto de e_largo_claude_code.py (mismo directorio, codigo
# propio de la primera tanda) y anade un motor en COMA FLOTANTE para
# |Pc| hasta 24, validado contra el exacto. Lo flotante es MEDICION [M];
# todo contraejemplo se re-verifica en racionales.
#
# Uso:  python e_largo_2_claude_code.py <modo>
#   modos: noU_exacto | mapa | flotante | loc | capas_arbitrarias |
#          paridad | jn | todo
# Salidas: resultados/salida_e_largo2_<modo>.txt (siempre LF).
import math
import os
import random
import sys
import time
from fractions import Fraction

import numpy as np

import e_largo_claude_code as el

Level = el.Level
e_largo_lattice = el.e_largo_lattice
boundary_decomp = el.boundary_decomp
direct_level = el.direct_level
rosser_prefix = el.rosser_prefix
OUTDIR = el.OUTDIR


class Out(el.Out):
    pass


def parts(lv, lat, rows, bb):
    """(B_U, B_noU, masa + fuera de U, masa - fuera de U, A+ total)."""
    BU = sum((r[3] for r in rows if lat.inU[r[1]]), Fraction(0))
    BnoU = sum((r[3] for r in rows if not lat.inU[r[1]]), Fraction(0))
    pos = sum((r[3] for r in rows if r[3] > 0 and not lat.inU[r[1]]),
              Fraction(0))
    neg = sum((r[3] for r in rows if r[3] < 0 and not lat.inU[r[1]]),
              Fraction(0))
    apt = sum((r[4] for r in rows), Fraction(0))
    return BU, BnoU, pos, neg, apt


# ====================================================================
# Motor flotante (float64, numpy)
# ====================================================================

def analyse_float(lv):
    k = lv.k
    N = 1 << k
    Pc = lv.Pc
    idx = np.arange(N, dtype=np.int64)
    pc = np.zeros(N, dtype=np.int64)
    for i in range(k):
        pc += (idx >> i) & 1
    mu = np.where(pc % 2 == 0, 1.0, -1.0)
    g = np.ones(1)
    for p in Pc:
        g = np.concatenate([g, g / (p - 1)])
    inC = np.zeros(N, dtype=bool)
    for (mask, n, pf) in lv.C:
        inC[mask] = True
    U = inC.copy()
    for i in range(k):
        a = U.reshape(-1, 2, 1 << i)
        a[:, 1, :] |= a[:, 0, :]
    Gb = float(lv.G_big)
    Pib = float(lv.Pi_big)
    Bm = np.array([m for (m, n, pf) in lv.B], dtype=np.int64)
    i0 = np.array([(int(m) & -int(m)).bit_length() - 1 for m in Bm],
                  dtype=np.int64)
    # A+ / phi(b)
    suphi = np.zeros(len(Bm))
    arr = np.where(U, g, 0.0)
    for j in range(k - 1, -1, -1):
        sel = np.nonzero(i0 == j)[0]
        if len(sel):
            suphi[sel] = arr[Bm[sel]]
        a = arr.reshape(-1, 2, 1 << j)
        a[:, 0, :] += a[:, 1, :]
    Ap = Gb * suphi
    # A- / phi(b)
    suplo = np.zeros(len(Bm))
    arr = np.where(U, mu * g, 0.0)
    for j in range(k):
        sel = np.nonzero(i0 == j)[0]
        if len(sel):
            suplo[sel] = arr[Bm[sel]]
        a = arr.reshape(-1, 2, 1 << j)
        a[:, 0, :] += a[:, 1, :]
    Am = mu[Bm] * suplo if len(Bm) else np.zeros(0)
    # A^C / phi(b)
    Cm = np.array([m for (m, n, pf) in lv.C], dtype=np.int64)
    Ac = np.zeros(len(Bm))
    full = N - 1
    pre = np.ones(k + 1)
    for j, p in enumerate(Pc):
        pre[j + 1] = pre[j] * (p - 2) / (p - 1)
    KC = 0.0
    for j in sorted(set(i0.tolist())) + [k]:
        wc = np.ones(len(Cm))
        for t, p in enumerate(Pc):
            has = ((Cm >> t) & 1).astype(bool)
            if t < j:
                wc = np.where(has, wc / (p - 2), wc)
            elif t > j:
                wc = np.where(has, wc / (p - 1), wc)
            else:
                wc = np.where(has, 0.0, wc)
        arrc = np.zeros(N)
        np.add.at(arrc, Cm, wc)
        for i in range(k):
            a = arrc.reshape(-1, 2, 1 << i)
            a[:, 1, :] += a[:, 0, :]
        if j == k:
            KC = arrc[full] * pre[k]
            continue
        sel = np.nonzero(i0 == j)[0]
        Ac[sel] = g[Bm[sel]] * pre[j] * arrc[full ^ Bm[sel]]
    kap = Am + Ac - Ap
    inU_b = U[Bm] if len(Bm) else np.zeros(0, dtype=bool)
    Kbig = float(np.sum(np.where(U, mu * g, 0.0))) + KC
    big = Kbig * (1.0 - Pib)
    BU = float(np.sum(kap[inU_b]))
    nU = ~inU_b
    BnoU = float(np.sum(kap[nU]))
    apt = float(np.sum(Ap))
    Eflat = BU + BnoU + (1.0 - 1.0 / Gb) * apt
    return dict(E=big + BU + BnoU, big=big, Kbig=Kbig, BU=BU, BnoU=BnoU,
                pos=float(np.sum(np.where(nU & (kap > 0), kap, 0.0))),
                neg=float(np.sum(np.where(nU & (kap < 0), kap, 0.0))),
                Eflat=Eflat, nkpos=int(np.sum(kap > 0)),
                kposU=int(np.sum(inU_b & (kap > 0))), nB=len(Bm))


# ====================================================================
# Modos
# ====================================================================

def mode_noU_exacto():
    out = Out("salida_e_largo2_noU_exacto.txt")
    t0 = time.time()
    out("== (NEG-noU) REFUTADA: contraejemplos exactos (racionales) ==")
    out("B_noU = suma de kappa(b)/phi(b) sobre la frontera del reticulo "
        "fuera de U. (NEG-noU) afirmaba B_noU <= 0.")
    for (z, L, lab) in [(89, 89 ** 4, "marco A (s = z), u_L = 4"),
                        (97, 97 ** 4, "marco A (s = z), u_L = 4"),
                        (71, int(71 ** 4.5), "u = 4,5")]:
        t = time.time()
        lv = Level(z, L)
        E, lat = e_largo_lattice(lv)
        rows, Kb, bb = boundary_decomp(lv, lat)
        E3 = sum((r[3] for r in rows), Fraction(0)) + bb
        BU, BnoU, pos, neg, apt = parts(lv, lat, rows, bb)
        q = lv.Qc
        out("")
        out("(z, L) = (%d, %d) [%s] | |Pc| = %d, primos grandes = %d, "
            "|C| = %d (compuestos %d), |frontera reticulo| = %d"
            % (z, L, lab, lv.k, len(lv.Big), len(lv.C),
               sum(1 for (_, _, pf) in lv.C if len(pf) > 1), len(lv.B)))
        out("   R2 == R3: %s | E/Q_c = %+.9e | B_U/Q_c = %+.6e"
            % (E == E3, float(E / q), float(BU / q)))
        out("   B_noU/Q_c = %+.9e  (masa positiva %+.6e, masa negativa "
            "%+.6e)  =>  B_noU > 0: %s" % (float(BnoU / q), float(pos / q),
                                           float(neg / q), BnoU > 0))
        out("   B_noU = %s" % el.frac_str(BnoU))
        out("   kappa(b) > 0 con b en U: %d (Lema U [T])"
            % sum(1 for r in rows if r[3] > 0 and lat.inU[r[1]]))
        kp = [r for r in rows if r[3] > 0]
        tres = sum(1 for r in kp if len(r[2]) == 3)
        sinA = sum(1 for r in kp if r[4] == 0)
        ratio = [float(r[5] / r[6]) for r in kp if r[6] > 0]
        out("   kappa(b) > 0: %d, todos fuera de U: %s | con 3 primos: %d | "
            "con A+ = 0: %d | A-/A^C: min %.0f, max %.0f"
            % (len(kp), all(not lat.inU[r[1]] for r in kp), tres, sinA,
               min(ratio) if ratio else 0, max(ratio) if ratio else 0))
        for r in sorted(kp, key=lambda r: -r[3])[:3]:
            out("     b = %d %s: kappa/phi = %+.3e Q_c (A+ %.2e, A- %+.2e, "
                "A^C %.2e)" % (r[0], r[2], float(r[3] / q), float(r[4] / q),
                               float(r[5] / q), float(r[6] / q)))
        if z == 71:
            d = direct_level(z, L, fibers=True)
            Cset = set(d["C"])
            acc = Fraction(0)
            nf = nfn = 0
            for dm, F in d["fib"].items():
                if d["lam"][dm] < L:
                    continue
                nf += 1
                b = 1
                for p in rosser_prefix(d["pfl"][dm], L):
                    b *= p
                if not any(b % c == 0 for c in Cset):
                    nfn += 1
                    acc += Fraction(d["mu"][dm], d["phi"][dm]) * F
            out("   ruta directa R1 (fibra a fibra): fibras largas %d, con "
                "prefijo fuera de U %d, pares %d | suma == B_noU: %s | "
                "E_largo R1 == R2: %s" % (nf, nfn, d["pairs_chk"],
                                          acc == BnoU, d["E_long"] == E))
        out("   (%.0f s)" % (time.time() - t))
    out("")
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def mode_mapa():
    out = Out("salida_e_largo2_mapa.txt")
    t0 = time.time()
    out("== Mapa EXACTO de (NEG-noU) y de E en u en [4, 5], z <= 71 ==")
    out("L = floor(z^u), u = 4 + 0,025 i (i = 0..40), z en {53, 59, 61, "
        "67, 71}; niveles con capa vacia o |Pc| > 17, omitidos y contados.")
    gen = chk = om = fails = epos = 0
    for z in (53, 59, 61, 67, 71):
        for i in range(41):
            u = 4.0 + 0.025 * i
            L = int(z ** u)
            gen += 1
            lv = Level(z, L)
            if lv.k > 17 or not lv.C:
                om += 1
                continue
            E, lat = e_largo_lattice(lv)
            rows, Kb, bb = boundary_decomp(lv, lat)
            BU, BnoU, pos, neg, apt = parts(lv, lat, rows, bb)
            chk += 1
            q = lv.Qc
            if BnoU > 0:
                fails += 1
                out("  B_noU > 0: z=%d u=%.3f L=%d |C|=%d  B_noU/Q_c=%+.4e "
                    "E/Q_c=%+.5f" % (z, u, L, len(lv.C), float(BnoU / q),
                                     float(E / q)))
            epos += (E > 0)
    out("niveles generados = %d, chequeados = %d, omitidos (capa vacia o "
        "|Pc| > 17) = %d | B_noU > 0 en %d | E > 0 en %d | %.0f s"
        % (gen, chk, om, fails, epos, time.time() - t0))
    out.close()


def mode_flotante():
    out = Out("salida_e_largo2_flotante.txt")
    t0 = time.time()
    out("== Motor FLOTANTE [M]: validacion contra el exacto y barridos "
        "z = 73..103 ==")
    worst = 0.0
    for (z, L) in [(53, 2585), (53, 11380), (71, 2213), (71, 49784),
                   (593, 351649), (53, 53 ** 5 // 5), (71, 25411681),
                   (71, int(71 ** 4.5)), (89, 89 ** 4), (97, 97 ** 4)]:
        lv = Level(z, L)
        E, lat = e_largo_lattice(lv)
        rows, Kb, bb = boundary_decomp(lv, lat)
        BU, BnoU, pos, neg, apt = parts(lv, lat, rows, bb)
        f = analyse_float(lv)
        sc = float(abs(BU)) + float(abs(BnoU)) + float(abs(bb)) + 1e-300
        rel = max(abs(f["E"] - float(E)), abs(f["BU"] - float(BU)),
                  abs(f["BnoU"] - float(BnoU)), abs(f["big"] - float(bb))) / sc
        worst = max(worst, rel)
        out("  validacion (%d, %d): error relativo %.2e | signos iguales: %s"
            % (z, L, rel, (f["BnoU"] > 0) == (BnoU > 0)
               and (f["E"] > 0) == (E > 0)))
    out("  peor error relativo (escala: suma de |partes|): %.2e" % worst)
    out("")
    out("Barridos (sin primos grandes en todos: u >= 3):")
    n = bad_e = bad_noU = bad_flat = 0
    for (zs, us) in [((73, 79, 83, 89, 97),
                      (4.0, 4.2, 4.35, 4.45, 4.5, 4.6, 4.7)),
                     ((89, 97, 101, 103),
                      (3.0, 3.2, 3.4, 3.6, 3.8, 3.9, 4.0))]:
        for z in zs:
            for u in us:
                L = int(z ** u)
                lv = Level(z, L)
                if not lv.C or lv.k > 24:
                    continue
                f = analyse_float(lv)
                q = float(lv.Qc)
                n += 1
                bad_e += f["E"] > 0
                bad_noU += f["BnoU"] > 0
                bad_flat += f["Eflat"] > 0
                out("  z=%3d u=%.2f L=%d k=%d |C|=%d | E/Q_c=%+.4e  B_U=%+.3e"
                    "  B_noU=%+.3e (+%.2e/%.2e)  E_flat=%+.3e | kappa>0 en U:"
                    " %d" % (z, u, L, lv.k, len(lv.C), f["E"] / q,
                             f["BU"] / q, f["BnoU"] / q, f["pos"] / q,
                             f["neg"] / q, f["Eflat"] / q, f["kposU"]))
    out("niveles = %d | E > 0: %d | B_noU > 0: %d | E_flat > 0: %d | %.0f s"
        % (n, bad_e, bad_noU, bad_flat, time.time() - t0))
    out.close()


def mode_loc():
    out = Out("salida_e_largo2_loc.txt")
    t0 = time.time()
    out("== (LOC-flat): E_flat = (B_U + B_noU) + (1 - 1/G_big)*A+_tot <= 0 "
        "en todos los niveles de capa compuesta de los barridos ==")
    levels = set()
    for name in ("salida_e_largo_malla.tsv", "salida_e_largo_marcos.tsv",
                 "salida_e_largo_escala.tsv", "salida_e_largo_u34.tsv"):
        for r in el.read_tsv(name):
            if int(r["nC"]) > 0 and r["prime_capa"] == "0":
                levels.add((int(r["z"]), int(r["L"])))
    levels = sorted(levels)
    n = bad = badloc = 0
    worst = None
    for (z, L) in levels:
        lv = Level(z, L)
        E, lat = e_largo_lattice(lv)
        rows, Kb, bb = boundary_decomp(lv, lat)
        BU, BnoU, pos, neg, apt = parts(lv, lat, rows, bb)
        Ef = BU + BnoU + (1 - 1 / lv.G_big) * apt
        n += 1
        badloc += (BU + BnoU > 0)
        if Ef > 0:
            bad += 1
            v = float(Ef / lv.Qc)
            if worst is None or v > worst[0]:
                worst = (v, z, L)
    out("niveles de capa compuesta: generados = %d, chequeados = %d | "
        "B_U + B_noU > 0 (LOC falla): %d | E_flat > 0 (LOC-flat falla): %d"
        " | %.0f s" % (len(levels), n, badloc, bad, time.time() - t0))
    out("(Con capa prima, E_flat <= 0 es [T]: las pruebas de (T2)/(T3) no "
        "usan los primos grandes.)")
    out.close()


def mode_capas_arbitrarias():
    out = Out("salida_e_largo2_capas_arbitrarias.txt")
    t0 = time.time()
    out("== Capas ARBITRARIAS C subset S\\{1} sin primos grandes: E > 0 "
        "ocurre -> (LOC-flat) necesita el predicado de la capa ==")
    rng = random.Random(20261130)
    tot = pos = 0
    ex = []
    for (z, L) in [(31, 31 ** 3 + 1), (37, 37 ** 3 * 2), (41, 41 ** 3 * 3),
                   (43, int(43 ** 3.5)), (47, int(47 ** 3.2)),
                   (37, int(37 ** 4)), (41, int(41 ** 4.2))]:
        base = Level(z, L)
        S1 = [(m, n, pf) for (m, n, pf, lam) in base.S if n > 1]
        even = [x for x in S1 if len(x[2]) % 2 == 0]
        for trial in range(60):
            lv = Level(z, L)
            mode = trial % 4
            if mode == 0:
                C = rng.sample(S1, rng.randint(1, min(12, len(S1))))
            elif mode == 1:
                C = rng.sample(even, rng.randint(1, min(8, len(even)))) \
                    if even else rng.sample(S1, 1)
            elif mode == 2:
                C = [x for x in S1 if rng.random() < 0.3]
            else:
                C = [x for x in even if rng.random() < 0.5] or \
                    rng.sample(S1, 1)
            lv.C = C
            lv.prime_capa = all(len(pf) == 1 for (_, _, pf) in C)
            E, lat = e_largo_lattice(lv)
            rows, Kb, bb = boundary_decomp(lv, lat)
            assert E == sum((r[3] for r in rows), Fraction(0)) + bb
            tot += 1
            if E > 0:
                pos += 1
                ex.append((float(E / lv.Qc), z, L,
                           sorted(n for (_, n, _) in C)))
    ex.sort(reverse=True)
    out("capas probadas (semilla 20261130): %d | con E > 0: %d" % (tot, pos))
    for e in ex[:5]:
        out("  E/Q_c = %+.3e en (%d, %d) con C = %s" % e)
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def capa_parity(lv):
    """(rho, omega -> masa h, hay elemento de omega par)."""
    hs = Fraction(0)
    ms = Fraction(0)
    byom = {}
    for (_, n, pf) in lv.C:
        h = Fraction(1)
        for p in pf:
            h /= (p - 2)
        hs += h
        ms += (-1) ** len(pf) * h
        byom[len(pf)] = byom.get(len(pf), 0) + 1
    even = any(len(pf) % 2 == 0 for (_, _, pf) in lv.C)
    return (ms / hs if hs else Fraction(0)), byom, even


def mode_paridad():
    out = Out("salida_e_largo2_paridad.txt")
    t0 = time.time()
    out("== LEY DE PARIDAD DE LA CAPA ==")
    out("rho = sum_C mu(c)h(c) / sum_C h(c), h(c) = prod 1/(p-2): +1 capa "
        "toda de omega par, -1 toda impar.")
    out("")
    out("-- A. La escalera de omega en u (z = 67, 71; L = floor(z^u)), "
        "exacta --")
    for z in (67, 71):
        for i in range(29):
            u = 2.0 + 0.125 * i
            L = int(z ** u)
            lv = Level(z, L)
            if not lv.C or lv.k > 17:
                continue
            E, lat = e_largo_lattice(lv)
            rows, Kb, bb = boundary_decomp(lv, lat)
            BU, BnoU, pos, neg, apt = parts(lv, lat, rows, bb)
            rho, byom, even = capa_parity(lv)
            q = lv.Qc
            out("  z=%d u=%.3f |C|=%4d omega:%s rho=%+.3f | grande/Q_c=%+.4f"
                " masa+ fuera de U/Q_c=%.2e B_U/Q_c=%+.4f E/Q_c=%+.5f"
                % (z, u, len(lv.C), dict(sorted(byom.items())), float(rho),
                   float(bb / q), float(pos / q), float(BU / q),
                   float(E / q)))
    out("")
    out("-- B. Todos los niveles con capa de los barridos (union, sin "
        "repetir): signo de E y del bloque grande contra la paridad --")
    seen = set()
    cnt = {}
    domcnt = {}
    bigpos_noeven = epos_noeven = epos_no2 = 0
    for name in ("salida_e_largo_malla.tsv", "salida_e_largo_marcos.tsv",
                 "salida_e_largo_escala.tsv", "salida_e_largo_u34.tsv"):
        for r in el.read_tsv(name):
            z, L = int(r["z"]), int(r["L"])
            if int(r["nC"]) == 0 or (z, L) in seen:
                continue
            seen.add((z, L))
            lv = Level(z, L)
            rho, byom, even = capa_parity(lv)
            sg = int(r["sign"])
            key = (even, sg > 0)
            cnt[key] = cnt.get(key, 0) + 1
            # omega dominante por masa h
            hm = {}
            for (_, n, pf) in lv.C:
                h = Fraction(1)
                for p in pf:
                    h /= (p - 2)
                hm[len(pf)] = hm.get(len(pf), Fraction(0)) + h
            dom = max(hm, key=lambda o: hm[o])
            dk = (dom, sg > 0)
            domcnt[dk] = domcnt.get(dk, 0) + 1
            if float(r["big_over_Qc"]) > 0 and not even:
                bigpos_noeven += 1
            if sg > 0 and not even:
                epos_noeven += 1
            if sg > 0 and 2 not in byom:
                epos_no2 += 1
    out("  niveles distintos con capa: generados = chequeados = %d"
        % len(seen))
    for k in sorted(cnt):
        out("  capa con algun elemento de omega par: %-5s | E > 0: %-5s -> %d"
            % (k[0], k[1], cnt[k]))
    out("  E > 0 sin ningun elemento par en la capa: %d" % epos_noeven)
    out("  E > 0 sin ningun elemento de omega = 2 en la capa: %d" % epos_no2)
    out("  bloque grande > 0 sin ningun elemento par: %d" % bigpos_noeven)
    for k in sorted(domcnt):
        out("  omega dominante (por masa h) %d | E > 0: %-5s -> %d"
            % (k[0], k[1], domcnt[k]))
    out("")
    out("-- C. Capas ARBITRARIAS solo impares (semilla 1130): la ley "
        "necesita la ventana del predicado --")
    rng = random.Random(1130)
    tot = npos = 0
    ex = []
    for (z, L) in [(31, 31 ** 3 + 1), (37, 37 ** 3 * 2), (41, 41 ** 3 * 3),
                   (43, int(43 ** 3.5)), (47, int(47 ** 3.2)),
                   (41, int(41 ** 4.2)), (53, 20000), (61, 30000),
                   (71, 50000), (67, 120000), (59, 60000)]:
        base = Level(z, L)
        odd = [(m, n, pf) for (m, n, pf, lam) in base.S
               if n > 1 and len(pf) % 2 == 1]
        odd3 = [x for x in odd if len(x[2]) >= 3]
        for trial in range(50):
            lv = Level(z, L)
            mode = trial % 3
            if mode == 0:
                C = rng.sample(odd, rng.randint(1, min(10, len(odd))))
            elif mode == 1:
                C = rng.sample(odd3, rng.randint(1, min(10, len(odd3)))) \
                    if odd3 else rng.sample(odd, 1)
            else:
                C = [x for x in odd if rng.random() < 0.3] or \
                    rng.sample(odd, 1)
            lv.C = C
            lv.prime_capa = all(len(pf) == 1 for (_, _, pf) in C)
            E, lat = e_largo_lattice(lv)
            tot += 1
            if E > 0:
                npos += 1
                ex.append((float(E / lv.Qc), z, L,
                           sorted(n for (_, n, _) in C)))
    out("  capas solo impares probadas: %d | E > 0: %d" % (tot, npos))
    for e in ex[:5]:
        out("    E/Q_c = %+.3e en (%d, %d) con C = %s" % e)
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def mode_jn():
    out = Out("salida_e_largo2_jn.txt")
    t0 = time.time()
    out("== Signo n a n: J(n) = sum_{d | n, d no en S, n/d no en C u {1}} "
        "mu(d), para n en U\\S del reticulo de Pc ==")
    out("(Para niveles con primos grandes solo se recorren los n del "
        "reticulo de Pc; enteros exactos.)")
    for (z, L) in [(53, 2585), (53, 2745), (61, 3450), (71, 2630),
                   (53, 11380), (71, 25411681), (53, 53 ** 5 // 5)]:
        lv = Level(z, L)
        lat = el.Lattice(lv)
        k, N = lat.k, lat.N
        mu = lat.mu
        Sm = lat.inS
        U = lat.inU
        idx = np.arange(N)
        sig = el.subset_sum(np.where(Sm, mu, 0).astype(np.int64), k)
        J = -sig - np.where(~Sm, mu, 0)
        notS_mu = np.where(~Sm, mu, 0)
        for (cm, cn, cpf) in lv.C:
            ms = idx[(idx & cm) == 0]
            J[ms | cm] -= notS_mu[ms]
        sel = U & ~Sm
        out("  (%d, %d): primos grandes = %d, capa prima = %s | n en U\\S "
            "(reticulo) generados = chequeados = %d | J > 0: %d, J < 0: %d, "
            "J = 0: %d" % (z, L, len(lv.Big), lv.prime_capa, int(sel.sum()),
                           int(np.sum(J[sel] > 0)), int(np.sum(J[sel] < 0)),
                           int(np.sum(J[sel] == 0))))
    out("Tiempo: %.0f s" % (time.time() - t0))
    out.close()


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "noU_exacto"
    modes = {"noU_exacto": mode_noU_exacto, "mapa": mode_mapa,
             "flotante": mode_flotante, "loc": mode_loc,
             "capas_arbitrarias": mode_capas_arbitrarias,
             "paridad": mode_paridad, "jn": mode_jn}
    if mode == "todo":
        for m in modes.values():
            m()
    else:
        modes[mode]()


if __name__ == "__main__":
    main()
