# Pre-registro: Puente IV-b — la variante rugosa a la escala de la paridad (matriz enmascarada en N = 10⁹ y torsiones de criba)

Claude Code (Opus 5.5), 2026-12-21. Proyecto Goldbach — LUMINA.

**Encargo de Dal:** «Hazlo», sobre el paso 2 de la nota de Puente IV (ESTADO 59): medir la variante rugosa con sensibilidad suficiente, con torsiones de criba, en N = 10⁸–10⁹.

Este pre-registro se escribe **antes** de escribir y ejecutar `numerico/puente_IVb_rugosa_torsiones_claude_code.py`. Los tamaños y las predicciones de abajo se calcularon solo con N, las formas y la máscara, que son deterministas. No se usó ningún valor de λ.

**Etiquetas:** [T] probado aquí · [T-lit] literatura · [N] numérico · [D] diagnóstico.

## Antecedentes

- **ESTADO (59).** La paridad de T1′ es un dato de tipo II para g = λ·r_z: CNR_N, o B_II.
- **El hueco que deja ese experimento.** La variante pura pasó con sensibilidad demostrada en N = 10⁸. La rugosa, que es la que pide T1′, solo se resolvió en 10⁸, en la forma cuadrada y por poco (falso_ε/azar = 1,124).

## Estructura exacta de la máscara [T]

Sea k = N − uv, y sea p < z = N^{9/80} un primo.

1. **Si p | N:** p | k ⟺ p | u o p | v. El factor de r_z es 1_{p∤u}·1_{p∤v}, una máscara producto. Basta quitar las filas y columnas con p | u o p | v; σ₁ y ‖·‖_F no cambian.
2. **Si p ∤ N:** p | k ⟺ p ∤ u y v ≡ N·ū (mod p).
   - Sea P′ = ∏_{p<z, p∤N} p. En filas y columnas coprimas con P_N = ∏_{p<z, p|N} p:

     M = Σ_{d | P′} μ(d)·(A ∘ 1_{d | N−uv}),

     y cada término se parte en bloques: A ∘ 1_{d|N−uv} = ⊕_{a ∈ (ℤ/d)^*} A_{d,a}, con A_{d,a} = [λ(N − uv)]_{u≡a, v≡N·ā (mod d)}.
   - En cada bloque, λ(N − uv) = λ(d)·λ((N − uv)/d): es Liouville de otra forma bilineal reflejada.
   - Por tanto σ₁(M) ≤ Σ_{d|P′} máx_a σ₁(A_{d,a}).
3. **Qué pasa en N ≤ 10⁹ + 2.** Aquí z ≤ 10,3, así que los primos < z son 2, 3, 5 y 7.
   - N = 10^k: P_N = {2, 5} y P′ = 21.
   - N = 10^k + 2: P_N = {2, 3} y P′ = 35.
   - La inclusión–exclusión es **exacta**; no hace falta el lema fundamental.

## Construcción (fija desde ahora)

**N y formas.**
- N ∈ {10⁸, 10⁸ + 2, 10⁹, 10⁹ + 2}.
- Formas: cuadrada, tercio y cuarto, como en (59). En total, 12 corridas.
- Filas u ∈ [U, 2U) coprimas con P_N; columnas v ∈ [V, 2V) coprimas con P_N.

**Modelos h(k).** Un valor por k, compartido por todas las entradas con el mismo uv.
- ver: λ(k).
- azar: ±1.
- falso: λ(N − k), es decir λ(u)λ(v).
- falso_ε: con probabilidad ε = 1/log N, por k, el valor de falso; si no, el de azar.
- Semilla numpy: default_rng([20261221, 2, N, forma]), con forma = 0, 1, 2. Orden de sorteo: primero azar (enteros 0/1), luego la Bernoulli (reales), ambos sobre los k distintos ordenados de menor a mayor.

**(a) Matriz enmascarada M.** M[u, v] = h(N − uv)·1[ningún primo de P′ divide a N − uv]. Es exactamente la variante rugosa de (59), sin las filas y columnas nulas.

**(b) Bloques torcidos A_{d,a}.** Para d | P′ y a ∈ (ℤ/d)^*: filas u ≡ a y columnas v ≡ N·ā (mod d), sin máscara.

**Degenerados (fijados ahora).** Un bloque con mín(n, m) < 30 se informa, pero no entra en T1–T3. Según la tabla de tamaños:

| N | forma | d no degenerados |
|---|---|---|
| 10⁸ | cuadrada | 1, 3, 7, 21 |
| 10⁸ | tercio | 1, 3 |
| 10⁸ | cuarto | 1 |
| 10⁸ + 2 | cuadrada | 1, 5, 7, 35 |
| 10⁸ + 2 | tercio | 1, 5 |
| 10⁸ + 2 | cuarto | 1 |
| 10⁹ | cuadrada | 1, 3, 7, 21 |
| 10⁹ | tercio | 1, 3, 7 |
| 10⁹ | cuarto | 1 |
| 10⁹ + 2 | cuadrada | 1, 5, 7, 35 |
| 10⁹ + 2 | tercio | 1, 5, 7 |
| 10⁹ + 2 | cuarto | 1 |

Las clases con mcd(d, N) > 1 no aparecen, porque d | P′.

**Cálculo.**
- λ en la ventana de los k usados: criba segmentada de Ω, con autocomprobación por división de prueba en 200 puntos.
- σ₁² es el autovalor máximo de la Gram del lado corto, en doble precisión, con eigh exacto de scipy.
- Se comprueba en código que M = Σ_d μ(d)·(A ∘ 1_{d|N−uv}) entrada a entrada, en los cuatro modelos.

