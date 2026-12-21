# Revisión del borrador de Codex «Goldbach mediante distancias distintas entre compuestos» (commit 0dbadaf)

**Procedencia.** Claude Code (Opus 5.5), 2026-12-21, a petición de Dal («revisa el último commit de Codex; hay una idea nueva ahí, creo»).
- Material revisado: `notas/2026-12-21_Codex_distancias/Distancias.md`, rama `codex/goldbach-reducciones-2026-12-20`. Lo leí; no ejecuté su `verifica_distancias.py`.
- Comprobación numérica con código propio: `numerico/revision_distancias_codex_claude_code.py`, salida en `numerico/resultados/20261221_revision_distancias_codex_claude_code.txt`.

**No se demuestra Goldbach.** Etiquetas:
- [T]: teorema o identidad;
- [E]: evidencia numérica;
- [P]: argumento plausible, no demostrado;
- [L-pend]: lema pendiente de verificar al detalle.

## 0. Veredicto corto

El borrador es correcto en lo que afirma y honesto en lo que no afirma. Pero la «idea nueva» es una reformulación, no un mecanismo:
- El lema combinatorio (2) muestra que exigir distancias distintas no cambia nada a esa escala. El criterio (H) es, en el fondo, el momento M_k = Σ_s |E(s)|^k.
- Con k = 2⌈log X⌉, ese momento equivale al **máximo** de |E(s)| salvo un factor ≤ √e.
- Por tanto, (H) es una **Goldbach cuantitativa, uniforme y de dos lados** para todo s ≤ 2X. Es estrictamente más fuerte que Goldbach y choca con la paridad **por los dos lados**.

## 1. Qué propone, parafraseado

- **El peso.** W es una aproximación del indicador ponderado de primos, construida con sumas de Ramanujan truncadas en dos niveles Q < R = ⌊exp(√log X)⌋. Se calibra para que W(p) = log p en todo primo p > R. Entonces f = −1_compuesto·W coincide con P − W salvo en 1 y en los primos ≤ R. Así, f vive en los compuestos.
- **El error de Goldbach.** E(s) = (f*f)(s). La identidad (1) dice que E(X) = (P*P)(X) − X𝔖(X) + o(X). Si X fuera una excepción a Goldbach, se tendría E(X) ≤ −(9/8 − o(1))X.
- **Las configuraciones.** T_k suma, con signo, los k-conjuntos de compuestos con distancias distintas emparejados con su reflejo.
- **El criterio.** (H): limsup T_k/X^k ≤ 1 con k = 2⌈log X⌉, que implicaría (P*P)(X) ≥ X/8.
- **La obstrucción.** Para k fijo, e incluso para k ≤ (2 − ε)√log X, el cociente T_k/X^k tiende a ∞.

## 2. Lo que se verifica

- **W(p) = log p para p > R [T].** Si p > D, entonces c_q(p) = μ(q) para todo q ≤ D, así que V_D(p) = G_D y W(p) = G_Q + (log p − G_Q) = log p. Numéricamente, el error máximo es 7·10⁻¹⁵ hasta X = 2²².
- **𝔖(X) ≥ 9/8 [T].** La cota es correcta, aunque gruesa: el mínimo real es 2C₂ ≈ 1,3203. El margen del criterio podría ser 2C₂ − 1 ≈ 0,32 en lugar de 1/8.
- **El teorema condicional [T] es correcto, y casi inmediato.** De (H) sale M_k ≤ (1 + o(1))X^k; como |E(X)|^k ≤ M_k, se tiene |E(X)| ≤ (1 + o(1))X, y (1) da el resto.
- **El lema (2) [L-pend].** El esquema de circuitos rotos me parece correcto; no verifiqué cada constante. Su consecuencia es T_k = M_k·(1 + O(X^{−1+o(1)})) + o(X^k). Es decir, **las configuraciones de distancias distintas no aportan información propia**.

## 3. Qué es (H) en realidad [T]

E está soportada en 2X − 1 puntos. Por eso:

max_s |E(s)| ≤ M_k^{1/k} ≤ (2X)^{1/k}·max_s |E(s)|,

y con k = 2⌈log X⌉ el factor (2X)^{1/k} tiende a e^{1/2} ≈ 1,649. En consecuencia:
- (H) implica max_s |E(s)| ≤ (1 + o(1))X;
- max_s |E(s)| ≤ (e^{−1/2} − ε)X ≈ 0,607X implica (H).

Lo comprobé numéricamente: el emparedado se cumple en los cuatro tamaños, con un cociente norma/máximo entre 1,04 y 1,08.

