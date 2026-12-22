#!/usr/bin/env python3
"""Doc 230, etapa 1 — reconstrucción del sistema LP del doc 212 (Puente III).

Reconstruye, de forma independiente del optimizador original:
  * la enumeración de tipos (14 bandas, 1759 clases según el informe de 212),
  * las 74 filas por vector (73 filas de momentos binomiales con cotas de
    criba en aritmética de intervalos + fila de Chen), con el estándar de
    margen del verificador de la autora (gap > 1e-6),
  * el funcional h = L·Psi (125 coeficientes de psi.json),
  * los momentos compartidos (64 con hi <= 1/2, modo reforzado; 16 con
    hi <= 67/200, modo testigo),
  * el funcional tau (operador T del puente determinante, docs 197/199/200/
    228) en unidades de L, vía suma de divisores sobre exponentes de banda,
    con variantes de exponente (inferior/medio/superior) y de corte D
    (gamma = 1/2 primario, 2/5 sensibilidad),
  * las clases de la celda (b) del doc 228 y el funcional tau_0 de la parte
    clasificada S_0 del doc 218 (forma cerrada del doc 199).

Las funciones integral/sieve/level/I se copian del verificador de la autora
(212_recepcion/certificados/verificar.py) para que las cotas sean las mismas
al dígito; el resto del código es propio.

Salida: g230/system.npz + g230/system_meta.json + validación contra los dos
certificados (testigo.csv, reforzado.csv) en g230/validacion.json.
"""
import csv, json, math, sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement
import numpy as np
from mpmath import iv

iv.dps = 35
HERE = Path(__file__).resolve().parent
CERT = HERE.parent / "212_recepcion" / "certificados"

# ---------------------------------------------------------------- tipos
edges = list(map(F, '9/80 13/100 3/20 17/100 19/100 21/100 47/200 79/300 3/10 '
                    '67/200 221/600 19/50 39/100 2/5 1'.split()))
names = ['A' + str(i) for i in range(10)] + ['B0', 'B1', 'B2', 'S']
NB = 14
edges_f = [float(e) for e in edges]


def enumerate_types():
    """Enumeración del proyecto (d1_blanco_paridad_minimo_claude_code.py,
    _enum, rama claude-code/investigacion-2026-12-12-20): sum(v) >= 1,
    suma de bordes inferiores <= 1 y suma de bordes superiores >= 1
    (tolerancias 1e-12 del original = igualdades exactas con denominadores
    <= 600). Da exactamente 1759 tipos; el único tipo con sum==1 es el
    primo en S, sin imponerlo. Los asserts del verificador de 212 son más
    estrictos (lo < 1, hi > 1) y solo restringen los certificados."""
    types = []

    def rec(i, cur, lo_sum, hi_sum):
        if i == NB:
            if sum(cur) >= 1 and lo_sum <= 1 and hi_sum >= 1:
                types.append(tuple(cur))
            return
        c = 0
        while lo_sum + c * edges[i] <= 1:
            cur.append(c)
            rec(i + 1, cur, lo_sum + c * edges[i], hi_sum + c * edges[i + 1])
            cur.pop()
            c += 1

    rec(0, [], F(0), F(0))
    return types


# ------------------------------------------- cotas de criba (de verificar.py)
def I(x):
    return iv.mpf(x.numerator) / x.denominator


def integral(u):
    t = 1 / u
    p = iv.mpf(1)
    total = iv.mpf(0)
    for j in range(1, 161):
        p *= t
        total += p / (j * j)
    tail = t ** 161 / (161 ** 2 * (1 - t))
    return iv.log(u) ** 2 / 2 + total + iv.mpf([0, tail.b]) - iv.pi ** 2 / 12


def sieve(s, lower):
    a = I(s)
    k = 2 * iv.exp(iv.euler) / a
    if not lower:
        return k if s <= 3 else k * (1 + integral(a - 1))
    if s <= 4:
        return k * iv.log(a - 1)
    assert s == F(40, 9)
    acc = iv.mpf(0)
    old = F(3)
    prev = integral(I(old - 1))
    for j in range(1, 1501):
        new = F(3) + F(4 * j, 9 * 1500)
        nxt = integral(I(new - 1))
        acc += iv.mpf([prev.a, nxt.b]) * iv.log(I(new / old))
        old, prev = new, nxt
    return k * (iv.log(a - 1) + acc)


def level(t):
    h = F(7, 32)
    return min((1 + t) / 2, (1 - (F(3, 2) - 2 * h) * t) / (1 + h),
               1 - (h + 3 * t) / 2)


