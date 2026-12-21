# Procedencia: Claude Code (Opus 5.5), 2026-12-21. Comprobación independiente de los Lemas 1 y 2 y del
# ejemplo N = 100000 del análisis de LUMINA sobre las derivadas de Buium. Código propio, biblioteca estándar.
# Predicción (escrita antes de ejecutar): los dos lemas y el ejemplo se cumplen; si alguno falla, se informa.
def delta(n, l): return (n - n**l) // l          # (n − n^l) es divisible por l (Fermat)
def jet(n, l, r):
    out, x = [], n
    for _ in range(r + 1):
        out.append(x % l); x = delta(x, l)
    return tuple(out)
ok1 = all((delta(n + k*l, l) - delta(n, l) - k) % l == 0
          for l in (2, 3, 5, 7, 11) for n in range(0, 60) for k in range(-5, 6))
print("Lema 1 (δ(n+kℓ) ≡ δ(n)+k mod ℓ):", ok1)
for l, r in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1), (7, 2)):
    m = l**(r + 1)
    bien_def = all(jet(n, l, r) == jet(n + t*m, l, r) for n in range(m) for t in (1, 2))
    biyec = len({jet(n, l, r) for n in range(m)}) == m
    print(f"Lema 2  ℓ={l} r={r}: depende solo de n mod ℓ^{r+1}: {bien_def}; biyección con 𝔽_ℓ^{r+1}: {biyec}")
def es_primo(n):
    if n < 2: return False
    d = 2
    while d * d <= n:
        if n % d == 0: return False
        d += 1
    return True
def factoriza(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0: f.append(d); n //= d
        d += 1
    return f + ([n] if n > 1 else [])
N = 100000
for p in (12203, 13103):
    n = N - p
    print(f"p={p} primo={es_primo(p)}  N−p={n} = {factoriza(n)}  mod 4,9,25 = {n % 4},{n % 9},{n % 25}")
print("diferencia:", (N - 12203) - (N - 13103), "; z = N^(9/80) ≈", round(N ** (9 / 80), 3))
