# Fase 1 de H-Puente: qué parte de la prueba de Alpöge–Claude se traslada a la paridad de N − p

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-15. **Estado:** PROPUESTA.
- Lectura de fuentes: [P-rev].
- Tabla de traslado: [P] inferencia mía.
- Lema R (reciprocidad): [T] demostración completa.

**Contexto:** fase 1 del plan de `notas/2026-12-15_CLAUDE_hipotesis_puente_Pellet_Stepanov.md`, por encargo de Dal.

**Fuentes leídas:**
- M. Rubinstein, *A study guide to the shortened Lean proof*, esquema v1.5.15, 15 pasos. Leído **verbatim** en su fuente LaTeX: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.tex. El propio esquema dice que se escribió con Claude, Codex y Gemini, y que los Teoremas A, B y C «descansan en la prueba formal».
- Primer tramo de `zeta-paper_v2.tex`, 265 págs. El resto se conoce solo por un resumen automático.
- **No legible:** alpo.ge/remark.pdf (llegaron flujos comprimidos). Nada de aquí procede de esa nota.

## 1. La desigualdad que prueba el método [P-rev]

- **Datos:** Q = 18480 y d primo con d ≡ Q/2 − 1 = 9239 (mod Q), de modo que d ≡ 7 (mod 8), y K = ℚ(√−d).
- **La suma:** S_d(y) = Σ_{n≤y, n≡1 (Q)} Λ(n)(1 − χ_d(n))(1/n − 1/y). El peso es 2 log p en las potencias impares de primos **inertes** y 0 en los primos que se descomponen.
- **Objetivo:** una cota **unilateral superior** del resto, R(y) ≤ y^{−1/2+ε}, para todo d de la clase.
- **De la cota a RH:**
  - el lema de Landau (una transformada de una función ≥ 0 tiene una singularidad en su abscisa) más el signo de los residuos;
  - los ceros de las L(s,ψ) y los de las torcidas L(s,ψχ_d) entran con signos opuestos;
  - la restricción n ≡ 1 (Q) hace que todos los ψ sumen, sin cancelaciones;
  - un argumento de densidad de ceros de las torcidas cuadráticas evita la circularidad.
- **La positividad es Landau, no Guinand–Weil.** Corrijo así lo que dice la nota del 23-11.

## 2. El mecanismo, en 15 pasos

| Pasos | Contenido |
|---|---|
| 1–4 | **Reducción analítica:** Landau, suma sobre primos inertes, no circularidad, densidad de ceros de las torcidas. |
| 5 | **Principio de Chebyshev:** si Δ ≠ 0 es un entero algebraico con p^{e_p} | Δ y |σ(Δ)| ≤ e^U en **cada** inmersión σ, entonces Σ e_p log p ≤ U. |
| 6 | **CM fuerza divisibilidad por primos inertes** (Deuring, reducción supersingular). En un primo inerte, Frobenius actúa como conjugación compleja: «α^{p^h} − conj(α(−p^h τ)) ∈ pR_p» (lema del compañero). |
| 7 | Norma gaussiana, período de Chowla–Selberg y la constante L′/L(1,χ_d) − γ. |
| 8–9 | Determinante de Gram de vectores de levantamientos theta: Hadamard por arriba y fórmula del producto por abajo («un entero no nulo es ≥ 1»), lo que da (M): m·rem ≤ f·a·(log b)^5. |
| 10 | m ≍ √x levantamientos theta. Cada uno añade la divisibilidad una vez más (ganancia **lineal** en m) y los costes son **cuadráticos** en m: de ahí el exponente 1/2. |
| 11–14 | Identidad seesaw, Teoremas A, B y C (CM, L de Hecke, sistemas de Euler). |
| 15 | GRH de Dirichlet, cambiando Q por Q·q_χ. |

**Stepanov** (zeta-paper, I.2, verbatim): la desigualdad puente de Chebyshev «es el análogo aritmético del conteo de ceros con multiplicidad de Stepanov». La «multiplicidad» es aquí **divisibilidad acumulada**.

## 3. Qué se traslada a la paridad de N − p [P]

| Pieza | ¿Depende de que la condición sea de Galois? | Con una condición aditiva («λ(N−p) = −1», «N−p primo») |
|---|---|---|
| Criterio unilateral (paso 1) | La idea no; la versión con Landau sí (necesita series de Dirichlet y ceros) | **La idea se traslada:** nuestro T1 ya es unilateral y no necesita Landau |
| Ortogonalidad, residuos y densidad de ceros (2–4, 15) | Sí | No se traslada |
| **Principio de Chebyshev (5)** | **No** | **Se traslada tal cual** |
| **Gram, Hadamard y fórmula del producto (8–9)** | **No** | **Se traslada tal cual** |
| **Optimización m ≍ √x (10)** | No, en su forma | Se traslada **si** existe un mecanismo de divisibilidad |
| **CM y Frobenius fuerzan la divisibilidad (6, 7, 12, 14)** | **Sí, de forma esencial** | **Es la pieza que falta** |
| Seesaw y Teoremas A, B, C (11–14) | Sí (cuerpo CM E) | No se traslada sin la pieza anterior |

