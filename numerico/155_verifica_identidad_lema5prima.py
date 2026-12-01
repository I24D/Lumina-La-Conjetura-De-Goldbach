#!/usr/bin/env python3
"""BORRADOR NO EJECUTADO — verificador propuesto para la identidad de frontera.

ADVERTENCIA: este archivo fue creado sin ejecutarse en la sesión en que se publicó.
No citar sus asserts, conteos ni salidas como resultados [M] hasta correrlo
completo y revisar independientemente su salida.

Importa solo la maquinaria exacta del doc 149. Recalcula directamente:
  - la identidad completa -kappa = Pi_minus * (producto total - 1 - suma_C);
  - el Lema 5' (bajo completo + singletons altos);
  - la cota axial reforzada (bajo completo + todos los altos);
  - la comparación LB_ax/UB de COUNT en los 46 niveles distintos del doc 151.

Todas las decisiones y comparaciones usan Fraction. No hay flotantes.
"""
import importlib.util
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("maq149_doc155", ROOT / "149_maquinaria.py")
maq = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(maq)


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


def axis_sums(fr, b):
    """Return exact full, L5', axial bounds and Pi for b in U∩boundary."""
    niv = fr.niv
    pc = niv.Pc
    k = niv.k
    i0 = (b & -b).bit_length() - 1
    low = list(range(i0))
    high = [j for j in range(i0 + 1, k) if not (b >> j) & 1]

    pi_minus = Fraction(1)
    low_product = Fraction(1)
    high_product = Fraction(1)
    for j in low:
        pi_minus *= Fraction(pc[j] - 2, pc[j] - 1)
        low_product *= Fraction(pc[j] - 1, pc[j] - 2)
    for j in high:
        high_product *= Fraction(pc[j], pc[j] - 1)

    c_sum = Fraction(0)
    low_c_sum = Fraction(0)
    high_c_sum = Fraction(0)
    for c in niv.C_masks:
        if c & b:
            continue
        weight = Fraction(1)
        for j in low:
            if (c >> j) & 1:
                weight *= Fraction(1, pc[j] - 2)
        for j in high:
            if (c >> j) & 1:
                weight *= Fraction(1, pc[j] - 1)
        c_sum += weight
        c_low = c & ((1 << i0) - 1)
        c_high = c & ~((1 << (i0 + 1)) - 1)
        if c_high == 0:
            low_c_sum += weight
        if c_low == 0:
            high_c_sum += weight

    full = pi_minus * (low_product * high_product - 1 - c_sum)
    low_only = low_product - 1 - low_c_sum
    high_singletons = sum(
        (Fraction(1, pc[j] - 1) for j in high if not fr.inC[1 << j]),
        Fraction(0),
    )
    high_all = high_product - 1 - high_c_sum
    l5 = pi_minus * (low_only + high_singletons)
    axial = pi_minus * (low_only + high_all)

    # Independent identities for b∈U.
    assert fr.Aminus[b] == pi_minus
    assert fr.Aplus[b] == high_product
    assert fr.AC[b] == pi_minus * c_sum
    assert full == fr.Aplus[b] - fr.Aminus[b] - fr.AC[b]
    assert full == -fr.kflat[b]
    assert Fraction(0) <= l5 <= axial <= full
    return full, l5, axial


def minimal_low_residues(fr, b):
    """Minimal nonempty residues c\\b lying wholly below p(b)."""
    i0 = (b & -b).bit_length() - 1
    low_mask = (1 << i0) - 1
    residues = set()
    for c in fr.niv.C_masks:
        rho = c & ~b
        if rho and (rho & ~low_mask) == 0:
            residues.add(rho)
    return [
        rho for rho in residues
        if not any(other != rho and (other & ~rho) == 0 for other in residues)
    ]


def aminus_plus(fr, b):
    """Exact A^-+ from doc 151: even e containing at least one minimal residue."""
    residues = minimal_low_residues(fr, b)
    if not residues:
        return Fraction(0)
    i0 = (b & -b).bit_length() - 1
    total = Fraction(0)
    for e in range(1 << i0):
        if fr.pop[e] % 2:
            continue
        if any((rho & ~e) == 0 for rho in residues):
            total += Fraction(1, fr.phi[e])
    return total


def main():
    totals = {
        "U_boundary": 0,
        "full_identity_failures": 0,
        "L5_failures": 0,
        "axial_failures": 0,
        "positive_nodes": 0,
        "U_omega5_nodes": 0,
        "count_levels": 0,
    }
    worst_l5 = None
    worst_axial = None
    count_rows = []

    for z, L in LEVELS:
        niv = maq.Nivel(z, L)
        if not niv.C_masks or niv.k > 17:
            continue
        fr = maq.Frontera(niv)

        ub = Fraction(0)
        lb5 = Fraction(0)
        lbax = Fraction(0)
        exact_negative = Fraction(0)
        positive_mass = Fraction(0)
        positive_count = 0
        u5_count = 0

        for b in fr.boundary:
            if fr.inU[b]:
                totals["U_boundary"] += 1
                full, l5, axial = axis_sums(fr, b)
                if full != -fr.kflat[b]:
                    totals["full_identity_failures"] += 1
                if l5 > full:
                    totals["L5_failures"] += 1
                if axial > full:
                    totals["axial_failures"] += 1

                if fr.pop[b] >= 5:
                    u5_count += 1
                    totals["U_omega5_nodes"] += 1
                    scale = fr.phi[b]
                    lb5 += l5 / scale
                    lbax += axial / scale
                    exact_negative += full / scale

            if fr.kflat[b] > 0:
                positive_count += 1
                totals["positive_nodes"] += 1
                positive_mass += fr.kflat[b] / fr.phi[b]
                ub += (aminus_plus(fr, b) + fr.AC[b]) / fr.phi[b]

        if positive_count and u5_count:
            totals["count_levels"] += 1
            assert lb5 <= lbax
            assert lbax >= ub
            ratio5 = lb5 / ub
            ratioax = lbax / ub
            row = (ratioax, ratio5, z, L, positive_count, u5_count)
            count_rows.append(row)
            if worst_l5 is None or ratio5 < worst_l5[0]:
                worst_l5 = (ratio5, z, L)
            if worst_axial is None or ratioax < worst_axial[0]:
                worst_axial = (ratioax, z, L)
        elif positive_count:
            # The degenerate (71,14632) level has no omega>=5 negative stratum.
            assert u5_count == 0

        del fr

    assert totals["U_boundary"] == 14302
    assert totals["full_identity_failures"] == 0
    assert totals["L5_failures"] == 0
    assert totals["axial_failures"] == 0
    assert totals["count_levels"] == 26
    assert worst_l5 is not None and worst_axial is not None

    print("U∩boundary checked:", totals["U_boundary"])
    print("full identity failures:", totals["full_identity_failures"])
    print("Lema 5' violations:", totals["L5_failures"])
    print("axial-bound violations:", totals["axial_failures"])
    print("positive nodes:", totals["positive_nodes"])
    print("U∩boundary, omega>=5:", totals["U_omega5_nodes"])
    print("COUNT levels checked:", totals["count_levels"])
    print("worst L5'/UB:", worst_l5[0], "at", worst_l5[1:])
    print("worst axial/UB:", worst_axial[0], "at", worst_axial[1:])
    print("worst axial/UB decimal:", float(worst_axial[0]))


if __name__ == "__main__":
    main()
