#!/usr/bin/env python3
# 130b_uniforme.py  (Doc 130b)
# Escalado de las piezas de B_ext a z = 97, 103, 109, 127
# (129a llego a z = 83), intento de mayorante de conteo y
# caza de contraejemplos.
#   Por nivel (z, L): B_ext = Sd (corolario [T] del 129a,
#   via level_sums); EXT-EXT exacto en fracciones por la
#   forma cerrada del 129a (extremes_only); B_ext^ne =
#   B_ext - EXT-EXT; descomposicion de EXT-EXT por omega(n)
#   y mayorante de conteo FULL = sum_{N(L)} 2/phi(n) en
#   flotante (diagnostico [M], precision declarada).
#   PASS por nivel: la suma de buckets omega (flotante)
#   reproduce el EXT-EXT exacto a < 1e-9 relativo;
#   generados == chequeados en cada nivel.
#   COBERTURA (declarada, verificada en la ejecucion):
#   build_level pico ~4,2 GB en z=97 (|N| ~ 3,93 M); el
#   constructor Level110 por si solo agota la memoria de
#   esta celda (~6 GB compartidos) en z=103: OOM dentro de
#   Level110, antes de cualquier almacenamiento propio
#   (sonda sin almacenamiento, z=103 L=9252). Cobertura
#   entregada: z=97, L=8386 y L=10507 exhaustivos. La
#   variante streaming run_level_stream (modos validate/
#   big/127s; no guarda npf por n) quedo VALIDADA EXACTA
#   contra build_level en ambos niveles de z=97 (gen y
#   npos identicos, EXT-EXT rel=0,0, FULL rel~2e-12,
#   pico 3,2 GB); big/127s quedan para una maquina con
#   mas memoria. Sin submuestreo dentro de un nivel; las
#   filas se escriben con flush por nivel.
# Solo stdlib; importa la maquinaria del 129a sin tocarla.
import gc
import importlib.util
import json
import math
import resource
import sys
import time
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "d129a", "129a_descomposicion.py")
d129 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d129)

extremes_only = d129.extremes_only
levels_of = d129.levels_of
lam_of_pf = d129.lam_of_pf
Level110 = d129.Level110
frame_levels = d129.frame_levels
level_sums = d129.level_sums
layer_records = d129.layer_records
lados = d129.lados

OUT = "salida_doc130b_local.txt"
DEFECT_ALERT = 0.15


def run_level(z, L):
    t0 = time.time()
    ctx, tot_ext, npos = extremes_only(z, L)
    qc = ctx["qc"]
    sd = ctx["s"]["Sd"]
    N, npf, phin = ctx["N"], ctx["npf"], ctx["phin"]
    gen = len(N)
    buckets = {}
    full = 0.0
    mneg = 0.0
    checked = 0
    for n in N:
        k = len(npf[n])
        w = 2.0 / phin[n]
        full += w
        if (-1) ** k == 1:
            b = buckets.setdefault(k, [0.0, 0])
            b[0] += w
            b[1] += 1
        else:
            mneg += w
        checked += 1
    ext_f = float(tot_ext)
    bucket_sum = sum(v[0] for v in buckets.values())
    err = abs(bucket_sum - ext_f) / max(1.0, ext_f)
    ok = (err < 1e-9) and (checked == gen)
    row = dict(z=z, L=L, qc=qc, sd=sd, ext=ext_f,
               ne=sd - ext_f, gen=gen, checked=checked,
               npos=npos, nneg=gen - npos, full=full,
               mneg=mneg,
               buckets={str(k): v for k, v in buckets.items()},
               err=err, ok=ok, dt=time.time() - t0)
    del ctx, N, npf, phin
    gc.collect()
    return row


def run_level_stream(z, L):
    """Version streaming de run_level: replica la generacion
    de N(L) de build_level (129a) pareja a pareja, sin
    almacenar npf por n (el pico de memoria que mata a
    build_level en z >= 103: 4,2 GB ya en z=97). Por n
    distinto guarda solo (phi(n), omega(n), lambda(n) >= L)
    en un dict; en el primer encuentro acumula EXT-EXT
    (fraccion exacta), FULL y buckets (flotante).
    Validada contra extremes_only en z=97 (modo validate):
    |N|, npos y EXT-EXT deben coincidir exactamente."""
    t0 = time.time()
    lnz = math.log(z)
    lv = Level110(z, 3, (), L)
    s = level_sums(lv, L, lnz)
    qc, sd = lv.qc, s["Sd"]
    seen = {}
    ext = Fraction(0)
    buckets = {}
    full = 0.0
    mneg = 0.0
    npos = 0
    nneg = 0
    gen_pairs = 0
    for (r, pf, phi, ur, Pi, dif, E, dl, d) in \
            layer_records(lv, L, lnz):
        ld = lados(lv, r)
        for dp, (cls, dpf, dmu, dphi) in ld.items():
            n = r * dp
            gen_pairs += 1
            if n in seen:
                continue
            npf = sorted(list(pf) + list(dpf), reverse=True)
            in_N = lam_of_pf(npf) >= L
            seen[n] = in_N
            if not in_N:
                continue
            k = len(npf)
            fn = phi * dphi
            w = 2.0 / fn
            full += w
            if (-1) ** k == 1:
                ext += Fraction(2, fn)
                b = buckets.setdefault(k, [0.0, 0])
                b[0] += w
                b[1] += 1
                npos += 1
            else:
                mneg += w
                nneg += 1
    gen = npos + nneg
    ext_f = float(ext)
    bucket_sum = sum(v[0] for v in buckets.values())
    err = abs(bucket_sum - ext_f) / max(1.0, ext_f)
    ok = (err < 1e-9)
    row = dict(z=z, L=L, qc=qc, sd=sd, ext=ext_f,
               ne=sd - ext_f, gen=gen, checked=gen,
               npos=npos, nneg=nneg, full=full, mneg=mneg,
               buckets={str(k): v for k, v in buckets.items()},
               err=err, ok=ok, dt=time.time() - t0,
               via="stream", gen_pairs=gen_pairs,
               maxrss_mb=resource.getrusage(
                   resource.RUSAGE_SELF).ru_maxrss / 1024.0)
    del seen
    gc.collect()
    return row