**Conclusión [P].** El esqueleto Chebyshev–Gram–Hadamard–fórmula del producto es agnóstico respecto a la condición. Lo que no se traslada es el **motor que fuerza la divisibilidad**: la acción de Frobenius sobre objetos CM. El puente se reformula así:

> **(D_N), el mecanismo que falta.** Una familia de enteros algebraicos Δ_N ≠ 0 tales que:
> - su tamaño es e^{U(N)} en **todas** las inmersiones;
> - son divisibles por los primos p ≤ N con un orden que refleje λ(N − p), o el carácter compuesto de N − p;
> - U(N) es menor que la suma ponderada correspondiente sobre primos.
>
> Por el principio de Chebyshev, una sola Δ_N así daría la cota **unilateral** que pide T1.

**Unificación con Sawin–Shusterman.** En 𝔽_q[T], Pellet también es Frobenius: el signo de la permutación de Frobenius sobre las raíces de f es el carácter cuadrático de Disc f. En los dos mundos, lo que detecta la paridad es **Frobenius actuando sobre un objeto algebraico ligado al número**. Así P1′ y (D_N) son el mismo problema: encontrar un objeto algebraico intrínseco a N − p sobre el que un «Frobenius» actúe con signo λ(N − p).

## 4. Lema R (reciprocidad): ningún símbolo de Jacobi es el análogo entero de Pellet [T]

**Enunciado.** Sea a ≠ 0 un entero fijo. La función m ↦ (a/m) (símbolo de Jacobi, m impar y positivo) es periódica en m con período que divide a 4|a|. En consecuencia:
- (i) para todo a fijo, la correlación (1/x)·Σ_{m≤x, m impar libre de cuadrados} λ(m)(a/m) tiende a 0. En particular, la proporción de m con λ(m) = (a/m) tiende a 1/2: el símbolo no acierta la paridad mejor que una moneda, ni en todo ℕ ni dentro de una clase;
- (ii) si a = a(p) depende de p y m = N − p, entonces (a(p)/(N−p)) = ε·((N−p)/a(p)), con ε ∈ {±1} función de residuos mod 8. Es un **carácter de N − p módulo a(p)**: no lleva información sobre la factorización de N − p más allá de su clase módulo a(p).

**Prueba.**
- Periodicidad: por la reciprocidad cuadrática y las leyes suplementarias, (a/m) = ε(a, m mod 8)·∏_{ℓ^k ∥ a, ℓ impar} (m/ℓ)^k, donde cada (m/ℓ) depende solo de m mod ℓ. Luego (a/m) depende solo de m mod 4|a| (mod 8|a| como mucho).
- (i): sea M = 8|a| y f(c) = (a/c), que solo depende de la clase c mod M. Entonces Σ_{m≤x} λ(m)(a/m) = Σ_c f(c)·Σ_{m≤x, m≡c (M)} μ²(m)λ(m), donde la restricción «m impar libre de cuadrados» va en el factor μ²(m) y en las clases c impares. Cada suma interior es o(x): en los libres de cuadrados λ = μ, y Σ_{m≤x, m≡c} μ(m) = o(x) equivale al teorema de los números primos en progresiones aritméticas. Hay como mucho M clases, así que el total es o(x).
- (ii): es la misma reciprocidad, aplicada término a término. ∎

**Lectura.** La fórmula de Pellet funciona en 𝔽_q[T] porque Disc f es un **invariante polinómico intrínseco** de f (de sus coeficientes), no un símbolo con módulo variable. Un análogo entero de P1′ tiene que usar un invariante intrínseco de N − p que **no** se reduzca por reciprocidad a una clase de congruencia. Esto **descarta [T]** la búsqueda sobre símbolos de Jacobi o Kronecker con numerador fijo. Con numerador variable a(p) la **reduce** a correlaciones de λ(N − p) con funciones de clases de congruencia de N − p. Esas correlaciones son otra vez el problema de paridad, así que no aportan un mecanismo nuevo y no vale la pena buscarlas por fuerza bruta.

## 5. Qué sigue (fase 2, para acordar con LUMINA)

Candidatos de invariante intrínseco, a contrastar numéricamente con pre-registro (se espera un resultado nulo, que igualmente acota la búsqueda):
- **Polinomio de dígitos:** n = f(b) con f(x) = Σ d_i x^i en base b. Por Stickelberger–Swan, la paridad del número de factores de f mod ℓ es (Disc f / ℓ). ¿Correlaciona λ(n) con (Disc f_n / ℓ) o con el signo de Disc f_n? Hay que recordar que la factorización de f no es la de n (criterio de Cohn: solo una dirección).
- **Formas norma:** n = N_{K/ℚ}(α) en un cuerpo fijo K. λ(n) se escribe con la factorización de α en ideales; ¿hay algún objeto (curva CM, campo de clases) donde Frobenius en α dé ese signo?
- **Pedirle a LUMINA** candidatos de (D_N): enteros algebraicos naturales (resultantes, valores de formas modulares CM en puntos ligados a N, coeficientes binomiales generalizados) cuya divisibilidad por p dependa de N − p.

**No se demuestra Goldbach.** La fase 1 no rompe la paridad: delimita qué hay que inventar.
