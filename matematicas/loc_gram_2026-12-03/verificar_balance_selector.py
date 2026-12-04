"""Codex (GPT-6), 2026-12-04. Certificado racional para chen_selector_uniforme.md.

Comprueba el signo de las integrales, no una cota de distribución de primos.
Python estándar. Cada celda se redondea hacia afuera antes de acumularla.
"""

from fractions import Fraction as F
from math import ceil, floor


def log_bounds(x):
    """Serie de 2 atanh(t), con cota geométrica del resto para x >= 1."""
    assert x >= 1
    t = (x - 1) / (x + 1)
    t2 = t * t
    power = t
    total = F(0)
    for j in range(12):
        total += 2 * power / (2*j + 1)
        power *= t2
    return total, total + 2 * power / (25 * (1 - t2))


def certify(c=F(39, 1000), cells=2500):
    scale = 10**12
    step = F(1, cells)
    # B(t) = integral_0^t log(1+x)/(2+x) dx, for 0 <= t <= 1.
    b_lo, b_hi = [0], [0]
    log_left = F(0)
    for i in range(cells):
        left, right = i * step, (i + 1) * step
        next_lo, next_hi = log_bounds(1 + right)
        b_lo.append(b_lo[-1] + floor(scale * step * log_left / (2 + right)))
        b_hi.append(b_hi[-1] + ceil(scale * step * next_hi / (2 + left)))
        log_left = next_lo

    s = (5 - 10*c) / (1 - c)
    assert 4 <= s <= 5
    f_integral_lo = 0
    for i in range(floor((s - 4) * cells)):
        right = (i + 1) * step
        f_integral_lo += floor(step * b_lo[i] / (3 + right))
    f_lo = 2 * (log_bounds(s - 1)[0] + F(f_integral_lo, scale)) / s

    j_half_hi = tail_hi = 0
    step_b = (F(1, 3) - F(1, 10)) / cells
    for i in range(cells):
        left = F(1, 10) + i * step_b
        right = left + step_b
        u_lo, u_hi = s - 10*right, s - 10*left
        index = ceil(max(F(0), u_hi - 3) * cells)
        assert u_lo > 1 and index <= cells
        j_half_hi += ceil(step_b * (scale + b_hi[index]) / (left * u_lo))
        tail_hi += ceil(scale * step_b * log_bounds(2 - 3*left)[1] / (left * (1 - right)))

    balance_lo = f_lo - F(j_half_hi, scale) - F(tail_hi, scale) / (5 * (1-c))
    assert balance_lo > F(1, 2000)
    print("Cota inferior para Bal/e^gamma, redondeada hacia abajo:",
          f"{floor(10**8 * balance_lo)} / 100000000")
    return balance_lo


if __name__ == "__main__":
    certify()
