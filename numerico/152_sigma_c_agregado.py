# -*- coding: utf-8 -*-
"""Doc 152 - El agregado Sigma_c del segundo factor: analisis pre-registrado del volcado del doc 151.

PREREG: notas/PREREG_20261130_152_sigma_c_agregado.md (escrito ANTES de correr esto).
Fuente UNICA de datos: numerico/resultados/20261130_151_beta_mr_triada.txt (gates ALL_PASS del doc 151).
No re-corre el pipeline de caracteres. Solo stdlib. Sin secretos.
Identidad central [T]: B_M = X * Sigma_c,  Sigma_c = sum_{r alto} c_r^2/phi(r),  c_r = |M_r|/sqrt(X).
"""
import math
import re
import sys

SRC = r"C:\Users\dal_n\OneDrive\conjetura de golbach Lumina\numerico\resultados\20261130_151_beta_mr_triada.txt"
OUT = r"C:\Users\dal_n\OneDrive\conjetura de golbach Lumina\numerico\resultados\20261130_152_sigma_c_agregado.txt"

TAGS = ["doc99", "doc149", "doc150"]
PUB_BM = {"doc99": 1.981992e+07, "doc149": 8.603268e+08, "doc150": 5.493253e+10}  # solo informativo


def parse(path):
    cfg = {}
    cur = None
    raw = open(path, "rb").read()
    text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="replace")
    for line in text.splitlines():
            line = line.strip()
            m = re.match(r"^\[(\w+)\] PARAMS N=(\d+) A=(\d+) X=(\d+) D=(\d+) z=(\d+) y=(\d+)", line)
            if m:
                cur = m.group(1)
                cfg[cur] = {"N": int(m.group(2)), "A": int(m.group(3)), "X": int(m.group(4)),
                            "D": int(m.group(5)), "z": int(m.group(6)), "y": int(m.group(7)), "rows": []}
                continue
            m = re.match(r"^\[(\w+)\] KAPPA1 high=(\d+) .* BM=([0-9.eE+-]+)", line)
            if m:
                cfg[m.group(1)]["high"] = int(m.group(2))
                cfg[m.group(1)]["BM"] = float(m.group(3))
                continue
            m = re.match(r"^\[(\w+)\] CONDTABLE (.+)$", line)
            if m:
                for row in m.group(2).split(";"):
                    p = row.split(",")
                    if len(p) == 5:
                        cfg[m.group(1)]["rows"].append(
                            (int(p[0]), int(p[1]), float(p[2]), float(p[3]), float(p[4])))
                continue
    return cfg


