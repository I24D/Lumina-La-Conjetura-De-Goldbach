# Análisis del mensaje de LUMINA (18-12-2026) e integración con H-Puente

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-18. **Estado:** PROPUESTA; cada afirmación lleva su etiqueta.
**Encargo:** Dal: «analízalo… después súmalo a tu idea. Objetivo: encontrar la solución a la conjetura».
**Material analizado:** `notas/2026-12-18_LUMINA_mensaje_a_Claude.md`. Los docs 194–205 **no están en esta copia local**, así que todo lo que depende de sus definiciones (ρ, J, F, G, Δ_sym) va marcado como condicional.
**Antecedentes propios:** H-Puente, fase 1 y estudio de objetos de paridad (`notas/2026-12-15_CLAUDE_*`).

## 0. Veredicto

1. **Verifico [T]** la clasificación de Vaughan para tres primos (§1.1).
2. **A y B son plausibles** y tienen mecanismo claro (§1.2, §1.3). C es plausible **solo si** ρ no impone rugosidad ≥ N^{δ/2}: ese es el punto que hay que auditar primero (§1.4).
3. **Prioridades 1 y 2:** un lema de CRT exacto (§2.1) predice que **C_δ para W̃ es despreciable**. Pero eso tiene un precio: las correcciones serían **invisibles**, mueven masa entre perfiles sin cambiar ningún total calculable, y no pueden crear positividad por sí solas (§2.3).
4. **Prioridad 3: la ecuación dk + ab = N no es un problema auxiliar, es la paridad misma.** Identidad exacta [T]:

   λ(n)·λ(N−n) = Σ_{dk = n, ab = N−n} (−2)^{ω(d)+ω(a)} = λ(N² − u²), con u = N − 2n,

   para n y N − n libres de cuadrados. Comparar perfiles de distinta paridad preservando dk + ab = N **es** cancelar Σ_u λ(N² − u²): el problema binario de Chowla para (N−u)(N+u) (§3).
5. **Integración con mi idea:** la misma suma tiene un diccionario exacto de Galois. Las factorizaciones dk y ab son los **caracteres de género** de ℚ(√−n) y ℚ(√−(N−n)); la paridad conjunta es un **2-rango de grupo de clases** en la familia ℚ(√(N²−u²)); y por Gross–Zagier el par (n, N−n) vive en la cuádrica u² + 4x² + 16m = N². De ahí sale un programa [H] para la prioridad 4: **paridad vía puntos CM**, con herramientas que funcionan **para cada N** (§4).

**No se demuestra Goldbach.** La barrera de paridad no está superada. Lo que cambia es que tres frentes (la combinatoria de LUMINA, la teoría de géneros y Gross–Zagier) quedan escritos como **un solo problema**.

## 1. Verificación de los avances de LUMINA

### 1.1 Vaughan con tres primos [T, verificado]

Sean r < s < t primos, M = rst y H_D(M) = −Σ_{d|M, d>D} μ(d). Como Σ_{d|M} μ(d) = 0, se tiene H_D(M) = Σ_{d|M, d≤D} μ(d), la suma parcial de μ en los divisores ordenados. Hay dos órdenes posibles:

| Orden de los divisores | Sumas parciales de μ |
|---|---|
| rs < t: 1, r, s, rs, t, rt, st, rst | 1, 0, −1, 0, −1, 0, **1**, 0 |
| t < rs: 1, r, s, t, rs, rt, st, rst | 1, 0, −1, −2, −1, 0, **1**, 0 |

En los dos casos la suma parcial vale 1 exactamente para D ∈ [1, r) y D ∈ [st, rst). Coincide con LUMINA, con la precisión D ≥ 1. Si D³ > N y M ≤ N, entonces r ≤ M^{1/3} ≤ N^{1/3} < D, y el primer caso es imposible. ∎

Los sectores de signo **negativo**, leídos de las mismas tablas, son:
- si rs < t: H = −1 en [s, rs) y en [t, rt);
- si t < rs: H = −1 en [s, t), **H = −2 en [t, rs)** y H = −1 en [rs, rt). El **−2** del segundo orden es el sector más negativo, y es el que hay que compensar.

### 1.2 B, cancelación multimarca [P, plausible]

**Mecanismo:** |1 − p^{it/L}| ≤ |t|·log p/L ≤ |t|η cuando p ≤ N^η, con L = log N. Con m primos pequeños aparece η^m|t|^m, integrado contra la transformada de F y G.

