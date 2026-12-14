# -*- coding: utf-8 -*-
"""
Reproducción independiente del certificado del lado derecho de T2 de LUMINA (d0c6d8a).
Agente: Claude Code (claude-opus-5-5), 2026-12-14.
Origen: port literal a Python del verificador `rhs_t2.cjs` de LUMINA IA, en
  matematicas/loc_paridad_2026-12-12/LI_T2_RHS_certificado.md (commit d0c6d8a, rama revision/loc-efectivo-2026-12-10).
  El método, las cotas dirigidas y las constantes son de LUMINA; aquí solo se traduce y se ejecuta en otra plataforma
  (en esta máquina no hay Node.js).
Método: aritmética entera exacta (int de Python). Todas las divisiones son de enteros no negativos, así que // coincide
  con la división BigInt de JS (truncamiento hacia cero); los techos de JS (Math.ceil) se escriben como -(-a // b).
Estado: [T] dadas las identidades de masas del modelo de la nota de LUMINA (ω_λ(u) = −ρ(u−1)/u, comprobada aparte) y las
  hipótesis de T2 (EH(3/4) y H_λ(s)). No hay experimento empírico. No se demuestra Goldbach.
Uso: uv run --system-certs --no-project python -I rhs_t2_port_claude_code.py resultados/certificado_T2_exacto_claude_code.json [salida.txt]
"""
import json, sys
J = json.load(open(sys.argv[1], encoding="utf-8"))
S = 10**19; K = 40000; KB = 40000
L = 5614263947905326314; U = 5615452638565477783
cd = lambda a, b: (a + b - 1) // b
assert all(x >= 0 for x in (S, L, U))
eg = [S * S // U, cd(S * S, L)]
X = [None] * (7 * K + 2); Y = [None] * (7 * K + 2); Z = [None] * (7 * K + 2); Q = [None] * (7 * K + 2)
ri = [None] * (8 * K + 2); rs = [None] * (8 * K + 2)
for i in range(K + 1): ri[i] = rs[i] = S
for i in range(K, 8 * K):
    ri[i + 1] = ri[i] - cd(rs[i - K], i)
    if ri[i + 1] < 0: ri[i + 1] = 0
    rs[i + 1] = rs[i] - ri[i - K + 1] // (i + 1)
for i in range(K, 3 * K + 1): X[i] = 2 * eg[0]; Y[i] = 2 * eg[1]
for i in range(K, 2 * K + 1): Z[i] = Q[i] = 0
for i in range(2 * K, 7 * K):
    j = i - K
    Z[i + 1] = Z[i] + X[j] // (j + 1)
    Q[i + 1] = Q[i] + cd(Y[j + 1], j)
    if i >= 3 * K:
        X[i + 1] = X[i] + Z[j] // (j + 1); Y[i + 1] = Y[i] + cd(Q[j + 1], j)
cuts = [675, 780, 900, 1020, 1140, 1260, 1410, 1580, 1800, 2010, 2210, 2280, 2340, 2400]
def row(m):
    wl = wu = S; a = b = 0
    for t in m:
        x = cuts[t + 1] - cuts[t]; y = cuts[t]; l0 = u0 = 0
        for j in range(1, 21):
            num = S * x**j; den = j * y**j
            if j % 2: l0 += num // den; u0 += cd(num, den)
            else:
                l0 -= cd(num, den)
                if j != 20: u0 -= num // den
        assert l0 >= 0 and u0 >= 0
        wl = wl * l0 // S; wu = cd(wu * u0, S); a += cuts[t]; b += cuts[t + 1]
    fact = 1
    for i in range(len(m)):
        r = 1 + sum(1 for j in range(i) if m[j] == m[i]); fact *= r
    wl //= fact; wu = cd(wu, fact)
    Sl = wl * L // U; Su = cd(wu * U, L)
    v0, v1 = 5325 - b, 5325 - a
    rhoL = ri[-(-(v1 * K) // 675)]; rhoU = rs[(v0 * K) // 675]
    tl = wl * eg[0] // S * rhoL // S * 675 // (6000 - a)
    tu = cd(cd(cd(wu * eg[1], S) * rhoU, S) * 675, 6000 - b)
    T = [tl, tu] if len(m) % 2 else [-tu, -tl]
    i = ((4500 - b) * K) // 675; j = -(-((4500 - b) * K) // 675)
    assert 4500 - b > 0
    f = KB * Z[i] // j; F = cd(KB * Y[j], i)
    return dict(Sl=Sl, Su=Su, T=T, f=f, F=F)
data = [row(m) for m in [[]] + J["monomios"]]
c0 = cb = 0; D = int(J["denominador"])
for rw in J["filas"]:
    e = -int(rw["numerador"]); d = data[rw["fila"] % 32]; assert e >= 0
    if rw["fila"] < 64:
        t = d["T"][1] if rw["fila"] < 32 else -d["T"][0]
        c0 -= cd(e * t, D) if t >= 0 else -((e * (-t)) // D)
        cb += cd(e * d["Su"], D)
    elif rw["fila"] < 96:
        low = d["f"] * d["Sl"] // S * 999 // 1000; c0 += e * low // D
    else:
        up = cd(cd(d["F"] * d["Su"], S) * 1001, 1000); c0 -= cd(e * up, D)
OUT = open(sys.argv[2], "w", encoding="utf-8") if len(sys.argv) > 2 else None
def say(s):
    print(s)
    if OUT: OUT.write(s + "\n")
say(f"C0 (x 10^-19) = {c0}"); say(f"Cbeta (x 10^-19) = {cb}")
assert c0 == 576828693488126750 and cb == 10282690199358896194, "no coincide con LUMINA (d0c6d8a)"
say("coincide con LUMINA (d0c6d8a): C0 = 0,0576828693488126750; Cbeta = 1,0282690199358896194")
assert 10000 * c0 > 560 * cb
say(f"umbral 0,0560 certificado (10000·C0 > 560·Cbeta); cero de C0 − Cbeta·s en s = {c0 / cb:.6f}")
if OUT: OUT.close()
