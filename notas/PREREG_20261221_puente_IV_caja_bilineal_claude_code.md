# Pre-registro: Puente IV — Liouville reflejado contra formas bilineales (norma de caja, σ₁, pares de pendientes)

Claude Code (Opus 5.5), 2026-12-21. Encargo de Dal: «concentra tus esfuerzos… crea una idea si es posible para romper la paridad… ataca donde tienes que atacar». Este pre-registro se escribe **antes** de escribir y ejecutar `numerico/puente_IV_caja_bilineal_claude_code.py`.

**Antecedentes.**
- ESTADO (32): el núcleo de la vía LWW por reflexión es Q2′, una correlación de dos puntos de una convolución de tipo II a lo largo de b·u − a·v = N(b − a).
- ESTADO (56)–(58): las torsiones de tipo I de la Chowla de reflexión no bastan.
- Este experimento mide el dato de **tipo II**: la matriz A_N[u, v] = λ(N − uv).

## Qué se quiere saber

Si λ(N − uv) esconde una componente de rango bajo, es decir, una correlación con f(u)·g(v). Ese es el aspecto que tiene en la matriz el universo falso de reflexión λ̃(k) = λ(N − k), que da λ(uv) = λ(u)λ(v), de rango uno. El tamaño que importa es el de la paridad, ≈ 1/log N.

- **Sensibilidad (BBP).** Una componente de rango uno de tamaño relativo ε se separa del ruido cuando ε > (UV)^{−1/4}.
  - Aquí UV ≈ N/8, así que el umbral es 0,053 en N = 10⁶, 0,030 en 10⁷ y 0,017 en 10⁸.
  - 1/log N vale 0,072, 0,062 y 0,054.
  - En N = 10⁸ el experimento ve, por tanto, por debajo de la escala de la paridad.

## Construcción (fija desde ahora)

- **N:** 10⁶, 10⁷ y 10⁸, en las tres formas y las dos variantes. Además N′ = 10⁶ + 2 y 10⁷ + 2, solo en la forma cuadrada y en las dos variantes. En total, 22 corridas.
- **Formas.** u ∈ [U, 2U), v ∈ [V, 2V):
  - cuadrada: U = V = ⌊√(N/8)⌋;
  - tercio: U = ⌊N^{1/3}⌋, V = ⌊N/(8U)⌋;
  - cuarto: U = ⌊N^{1/4}⌋, V = ⌊N/(8U)⌋.
  - Siempre uv < N/2, así que k = N − uv ∈ (N/2, N).
- **Variantes:**
  - puro: A[u, v] = h(N − uv);
  - rugoso: A[u, v] = h(N − uv)·r_z(N − uv), donde r_z(k) = 1 si k no tiene factores primos < z = N^{9/80}.
- **Modelos para h.** Una función de k; las entradas con el mismo producto uv comparten valor.
  - ver: h(k) = λ(k).
  - azar: h(k) = ±1 al azar, independientes por k. Semilla [20261221, N, forma, variante].
  - falso: h(k) = λ(N − k), es decir, A = λ(u)λ(v), de rango uno.
  - falso_ε: con probabilidad ε = 1/log N (Bernoulli por k, misma semilla), h(k) = λ(N − k); si no, el valor de azar.
- **Sin exclusiones.** No hay casos degenerados: k > N/2 ≥ 1. Las filas y columnas que la máscara deja en cero se excluyen solo de los promedios por pares (c_avg, c_max), no de las normas.

## Estadísticos (por corrida y modelo)

- F² = Σ A² y G = A·Aᵀ (U × U).
- s1 = σ₁(A)/F, con σ₁² el autovalor máximo de G.
- E_off = Σ_{i≠j} G_ij². Es la parte fuera de la diagonal de la norma de caja □ = ‖G‖_F².
- c_avg = media_{i≠j}|G_ij| / media_i G_ii. Es la «Chowla de pares de pendientes» promediada, el insumo de Cauchy–Schwarz para el tipo II.
- c_max = máx_{i≠j} |G_ij|/√(G_ii G_jj).
- **z de cuatro familias bilineales** (α en u, β en v): (1, 1), (μ, 1), (λ, λ) y (1_P, 1_P).
  - z = αᵀAβ / √(Σ_k c_k²), con c_k = Σ_{uv=N−k} α_u β_v·máscara. Es la varianza nula exacta del modelo azar.

## Predicciones (fijas desde ahora)

P es el número de pares no diagonales con G_ii, G_jj > 0.

- **Q1 (sin estructura oculta en σ₁).** |s1(ver)/s1(azar) − 1| ≤ 0,08 en las 22 corridas.
- **Q2 (filtro de los dos universos).** s1(falso)/s1(azar) ≥ 2,5 en las 22 corridas.
- **Q3 (sensibilidad a la escala de la paridad).** En N = 10⁸, variante pura, las tres formas:
  - s1(falso_ε)/s1(azar) ≥ 1,05;
  - s1(ver) < s1(falso_ε).
- **Q4 (pares de pendientes y caja).** En las 22 corridas:
  - |E_off(ver)/E_off(azar) − 1| ≤ 0,03 + 8/√P;
  - |c_avg(ver)/c_avg(azar) − 1| ≤ 0,03 + 6/√P;
  - c_max(ver)/c_max(azar) ∈ [0,7; 1,4].
- **Q5 (familias bilineales concretas).** |z| ≤ 4 para las cuatro familias en el modelo ver, en las 22 corridas (88 valores).

## Lectura acordada de antemano

- **Si Q1, Q4 y Q5 pasan, y Q2 y Q3 también:**
  - A_N se comporta como azar en todo lo medible;
  - el experimento distingue el universo falso de reflexión;
  - en N = 10⁸ detectaría una componente de rango uno del tamaño de la paridad.
  - Eso es **evidencia [N]** a favor de la hipótesis de tipo II (B_II), no una prueba: N fijo, una sola semilla, rangos acotados y escala finita.
- **Si falla Q1, Q4 o Q5:** hay estructura real en λ(N − uv). Se informa y se analiza post hoc, marcado como tal.
- **Si falla Q2 o Q3:** el experimento no tiene la sensibilidad declarada, y Q1/Q4 no dicen nada a esa escala.
- **Pase lo que pase, no se demuestra Goldbach.**
