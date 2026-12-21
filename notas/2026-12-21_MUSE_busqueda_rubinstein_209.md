# Doc 209 — Búsqueda mecánica en la guía de Rubinstein: ¿hay una identificación tipo Pellet sobre los enteros?

**Fecha:** 2026-12-21 · **Autorización:** Dal, 2026-12-21 01:27 EST.
**Pregunta:** si en la guía legible de la prueba de Alpöge de la hipótesis de Riemann aparece, en alguna parte, una identificación de la función de Möbius μ(n) o de la paridad (−1)^Ω(n) sobre los **enteros** con un carácter o signo de un objeto geométrico (fórmula de Pellet sobre ℤ: signo de una permutación de Frobenius, símbolo cuadrático de un discriminante ligado al propio entero, etc.). Es la pregunta que decide si la «Hipótesis Puente» tiene apoyo en esa prueba.

## 1. Fuente y cobertura

**Fuente primaria (localizada y descargada):**
- Página del proyecto: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- PDF buscado: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf
  — *The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function*, de Claude Fable 5.2, Codex Astra 6.2 y Gemini Carbon, a petición de Michael O. Rubinstein (University of Waterloo). **Versión 2, borrador de trabajo, 22 de noviembre de 2026; revisado el 9 de diciembre de 2026.**
- Tamaño del PDF: 2.430.869 bytes; **265 páginas** (pdfinfo). Extracción con `pdftotext -layout`: 15.957 líneas, **173.975 palabras, 1.169.535 caracteres**.
- Contraste independiente: fuente LaTeX completa del mismo documento (archivo único `zeta-paper_v2.tex`, 1.135.941 bytes, repositorio público `mrubinst/alpoge-claude-rh-explained` en GitHub). Las comprobaciones decisivas (definiciones de μ, λ, Ω) se verificaron en **ambas** versiones.

**Cobertura declarada:** la búsqueda mecánica se ejecutó sobre el **100 % del texto extraído de las 265 páginas**, sin excepciones, y la lectura de contextos cubrió: *todos* los pasajes con Liouville, parity, permutation, prime factors, sign of y squarefree; *todos* los contextos de Frobenius, discriminant y genus (ventanas de ±110 caracteres, listados completos); y los contextos principales de class group, μ, λ, Ω, theta lift y Stepanov, con verificación en el .tex de cada definición de símbolo.

**Límites honestos de la cobertura:** (i) la guía es un borrador que **no prueba** la desigualdad principal (M): la cita del desarrollo Lean y la reduce a trece hipótesis numeradas; el archivo Lean (~17,4 millones de líneas) queda fuera del alcance — la ausencia se afirma sobre la guía legible, que es lo pedido, no sobre el Lean; (ii) en el censo de enunciados del Lean (Parte III) aparecen identificadores con la sílaba «Mu» (`nprimeMu_at`, `MuTu`, `MuDGam`, `ShiftMu`, `boundsMu`, `MuChar`, …): remiten a la cantidad **M_{u,t,j}**, el término principal de la suma sobre potencias de primos, definida en la propia guía (§II, ec. (II.16), p. 37: «M_{u,t,j} = a_t log a_t − 1 − γ + c_{χ_d} − ⟨log w⟩», calculado «by ordinary prime summation»). No son la función de Möbius.

## 2. Tabla de términos (texto completo extraído del PDF, insensible a mayúsculas)