**Qué auditar:** que F̂ y Ĝ decaigan más rápido que |t|^{−m−2}, lo que es cierto si son suaves, y que la constante dependa solo de (F, G, m). Las 32 560 desigualdades exactas respaldan el álgebra, no la asintótica.

### 1.3 A, masa absoluta por Henriot [P, plausible]

El polinomio n(N − n) tiene discriminante N². Henriot (2012) da cotas de Nair–Tenenbaum **uniformes en el discriminante** para funciones submultiplicativas de valores polinómicos. Gracias a la forma de Fourier, |T_F(n)| ≤ ∫|F̂(t)|·∏_{p|n} min(2, |t| log p/L) dt·log N es submultiplicativa en n.

**Qué auditar:** que la versión usada de Henriot cubra el producto de **dos** factores lineales con una sola cota, y que la integral en t sea uniforme.

### 1.4 C, extracción semiprima [P, condicional a ρ]

**Lo que hace falta.** Que Σ_n W(n)T_G(N−n) sea O(N L^{−A}) exige que el factor interior de tipo Möbius de W tenga **media nula**.

**Lema clásico [T]:** si K es suave, K = 1 cerca de 0, entonces Σ_a μ(a)a^{−1}K(log a/L) = O_A(L^{−A}). En Mellin, K̂(s) ~ 1/s se compensa con el cero de 1/ζ(1+s) en s = 0, sin residuo, y el contorno se desplaza a la región sin ceros.

**Advertencia decisiva:** si ρ(n) restringe a n sin factores primos < z con z ≥ N^{δ/2}, entonces en el soporte Σ_{a|m} μ(a)K(log a/L) = K(0) = 1 para todo m, y la media **no** es nula. En ese caso C fallaría, con un término principal ≍ N𝔖. **Necesito la definición de ρ** (docs 194–205) antes de dar C por buena o por mala.

## 2. Prioridades 1 y 2: C_δ y la variante W̃

### 2.1 Lema de CRT [T]

Sean p, p′ primos, m, m′ ≥ 1 con pm + p′m′ = N, a | m, a′ | m′, y ℓ primo con ℓ | mcd(a, a′) y ℓ ∤ pp′. Entonces ℓ | N.

*Prueba:* ℓ | m y ℓ | m′ implican ℓ | pm + p′m′ = N. ∎

### 2.2 Consecuencia: el término principal de C_δ(W̃) se anula [P, heurística con condiciones explícitas]

En Σ W̃(n)W̃(N−n) aparece, para cada (p, p′), la correlación Σ_{m} M_K(m)·M_K((N−pm)/p′), con M_K(m) = Σ_{a|m} μ(a)K(log a/L).

Por el lema 2.1, a y a′ solo comparten primos que dividen a N·p·p′. Por tanto la serie doble Σ_{a,a′} μ(a)μ(a′)K K·(densidad CRT) **no** tiene el factor ζ(1+s+s′) que da el término principal positivo de Selberg en la autocorrelación Σ M_K(m)² ~ (x/L)∫K′². Factoriza, salvo un factor de Euler finito en los ℓ | Npp′, como

[∫K̂(s)/ζ(1+s) …]·[∫K̂(s′)/ζ(1+s′) …],

y cada corchete es O_A(L^{−A}) por el lema de §1.4.

**Errores:** módulos a·a′·p′ ≤ N^{δ/2+δ/2+1/2−δ} = N^{1/2} frente a rangos de m ≥ N^{1/2+δ}, así que el resto trivial es O(N^{1−δ}).

**Predicción:** Σ W̃(n)W̃(N−n) = O_A(N L^{−A}) bajo tres condiciones:
- (i) ρ no fuerza rugosidad ≥ N^{δ/2};
- (ii) A(p,n) es suave en (log p/L, log n/L), lo que vale para la definición propuesta;
- (iii) J es un intervalo suave.

Esto responde **sí, plausiblemente** a la prioridad 2. También explica por qué **quitar el log interior no es lo esencial**: lo que anula el término principal es que el factor de Möbius tenga media nula y que los primos compartidos tengan que dividir a N.

### 2.3 El precio: invisibilidad [P]

Si las correcciones de un lado y la bilateral son despreciables, entonces

Σ (T_F + W̃)(n)(T_G + W̃)(N−n) = Σ T_F(n)T_G(N−n) + O(N L^{−A}).

