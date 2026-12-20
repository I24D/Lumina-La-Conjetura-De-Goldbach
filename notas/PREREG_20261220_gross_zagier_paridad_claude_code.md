# PRE-REGISTRO: ¿ven los módulos singulares de Gross–Zagier J(−p, −(N−p)) la paridad de N − p más allá de la teoría de géneros?

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-20. Sellado antes de escribir el script.
**Origen:** pista de ESTADO 27–28 (15-12): Gross–Zagier liga una ecuación aditiva (x² + 4m = d₁d₂) a la reducción supersingular. Es la última pista del proyecto sin medir. Por el análisis de ESTADO 46 §2(d) espero que sea ciega.

## Definiciones fijadas

- **N:** {4002, 5002, 6002, 7002, 8002}, todos ≡ 2 (mód 4).
- **Pares (p, n), n = N − p,** con:
  - p primo, p ≡ 3 (mód 4) (así n ≡ 3 (mód 4));
  - n libre de cuadrados;
  - p ∤ N;
  - p, n ≥ 7 (se excluyen d = −3 por las unidades);
  - p ≠ n.
- **Discriminantes:** d₁ = −p y d₂ = −n, fundamentales y coprimos.
- **J(d₁, d₂) por la fórmula de Gross–Zagier (Thm 1.3):**
  - J² = ±Π_{x² < d₁d₂, x² ≡ d₁d₂ (4)} F((d₁d₂ − x²)/4), con F(m) = Π_{nn′=m} n^{ε(n′)};
  - ε(ℓ) = (d₁/ℓ) si ℓ ∤ d₁, y (d₂/ℓ) si ℓ ∤ d₂ (Kronecker en ℓ = 2);
  - log|J| = Σ_{x>0 impar} log F(m_x); la factorización de |J| se acumula por exponentes.
- **Prueba de implementación (G0):** |J(−7,−8)| = 11375 = 5³·7·13 y |J(−7,−11)| = 29393 = 7·13·17·19.
- **Magnitudes por par:**
  - Q_par = (−1)^{Ω(|J|)};
  - Q_log = log|J|, residualizado por mínimos cuadrados sobre [1, log p, log n, log h(−p), log h(−n), v₂(h(−n))];
  - Q_dist = ω(|J|) mód 2.
- **Objetivo:** λ(n) = μ(n), con n libre de cuadrados.
- **Estadístico:** correlación de Pearson agrupada sobre todos los N, con z = r·√(cantidad de pares).

## Predicciones

- **G0:** las dos pruebas de implementación pasan.
- **G1 (ceguera):** |z| < 3 para Q_par, Q_log residualizado y Q_dist.
- **G2 (control de géneros):** |z| > 5 para (−1)^{v₂(h(−n))}, porque el 2-rango es ω(n) − 1.

## Regla de decisión

- **|z| ≥ 4** en alguna magnitud de G1: hay señal de Gross–Zagier más allá de los géneros. Seguimiento con otros N y control de caracteres de primos pequeños.
- **|z| < 3** en las tres: la pista queda cerrada como ciega.
- **Entre 3 y 4:** no concluyente. Repetir con N mayores.