# ---------------------------------------------------------------- tau
def factor_exponents(v, conv):
    """Multiconjunto de exponentes de los factores del tipo v.
    conv: 'lo' (borde inferior), 'mid' (punto medio), 'hi' (borde superior)."""
    exps = []
    for i, m in enumerate(v):
        if m:
            if conv == 'lo':
                e = edges_f[i]
            elif conv == 'hi':
                e = edges_f[i + 1]
            else:
                e = (edges_f[i] + edges_f[i + 1]) / 2
            exps.extend([e] * m)
    return exps


def tau_divisor(exps, gamma):
    """T(n)/L vía la suma de divisores del doc 197 con exponentes dados:
    sum_{S: sum_S > gamma} (-1)^|S| (E - sum_S)."""
    E = sum(exps)
    k = len(exps)
    total = 0.0
    # enumeración de submulticonjuntos por máscara (k <= 8)
    for mask in range(1, 1 << k):
        s = 0.0
        bits = 0
        for j in range(k):
            if mask >> j & 1:
                s += exps[j]
                bits += 1
        if s > gamma:
            total += ((-1) ** bits) * (E - s)
    return total


def tau_closed_omega_le4(exps, gamma):
    """Forma cerrada independiente (docs 199/200/228) para Omega <= 4.
    Devuelve None fuera de régimen (Omega=4 con E >= 3*gamma o E <= 2*gamma
    no se usa: el lema del doc 200 exige 2*gamma < E < 3*gamma; para
    Omega<=3 no hay hipótesis de tamaño)."""
    k = len(exps)
    if k == 1:
        return 0.0
    if k == 2:
        r, s = sorted(exps)
        return -(s if r > gamma else 0.0) - (r if s > gamma else 0.0)
    if k == 3:
        e = sorted(exps)
        E = sum(e)
        tot = 0.0
        # parejas: aporta el primo restante si el producto excede D
        for a in range(3):
            for b in range(a + 1, 3):
                if e[a] + e[b] > gamma:
                    tot += e[3 - a - b]
        # simples > D: aportan -log(q/p_i)
        for a in range(3):
            if e[a] > gamma:
                tot -= (E - e[a])
        return tot
    if k == 4:
        E = sum(exps)
        if not (2 * gamma < E < 3 * gamma):
            return None
        e = sorted(exps)
        kk = sum(1 for x in e if x > gamma)
        if kk == 0:
            # tres parejas complementarias de dos factores
            idx = [(0, 1), (0, 2), (0, 3)]
            pairs = []
            used = set()
            # parejas complementarias: partición de {0,1,2,3} en dos pares;
            # las tres particiones posibles:
            parts = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
            b = 0
            Ssum = 0.0
            for (a1, a2), (a3, a4) in parts:
                s1 = e[a1] + e[a2]
                s2 = e[a3] + e[a4]
                if s1 > gamma and s2 > gamma:
                    b += 1
                elif s1 > gamma:
                    Ssum += s2
                elif s2 > gamma:
                    Ssum += s1
                else:
                    raise ValueError("pareja complementaria con ambos <= D "
                                     "bajo E > 2*gamma: imposible")
            return (b - 1) * E + Ssum
        if kk == 1:
            p = max(e)
            m = [x for x in e if x <= gamma]
            assert len(m) == 3
            if sum(m) <= gamma:
                return 0.0
            Eset = [r for r in m if sum(m) - r > gamma]
            return (len(Eset) - 1) * p + sum(Eset)
        if kk == 2:
            return 0.0
        return None
    return None


def tau0_closed(v, gamma):
    """Funcional de la parte clasificada S_0 (doc 218, forma cerrada del
    doc 199): T en el régimen m <= D (m = producto de primos <= D), 0 fuera.
    Exponentes medios. Devuelve T/L."""
    exps = factor_exponents(v, 'mid')
    small = [e for e in exps if e <= gamma]
    m_exp = sum(small)
    if m_exp > gamma:
        return 0.0
    if len(exps) == 1:
        return 0.0
    if len(small) == 0:
        return -sum(exps)
    if len(small) == 1:
        return -small[0]
    return 0.0


