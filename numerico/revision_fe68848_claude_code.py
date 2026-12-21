# Procedencia: Claude Code (Opus 5.5), 2026-12-21. Revisión del commit fe68848 de Lumina/Codex
# (rama codex/goldbach-reducciones-2026-12-20). Código propio; no ejecuta ni importa scripts de Codex.
# Uso: uv run --system-certs --no-project --with mpmath python -I revision_fe68848_claude_code.py
# Parte 1 [E]: fórmula de dígitos (Kronecker) y ejemplo N = 20 de la matriz de momentos.
# Parte 2 [E]: normalización G/M (pre-registro en el encabezado de esa parte).
import math
from fractions import Fraction as Fr
from mpmath import mp, zeta, pi, log
X = 10**6
s = bytearray([1]) * (X + 1); s[0] = s[1] = 0
for i in range(2, int(X**0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, X + 1, i)))
def r(N): return sum(1 for p in range(2, N//2 + 1) if s[p] and s[N - p])
reg = {4:1,6:1,8:1,10:2,12:1,20:2,26:3,42:4,100:6,1000:28,10000:127,68072:460,100000:810,1000000:5402}
print("r(N) directo = registro de Codex:", all(r(N) == v for N, v in reg.items()))
# Kronecker: dígito de A_X^2 en base B (propio, X = 3000)
Xk = 3000; B = 1 << 13; assert B > 2 * Xk
A = sum(B**m for m in range(2, Xk + 1) if s[m])
sq = A * A
ok = all(math.ceil(((sq >> (13 * N)) & (B - 1)) / 2) == r(N) for N in range(4, Xk + 1, 2))
print("fórmula de dígitos = recuento directo para todo N par ≤ 3000:", ok)
# Matriz de momentos, N = 20
N = 20; P = [p for p in range(2, int((N - 2)**0.5) + 1) if s[p]]
D = lambda n: sum(1 for p in P if p*p <= n and n % p == 0)
d = [D(n) + D(N - n) for n in range(2, N - 1)]
m = [sum(x**j for x in d) for j in range(4)]
K1 = [[m[0]-m[1], m[1]-m[2]], [m[1]-m[2], m[2]-m[3]]]
Q1 = Fr(K1[0][0]) + Fr(K1[0][1])**2 / Fr(-K1[1][1])
print("N=20: momentos", m, "K1", K1, "Q1", Q1, "G(20) ordenado", 2 * r(20))
mp.dps = 30
S = 1 - 4*log(2) + pi**2/6 + 2*pi**2/3*log(2) - 3*zeta(3) - pi**4/120
print("S* (forma cerrada de Fase.md) =", mp.nstr(S, 12), "(cota de Codex: < 0.01519109)")
print("2(A+S−D) con sus cotas:", 2*(Fr('0.24007781') + Fr('0.01519109') - Fr('0.08531965')), "→ 4 − eso =", 4 - 2*(Fr('0.24007781') + Fr('0.01519109') - Fr('0.08531965')))

print('--- Parte 2 ---')
# M = N·S(N)/3, S(N) = 2C2·Π_{p|N, p>2}(p−1)/(p−2), predigo G/M ∈ [0.85, 1.15] para los tres N.
# Sin casos degenerados (N par ≥ 4). Si falla, mi lectura "Hardy–Littlewood ⇒ G/M → 1" está mal.
import math
X2 = 4_000_000
s = bytearray([1]) * (X2 + 1); s[0] = s[1] = 0
for i in range(2, int(X2**0.5) + 1):
    if s[i]: s[i*i::i] = bytearray(len(range(i*i, X2 + 1, i)))
C2 = 0.6601618158468696
def S(N):
    v, m, p = 2*C2, N, 3
    while m % 2 == 0: m //= 2
    while p * p <= m:
        if m % p == 0:
            v *= (p - 1) / (p - 2)
            while m % p == 0: m //= p
        p += 2
    if m > 2: v *= (m - 1) / (m - 2)
    return v
for N in (1_000_000, 999_998, 2_310_000, 4_000_000):
    G = sum(math.log(n) * math.log(N - n) for n in range(N // 3 + 1, (2 * N + 2) // 3) if s[n] and s[N - n])
    print(N, "G/M =", round(G / (N * S(N) / 3), 4))
