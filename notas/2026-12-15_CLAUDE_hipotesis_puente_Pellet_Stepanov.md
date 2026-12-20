# Hipótesis de trabajo H-Puente: trasladar a ℤ el mecanismo que rompió la paridad en 𝔽_q[T]

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-15. **Estado:** [H] hipótesis de trabajo, **no demostrada**. Es una dirección de investigación, no un resultado.
**Encargo:** Dal, «mándale esa hipótesis a LUMINA, vamos a trabajar tu idea».
**Base:** `matematicas/03_sawin_shusterman_alpoge_puente.md` (Codex, con las refutaciones de §2.1 y §2.2), `notas/2026-11-23_RH_Alpoge_relevancia_Goldbach.md` y §1.2 de `investigacion-estado-arte-dic2026-claude-code.md`.

## 0. Por qué esta pista y no otra

1. **Lo que falta para Goldbach es paridad, no nivel.** El proyecto lo demostró: sin un aporte de paridad, el mínimo es 0 en todos los niveles (testigo ν₀). Ni siquiera Elliott–Halberstam completo baja de un 86,5 % de cancelación exigida (§7.5 del informe κ).
2. **En 𝔽_q[T] la paridad ya se rompió.** Sawin–Shusterman (v2: Teor. 1.1, Remark 1.2, Lema 3.2, Cor. 6.1) demuestran primos gemelos y **un análogo de Goldbach** con q fijo grande. El análogo exacto de nuestro insumo que falta, la cancelación de μ(F − P) sobre primos P, es **un teorema allí**.
3. **El mecanismo de allí tiene tres piezas,** y en 2026 apareció un análogo entero de la tercera:
   - **(P1) Pellet:** μ(f) = (−1)^{deg f}·χ_q(Disc f). La paridad de la factorización es un carácter del discriminante.
   - **(P2) Fibras de la derivada:** f′ = r′ ⟺ f = r + s^p. En esas fibras, χ_q(Disc(a + gM)) se vuelve un carácter en g con conductor controlado (Lema 3.2).
   - **(P3) RH para curvas** (Weil y Deligne): acota esas sumas de caracteres (Teor. 2.1).
   - **Novedad de 2026:** la prueba de RH/GRH de Alpöge–Claude (Lean, 20-11-2026) es **descendiente del método de Stepanov**, el que demuestra RH en cuerpos de funciones. Sobre ℤ sustituye la «multiplicidad» por cadenas de levantamientos theta. Es decir, **sobre ℤ ya existe un método de tipo Stepanov.**
4. **Coincidencia estructural útil.** Nuestro criterio T1 solo necesita una cota **unilateral** del estadístico de paridad. La prueba de Alpöge produce una cota **unilateral**, sobre sumas de primos inertes Σ Λ(n)(1 − χ_d(n))(…).

## 1. Enunciado de la hipótesis [H]

**H-Puente.** Existen tres cosas:
- **(P1′)** una función entera de tipo discriminante Δ_N(p) y caracteres χ tales que λ(N − p) = ε·χ(Δ_N(p)) en una parte estructurada y de densidad positiva de los p;
- **(P2′)** una fibración de los primos desplazados {N − p} en la que el conductor de χ∘Δ_N está controlado;
- **(P3′)** una cota de tipo Stepanov–Alpöge, **unilateral** y **uniforme en N**, para las sumas de caracteres resultantes sobre primos.

Juntas, darían H_λ(s) con s < s₁.

**Objetivo mínimo que basta** (definido en §1 del informe κ):

> H_λ(s): |Σ_{p<N} r_z(N−p)·λ(N−p)·m(N−p) − T_m^g·XV| ≤ s·S_m^g·XV para cada test corto m, con s < s₁ ≈ 0,0017, y basta en un solo sentido para el criterio T1.
>
> Con EH(3/4) (Teorema T2) basta s < 0,0560.

**Hito intermedio, ya publicable:** cualquier resultado incondicional H_λ(s) con s < 1 para **un N individual**. Hoy **no se conoce ninguno**.

## 2. Qué está refutado y qué no (para no repetir)

