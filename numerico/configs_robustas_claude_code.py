# -*- coding: utf-8 -*-
"""
Versión robusta de configs_lisas: agranda cada región cubierta en 0,003 y lista lo que sigue sin cubrir.
Agente: Claude Code (claude-opus-5-5), 2026-12-14.
Método: importa configs_lisas_claude_code.py (ruta como argumento) y repite la enumeración con margen.
Estado: [N] obstáculo de un método.
Fuentes: igual que configs_lisas_claude_code.py.
No se demuestra Goldbach. Parte de la sección 8 de investigacion-paridad-kappa-minorante-claude-code.md.
Uso: uv run --system-certs --no-project python -I configs_robustas_claude_code.py configs_lisas_claude_code.py
"""
# Igual que configs_lisas.py pero agrandando cada region cubierta en D (unidades 1/1000):
# lo que sigue sin cubrir es la familia robusta (no artefacto de igualdades en el borde).
import importlib.util, sys
from itertools import combinations
spec = importlib.util.spec_from_file_location("cl", sys.argv[1]); cl = importlib.util.module_from_spec(spec)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(cl)
U, c, D = cl.U, cl.c, 3
def unc(cfg, t):
    for k in range(1, len(cfg)):
        for sub in combinations(cfg, k):
            S = sum(sub); n = min(S, U - S)
            if 0 < n < U - c - t + D or t - D < n < U - c + D: return False
    if any(a + b >= 3 * c / 2 - D for a, b in combinations(cfg, 2)): return False
    if any(a > c - D for a in cfg): return False
    return True
for t in [254, 311, 320, 329]:
    minp = U - c - t
    bad = [cfg for cfg in cl.parts(U, minp, 8, minp) if len(cfg) >= 2 and unc(cfg, t)]
    by = {}
    for cfg in bad: by.setdefault(len(cfg), []).append(cfg)
    print(f"t = {t/U}: {len(bad)} configuraciones robustas sin cubrir (margen {D/U})")
    for L in sorted(by):
        cf = by[L]
        rng = [(min(x[i] for x in cf) / U, max(x[i] for x in cf) / U) for i in range(L)]
        print(f"   {L} factores: {len(cf)}; partes ordenadas en " + ", ".join(f"[{a:.3f},{b:.3f}]" for a, b in rng))
