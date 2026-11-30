#!/usr/bin/env python3
# 146_auditoria_lambda.py  (Doc 146)
# Auditoria de lambda pedida por Lumina Chat:
#  T1: lambda NO es multiplicativa: verificar con la
#      definicion efectiva lam_of_pf (129a, doc 113) los
#      valores lambda(3), lambda(6), lambda(15) y la
#      descripcion posicional correcta en todo n <= 500.
#  T2: la descomposicion del doc 145 paso 2,
#      lam(r'p) = max(A, p*D, [j par] p^3*Lam), como
#      identidad pura de lambda: exhaustiva sobre todo r'
#      libre de cuadrados en primos 5<=p<53 y todo primo
#      p no divisor de r' (minC = maxC = p).
# Todo entero exacto; generados = chequeados.
import importlib.util
import sys
from math import gcd

spec = importlib.util.spec_from_file_location(
    "d129", "129a_descomposicion.py")
d129 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d129)
lam_of_pf = d129.lam_of_pf

spec145 = importlib.util.spec_from_file_location(
    "d145", "145_identidad_B.py")
d145 = importlib.util.module_from_spec(spec145)
spec145.loader.exec_module(d145)
lam_decomp = d145.lam_decomp
lam_pred = d145.lam_pred


def pf_of(n):
    """Factores primos distintos de n, decrecientes."""
    pf = []
    m = n
    q = 2
    while q * q <= m:
        if m % q == 0:
            pf.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        pf.append(m)
    return tuple(sorted(pf, reverse=True))


def lam_desc(pf):
    """Descripcion posicional (doc 146 T1): con la lista
    decreciente x_1>...>x_k y P_m = x_1*...*x_m,
    lam = max(n, max_{m impar} x_m^2 * P_m). Ruta de
    calculo independiente: primero todos los P_m."""
    if not pf:
        return 1
    prefs = []
    prod = 1
    for p in pf:
        prod *= p
        prefs.append(prod)
    n = prefs[-1]
    best = n
    for i, p in enumerate(pf):
        if (i + 1) % 2 == 1:
            best = max(best, p * p * prefs[i])
    return best


def main():
    out = open("salida_doc146.txt", "w")

    def log(s=""):
        print(s)
        out.write(s + "\n")
        out.flush()

    # ---------- T1a: los valores de Lumina ----------
    log("== T1a: valores con la definicion efectiva ==")
    for n, claim in ((3, 27), (6, 27), (15, 125)):
        pf = pf_of(n)
        v = lam_of_pf(pf)
        log("lam(%d): pf=%s -> %d | afirmado %d | %s"
            % (n, pf, v, claim, v == claim))
    log("lam(2) = %d, lam(5) = %d (para las predicciones)"
        % (lam_of_pf((2,)), lam_of_pf((5,))))
    log("prediccion multiplicativa estricta: "
        "lam(2)lam(3) = %d (real lam(6) = %d); "
        "lam(3)lam(5) = %d (real lam(15) = %d)"
        % (lam_of_pf((2,)) * lam_of_pf((3,)), lam_of_pf((3, 2)),
           lam_of_pf((3,)) * lam_of_pf((5,)), lam_of_pf((5, 3))))
    log("los valores 54 y 135 de la auditoria son "
        "lam(3)*2 y lam(3)*5 (adjuntar el otro primo "
        "multiplicando solo por el primo): tampoco se "
        "alcanzan: lam(6)=27, lam(15)=125")

    # ---------- T1b: descripcion en n <= 500 ----------
    log("== T1b: descripcion posicional, n <= 500 ==")
    gen = chk = 0
    bad = 0
    cnt_cube = cnt_prod = cnt_mid = 0
    for n in range(1, 501):
        gen += 1
        pf = pf_of(n)
        v1 = lam_of_pf(pf)
        v2 = lam_desc(pf)
        chk += 1
        if v1 != v2:
            bad += 1
            log("  FALLO n=%d pf=%s: efectiva %d, desc %d"
                % (n, pf, v1, v2))
            continue
        if not pf:
            continue
        x1 = pf[0]
        prefs = []
        prod = 1
        for p in pf:
            prod *= p
            prefs.append(prod)
        terms = [(i + 1, pf[i] * pf[i] * prefs[i])
                 for i in range(len(pf)) if (i + 1) % 2 == 1]
        mterm = max(t for (_, t) in terms)
        if v1 == x1 ** 3 and v1 >= n:
            cnt_cube += 1
        elif v1 == n and n > mterm:
            cnt_prod += 1
        else:
            cnt_mid += 1
    log("generados = chequeados = %d | fallos = %d"
        % (chk, bad))
    log("donde se alcanza el max (n>=2): x_1^3 domina: %d | "
        "el producto n domina: %d | posicion impar "
        "intermedia m>=3 necesaria: %d"
        % (cnt_cube, cnt_prod, cnt_mid))

    # ---------- T1c: no multiplicatividad, conteo ----------
    log("== T1c: pares coprimos a<b, ab<=500 ==")
    tot = eq = 0
    for a in range(2, 500):
        for b in range(a + 1, 500):
            if a * b > 500 or gcd(a, b) != 1:
                continue
            tot += 1
            if lam_of_pf(pf_of(a * b)) == \
                    lam_of_pf(pf_of(a)) * lam_of_pf(pf_of(b)):
                eq += 1
    log("pares generados = chequeados = %d | con "
        "lam(ab)=lam(a)lam(b): %d | distintos: %d"
        % (tot, eq, tot - eq))

    # ---------- T2: descomposicion como identidad pura --
    log("== T2: lam(r'p) = max(A, pD, [j par] p^3 Lam), "
        "identidad pura de lambda ==")
    primes = [p for p in range(5, 53)
              if all(p % q for q in range(2, p))]
    gen = chk = bad = 0
    for mask in range(1 << len(primes)):
        rpf = tuple(primes[i] for i in range(len(primes))
                    if mask & (1 << i))
        rpf = tuple(sorted(rpf, reverse=True))
        for p in primes:
            if p in rpf:
                continue
            gen += 1
            pred = lam_pred(rpf, p, p, p)
            merged = tuple(sorted(rpf + (p,), reverse=True))
            real = lam_of_pf(merged)
            chk += 1
            if pred != real:
                bad += 1
                if bad <= 5:
                    log("  FALLO r'=%s p=%d: pred %d, real %d"
                        % (rpf, p, pred, real))
    log("pares (r', p) generados = chequeados = %d | "
        "fallos = %d" % (chk, bad))
    out.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