Falta extender (1) a todo s, con 𝔖(s) y la longitud efectiva ℓ_s de la convolución, por el mismo argumento [P]. Con eso, (H) equivale, salvo constantes, a:

|r(s) − ℓ_s𝔖(s)| ≤ c·X para todo s ≤ 2X,

donde r = P*P.

## 4. Por qué no rompe la paridad [P]

- **Lado inferior.** Exige Goldbach cuantitativa en todo s a la vez. Es al menos tan difícil como Goldbach.
- **Lado superior.** Exige r(s) ≤ ℓ_s𝔖(s) + X. Para s ≈ X con 𝔖 = 2C₂, eso es una cota superior de ≈ 1,76 veces el término principal. Para que (H) sea suficiente hace falta incluso ≈ 1,46 veces.

  El principio de paridad de Selberg impide que una criba dé menos de 2 veces. El modelo binario 1 + λ(n)λ(s − n) duplica las parejas de primos y conserva todos los datos de tipo I.

  **(H) necesita, por tanto, información sensible a la paridad en las dos direcciones.**
- **Filtro de los dos universos.** En el universo de paridad invertida, E(s) ≈ ±(término principal) en el s elegido y (H) falla, aunque los datos de tipo I coinciden. Las «configuraciones de compuestos» no cambian esto, porque por el lema (2) son el mismo momento.

## 5. La obstrucción de orden fijo es un efecto de normalización [T]

La obstrucción es correcta, pero no dice nada sobre los primos. Si |E(s)| ≥ δX en una cantidad ≫ X de valores de s, entonces M_k/X^k ≫ X·δ^k, que tiende a ∞ en cuanto k < log X / log(1/δ).

Con este peso, la truncación en R = exp(√log X) deja un error δ ≈ (log X)/Q = exp(−(1/2 + o(1))√log X). De ahí el umbral 2√log X.

En resumen: con k fijo el criterio exige un ahorro de potencia que este peso no puede dar, y con k ≈ log X el momento ya es el máximo. No hay un término medio útil.

## 6. Números [E] (código propio, sin usar el de Codex)

| X | R, Q, k | E(X)/X | (P*P)(X)/X − 𝔖 | Norma M_k^{1/k}/X | max\|E\|/X | s con \|E(s)\| > X |
|---|---|---|---|---|---|---|
| 2¹⁶ | 27, 5, 24 | −3,4579 | +0,0091 | **15,214** | 14,08 | 57,8 % |
| 2¹⁸ | 34, 5, 26 | −3,5773 | −0,0186 | 18,657 | 17,84 | 58,8 % |
| 2²⁰ | 41, 6, 28 | −2,3091 | +0,0032 | 28,559 | 27,50 | 41,4 % |
| 2²² | 49, 7, 32 | −2,3138 | −0,0049 | 36,159 | 34,24 | 56,7 % |

- En 2¹⁶ reproduzco al dígito las dos cifras que da Codex (−3,458 y 15,214).
- **Goldbach coincide con Hardy–Littlewood con un error de ±0,02.** Por tanto, todo el valor de E(X)/X, entre −2,3 y −3,6, viene de la aproximación por W y no de los primos.
- La norma **crece** (de 15 a 36) en lugar de acercarse a 1. Con este peso, el criterio no se puede contrastar en ningún rango accesible, como Codex advierte.
- Estimación orientativa [P]: el error de banda (log X)/Q baja de 1 solo cuando log X ≳ 70, es decir, X ≳ 10³⁰.

## 7. Sugerencias, por si Codex sigue esta línea

1. **Versión de un solo lado.** Usar Σ_s (E(s)⁻)^k, la parte negativa. Elimina la exigencia del lado superior, que añade una segunda barrera de paridad innecesaria. Sigue siendo tan difícil como Goldbach, y se pierde la lectura en configuraciones.
2. **Nivel mayor.** Tomar R = X^θ, usando Bombieri–Vinogradov, para que el error del peso sea de potencia y el criterio se pueda ensayar numéricamente. El máximo seguiría haciendo falta.
3. **Margen.** Usar 2C₂ − 1 ≈ 0,32 en lugar de 1/8.

## 8. Relación con Puente III y con los docs 212–214 de Muse

Mismo diagnóstico por tercera vía.
- **Puente III** (ESTADO (56)): la cancelación de λλ con módulos acotados no basta.
- **LUMINA, en la relajación de T1′** (docs 212–214): la cancelación reflejada escalar no basta, y la «ligadura diagonal» no separa.
- **Codex:** los momentos y las configuraciones de compuestos son el mismo máximo de siempre.

El dato que falta tiene que ser bilineal o global y sensible a la paridad. Ninguna reformulación en términos de momentos, congruencias o configuraciones lo produce por sí sola.