def emit(row, fh):
    flag = "  <<< DEFECTO > 0.15" \
        if row["sd"] / row["qc"] > DEFECT_ALERT else ""
    line = ("  z=%d L=%d: |N| gen=%d cheq=%d | mu+1=%d "
            "mu-1=%d | EXT-EXT/Qc=%.4f ne/Qc=%.4f "
            "defecto/Qc=%.4f | FULL/Qc=%.4f | err=%.1e "
            "| %.1f s => %s%s"
            % (row["z"], row["L"], row["gen"], row["checked"],
               row["npos"], row["nneg"], row["ext"] / row["qc"],
               row["ne"] / row["qc"], row["sd"] / row["qc"],
               row["full"] / row["qc"], row["err"], row["dt"],
               "PASS" if row["ok"] else "FAIL", flag))
    print(line, flush=True)
    fh.write(line + "\n")
    fh.write("ROWJSON " + json.dumps(row) + "\n")
    fh.flush()


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "main"
    plan = []
    if mode == "main":
        lv97 = levels_of(97)
        plan = [(97, lv97[0]), (97, lv97[-1]),
                (103, levels_of(103)[0]),
                (109, levels_of(109)[0])]
        fh = open(OUT, "w")
        fh.write("== DOC 130b: escalado de piezas de B_ext "
                 "(z = 97..127) ==\n")
        fh.write("cobertura: z=97 niveles L=%s y L=%s (de %s); "
                 "z=103 L menor; z=109 L menor; z=127 en "
                 "corrida separada\n"
                 % (lv97[0], lv97[-1], lv97))
        fh.flush()
    elif mode == "rest":
        # Recuperacion: niveles (103, L menor) y (109, L
        # menor) tras una interrupcion de la corrida "main"
        # (los dos niveles de z=97 ya estan en el archivo).
        plan = [(103, levels_of(103)[0]),
                (109, levels_of(109)[0])]
        fh = open(OUT, "a")
    elif mode == "validate":
        # Puerta de validacion del streaming contra las
        # filas exactas (build_level) ya guardadas en OUT.
        refs = {}
        with open(OUT) as fh:
            for line in fh:
                if line.startswith("ROWJSON "):
                    rj = json.loads(line[8:])
                    refs[(rj["z"], rj["L"])] = rj
        okv = True
        for key in sorted(refs):
            row = run_level_stream(*key)
            ref = refs[key]
            same = (row["gen"] == ref["gen"]
                    and row["npos"] == ref["npos"]
                    and abs(row["ext"] - ref["ext"])
                    / ref["ext"] < 1e-12
                    and abs(row["full"] - ref["full"])
                    / ref["full"] < 1e-9)
            okv &= same
            print("  validate z=%d L=%d: gen %d vs %d | "
                  "npos %d vs %d | ext rel=%.1e | full "
                  "rel=%.1e | maxrss=%.0f MB => %s"
                  % (key[0], key[1], row["gen"], ref["gen"],
                     row["npos"], ref["npos"],
                     abs(row["ext"] - ref["ext"]) / ref["ext"],
                     abs(row["full"] - ref["full"])
                     / ref["full"], row["maxrss_mb"],
                     "PASS" if same else "FAIL"), flush=True)
        print("VALIDATE %s" % ("PASS" if okv else "FAIL"))
        return 0 if okv else 1
    elif mode == "big":
        plan = [(103, levels_of(103)[0]),
                (109, levels_of(109)[0])]
        fh = open(OUT, "a")
        ok = True
        for (z, L) in plan:
            row = run_level_stream(z, L)
            ok &= row["ok"]
            emit(row, fh)
        fh.write("FIN modo=big %s\n"
                 % ("PASS" if ok else "FAIL"))
        fh.close()
        print("FIN modo=big %s" % ("PASS" if ok else "FAIL"))
        return 0 if ok else 1
    elif mode == "127s":
        fh = open(OUT, "a")
        row = run_level_stream(127, levels_of(127)[0])
        emit(row, fh)
        fh.write("FIN modo=127s %s\n"
                 % ("PASS" if row["ok"] else "FAIL"))
        fh.close()
        print("FIN modo=127s %s"
              % ("PASS" if row["ok"] else "FAIL"))
        return 0 if row["ok"] else 1
    elif mode == "127":
        plan = [(127, levels_of(127)[0])]
        fh = open(OUT, "a")
    else:
        print("modo desconocido")
        return 1
    ok = True
    for (z, L) in plan:
        row = run_level(z, L)
        ok &= row["ok"]
        emit(row, fh)
    fh.write("FIN modo=%s %s\n"
             % (mode, "PASS" if ok else "FAIL"))
    fh.close()
    print("FIN modo=%s %s" % (mode, "PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