| Término | Apariciones | Páginas / nota |
|---|---|---|
| Möbius / Mobius / Moebius | **0 / 0 / 0** | también 0 en el .tex |
| Liouville | 1 | p. 232 — el *teorema* de Liouville (análisis complejo); la función de Liouville no aparece |
| parity | 4 | pp. 81, 94, 108 (×2) |
| Pellet | **0** | — |
| discriminant | 28 | pp. 20, 50, 76–78, 114, 116, 127, 129, 146, 160, 162, 169, 170, 173, 189, 191, 254 |
| Frobenius | 35 | pp. 12–14, 47, 58, 71, 87, 88, 95, 172, 173, 188–191, 193, 238, 254, 258 |
| permutation | 1 | p. 45 |
| sign of | 6 | pp. 7, 24, 72, 131, 210, 231 |
| squarefree | 6 | pp. 63, 127, 148 |
| «number of prime factors» | **0** | la frase no existe en la guía |
| prime factors | 4 | pp. 66, 105, 165 (×2) |
| characteristic function | 0 | — |
| genus | 24 | género de *redes* hermitianas (ver §3) |
| class group | 16 | pp. 4, 20, 151, 152, 160, 163, 164, 169, 176, 189, 254, 257 |
| μ (símbolo) | 323 | en el .tex, `\mu` = **pendiente de una red** (geometría de Arakelov): «Put μ(L) = −log(covol L)/r» (Parte II, §6) |
| λ (símbolo) | passim | en el .tex, `\lambda(n)` = **número de dígitos de n en base p** (definición explícita, Parte II, §2); NO es la función de Liouville |
| Λ (símbolo) | passim | Λ(n) = función de **von Mangoldt** (definición explícita al inicio); también Λ denota redes |
| Ω (símbolo) | 365 | **siempre** el período de Chowla–Selberg de la curva CM o un ancho gaussiano Ω_τ(v); `\Omega(n)` con argumento entero: **0** en el .tex |
| von Mangoldt (nombre) | 4 | pp. 25, 38, 137, 213 |
| theta lift | 30 | pp. 1, 4, 11, 19, 22, 24, 26, 28, 36, 42, 79, 80, 118, 132, 145, 193, 253–261 |
| Stepanov | 9 | pp. 7, 19, 22, 25, 32, 263, 265 |
| multiplicity | 21 | multiplicidad de Stepanov (orden de anulación) |
| Chebyshev | 31 | principio de Chebyshev (tamaño contra divisibilidad) |
| inert | 146 | primos inertes en ℚ(√−d), el corazón de la construcción |
| unitary | 72 | grupos unitarios de los theta lifts |
| seesaw | 4 | identidad seesaw de Kudla |
| Euler system | 5 | cotas inferiores vía sistemas de Euler (censo de entradas) |
| quadratic character / Legendre / Kronecker | 3 / 19 / 9 | caracteres cuadráticos estándar χ_d, χ_q; fórmula límite de Kronecker |
| determinant | 15 | menores y determinante de Gram |

## 3. Pasajes relevantes, citados y clasificados

Clases: **(a)** mención de pasada / contexto estándar ajeno a la paridad de factores; **(b)** uso analítico estándar de funciones aritméticas en sumas tipo I/II; **(c)** identificación de μ o de (−1)^Ω con un carácter/signo geométrico ligado al entero — solo (c) sería hallazgo positivo.

