#!/usr/bin/env python3
"""Doc 149 — malla de niveles: signo exacto de E♭ (LOC♭) con maquinaria propia.

Malla declarada:
- z ∈ {43, 53, 61, 71, 79, 89} × u ∈ {2.25, 2.5, 2.75, 3.0, 3.25, 3.5,
  3.75, 4.0, 4.5}, L = ⌊z^u⌋;
- z = 97 × u ∈ {2.25, 2.5, 2.75};
- niveles nombrados: (53,11380), (61,11570), (71,49784), (89,89^4),
  (97,97^4), (71,⌊71^4.5⌋).
Generados = todos los niveles de la malla. Chequeados para (LOC♭) =
los de capa compuesta no vacía (los de capa prima ya son [T] por (T3)
del informe 1 + la reducción del informe 2; los de capa vacía dan
E♭ = 0 trivial). Todo E♭ se calcula en fracciones exactas (vía J).
Salida: salida_doc149_malla.txt
"""
import importlib.util
import sys
import time
from collections import Counter

spec = importlib.util.spec_from_file_location(
    "maq149", "/home/hatch/workspace/goldbach/149_maquinaria.py")
maq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(maq)

out = []
def P(s=""):
    out.append(s)
    print(s, flush=True)

niveles = []
for z in (43, 53, 61, 71, 79, 89):
    for u in (2.25, 2.5, 2.75, 3.0, 3.25, 3.5, 3.75, 4.0, 4.5):
        niveles.append((z, int(z ** u), f"u={u}"))
for u in (2.25, 2.5, 2.75):
    niveles.append((97, int(97 ** u), f"u={u}"))
niveles += [(53, 11380, "nombrado"), (61, 11570, "nombrado"),
            (71, 49784, "nombrado"), (89, 89 ** 4, "nombrado z^4"),
            (97, 97 ** 4, "nombrado z^4"), (71, int(71 ** 4.5), "nombrado")]

P("== Doc 149: malla (LOC♭) — signo exacto de E♭ ==")
P(f"niveles generados: {len(niveles)}")
P()
P(f"{'z':>4} {'L':>12} {'etq':>12} {'|Pc|':>4} {'cand':>7} {'|C|':>5} "
  f"{'ω(C)':>22} {'tipo':>9} {'E♭':>12} {'signo':>5}")
res = {"vacia": 0, "prima": 0, "compuesta": 0}
fallos = []
t0 = time.time()
for (z, L, etq) in niveles:
    niv = maq.Nivel(z, L)
    Ef, J = niv.e_flat_via_J()
    om = Counter(int(niv.pop[m]) for m in niv.C_masks)
    om_s = ",".join(f"{w}:{c}" for w, c in sorted(om.items())) or "-"
    if not niv.C_masks:
        tipo = "vacia"
    elif all(niv.pop[m] == 1 for m in niv.C_masks):
        tipo = "prima"
    else:
        tipo = "compuesta"
    res[tipo] += 1
    signo = "+" if Ef > 0 else ("0" if Ef == 0 else "−")
    if tipo == "compuesta" and Ef > 0:
        fallos.append((z, L, Ef))
    P(f"{z:>4} {L:>12} {etq:>12} {niv.k:>4} {niv.generados:>7} "
      f"{len(niv.C_masks):>5} {om_s:>22} {tipo:>9} {float(Ef):>12.4e} "
      f"{signo:>5}")
P()
P(f"generados = {len(niveles)}; por tipo: {res}")
P(f"chequeados (LOC♭), capa compuesta: {res['compuesta']}; "
  f"E♭ > 0 entre ellos: {len(fallos)}")
for f in fallos:
    P(f"  CONTRAEJEMPLO: {f}")
P(f"controles de capa prima con E♭ > 0: "
  f"(ninguno esperable; ver tabla)")
P(f"tiempo total: {time.time() - t0:.0f} s")

with open("/home/hatch/workspace/goldbach/salida_doc149_malla.txt",
          "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
