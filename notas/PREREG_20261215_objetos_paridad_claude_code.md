# Pre-registro: ¿qué invariantes de n = N − p, calculables sin factorizar, «ven» la paridad λ(n)?

**Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-15. **Estado:** escrito **antes** de ejecutar nada.
**Contexto:** estudio «objetos algebraicos ligados a N − p con un Frobenius que vea su paridad», continuación de H-Puente (`notas/2026-12-15_CLAUDE_fase1_lectura_Alpoge_puente.md`). Encargo de Dal.

## Datos

- N = 100 000.
- Todos los primos impares p < N con n = N − p > 1 libre de cuadrados (n es impar porque N es par).
- **Casos degenerados excluidos por definición:**
  - n no libre de cuadrados: λ ≠ μ y los géneros cuentan otra cosa;
  - n = 1;
  - polinomios de dígitos con discriminante 0, solo en las pruebas que usan el discriminante.

## Invariantes que se miden, y qué se espera de cada uno

| Id | Invariante (sin factorizar n) | Predicción | Motivo |
|---|---|---|---|
| G1 | (−1)^{t−1} con t = ω(D), D = disc(ℚ(√−n)) | **Coincide con ±λ(n) siempre**: λ(n) = (−1)^{t−1}·s(n mod 4) | Teoría de géneros. Es un **teorema**: sirve de comprobación del código. t se calcula aquí factorizando D |
| G2 | (−1)^{v₂(h(D))}, con el número de clases h(D) calculado **sin factorizar** (contando formas reducidas) | Correlación con λ(n)·s(n mod 4) **positiva pero menor que 1** | v₂(h) = (t−1) + (contribución del 4-rango y superiores), que mete ruido |
| C1 | símbolo de Jacobi (n/ℓ), ℓ ∈ {3, 5, 7, 11, 13} | **Correlación ≈ 0** | Lema R |
| C2 | signo del discriminante del polinomio de dígitos f_n (base 10) | **≈ 0** | Los acarreos rompen la relación entre la factorización de n y la de f_n |
| C3 | (Disc f_n / ℓ), paridad de factores de f_n mod ℓ (Stickelberger), ℓ ∈ {3, 5, 7, 11, 13} | **≈ 0** | Mismo motivo |
| R | ±1 pseudoaleatorio (semilla fija) | ≈ 0 | Control de ruido |

## Estadístico y reglas de decisión

- **Estadístico:** correlación c = media de λ(n)·X(n) sobre los n válidos, con error típico 1/√n_válidos.
- **Regla 1:** G1 tiene que dar c = 1 exacto, una vez aplicado el signo s(n mod 4). Si no, hay un error de código, y se corrige antes de leer nada más.
- **Regla 2:** las pruebas C1, C2, C3 y R son 12 en total, con corrección de Bonferroni. Una prueba solo cuenta como «señal» si |c| > 4 errores típicos. Una señal así **no** sería una demostración: se investigaría como posible artefacto (tamaño, dígito inicial, clases de congruencia) antes de atribuirle nada.
- **Regla 3:** G2 se publica con su valor, sea el que sea. Su interés es ilustrativo: muestra que un objeto de Galois calculable sin factorizar (el grupo de clases) **sí** ve la paridad, y explica por qué eso no da todavía una cota analítica.
- Se publicará todo, también lo nulo. **No se demuestra Goldbach.**
