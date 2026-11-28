#!/usr/bin/env python3
# contraste_pnear_cc.py
# Contraste independiente (maquinaria PROPIA de la serie: docs
# 110/120a/123b, la misma que importan 128a y 129a) de DOS
# afirmaciones del informe de Claude Code sobre (P-NEAR).
# No se usa codigo de Claude Code.
#   Checo 1: z=53, L=1756 (nivel unico, capa COMPLETA):
#            B_ext = sum_capa delta/phi contra Q_c; afirmacion:
#            0.2656, cargado por r=5 y r=7.
#   Checo 2: teorema de fibras en una instancia: p0 primo de capa,
#            q1 en Q(p0); toda la fibra q1*d'' cae en Near(p0) y su
#            parte mu=+1 suma el termino PA cerrado (fracciones).
import importlib.util
import math
from fractions import Fraction

spec = importlib.util.spec_from_file_location(
    "d123b", "123b_outmass.py")
d123 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d123)
spec120 = importlib.util.spec_from_file_location(
    "d120a", "120a_banda_delta_hi.py")
d120 = importlib.util.module_from_spec(spec120)
spec120.loader.exec_module(d120)

Level110 = d123.Level110
layer_records = d123.layer_records
level_sums = d123.level_sums
lados = d120.lados
in_Vhat = d120.in_Vhat

ok_all = True

# ------------------------------------------------------------------
# Checo 1: marco completo, un nivel: z=53, L=1756
# ------------------------------------------------------------------
z, L = 53, 1756
assert 53 ** 5 // 238099 == L, "L no es floor(53^5/238099)"
lnz = math.log(z)
u_L = math.log(L) / lnz
lv = Level110(z, 3, (), L)
qc = lv.qc
s = level_sums(lv, L, lnz)
Bext = s["Sd"]            # sum_capa delta/phi = B_ext (doc 129 [T])
ratio = Bext / qc
print("CHECO 1  z=%d L=%d  u_L=%.4f  Q_c=%.6f" % (z, L, u_L, qc))
print("  capa completa: %d conductores (sin seleccion de niveles)"
      % len(s["recs"]))
print("  sum delta/phi = %.6f | sum (M-P)/phi = %.6f | "
      "identidad Snet=Sd-SEr: err %.2e"
      % (Bext, s["Snet"], s["e_split"]))
print("  B_ext/Q_c = %.4f   (afirmacion CC: 0.2656)" % ratio)
contrib = []
for (r, pf, phi, ur, Pi, dif, E, dl, d) in layer_records(lv, L, lnz):
    contrib.append((dl / phi, r))
contrib.sort(reverse=True)
print("  top-5 aportes delta/phi (sin normalizar / entre Q_c):")
for val, r in contrib[:5]:
    print("    r=%-4d  %.6f  = %.4f Q_c" % (r, val, val / qc))
ok1 = abs(ratio - 0.2656) < 5e-4
print("  => %s" % ("REPRODUCE" if ok1 else "NO REPRODUCE"))
ok_all &= ok1

# ------------------------------------------------------------------
# Checo 2: fibra completa de q1 en Near(p0), instancia exacta
# ------------------------------------------------------------------
p0, q1 = 5, 13
recs = {r: d for (r, pf, phi, ur, Pi, dif, E, dl, d)
        in layer_records(lv, L, lnz)}
assert p0 in recs, "p0 no esta en la capa"
# Q(p0) segun la ventana del 128a/125a: q primo, q^3 >= L, q > p0,
# p0*q < L (primos del marco: < z)
primes = [p for p in range(2, z)
          if all(p % t for t in range(2, int(p ** 0.5) + 1))]
Q = [q for q in primes if q ** 3 >= L and q > p0 and p0 * q < L]
print("CHECO 2  p0=%d (en capa)  Q(p0)=%s  q1=%d" % (p0, Q, q1))
assert q1 in Q
ld = lados(lv, p0)
Vset = lv.Vset
info = {dp: (dpf, dmu, dphi) for (dp, dpf, dmu, dphi) in lv.enum}

def phi_of(pf):
    f = 1
    for p in pf:
        f *= (p - 1)
    return f

# Generar la fibra: d'' libre de cuadrados sobre el universo de la
# serie (primos de lv.allow: impares < z, no | A; con A=3 quedan
# fuera 2 y 3), primos < q1, coprimo con p0, p0*q1*d'' < L
small = [p for p in lv.allow if p < q1 and p != p0]
fibra = []
def rec(i, cur, pf):
    if p0 * q1 * cur >= L:
        return
    if i == len(small):
        fibra.append((cur, pf))
        return
    rec(i + 1, cur, pf)
    rec(i + 1, cur * small[i], pf + [small[i]])
rec(0, 1, [])
gen = len(fibra)
checked = 0
all_near = True
pa_fibra = Fraction(0)     # suma mu=+1 de la fibra, via 1/phi(d')
pa_cerrada = Fraction(0)   # (1/(q1-1)) * sum_{w(d'') impar} 1/phi(d'')
for (dpp, pfpp) in fibra:
    dp = q1 * dpp
    dpf, dmu, dphi = info[dp]
    cls = ld[dp][0]
    near = (cls == "Neither") and (p0 * dp < L)
    inv = (p0 * dp) in Vset
    inhat = (dp * p0 < L) and in_Vhat(dpf, L, p0)
    checked += 1
    if not (near and not inv and not inhat):
        all_near = False
        print("    FALLO fibra: d'=%d clase=%s enV=%s enVhat=%s"
              % (dp, cls, inv, inhat))
    if dmu == 1:
        pa_fibra += Fraction(1, dphi)
    if len(pfpp) % 2 == 1:
        pa_cerrada += Fraction(1, phi_of(pfpp))
pa_cerrada /= (q1 - 1)
print("  fibra q1*d'': generados=%d chequeados=%d" % (gen, checked))
print("  toda la fibra en Near(p0) (Neither, fuera de V y Vhat): %s"
      % all_near)
print("  PA fibra (suma directa mu=+1) = %s = %.6f"
      % (pa_fibra, float(pa_fibra)))
print("  PA cerrada (1/(q1-1))*sum_{w impar} 1/phi(d'') = %s = %.6f"
      % (pa_cerrada, float(pa_cerrada)))
print("  diferencia exacta: %s" % (pa_fibra - pa_cerrada))
# la parte de la fibra dentro de P_near(p0) de decompose2:
Pn = recs[p0]["P_near"]
print("  P_near(p0) total (serie) = %.6f; la fibra aporta %.6f "
      "(%.1f%%)" % (Pn, float(pa_fibra), 100.0 * float(pa_fibra) / Pn))
ok2 = all_near and (pa_fibra == pa_cerrada) and gen == checked
print("  => %s" % ("REPRODUCE" if ok2 else "NO REPRODUCE"))
ok_all &= ok2

print("VEREDICTO GLOBAL: %s" % ("PASS" if ok_all else "FAIL"))