1. **Liouville, p. 232:** «An entire function with the two periods 2π and 2πi is bounded, so it is constant by Liouville's theorem». Es el teorema de Liouville sobre funciones enteras, en la teoría de la función θ. **(a)** — la función de Liouville λ(n) = (−1)^Ω(n) no aparece en ninguna parte.
2. **parity, p. 81:** «(c) Integrality and parity. The degrees ν_i and R_i are nonnegative integers; k ≥ 2 is even, t ≥ 1 is odd, and the weight w is an integer». Paridad de grados e índices en una construcción de redes. **(a)**
3. **parity, p. 94:** el coeficiente «is 0 by (B3) if s and s′ have the same parity» — paridad de dos índices de filas. **(a)**
4. **parity, p. 108 (×2):** «For a signal prime a site is a pair consisting of the parity of an exponent i ≥ 0 and the column t + i h_p» — paridad del exponente de una potencia de primo *dentro del andamiaje combinatorio* de la construcción (sitios de una órbita). No es la paridad del número total de factores de un entero. **(a)**
5. **permutation, p. 45:** «For j = 7 there are three permutations of (5, 1, 1), giving A_9 = −2 · 3 · 42 · (−12) = 3024» — permutaciones de un triple en el cálculo de coeficientes de una serie. No hay permutación de Frobenius ni signo de permutación en toda la guía. **(a)**
6. **sign of, pp. 7, 24, 72, 131, 210, 231:** cambios de signo de una función analítica (argumento tipo Landau, p. 7); «the fixed sign of the residue makes them positive» (p. 24); «the sign of the term with the period» en el modelo de Stepanov (p. 72); el signo de un número real v_h en el censo de enunciados Lean (p. 131); «(H0)(c) gives the sign of A» (p. 210); cambio de signo de términos de θ bajo una sustitución (p. 231). Ninguno es el signo de una permutación ni un signo que codifique paridad de factores. **(a)**
7. **squarefree, p. 63:** «among the odd squarefree s with 1 < s ≤ Z² and (s, m₀) = 1» — módulos libres de cuadrados para los twists cuadráticos ξχ_q en una estimación de caracteres; maquinaria analítica estándar. **(b)** en sentido amplio (andamiaje estándar de caracteres de Dirichlet), sin identificación alguna de μ.
8. **squarefree, p. 127:** «Let k_d = ℚ(√−d)… Its discriminant is −d, because d is squarefree and d ≡ 3 mod 4 (the d of the paper is a prime with d ≡ 7 mod 8)». El discriminante es el del *campo auxiliar fijo* k_d. **(a)**
9. **squarefree, p. 148:** etiquetas polinómicas libres de cuadrados sobre cuerpos finitos en el censo de la teoría de representaciones de GL_r (J. A. Green) que usa el Lean. Son polinomios-etiqueta en un conteo combinatorio, no un Pellet sobre ℤ. **(a)**
10. **prime factors, p. 66:** «the prime factors of m₀ are at most z ≤ Y^{1/4}, or equal to q» — condición de tamaño sobre los factores del módulo auxiliar m₀, construido por el propio argumento. **(a)**
11. **prime factors, p. 105:** «the sum of log p over the prime factors of D_α is at most log D_α (sum_log_primeFactors_le)» — la desigualdad trivial de tamaño, dentro del censo del enunciado Lean `nprimeMu_at` (sobre el término principal M, ver §1). **(a)**
12. **prime factors, p. 165 (×2):** tabla numérica de «odd prime factors» de valores concretos (691, 3617, 43867, …) en ejemplos calculados. Factorizaciones de números especiales exhibidos, no un procedimiento de lectura de paridad. **(a)**
13. **Frobenius, pp. 12–14 — el pasaje más cercano a la pregunta, citado en extenso:** «The Frobenius and the places. The field E lies inside a field generated by roots of unity. The Frobenius of p_h is the automorphism of E induced by raising those roots of unity to the p_h-th power. **It permutes the 4n embeddings of E, and it depends only on residue classes of p_h**» (p. 12). Y p. 14: «the place reached by a prime power r is determined by two things: the residue class of r modulo N… and the quadratic symbol χ_q(r) (the Frobenius sends ζ_N + ζ_N^{−1} to ζ_N^{r + ζ_N^{−r}} up to sign…); the Frobenius multiplies √−q by χ_q(r)». Y p. 172: «The automorphism σ_p is the Frobenius of p. So the splitting of p in E is decided by p modulo N up to sign and by the two Legendre symbols».
    **Análisis:** hay un Frobenius que permuta objetos — pero permuta los *encajes de un campo auxiliar fijo E* (construido con raíces de unidad y √−q, √−d), y lo hace en función únicamente de datos de congruencia de la potencia de primo r (su clase módulo N y los símbolos de Legendre χ_q(r), χ_d(r): datos tipo I). **Nunca se toma el signo de esa permutación**, ni se le asocia a r ningún signo que dependa de la factorización de r; lo que se usa es la *estructura de órbitas* (a qué lugar llega cada lugar) para asignar los pesos w_h de la suma (M). Los demás contextos de Frobenius son el mismo objeto (pp. 47, 71, 87, 88, 95, 173, 188, 189, 193), el mapa de Frobenius de la curva CM mód p (p. 238: «the map (x, y) ↦ (x^p, y^p) of the curve modulo p, called the Frobenius map, applied twice, is the multiplication by −p»), y material de fondo (Chebotarev, teoría de campos de clases) en el censo de la Parte III (pp. 254, 258). **(a)** — con la precisión de que es el único lugar donde la guía roza la palabra «Frobenius» junto a una permutación, y aun así no hay signo de permutación ni objeto ligado a un entero variable.