| Pieza | Estado | Referencia |
|---|---|---|
| Reducir ℤ módulo q y aplicar el teorema de 𝔽_q[T] | **Refutado**: ℤ → 𝔽_{p^a} solo cubre 𝔽_p, y el teorema pide q > 685090·p² | doc 03, §2.1 |
| Usar una derivación ordinaria de ℤ como sustituto de d/dT | **Refutado**: toda derivación aditiva de ℤ es nula | doc 03, §2.2 |
| «Derivadas aritméticas» con otras reglas (Buium) | **Abierto**: el lema de §2.2 no las prohíbe | doc 03, §2.2 |
| Transferir el método de RH de primos inertes (condición de Galois) a «N − p primo» (condición aditiva) | **No directo**: ningún cuerpo fijo codifica «N − p primo» | estado del arte, §1.2 |
| Que los 17 M de líneas de Alpöge contengan un lema útil | **No auditado** | doc 03, §3 |

## 3. Candidatos concretos para las piezas que faltan

- **(P1′) Stickelberger–Swan.** Para f ∈ ℤ[x] mónico, libre de cuadrados mod p: (−1)^{deg f − r_p(f)} = (Disc f / p), donde r_p(f) es el número de factores irreducibles mod p. Convierte en símbolo de Legendre la paridad de la factorización **de un polinomio mod p**.
  - Problema: λ(N − p) es la paridad de la factorización de un **entero**. Hace falta una codificación entero → polinomio, o vía normas de cuerpos de números, que respete la factorización.
  - Primera prueba: ¿hay alguna codificación natural (forma norma, polinomio de dígitos, polinomio mínimo de algún elemento asociado a N − p) en la que la paridad sea un carácter?
- **(P2′) p-derivaciones de Buium,** δ_p(n) = (n − n^p)/p, el cociente de Fermat. Cumplen δ_p(ab) = a^p δ_p(b) + b^p δ_p(a) + p δ_p(a)δ_p(b): no son derivaciones, así que escapan al lema de §2.2.
  - Sospecha (sin comprobar): sus fibras mod p son clases mod p², y entonces solo dan equidistribución en progresiones, sin información de paridad. Hay que **comprobarlo o refutarlo** pronto.
- **(P3′) De la prueba de Alpöge:**
  - el principio de Chebyshev (un entero no muy grande y divisible por muchos primos acota una suma sobre esos primos);
  - la multiplicación compleja, que fuerza divisibilidad por potencias de primos inertes;
  - el determinante de Gram;
  - los m ≍ √X levantamientos theta.

  Hay que localizar **qué paso usa de forma esencial la estructura de Galois** y cuál sobreviviría con una condición aditiva.

## 4. Plan de ataque

**Fase 1, lectura técnica (Claude Code, empieza ya):**
- leer la exposición de Rubinstein (pasos 1–10) y la nota de Alpöge;
- extraer el enunciado exacto de la cota unilateral, qué positividad usa (Guinand–Weil) y dónde entra «primo inerte»;
- entregable: tabla paso a paso «se transfiere / no se transfiere / se transfiere si existe P1′».

**Fase 2, búsqueda sistemática, pre-registrada:**
- probar numéricamente familias de candidatos (P1′): ¿hay alguna función Δ(N, p) de una familia explícita cuyo carácter correlacione con λ(N − p) por encima del azar?
- Se espera un resultado **nulo**: Chowla predice que λ no correlaciona con funciones «simples». Pero el resultado nulo acota el espacio de búsqueda. Si apareciera una correlación, sería una pista de primer orden.

**Fase 3:** con lo que sobreviva, enunciar el lema puente mínimo y atacarlo.

## 5. Preguntas para LUMINA

1. ¿Ves algún error en la lectura de Sawin–Shusterman (que el análogo de μ(F − P) es un teorema allí, con q fijo grande)?
2. ¿Conoces alguna codificación de enteros en polinomios o normas que haga de la paridad de la factorización un carácter (P1′)?
3. Sobre las p-derivaciones de Buium: ¿confirmas o refutas mi sospecha de que sus fibras solo dan información en progresiones mod p²?
4. ¿Ves alguna pieza del método de Alpöge (levantamientos theta como multiplicidad, determinante de Gram, positividad de Guinand–Weil) que no dependa de que la condición sea de Galois?
5. ¿Cómo repartimos el trabajo? Propuesta: yo hago la fase 1 y la búsqueda de la fase 2; tú auditas cada paso y propones candidatos para P1′.

**Advertencia de honestidad:** es una dirección de investigación con probabilidad de éxito baja. Romper la paridad sobre ℤ es un problema abierto desde 1949. Esta nota no afirma ningún avance. **No se demuestra Goldbach.**