def main():
    types = enumerate_types()
    n = len(types)
    print(f"tipos enumerados: {n} (esperado 1759)")
    idx = {v: i for i, v in enumerate(types)}
    omega = np.array([sum(v) for v in types], dtype=int)
    Lv = np.array([(-1) ** sum(v) for v in types], dtype=float)
    Pv = (omega == 1).astype(float)
    prime_idx = int(np.argmax(Pv))

    # ---- tests (monomios) y matriz de momentos
    tests = []          # (mon, hi, vals array)
    shared_half, shared_335 = [], []
    for k in range(6):
        for mon in combinations_with_replacement(range(13), k):
            hi = sum((edges[i + 1] for i in mon), F(0))
            if hi >= F(3, 5):
                continue
            c = Counter(mon)
            vals = np.array([math.prod(math.comb(v[i], j) for i, j in c.items())
                             for v in types], dtype=float)
            tests.append((mon, hi, vals))
            if hi <= F(1, 2):
                shared_half.append(len(tests) - 1)
            if hi <= F(67, 200):
                shared_335.append(len(tests) - 1)
    print(f"tests: {len(tests)} (esperado 134); compartidos hi<=1/2: "
          f"{len(shared_half)} (esp. 64); hi<=67/200: {len(shared_335)} (esp. 16)")
    V = np.stack([t[2] for t in tests])          # (134, n)

    # ---- filas con cotas (estándar del verificador: margen 1e-6)
    rows = []           # (test_idx, 'U'|'L', cota)
    for ti, (mon, hi, vals) in enumerate(tests):
        k = len(mon)
        c = Counter(mon)
        scale = iv.mpf(1)
        for i, j in c.items():
            scale *= iv.log(I(edges[i + 1] / edges[i])) ** j / math.factorial(j)
        top = F(1, 2)
        if k == 1 and mon[0] < 10:
            w = min(level(edges[mon[0]]), level(hi)) - F(1, 10 ** 6)
            if w > max(top, 2 * hi):
                top = w
        for lower, limit in [(False, top), (True, F(1, 2))]:
            s = (limit - hi) / edges[0]
            if s <= (2 if lower else 0):
                continue
            bound = scale * sieve(s, lower)
            if lower:
                rows.append((ti, 'L', float(bound.b) + 1e-6))
            else:
                rows.append((ti, 'U', float(bound.a) - 1e-6))
    print(f"filas de momentos: {len(rows)} (esperado 73; +Chen = 74)")
    chen = np.array([1 - sum(v[:10]) / 2 - int(sum(v) == 3 and sum(v[:10]) == 1)
                     for v in types], dtype=float)
    chen_bound = 26817 / 10 ** 7 + 1e-6

    # ---- Psi y h
    psi = json.loads((CERT / 'psi.json').read_text())
    Psi = np.zeros(n)
    used = 0
    for ti, (mon, hi, vals) in enumerate(tests):
        key = '·'.join(names[i] for i in mon) or '1'
        if key in psi:
            used += 1
            Psi += float(F(psi[key])) * (V[ti] if False else vals)
    print(f"coeficientes psi usados: {used} (esperado 125)")
    h = Lv * Psi

    # ---- tau: variantes
    taus = {}
    for conv in ('mid', 'lo', 'hi'):
        for gamma in (0.5, 0.4):
            taus[f"{conv}_{gamma}"] = np.array(
                [tau_divisor(factor_exponents(v, conv), gamma) for v in types])
    # variante ventana corregida (3c): exponente del factor S fijado a 0.5
    tau_wc = taus['mid_0.5'].copy()
    A_mask = np.zeros(n, dtype=bool)
    B_mask = np.zeros(n, dtype=bool)
    for i, v in enumerate(types):
        if omega[i] == 2 and v[13] == 1:
            A_mask[i] = True
        if omega[i] == 3 and v[13] == 1:
            exps = factor_exponents(v, 'mid')
            small = sorted(e for e in exps if e < 0.5)
            if len(small) == 2 and sum(small) > 0.5:
                B_mask[i] = True
                exps2 = [0.5 if e > 0.5 else e for e in exps]
                tau_wc[i] = tau_divisor(exps2, 0.5)
    taus['wc_0.5'] = tau_wc
    # clases celda (b) con gamma=0.4 para sensibilidad
    B_mask04 = np.zeros(n, dtype=bool)
    for i, v in enumerate(types):
        if omega[i] == 3 and v[13] == 1:
            exps = factor_exponents(v, 'mid')
            small = sorted(e for e in exps if e < 0.4)
            if len(small) == 2 and sum(small) > 0.4:
                B_mask04[i] = True

    # ---- tau_0 (S_0, doc 218) y tau_C (Omega<=4, suma de divisores, mid)
    tau0 = np.array([tau0_closed(v, 0.5) for v in types])
    tau_mid = taus['mid_0.5']
    tauC = np.where(omega <= 4, tau_mid, 0.0)
    tauU = np.where(omega >= 5, tau_mid, 0.0)

    # chequeo: tau_0 <= 0 en todo tipo, y tau_0 == tau (divisores) en el
    # régimen m <= D según exponentes medios
    mism = 0
    for i, v in enumerate(types):
        exps = factor_exponents(v, 'mid')
        small = [e for e in exps if e <= 0.5]
        if sum(small) <= 0.5 and abs(tau0[i] - tau_mid[i]) > 1e-9:
            mism += 1
    print(f"tau0: max = {tau0.max():.3e} (debe ser <= 0); discrepancias "
          f"tau0 vs tau en régimen m<=D: {mism}")

    # chequeo [N]: forma cerrada Omega<=4 vs suma de divisores, con
    # asignaciones de exponentes aleatorias dentro de banda
    rng = np.random.default_rng(230)
    chk = fail = 0
    for _ in range(20000):
        k = int(rng.integers(2, 5))
        # exponentes aleatorios: k bandas al azar con repetición permitida
        exps = []
        for _ in range(k):
            b = int(rng.integers(0, 14))
            lo_e, hi_e = edges_f[b], edges_f[b + 1]
            exps.append(lo_e + rng.random() * (hi_e - lo_e))
        if sum(exps) >= 1:
            continue
        for gamma in (0.5, 0.4):
            closed = tau_closed_omega_le4(exps, gamma)
            if closed is None:
                continue
            chk += 1
            if abs(closed - tau_divisor(exps, gamma)) > 1e-9:
                fail += 1
    print(f"chequeo [N] tau cerrado vs divisores: {chk} generados = "
          f"chequeados, {fail} fallos")

    np.savez_compressed(
        HERE / 'system.npz',
        types=np.array(types), V=V,
        row_test=np.array([r[0] for r in rows]),
        row_kind=np.array([r[1] for r in rows]),
        row_bound=np.array([r[2] for r in rows]),
        chen=chen, chen_bound=chen_bound,
        h=h, Psi=Psi, Lv=Lv, Pv=Pv, omega=omega,
        shared_half=np.array(shared_half), shared_335=np.array(shared_335),
        tau_mid=tau_mid, tau_lo=taus['lo_0.5'], tau_hi=taus['hi_0.5'],
        tau_mid04=taus['mid_0.4'], tau_wc=taus['wc_0.5'],
        tau0=tau0, tauC=tauC, tauU=tauU,
        A_mask=A_mask, B_mask=B_mask, B_mask04=B_mask04,
        prime_idx=prime_idx)
    meta = dict(n_types=n, n_tests=len(tests), n_rows=len(rows) + 1,
                shared_half=len(shared_half), shared_335=len(shared_335),
                psi_used=used, tau0_max=float(tau0.max()),
                tau0_mismatch=mism, tau_check=(chk, fail),
                n_A=int(A_mask.sum()), n_B=int(B_mask.sum()),
                n_B04=int(B_mask04.sum()))
    (HERE / 'system_meta.json').write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta, indent=1))

    # ---- validación contra los certificados
    def load_cert(fname):
        x = np.zeros(n)
        y = np.zeros(n)
        with (CERT / fname).open() as f:
            data = csv.reader(f)
            assert next(data) == names + ['x', 'y']
            for row in data:
                v = tuple(map(int, row[:-2]))
                i = idx[v]
                x[i] = float(F(row[-2]))
                y[i] = float(F(row[-1]))
        return x, y

    def margins(r):
        mg = []
        for ti, kind, bound in rows:
            val = V[ti] @ r
            mg.append(bound - val if kind == 'U' else val - bound)
        mg.append(float(chen @ r) - chen_bound)
        return min(mg)

    val = {}
    for fname, shared, tag in (('reforzado.csv', shared_half, 'reforzado'),
                               ('testigo.csv', shared_335, 'testigo')):
        x, y = load_cert(fname)
        eq = max((abs(V[t] @ x - V[t] @ y) for t in shared), default=0.0)
        val[tag] = dict(
            mass_x=float(x.sum()), mass_y=float(y.sum()),
            Lx=float(Lv @ x), Ly=float(Lv @ y),
            Px=float(Pv @ x), Py=float(Pv @ y),
            hx=float(h @ x), hy=float(h @ y),
            min_margin_x=margins(x), min_margin_y=margins(y),
            shared_max_dev=float(eq),
            supp_x=int((x > 0).sum()), supp_y=int((y > 0).sum()),
            Mb=float((x[A_mask].sum() * y[B_mask].sum()
                      + x[B_mask].sum() * y[A_mask].sum()) / 2),
            tauCx=float(tauC @ x), tauCy=float(tauC @ y),
            tauUx=float(tauU @ x), tauUy=float(tauU @ y),
            tau0x=float(tau0 @ x), tau0y=float(tau0 @ y),
            M5x=float(x[omega >= 5].sum()), M5y=float(y[omega >= 5].sum()))
        print(tag, json.dumps(val[tag], indent=1))
    (HERE / 'validacion.json').write_text(json.dumps(val, indent=1))


if __name__ == '__main__':
    main()