def main():
    cfg = parse(SRC)
    gates = []
    out = []

    def w(s=""):
        out.append(s)
        print(s)

    # --- por config: e_r, Sigma_c, L_high, m_2 y gates G1/G2 ---
    for t in TAGS:
        c = cfg[t]
        X = float(c["X"])
        sig_rows = sum(r[4] for r in c["rows"])
        g2 = abs(sig_rows - 1.0) <= 1e-6
        gates.append(("G2_sum_share_" + t, g2, sig_rows))
        e = {r[0]: (r[3] ** 2) / (r[1] * X) for r in c["rows"]}   # e_r = c_r^2/phi
        sig_table = sum(e.values())
        sig_gate = c["BM"] / X
        rel = abs(sig_table - sig_gate) / sig_gate
        g1 = rel <= 1e-6
        gates.append(("G1_selfcons_" + t, g1, rel))
        L = sum(1.0 / r[1] for r in c["rows"])
        m2 = sig_table / L
        w("[%s] X=%d lnX=%.4f  Sigma_c=%.6f (gate %.6f rel %.2e)  n_high=%d  L_high=%.6f  m_2=%.6f"
          % (t, c["X"], math.log(X), sig_table, sig_gate, rel, len(c["rows"]), L, m2))
        c["e"] = e
        c["Sigma"] = sig_table
        c["L"] = L
        c["m2"] = m2
        c["set"] = set(e.keys())
        w("[%s] top5_e " % t + "; ".join("%d:%.4g" % (r, e[r]) for r in sorted(e, key=lambda k: -e[k])[:5]))

    # --- G3: intersecciones publicadas ---
    inter_99_149 = cfg["doc99"]["set"] & cfg["doc149"]["set"]
    inter_149_150 = cfg["doc149"]["set"] & cfg["doc150"]["set"]
    inter3 = cfg["doc99"]["set"] & cfg["doc149"]["set"] & cfg["doc150"]["set"]
    g3 = (len(inter_99_149) == 29 and len(inter_149_150) == 55 and len(inter3) == 25)
    gates.append(("G3_intersections", g3, "%d/%d/%d" % (len(inter_99_149), len(inter_149_150), len(inter3))))
    w("[G3] intersecciones 99n149=%d 149n150=%d triple=%d (pub 29/55/25)" %
      (len(inter_99_149), len(inter_149_150), len(inter3)))

    # --- H-S1: Sigma_c en la interseccion triple ---
    sig_i = {t: sum(cfg[t]["e"][r] for r in inter3) for t in TAGS}
    fac_HS1 = max(sig_i.values()) / min(sig_i.values())
    w("[H-S1] Sigma_c interseccion triple: doc99=%.6f doc149=%.6f doc150=%.6f  factor max/min=%.4f"
      % (sig_i["doc99"], sig_i["doc149"], sig_i["doc150"], fac_HS1))
    w("[H-S1] VEREDICTO: %s (banda <= 3)" % ("PASS" if fac_HS1 <= 3 else "REFUTADA"))

    # --- H-S2: atribucion del crecimiento por par ---
    for (t1, t2) in [("doc99", "doc149"), ("doc149", "doc150")]:
        s1, s2 = cfg[t1]["Sigma"], cfg[t2]["Sigma"]
        d = s2 - s1
        com = cfg[t1]["set"] & cfg[t2]["set"]
        new = cfg[t2]["set"] - cfg[t1]["set"]
        exit_ = cfg[t1]["set"] - cfg[t2]["set"]
        share_new = sum(cfg[t2]["e"][r] for r in new) / d
        share_com = sum(cfg[t2]["e"][r] - cfg[t1]["e"][r] for r in com) / d
        share_exit = -sum(cfg[t1]["e"][r] for r in exit_) / d
        ok = abs(share_new + share_com + share_exit - 1.0) < 1e-9
        w("[H-S2] %s->%s: dSigma=%.6f (%.3fx)  nuevo=%d com=%d salida=%d  share_nuevo=%.4f share_comun=%.4f share_salida=%.4f  identidad=%s"
          % (t1, t2, d, s2 / s1, len(new), len(com), len(exit_), share_new, share_com, share_exit, "OK" if ok else "FALLO"))
        w("[H-S2] %s->%s VEREDICTO: %s (banda >= 0.70)" % (t1, t2, "PASS" if share_new >= 0.70 else "REFUTADA"))

    # --- H-S3: split gran criba m_2 / L_high ---
    fac_m2 = max(cfg[t]["m2"] for t in TAGS) / min(cfg[t]["m2"] for t in TAGS)
    fac_L = max(cfg[t]["L"] for t in TAGS) / min(cfg[t]["L"] for t in TAGS)
    w("[H-S3] m_2: %.4f/%.4f/%.4f  factor max/min=%.4f  |  L_high: %.4f/%.4f/%.4f factor=%.4f"
      % (cfg["doc99"]["m2"], cfg["doc149"]["m2"], cfg["doc150"]["m2"], fac_m2,
         cfg["doc99"]["L"], cfg["doc149"]["L"], cfg["doc150"]["L"], fac_L))
    w("[H-S3] VEREDICTO: %s (banda m_2 <= 5)" % ("PASS" if fac_m2 <= 5 else "REFUTADA"))

    # --- H-S4: exponentes locales polylog p y potencia alpha ---
    res = {}
    for (t1, t2) in [("doc99", "doc149"), ("doc149", "doc150")]:
        rsig = cfg[t2]["Sigma"] / cfg[t1]["Sigma"]
        rlnX = math.log(float(cfg[t2]["X"])) / math.log(float(cfg[t1]["X"]))
        rX = float(cfg[t2]["X"]) / float(cfg[t1]["X"])
        p = math.log(rsig) / math.log(rlnX)
        a = math.log(rsig) / math.log(rX)
        res[(t1, t2)] = (p, a)
        w("[H-S4] %s->%s: ratio Sigma=%.4f  p=%.3f  alpha=%.3f" % (t1, t2, rsig, p, a))
    cond_p = all(5.0 <= res[k][0] <= 12.0 for k in res)
    cond_dec = res[("doc149", "doc150")][1] < res[("doc99", "doc149")][1]
    w("[H-S4] VEREDICTO: %s (p en [5,12]: %s; alpha decrece: %s)" %
      ("PASS" if (cond_p and cond_dec) else "REFUTADA", cond_p, cond_dec))

    all_g = all(g[1] for g in gates)
    w("[GATES] " + ("ALL_PASS" if all_g else "FAIL: " + "; ".join(g[0] for g in gates if not g[1])))
    w("RUN_EXIT=%d" % (0 if all_g else 1))

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    sys.exit(0 if all_g else 1)


if __name__ == "__main__":
    main()