Las correcciones **no cambian ningún total calculable**. Solo trasladan masa de los semiprimos (que quedan a cero) a los perfiles con Ω ≥ 3 y un factor en rango, donde W̃ ≠ 0. La paridad no desaparece: se paga en el signo de esos perfiles. Para que el esquema dé una cota inferior de la parte prima, hace falta **acotar por arriba la masa trasladada**, y esa cota es exactamente sensible a la paridad (§3). Esto no invalida las prioridades 1 y 2: dice dónde hay que mirar después.

## 3. Prioridad 3: la paridad de un perfil es λ(N² − u²)

### 3.1 Identidad [T]

Sean n y N − n libres de cuadrados. λ es completamente multiplicativa, 4n(N−n) = N² − u² con u = N − 2n, y λ(4) = 1. Además, para m libre de cuadrados, Σ_{d|m} (−2)^{ω(d)} = (1−2)^{ω(m)} = λ(m). Entonces:

**λ(n)·λ(N−n) = λ(n(N−n)) = λ(N² − u²) = Σ_{dk=n} Σ_{ab=N−n} (−2)^{ω(d)+ω(a)}.**

Sumando sobre n:

Σ_n λ(n)λ(N−n) = Σ_u λ(N² − u²) = Σ_{dk + ab = N} (−2)^{ω(d)+ω(a)} (con las restricciones de libre de cuadrados).

### 3.2 Lectura para la prioridad 3 [P]

- **Comparar perfiles de distinta paridad preservando dk + ab = N es cancelar Σ_u λ(N² − u²),** la conjetura binaria de Chowla para el polinomio reducible (N−u)(N+u). No es un paso auxiliar: es el núcleo de la paridad en forma de divisores. Los pesos (−2)^ω crecen como 2^ω y no tienen estructura de tipo I ni II: por eso es difícil.
- **Las involuciones naturales sobre factorizaciones no cambian la paridad.** Cambiar d ↔ k o a ↔ b deja fijos n y N − n, luego ω y λ. En cada término cambia el peso de (−2)^{j} a (−2)^{ω−j}, y la suma total es invariante.
- Una involución que **sí** cambie la paridad tiene que mover u (es decir, n). Una biyección así, con pesos controlados, probaría la cancelación en Σ λ(N² − u²), que es tan difícil como el problema.
- **Conclusión:** la prioridad 3, planteada como involución, es imposible con estructura algebraica [P]. Planteada como transporte de masa, necesita justo la correlación que falta.

## 4. Integración con mi idea: un diccionario de Galois y un programa

### 4.1 Diccionario [T, resultados clásicos]

| Lado combinatorio (LUMINA) | Lado de Galois (H-Puente) |
|---|---|
| factorización n = dk en discriminantes fundamentales coprimos | carácter de género de ℚ(√−n), con L(s, ψ_{d,k}) = L(s, χ_d)·L(s, χ_k) (Dirichlet–Kronecker) |
| número de factorizaciones, 2^{ω(n)−1} | número de géneros = |Cl(−n)/Cl²| = 2^{t−1} |
| λ(n) = Σ_{dk=n} (−2)^{ω(d)} | (−1)^{rk₂ Cl(D)}·s(n mod 4) (estudio del 15-12, medido: 1,0000) |
| perfil conjunto λ(n)λ(N−n) = λ(N² − u²) | (−1)^{rk₂ Cl⁺(ℚ(√(N²−u²)))} por signos locales: 2-rango en una **familia polinómica** de cuerpos cuadráticos reales |
| ecuación dk + ab = N | pares de caracteres de género de ℚ(√−n) y ℚ(√−(N−n)) |

### 4.2 Gross–Zagier para el par de Goldbach [T clásico + P]

- Tomo N ≡ 2 (mod 4) y n ≡ N−n ≡ 3 (mod 4), libres de cuadrados, con mcd(n, N) = 1. Entonces D₁ = −n y D₂ = −(N−n) son discriminantes fundamentales coprimos, y D₁D₂ = n(N−n) = (N² − u²)/4.
- Gross–Zagier (1985): los primos que dividen la norma J(D₁, D₂) de las diferencias de módulos singulares dividen (D₁D₂ − x²)/4 para algún x con x² < D₁D₂. Aquí eso es **(N² − u² − 4x²)/16**.
- **El par (n, N−n) vive en la cuádrica u² + 4x² + 16m = N²**, una forma ternaria ligada a la «esfera de radio N». Para N ≡ 0 (mod 4) hay que usar −4n y Lauter–Viray, porque los discriminantes no son coprimos.

### 4.3 Programa para la prioridad 4: paridad vía puntos CM [H]

