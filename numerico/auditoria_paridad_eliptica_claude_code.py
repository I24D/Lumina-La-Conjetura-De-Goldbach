# Procedencia: Claude Code (Opus 5.5), 2026-12-21. Auditoría de «Hipótesis Puente II — Paridad elíptica» (LUMINA).
# Código propio, biblioteca estándar. Partes: (S7) identidad Σ_m a_ℓ(m) = −ℓ(2/ℓ); (S8) conteos de N = 10⁵ y 10⁶.
# Predicción (antes de ejecutar): S7 se cumple; los conteos de S8 se reproducen si «excepción» = n o 1+1728An no libres de cuadrados.
import sys
def criba(M):
    s = bytearray([1]) * (M + 1); s[0] = s[1] = 0
    for i in range(2, int(M**0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(range(i*i, M + 1, i)))
    return s
def leg(a, l):
    a %= l
    return 0 if a == 0 else (1 if pow(a, (l - 1) // 2, l) == 1 else -1)
def a_l(m, l):   # a_ℓ = −Σ_x χ(x²(4x+1) − 4m(36x+1)), ecuación tras completar el cuadrado
    return -sum(leg(x*x*(4*x + 1) - 4*m*(36*x + 1), l) for x in range(l))
P = criba(400)
primos = [l for l in range(5, 200) if P[l]]
ok7 = all(sum(a_l(m, l) for m in range(l)) == -l * leg(2, l) for l in primos)
print(f"S7: Σ_m a_ℓ(m) = −ℓ(2/ℓ) para los {len(primos)} primos 5 ≤ ℓ < 200: {ok7}")
# comprobación directa de a_ℓ por conteo de puntos en la ecuación original (ℓ pequeños)
def a_l_directo(m, l):
    cnt = 1
    for x in range(l):
        for y in range(l):
            if (y*y + x*y - x**3 + 36*m*x + m) % l == 0: cnt += 1
    return l + 1 - cnt
print("S7: fórmula de a_ℓ = conteo directo (ℓ ≤ 31, todos los m):",
      all(a_l(m, l) == a_l_directo(m, l) for l in (5, 7, 11, 13, 17, 19, 23, 29, 31) for m in range(l)))
def conteos(N, As):
    sp = criba(N)
    comp = [N - p for p in range(2, N) if sp[p] and all((N - p) % q for q in (2, 3, 5, 7, 11))]
    cs = set(comp)
    lib_n = {n for n in comp if all(n % (q*q) for q in range(2, int(n**0.5) + 1) if sp[q])}
    malos = {}
    for A in As:
        tmax = 1 + 1728 * A * N; Q = int(tmax**0.5) + 1; spQ = criba(Q); m = set()
        for q in range(5, Q + 1):
            if not spQ[q] or (1728 * A) % q == 0: continue
            q2 = q * q; r = (-pow(1728 * A, -1, q2)) % q2
            for n in range(r, N, q2):
                if n in cs: m.add(n)
        malos[A] = m | (cs - lib_n)
    return comp, malos
for N, ref in ((100000, (3605, 357, 113, 77, 3349)),):
    comp, malos = conteos(N, (1, 35, 385))
    buenos = len(comp) - len(malos[35] | malos[385])
    print(f"S8 N={N}: complementos {len(comp)}, excepciones A=1/35/385: {len(malos[1])}/{len(malos[35])}/{len(malos[385])}, "
          f"buenos para 35 y 385: {buenos}   (LUMINA: {ref})")
# Lectura alternativa (añadida tras ver la salida): «excepción A» = solo 1+1728An no libre de cuadrados.
for N in (100000,):
    comp, malos = conteos(N, (1, 35, 385))
    sp = criba(N); nsf = {n for n in comp if any(n % (q*q) == 0 for q in range(2, int(n**0.5) + 1) if sp[q])}
    # malos[A] = (t no libre) ∪ (n no libre); se reconstruye «solo t» recalculando sin la unión
    solo_t = {}
    for A in (1, 35, 385):
        tmax = 1 + 1728 * A * N; Q = int(tmax**0.5) + 1; spQ = criba(Q); cs = set(comp); m = set()
        for q in range(5, Q + 1):
            if not spQ[q] or (1728 * A) % q == 0: continue
            q2 = q * q; r = (-pow(1728 * A, -1, q2)) % q2
            for n in range(r, N, q2):
                if n in cs: m.add(n)
        solo_t[A] = len(m)
    print(f"S8 N={N}: solo t no libre, A=1/35/385: {solo_t[1]}/{solo_t[35]}/{solo_t[385]}; n no libres: {len(nsf)}")