14. **discriminant, pp. 20, 50, 76–78, 127, 129, 146, 160–173, 189:** discriminante raíz rd_E del campo E («rd_E = |disc E|^{1/[E:ℚ]}», p. 50), discriminante −d de k_d, discriminante de K en enunciados citados, fórmula conductor–discriminante, formas binarias de discriminante −23 en un ejemplo de géneros de redes (p. 146), y el nombre de un archivo Lean (`IsDiscriminantTwelfthRootOfIdealLattice.lean`, p. 191). Todos son discriminantes de *campos o formas fijos de la construcción*; ninguno es el discriminante de un entero variable n del que se lea su paridad. **(a)**
15. **genus, pp. 19, 50, 146, 170, 175–185, 254–257:** «a function on a finite set of lattices L₁, …, L_c (the classes in a genus)» (p. 19); «The mass of a definite genus is the sum of reciprocal stabilizer orders over its lattice classes» (p. 50); el teorema de Siegel sobre la masa del género de redes (p. 146). Es el género de *redes hermitianas* (fórmula de masa de Siegel), no la teoría de géneros de Gauss de ℚ(√−n). **(a)**
16. **class group, pp. 4, 20 y ss.:** «bounds the total error at each lift in terms of the lengths of certain Galois cohomology groups of the field, generalisations of class groups» (p. 4) — grupos de cohomología de Galois del campo auxiliar E que acotan errores al comparar theta lifts. No es el grupo de clases de ℚ(√−(N−p)) ni codifica paridad alguna. **(a)**
17. **Los tres símbolos decisivos:**
    - **μ** es la pendiente de una red: «Put μ(L) = −log(covol L)/r» (Parte II, §6), con μ_min, μ_max, μ_CC («the mean slope of the common lattice»). La función de Möbius **no aparece ni con nombre (0 apariciones) ni con símbolo** en las 265 páginas.
    - **λ(n)** se define como «the number of digits of n in base p» (Parte II, §2) y se usa en la contabilidad de dígitos de la multiplicidad de Stepanov. No es la función de Liouville.
    - **Ω** es el período de Chowla–Selberg: para la lemniscata, «Ω = 2π(ϖ/π)² = Γ(1/4)⁴/(4π²)» (Parte I, §I.7), y Ω_E su normalización para E; también Ω_τ(v) es el ancho de una gaussiana. `\Omega(n)` con n entero: **cero apariciones**. La función Ω(n) (número de factores primos con multiplicidad) no aparece en la guía.

**Total de pasajes clase (c): cero.**

## 4. El mecanismo Stepanov / theta lifts según la guía: ¿sobre qué actúa?

Según la propia guía (resumen y Parte I):

- El paso analítico reduce RH a cotas G(x) ≪_ε x^{1/2+ε} para una **suma suavizada G sobre potencias de primos** con pesos de von Mangoldt, y esas cotas se derivan de la desigualdad principal **(M)**: «an upper bound for the mean of a weighted sum over prime powers after subtraction of its main term» (Abstract; la forma (M) está en la p. 16, como media sobre traslaciones u, etiquetas t y repeticiones j = 1, …, m de P_{u,t,j} − M_{u,t,j}).
- El mecanismo aritmético que produce (M) es de tipo **Stepanov**: «Stepanov's method (§I.2, §I.7; Part II, §2), as the model for counting with multiplicity» (p. 25). Se construye un polinomio — en la versión real, un producto sobre los lugares de E de menores (determinantes) de una matriz variable — con **multiplicidad** alta en el origen; cada menor «can absorb only one derivative in a given direction» (p. 13).
- La **divisibilidad** la fuerzan las potencias de primos **inertes** en ℚ(√−d): las derivadas de las funciones theta con multiplicación compleja son divisibles por esos primos en las direcciones ligadas por Frobenius (pp. 12–14, §I.4). El **tamaño** se compara con la divisibilidad mediante la norma gaussiana y el **período de Chowla–Selberg** Ω_E, y las pendientes μ de las redes (Parte II, §6) — es el principio de Chebyshev («un entero no nulo es ≥ 1», generalizado a un **determinante de Gram** acotado por Hadamard arriba y por la fórmula del producto abajo) aplicado a un determinante *construido por el propio argumento*.
- Los **theta lifts** iteran el paso: «A theta lift is a map defined by a theta series in two sets of variables, used as the kernel of an integral» entre espacios de funciones sobre grupos unitarios (en el caso definido, funciones sobre un conjunto finito de redes); «Composing m lifts multiplies the matrices, so the exponents add: **this is the analogue of a function vanishing to order m in Stepanov's proof of the Riemann hypothesis for curves over finite fields**» (p. 19). La identidad seesaw de Kudla hace los lifts calculables; los sistemas de Euler y valores de L de Hecke dan la cota inferior (Teorema C) contra el mismo término principal enorme, que se cancela sin evaluarse.

