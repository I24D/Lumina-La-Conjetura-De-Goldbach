#!/usr/bin/env python3
# 129b_caza_completa.py  (Doc 129b, seccion 6)
# Re-ejecucion COMPLETA y sin submuestreo de la caza KC del
# doc 128b: el script original reducia la lista de control
# de cada nivel con ctl[::len(ctl)//40 + 1] ANTES de
# calcular Rem (2242 instancias chequeadas de ~26995
# generadas no degeneradas, segun la auditoria 128c).
# Aqui se calcula Rem exacto para el 100% de los candidatos
# generados en AMBAS regiones (objetivo y control), con los
# filtros de generacion del KC copiados filtro a filtro y
# la funcion rem_exact del propio script 128b, sin tocarla.
# Reporta por region: generados (tras filtros de rebanada y
# visibilidad), no degenerados (|Vhat| >= 2), con Rem,
# E_Rem > 0, omega=3 en Vhat y en Rem, omega max en Rem,
# formas de Rem. Control de fidelidad: la region objetivo
# debe reproducir las cifras del 128b (3210 instancias,
# 887 con Rem).
# Solo stdlib. Ejecutar con cwd = ~/workspace/goldbach.
import importlib.util
import sys
import time
from fractions import Fraction


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


b128 = load("b128", "128b_erem_sign.py")
frame_levels = b128.frame_levels
allowed_primes = b128.allowed_primes
in_Vplus = b128.in_Vplus
sqfree_in_window = b128.sqfree_in_window
rem_exact = b128.rem_exact


class Stats:
    def __init__(self):
        self.gen = 0          # candidatos generados (filtros KC)
        self.nodeg = 0        # instancias no degeneradas
        self.con_rem = 0
        self.pos = 0          # E_Rem > 0
        self.w3_vhat = 0      # omega=3 en la fibra Vhat
        self.w3_rem = 0       # omega=3 en Rem
        self.maxw_rem = 0
        self.worst = Fraction(0)
        self.shapes = {}
        self.examples = []

    def add(self, vhat, rem, erem, ctx):
        if len(vhat) < 2:
            return            # degenerada: generada, no instancia
        self.nodeg += 1
        for (dp, dpf) in vhat:
            if len(dpf) == 3:
                self.w3_vhat += 1
        if rem:
            self.con_rem += 1
        for (dp, dpf) in rem:
            if len(dpf) == 3:
                self.w3_rem += 1
            self.maxw_rem = max(self.maxw_rem, len(dpf))
            self.shapes[dp] = self.shapes.get(dp, 0) + 1
        if erem > self.worst:
            self.worst = erem
        if erem > 0:
            self.pos += 1
            self.examples.append(ctx + (erem, rem))


def main():
    t0 = time.time()
    tot_t, tot_c = Stats(), Stats()
    for z in (127, 131, 137, 139, 149, 151):
        tz = time.time()
        allow = allowed_primes(z, 3, ())
        levels = sorted(set(frame_levels(
            z, z ** 5, int(z ** (10.0 / 3.0)))))
        st, sc = Stats(), Stats()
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
            # SIN submuestreo: se procesan TODOS los candidatos.
            for (lst, s) in ((tgt, st), (ctl, sc)):
                for (r, pf) in lst:
                    s.gen += 1
                    vhat, rem, erem = rem_exact(r, pf, L, allow)
                    s.add(vhat, rem, erem, (z, L, r))
        for (s, tot) in ((st, tot_t), (sc, tot_c)):
            tot.gen += s.gen
            tot.nodeg += s.nodeg
            tot.con_rem += s.con_rem
            tot.pos += s.pos
            tot.w3_vhat += s.w3_vhat
            tot.w3_rem += s.w3_rem
            tot.maxw_rem = max(tot.maxw_rem, s.maxw_rem)
            tot.worst = max(tot.worst, s.worst)
            for (k, v) in s.shapes.items():
                tot.shapes[k] = tot.shapes.get(k, 0) + v
            tot.examples += s.examples
        print("z=%d (%d niveles): OBJETIVO generadas %d,"
              " chequeadas(no deg) %d (%d con Rem) | CONTROL"
              " generadas %d, chequeadas(no deg) %d (%d con"
              " Rem) | E_Rem>0: obj %d, ctl %d | omega=3 en"
              " Vhat: obj %d, ctl %d | en Rem: %d | max omega"
              " Rem: %d | %.1f s"
              % (z, len(levels), st.gen, st.nodeg, st.con_rem,
                 sc.gen, sc.nodeg, sc.con_rem, st.pos, sc.pos,
                 st.w3_vhat, sc.w3_vhat,
                 st.w3_rem + sc.w3_rem,
                 max(st.maxw_rem, sc.maxw_rem),
                 time.time() - tz))
        sys.stdout.flush()
    print("TOTALES: OBJETIVO generadas %d, chequeadas %d"
          " (%d con Rem) | CONTROL generadas %d, chequeadas"
          " %d (%d con Rem)"
          % (tot_t.gen, tot_t.nodeg, tot_t.con_rem,
             tot_c.gen, tot_c.nodeg, tot_c.con_rem))
    print("E_Rem>0: objetivo %d, control %d | omega=3 en"
          " Vhat: obj %d, ctl %d | omega=3 en Rem: %d | max"
          " omega Rem: %d | peor E_Rem: %s"
          % (tot_t.pos, tot_c.pos, tot_t.w3_vhat,
             tot_c.w3_vhat, tot_t.w3_rem + tot_c.w3_rem,
             max(tot_t.maxw_rem, tot_c.maxw_rem),
             max(tot_t.worst, tot_c.worst)))
    print("Formas Rem objetivo: %s"
          % dict(sorted(tot_t.shapes.items())))
    print("Formas Rem control: %s"
          % dict(sorted(tot_c.shapes.items())))
    for e in (tot_t.examples + tot_c.examples)[:5]:
        print("  E_Rem>0 !! z=%d L=%d r=%d E_Rem=%s Rem=%s" % e)
    ok = True
    fid = (tot_t.nodeg == 3210 and tot_t.con_rem == 887)
    print("Control de fidelidad (objetivo = cifras 128b"
          " 3210/887): %s" % ("OK" if fid else "DISCREPANCIA"))
    ok &= fid
    ok &= tot_t.pos == 0 and tot_c.pos == 0
    ok &= (tot_t.w3_rem + tot_c.w3_rem) == 0
    print("Tiempo total: %.1f s" % (time.time() - t0))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
