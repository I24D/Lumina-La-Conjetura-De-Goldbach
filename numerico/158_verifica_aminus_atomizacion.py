#!/usr/bin/env python3
from fractions import Fraction
from itertools import combinations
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


def minimal_low_residues(niv, b, i0):
    low_mask = (1 << i0) - 1
    residues = set()
    for c in niv.C_masks:
        rho = c & ~b
        if rho and (rho & ~low_mask) == 0:
            residues.add(rho)
    return [
        rho for rho in residues
        if not any(other != rho and (other & ~rho) == 0 for other in residues)
    ]


def atom_probability(pc, i0, mask):
    out = Fraction(1)
    for i in range(i0):
        p = pc[i]
        out *= Fraction(p - 2, p - 1)
        if (mask >> i) & 1:
            out *= Fraction(1, p - 2)
    return out


def atomized_aminus(niv, fr, b):
    pc = niv.Pc
    i0 = (b & -b).bit_length() - 1
    residues = minimal_low_residues(niv, b, i0)
    # DP of union masks: dp[m] = sum_{I: union(I)=m} (-1)^|I|.
    # This avoids enumerating all 2^|R| subfamilies when many residues occur.
    dp = {0: 1}
    for rho in residues:
        nxt = dict(dp)
        for mask, value in dp.items():
            union = mask | rho
            nxt[union] = nxt.get(union, 0) - value
        dp = nxt
    coeffs = {mask: ((-1) ** (mask.bit_count() + 1)) * value
              for mask, value in dp.items() if mask}
    total = sum((Fraction(coeff) * atom_probability(pc, i0, mask)
                 for mask, coeff in coeffs.items()), Fraction(0))
    return total, residues, coeffs


def atomized_ac(niv, b):
    pc = niv.Pc
    i0 = (b & -b).bit_length() - 1
    low_mask = (1 << i0) - 1
    high_and_p0 = ~((1 << (i0 + 1)) - 1)
    pi = Fraction(1)
    for i in range(i0):
        pi *= Fraction(pc[i] - 2, pc[i] - 1)
    total = Fraction(0)
    for c in niv.C_masks:
        if c & b:
            continue
        low = c & low_mask
        high = c & high_and_p0
        atom = pi
        den_high = 1
        for i in range(i0):
            if (low >> i) & 1:
                atom *= Fraction(1, pc[i] - 2)
        for i in range(i0 + 1, niv.k):
            if (high >> i) & 1:
                den_high *= pc[i] - 1
        total += atom / den_high
    return total


def main():
    positives = 0
    aminus_checks = 0
    ac_checks = 0
    aplus_checks = 0
    aplus_nonzero = 0
    residue_hist = {}
    max_residues = 0
    max_atoms = 0
    coeff_positive = coeff_negative = coeff_zero = 0
    coeff_abs_gt1 = 0
    max_abs_coeff = 0
    coeff_abs_hist = {}
    aminus_signs = {"positive": 0, "negative": 0, "zero": 0}
    critical_max_abs = 0
    critical_examples = []

    for z, L in LEVELS:
        niv = maq.Nivel(z, L)
        if not niv.C_masks or niv.k > 17:
            continue
        fr = maq.Frontera(niv)
        for b in fr.boundary:
            if fr.kflat[b] <= 0:
                continue
            positives += 1
            i0 = (b & -b).bit_length() - 1
            am, residues, coeffs = atomized_aminus(niv, fr, b)
            assert am == fr.Aminus[b]
            aminus_checks += 1
            if am > 0:
                aminus_signs["positive"] += 1
            elif am < 0:
                aminus_signs["negative"] += 1
            else:
                aminus_signs["zero"] += 1
            ac = atomized_ac(niv, b)
            assert ac == fr.AC[b]
            ac_checks += 1
            # A+ by direct high-subset summation.
            high = [j for j in range(i0 + 1, niv.k) if not ((b >> j) & 1)]
            ap = Fraction(0)
            for size in range(len(high) + 1):
                for group in combinations(high, size):
                    t = 0
                    den = 1
                    for j in group:
                        t |= 1 << j
                        den *= niv.Pc[j] - 1
                    if fr.inU[b | t]:
                        ap += Fraction(1, den)
            assert ap == fr.Aplus[b]
            aplus_checks += 1
            if ap:
                aplus_nonzero += 1
            residue_hist[len(residues)] = residue_hist.get(len(residues), 0) + 1
            max_residues = max(max_residues, len(residues))
            max_atoms = max(max_atoms, len(coeffs))
            for value in coeffs.values():
                max_abs_coeff = max(max_abs_coeff, abs(value))
                coeff_abs_hist[abs(value)] = coeff_abs_hist.get(abs(value), 0) + 1
                if (z, L) == (43, 521362):
                    critical_max_abs = max(critical_max_abs, abs(value))
                if abs(value) > 1:
                    coeff_abs_gt1 += 1
                if value > 0:
                    coeff_positive += 1
                elif value < 0:
                    coeff_negative += 1
                else:
                    coeff_zero += 1
            if (z, L) == (43, 521362) and len(critical_examples) < 5:
                critical_examples.append((int(fr.prod[b]), [int(fr.prod[r]) for r in residues],
                                          str(fr.Aminus[b]), str(am), str(fr.AC[b]), str(ap)))

    assert positives == 306
    assert aminus_checks == positives
    assert ac_checks == positives
    assert aplus_checks == positives
    print("positive boundary nodes:", positives)
    print("Aminus atomization exact:", aminus_checks, "/", positives)
    print("AC atomization exact:", ac_checks, "/", positives)
    print("Aplus direct high-subset exact:", aplus_checks, "/", positives)
    print("positive nodes with Aplus nonzero:", aplus_nonzero)
    print("minimal low-residue count histogram:", sorted(residue_hist.items()))
    print("maximum minimal residues:", max_residues)
    print("maximum distinct union atoms:", max_atoms)
    print("union-atom coefficient counts (+,-,0):", coeff_positive, coeff_negative, coeff_zero)
    print("coefficient entries with |c|>1:", coeff_abs_gt1)
    print("maximum absolute union-atom coefficient:", max_abs_coeff)
    print("absolute coefficient histogram:", sorted(coeff_abs_hist.items()))
    print("Aminus signs among positive nodes:", aminus_signs)
    print("maximum |coefficient| at (43,521362):", critical_max_abs)
    print("critical examples (b, residues, Aminus, atomized, AC, Aplus):")
    for row in critical_examples:
        print(row)


if __name__ == "__main__":
    main()