## Estadísticos

**En M**, los mismos de (59):
- s1 = σ₁/‖M‖_F;
- E_off;
- c_avg;
- c_max;
- z de las familias (1, 1), (μ, 1), (λ, λ) y (1_P, 1_P), con la varianza nula exacta Σ_k c_k².

**En cada bloque:** s1 de los cuatro modelos, con ‖A_{d,a}‖_F² = n·m.

## Predicciones de sensibilidad (fijas desde ahora)

**Fórmula (BBP para una componente de rango uno).**
- Sean n′ = mín(n, m), c = n′/máx(n, m) y t = ε·√δ·√n′/√(1 − ε²).
- Si t > c^{1/4}: pred = √((1 + t²)(c + t²))/t / (1 + √c). Si no: pred = 1.
- Para M, δ es la densidad exacta de la máscara (aproximación de campo medio). Para los bloques, δ = 1.

**Variante rugosa M (pred de falso_ε/azar):**

| N | cuadrada | tercio | cuarto |
|---|---|---|---|
| 10⁸ | 1,1405 | 1,0598 | 1,0154 |
| 10⁸ + 2 | 1,1134 | 1,0476 | 1,0129 |
| 10⁹ | **1,5220** | **1,1815** | 1,0403 |
| 10⁹ + 2 | **1,4635** | **1,1597** | 1,0342 |

**Bloques con pred ≥ 1,10 (los únicos que resuelven la escala de la paridad):**

| N | forma | d | pred |
|---|---|---|---|
| 10⁸ | cuadrada | 1 | 1,2668 |
| 10⁸ | tercio | 1 | 1,1168 |
| 10⁸ + 2 | cuadrada | 1 | 1,2012 |
| 10⁹ | cuadrada | 1 | 1,7701 |
| 10⁹ | cuadrada | 3 | 1,2005 |
| 10⁹ | tercio | 1 | 1,2818 |
| 10⁹ + 2 | cuadrada | 1 | 1,6440 |
| 10⁹ + 2 | tercio | 1 | 1,2307 |

Los bloques con d ≥ 5 tienen pred ≤ 1,04: **a estos N no resuelven la escala de la paridad**. Es un límite declarado de antemano.

## Predicciones (fijas desde ahora)

**Sobre M, la variante rugosa:**
- **R1.** |s1(ver)/s1(azar) − 1| ≤ 0,08 en las 12 corridas.
- **R2.** s1(falso)/s1(azar) ≥ 2,5 en las 12 corridas.
- **R3.** En N = 10⁹ y 10⁹ + 2, formas cuadrada y tercio (las cuatro con pred ≥ 1,15):
  - s1(falso_ε)/s1(azar) ≥ 1 + (pred − 1)/2, es decir ≥ 1,261, 1,091, 1,232 y 1,080;
  - s1(ver) < s1(falso_ε).
- **R4.** Las mismas tolerancias que Q4 de (59), en las 12 corridas:
  - |E_off(ver)/E_off(azar) − 1| ≤ 0,03 + 8/√P;
  - |c_avg(ver)/c_avg(azar) − 1| ≤ 0,03 + 6/√P;
  - c_max(ver)/c_max(azar) ∈ [0,7; 1,4].
- **R5.** |z| ≤ 4 en las cuatro familias del modelo ver (48 valores).

**Sobre los bloques torcidos:**
- **T1.** Para cada (corrida, d) con bloques no degenerados:
  - la media sobre a de s1(ver)/s1(azar) está en [0,95; 1,05];
  - cada bloque cumple |s1(ver)/s1(azar) − 1| ≤ máx(0,08; 6·sd), con sd = √2·0,635·(n^{−1/2} + m^{−1/2})^{1/3}/(√n + √m), la escala de Tracy–Widom.
- **T2.** En todo bloque no degenerado: s1(falso) ≥ 0,999 (rango uno) y s1(falso)/s1(azar) ≥ 2.
- **T3.** En los ocho (corrida, d) de la tabla de bloques con pred ≥ 1,10:
  - la media sobre a de s1(falso_ε)/s1(azar) está a ≤ máx(0,04; 0,25·(pred − 1)) de pred;
  - la media de s1(ver) es menor que la de s1(falso_ε).
- **T4.** σ₁(M) ≤ Σ_{d|P′} máx_a σ₁(A_{d,a}) en las 12 corridas y los cuatro modelos, incluidos los bloques degenerados. Es un teorema; aquí sirve de control del código.

## Lectura acordada de antemano

- **Si pasan R1, R4, R5 y T1, con R2, R3, T2 y T3 también:**
  - la variante rugosa, el objeto exacto de B_II para g = λ·r_z, es indistinguible del azar en N = 10⁹;
  - el experimento tiene sensibilidad demostrada a la escala de la paridad;
  - los bloques torcidos con d ∈ {1, 3} también son indistinguibles del azar.
  - Es **evidencia [N]**, no prueba: N fijo, una semilla y escala finita.
- **Si falla R1, R4, R5 o T1:** hay estructura. Se informa y se analiza post hoc, marcado como tal.
- **Si falla R2, R3, T2 o T3:** falta la sensibilidad declarada, y lo demás no dice nada a esa escala.
- **Pase lo que pase:**
  - los bloques con d ≥ 5 quedan fuera de la escala de la paridad;
  - **no se demuestra Goldbach.**