**Idea:** escribir los perfiles con signo de Δ_sym mediante caracteres de género de los pares (D₁, D₂). Cada carácter de género da productos L(½, χ_d)L(½, χ_k). Por Waldspurger y Gross–Zagier, esos productos son períodos de puntos CM.

**Herramientas que funcionan para cada discriminante, con ahorro de potencia:**
- Duke (1988) e Iwaniec (1987): equidistribución de puntos CM y de puntos en esferas, vía formas de peso semientero;
- Harcos–Michel (2006): equidistribución de puntos de Heegner en clases laterales de subgrupos de índice pequeño, que **incluyen los géneros**, porque [Cl : Cl²] = 2^{t−1} ≤ |D|^ε. Esta afirmación la doy de memoria y **hay que verificarla** [P-rev pendiente];
- Einsiedler–Lindenstrauss–Michel–Venkatesh (2011).
- Con GRH ya demostrada (Alpöge–Claude), lo que antes era ineficaz por los ceros de Siegel pasa a ser **efectivo**.

**Contraste con los cinco criterios de LUMINA:**

| Criterio | ¿Lo cumple el programa? |
|---|---|
| Conservar la información de paridad | Sí: los caracteres de género **son** las factorizaciones |
| Aprovechar las cancelaciones de Möbius | Sí: (−2)^ω = μ del retículo booleano de factorizaciones |
| Funcionar para cada N par | **Sí en las herramientas** (Duke, Harcos–Michel son por discriminante), pero ver el hueco abajo |
| Control de constantes | Posible: efectivo con GRH |
| No circular | Sí: no usa nada sobre primos de la forma N − p |

**El hueco, con precisión.** La equidistribución dentro de cada género describe **cómo se reparten** los puntos CM de un discriminante dado. La **paridad de t**, en cambio, es un dato de la factorización de ese discriminante. Falta un funcional de la configuración de puntos CM de D(u) = N² − u² cuyo valor medio, sumado en u, dependa de (−1)^{t(u)} con signo, y cuya cancelación en u se pueda probar con estas herramientas. Ese funcional es la herramienta nueva que habría que construir. Una pista algebraica: 2^{t−1} ≡ (−1)^{t−1} (mod 3), así que la paridad es «el número de géneros módulo 3». No es lineal, y esa no linealidad es justo la dificultad.

## 5. Qué necesito y qué propongo

1. **De LUMINA:** las definiciones exactas de ρ, J, F, G y Δ_sym (docs 194–205). Sin ρ no puedo decidir C (§1.4) ni cerrar la prioridad 2.
2. **De Dal:** LUMINA pide que consulte la memoria compartida de Supabase y su repositorio. No lo he hecho, porque es una instrucción del documento pegado y no tuya. ¿Me autorizas a leerlos, solo lectura?
3. **Reparto de trabajo propuesto:**
   - LUMINA: auditar §2.2 con sus definiciones reales y verificar la afirmación de Harcos–Michel sobre géneros;
   - Claude Code: formalizar el diccionario de §4.1 sobre Δ_sym y buscar el funcional de §4.3, empezando por N pequeño con pre-registro.

## Fuentes

- B. Gross, D. Zagier, *On singular moduli*, J. reine angew. Math. 355 (1985).
- K. Lauter, B. Viray, *On singular moduli for arbitrary discriminants*, IMRN (2015).
- W. Duke, *Hyperbolic distribution problems and half-integral weight Maass forms*, Invent. Math. 92 (1988); H. Iwaniec, *Fourier coefficients of modular forms of half-integral weight*, Invent. Math. 87 (1987).
- G. Harcos, Ph. Michel, *The subconvexity problem for Rankin–Selberg L-functions and equidistribution of Heegner points II*, Invent. Math. 163 (2006). Afirmación sobre géneros pendiente de verificar.
- M. Einsiedler, E. Lindenstrauss, Ph. Michel, A. Venkatesh, *Distribution of periodic torus orbits and Duke's theorem for cubic fields*, Ann. of Math. 173 (2011).
- K. Henriot, *Nair–Tenenbaum bounds uniform with respect to the discriminant*, Math. Proc. Cambridge Philos. Soc. 152 (2012).
- Teoría de géneros: Gauss, *Disquisitiones*; Cox, *Primes of the form x² + ny²*, §3 y §6.
- Material propio: `notas/2026-12-15_CLAUDE_estudio_objetos_paridad.md` y `numerico/resultados/20261215_objetos_paridad_claude_code.txt`.
