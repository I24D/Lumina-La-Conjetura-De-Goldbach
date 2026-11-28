#!/usr/bin/env python3
"""Compare 130a's floating EXT-FAR membership with exact integer tests."""
import importlib.util
import math

spec = importlib.util.spec_from_file_location(
    "d129a", "129a_descomposicion.py")
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)

K = {1.5: (3, 2), 2.0: (2, 1), 4.0: (4, 1)}


def exact_far(rp, lam, L, z, kap):
    a, b = K[kap]
    rho_low = a * rp * lam < b * L
    rho_high = b * rp * lam > a * L
    if rp * z > L:
        band_far = b * z * rp > a * L
    elif rp * rp * z**3 < L*L:
        band_far = b*b*L*L > a*a*rp*rp*z**3
    else:
        band_far = False
    return (rho_low or rho_high) and band_far


def check(z, L):
    ctx = d.build_level(z, L)
    N, npf, phin, capas = ctx["N"], ctx["npf"], ctx["phin"], ctx["capas"]
    totals = {k: 0 for k in K}
    mismatches = {k: 0 for k in K}
    for n in N:
        for rp, dp, mu, dpf in d.gen_divs(npf[n]):
            if rp in capas or rp in (1, n):
                continue
            lam = d.lam_of_pf(dpf)
            rho = rp * lam / L
            u = math.log(L / rp) / math.log(z)
            du = max(0.0, 1.0-u, u-1.5)
            for kap in K:
                float_far = ((rho < 1.0/kap or rho > kap)
                             and z**du > kap)
                int_far = exact_far(rp, lam, L, z, kap)
                totals[kap] += 1
                mismatches[kap] += (float_far != int_far)
    for kap in K:
        print(f"z={z} L={L} kappa={kap} pairs={totals[kap]} "
              f"mismatches={mismatches[kap]} "
              f"{'PASS' if mismatches[kap] == 0 else 'FAIL'}")


if __name__ == "__main__":
    check(37, 1286)
    check(53, 2585)
