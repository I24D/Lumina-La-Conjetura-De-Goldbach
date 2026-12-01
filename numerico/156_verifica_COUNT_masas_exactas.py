#!/usr/bin/env python3
from fractions import Fraction
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("maq149", ROOT / "149_maquinaria.py")
maq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maq)

LEVELS = [
    (53, 11380), (61, 11570), (71, int(71 ** 2.25)),
    (71, int(71 ** 2.5)), (71, int(71 ** 3.0)), (71, int(71 ** 3.5)),
    (71, 214122630), (53, 53 ** 5 // 5), (53, int(53 ** 4.5)),
    (61, int(61 ** 4.0)), (43, int(43 ** 4.5)), (89, int(89 ** 2.5)),
    (97, int(97 ** 2.75)), (79, int(79 ** 2.5)),
    (41, 1116707), (41, 2825761), (41, 45785010), (43, 521362),
    (43, 1335078), (43, 3418801), (43, 22418577), (43, 57408363),
    (47, 711774), (47, 1863661), (47, 4879681), (47, 12776617),
    (47, 33453407), (47, 87592077), (53, 401695), (53, 1083840),
    (53, 2924384), (53, 7890481), (53, 21289842), (53, 57443568),
    (53, 154992391), (59, 569205), (59, 1577546), (59, 4372149),
    (59, 12117361), (59, 33583120), (59, 93075215), (59, 257956844),
    (61, 634339), (61, 1772778), (61, 4954352), (61, 13845841),
    (61, 38694728), (61, 108139475), (61, 302215487),
]
LEVELS = list(dict.fromkeys(LEVELS))


def lema5prime_weight(fr, b):
    pc = fr.niv.Pc
    i0 = (b & -b).bit_length() - 1
    low_mask = (1 << i0) - 1
    pi = Fraction(1)
    low_prod = Fraction(1)
    for i in range(i0):
        pi *= Fraction(pc[i] - 2, pc[i] - 1)
        low_prod *= Fraction(pc[i] - 1, pc[i] - 2)
    low = low_prod - 1
    for c in fr.niv.C_masks:
        if c and (c & ~low_mask) == 0:
            den = 1
            for i in range(i0):
                if (c >> i) & 1:
                    den *= pc[i] - 2
            low -= Fraction(1, den)
    high = Fraction(0)
    for j in range(i0 + 1, fr.niv.k):
        if not ((b >> j) & 1) and not fr.inC[1 << j]:
            high += Fraction(1, pc[j] - 1)
    return pi * (low + high)


def main():
    rows = []
    skipped = []
    computed = 0
    for z, L in LEVELS:
        niv = maq.Nivel(z, L)
        if not niv.C_masks or niv.k > 17:
            skipped.append((z, L, "empty C or k>17"))
            continue
        computed += 1
        fr = maq.Frontera(niv)
        pos = Fraction(0)
        neg_u5 = Fraction(0)
        lb5 = Fraction(0)
        npos = nu5 = 0
        for b in fr.boundary:
            v = fr.kflat[b] / fr.phi[b]
            if fr.kflat[b] > 0:
                pos += v
                npos += 1
            if fr.inU[b] and fr.pop[b] >= 5 and fr.kflat[b] < 0:
                neg_u5 += -v
            if fr.inU[b] and fr.pop[b] >= 5:
                nu5 += 1
                w = lema5prime_weight(fr, b)
                assert 0 <= w <= -fr.kflat[b]
                lb5 += w / fr.phi[b]
        if npos and nu5:
            assert neg_u5 >= pos
            assert lb5 <= neg_u5
            assert lb5 >= pos
            rows.append((z, L, npos, nu5, pos, neg_u5, lb5,
                         neg_u5 / pos, lb5 / pos, lb5 / neg_u5))
        elif npos:
            rows.append((z, L, npos, nu5, pos, neg_u5, lb5, None, None, None))
        del fr

    active = [r for r in rows if r[2] and r[3]]
    ratios = [r[7] for r in active]
    ratios_lb = [r[8] for r in active]
    print("levels distinct:", len(LEVELS))
    print("levels computed:", computed, "skipped:", len(skipped))
    print("levels with positive mass:", sum(1 for r in rows if r[2]))
    print("levels with positive mass and U5:", len(active))
    print("positive levels without U5:", [(r[0], r[1], r[2]) for r in rows if r[2] and not r[3]])
    print("exact COUNT pass:", sum(r[5] >= r[4] for r in active), "/", len(active))
    print("Lema 5' lower bound vs exact positive mass:", sum(r[6] >= r[4] for r in active), "/", len(active))
    if active:
        worst = min(active, key=lambda r: r[7])
        worst_lb = min(active, key=lambda r: r[8])
        print("worst exact negative/positive:", worst[7], float(worst[7]), "at", (worst[0], worst[1]))
        print("worst LB'/positive:", worst_lb[8], float(worst_lb[8]), "at", (worst_lb[0], worst_lb[1]))
    target = [r for r in rows if (r[0], r[1]) == (43, 521362)]
    if target:
        r = target[0]
        print("CRITICAL (43,521362):")
        print("  positive nodes:", r[2], "U5 nodes:", r[3])
        print("  exact positive mass:", r[4])
        print("  exact negative U5 mass:", r[5])
        print("  Lema 5' lower mass:", r[6])
        print("  exact negative/positive:", r[7], float(r[7]))
        print("  LB'/positive:", r[8], float(r[8]))
        print("  LB'/exact negative:", r[9], float(r[9]))
    for r in rows:
        if r[2] and r[3]:
            print((r[0], r[1]), "pos", r[2], "U5", r[3],
                  "exact", float(r[7]), "LB'/pos", float(r[8]))
    if skipped:
        print("SKIPPED", skipped)


if __name__ == "__main__":
    main()