# Procedencia: Claude Code (claude-opus-5-5), 2026-12-18.
# Comprueba la Prop. Q2.1 de notas/2026-12-18_CLAUDE_Q2_por_que_Fq_t_si_y_Z_no.md:
#   para m > 1 que no es cuadrado, (1 + lambda(m)) * A(m) = 0, con A(m) = sum_{e | m, e < sqrt(m)} lambda(e).
# Comprueba tambien los valores de A en primos, semiprimos y en p1 p2 p3 libres de cuadrados.
# Evidencia numerica de una identidad ya demostrada; no es una prueba.
import sys
from math import isqrt


def main(M):
    # Omega(n) con una criba de menor factor primo.
    spf = list(range(M + 1))
    for i in range(2, isqrt(M) + 1):
        if spf[i] == i:
            for j in range(i * i, M + 1, i):
                if spf[j] == j:
                    spf[j] = i
    Omega = [0] * (M + 1)
    for n in range(2, M + 1):
        Omega[n] = Omega[n // spf[n]] + 1
    lam = [0] + [(-1) ** Omega[n] for n in range(1, M + 1)]
    # A(m) = suma de lambda(e) sobre divisores e < sqrt(m).
    A = [0] * (M + 1)
    for e in range(1, isqrt(M) + 1):
        for m in range(e * e + e, M + 1, e):  # m = e*k con k > e, es decir e < sqrt(m)
            A[m] += lam[e]
    fallos = 0
    casos = 0
    tipos = {}
    for m in range(2, M + 1):
        r = isqrt(m)
        if r * r == m:
            continue
        casos += 1
        if (1 + lam[m]) * A[m] != 0:
            fallos += 1
        # Factorizacion para clasificar los casos libres de cuadrados.
        fs = []
        n = m
        while n > 1:
            p = spf[n]
            fs.append(p)
            n //= p
        if len(set(fs)) == len(fs) and len(fs) <= 3:
            k = len(fs)
            if k == 3:
                p1, p2, p3 = sorted(fs)
                esperado = -2 if p3 < p1 * p2 else 0
            elif k == 2:
                esperado = 0
            else:
                esperado = 1
            clave = (k, A[m] == esperado)
            tipos[clave] = tipos.get(clave, 0) + 1
    print("M =", M, "| no cuadrados comprobados:", casos, "| fallos de (1+lambda)A = 0:", fallos)
    for k in (1, 2, 3):
        ok = tipos.get((k, True), 0)
        mal = tipos.get((k, False), 0)
        print("  libres de cuadrados con", k, "factores: valor de A como se predijo en", ok, "| distinto en", mal)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 300000)