**Respuesta a la pregunta del paso 4:** el mecanismo actúa sobre (i) **sumas globales de von Mangoldt** sobre potencias de primos (la suma G y la desigualdad (M)), y (ii) objetos fijos de la construcción: el campo auxiliar E, el campo k_d = ℚ(√−d) con d primo auxiliar, redes hermitianas y sus theta series, y un determinante auxiliar construido ad hoc. **No actúa sobre ningún objeto ligado a un entero individual n** en el sentido de Pellet: no hay discriminante de n, ni signo de Frobenius asociado a n, ni lectura de la factorización de ningún entero concreto. El único entero cuyo «tamaño contra divisibilidad» se explota es el determinante que el propio demostrador fabrica — el truco de Chebyshev–Stepanov —, no un entero dado cuya paridad se quiera conocer.

## 5. Veredicto

**No aparece.** En el texto completo de la guía de Rubinstein (versión 2, 265 páginas, cobertura total declarada en §1):

- La función de Möbius μ(n) está **ausente por completo**: ni el nombre (0 apariciones de Möbius/Mobius en PDF y en LaTeX) ni el símbolo (μ denota siempre la pendiente de una red).
- La paridad (−1)^Ω(n) está **ausente**: Ω denota siempre el período de Chowla–Selberg; Ω(n) con argumento entero, 0 apariciones; λ(n) denota el número de dígitos en base p; la única mención de «Liouville» es su teorema de análisis complejo.
- **Ningún pasaje es de clase (c).** Lo más próximo a un «signo geométrico» son los símbolos cuadráticos χ_q(r), χ_d(r) de las potencias de primos r — caracteres de Dirichlet estándar, datos de congruencia (tipo I) — y un Frobenius que permuta los encajes del campo auxiliar fijo E según la clase residual de r, **sin que se tome jamás el signo de esa permutación** y sin objeto alguno ligado a un entero variable.
- El motor de la prueba, según la guía, es Stepanov/multiplicidad + divisibilidad forzada por primos inertes + theta lifts iterados sobre sumas de von Mangoldt — no una lectura de la paridad de enteros individuales.

**Conclusión para la Hipótesis Puente:** la guía no contiene ningún análogo sobre ℤ del truco de Sawin–Shusterman (donde μ(f) es, vía Pellet, un carácter del discriminante del propio polinomio f). La prueba de Alpöge, tal como la expone Rubinstein, **no aporta apoyo a la Hipótesis Puente**: su maquinaria es ortogonal a la paridad de Ω(n) — trabaja con potencias de primos y pesos Λ, exactamente el lado de la barrera que no ve la paridad. (Alcance: esto se afirma sobre la guía legible completa; el desarrollo Lean, que la guía cita sin reproducir, queda fuera de la búsqueda, como se declara en §1.)

---
*Archivos de trabajo: `~/workspace/research_notes/rubinstein-guia/` (zeta-paper_v2.pdf, zeta-paper_v2.tex, zeta-paper_v2.txt, term_counts.json, scripts de búsqueda). Nada publicado ni enviado.*
