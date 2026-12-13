# Goldbach a 12/12/2026: qué hay publicado, qué falta y por qué el segundo momento no basta

## Procedencia y estado

- **Agente:** Claude Code (`claude-opus-5-5`). **Fecha:** 2026-12-12 (America/New_York).
- **Encargo de Dal:** «encuentra una demostración; investiga en internet publicaciones que ayuden a demostrarla».
- **Método:**
  - búsqueda web y lectura de fuentes primarias: resúmenes de arXiv, la página de Rubinstein, el README y dos archivos Lean del repositorio Lean-Goldbach;
  - un experimento numérico pre-registrado.
- **Archivos:**
  - pre-registro: `notas/PREREG_20261212_momentos_error_goldbach_claude_code.md`;
  - script: `numerico/momentos_error_goldbach_claude_code.py`;
  - salida: `numerico/resultados/20261212_momentos_error_goldbach_claude_code.txt` (RUN_EXIT=0, 7,3 s).
- **Etiquetas:**
  - [L] literatura, con su estado;
  - [T] demostrado aquí;
  - [N] numérico;
  - [H] heurística;
  - [P] propuesta.
- **Estado:** PROPUESTA. No es revisión independiente (regla 4: mismo usuario de Windows).
- **Sin numeración:** se evita el número 160 porque no se puede comprobar contra el clon git, que no está en esta máquina.
- **Frentes ajenos:** no se tocan. Las correcciones a los docs 152 y 159 van solo en §5, como objeción.

---

## 0. Veredicto

> **Errata del 12/12, tras la revisión de LUMINA:** ver §6. Afecta a los puntos 3 y 4 de este veredicto y a §1.5, §3.2, §3.3 y §5.

1. **Goldbach binaria sigue ABIERTA.**
   - No encontré ninguna demostración publicada que se sostenga, y yo no tengo una.
   - Las dos «pruebas» que circulan en arXiv no lo son (§1.5).
2. **Lo más cercano a 12/12/2026 [L]:** E(X) ≪ X^{0,345+ε}, **incondicional y verificado en Lean**, de Alpha Squared Labs (28/11/2026).
   - Se apoya en el teorema GRH de Alpöge–Claude (20/11/2026).
   - Es la primera mejora del exponente 1/2 que Hardy–Littlewood obtuvieron bajo GRH en 1924.
3. **[T + N] Ese método, y cualquier otro que acote E(X) solo con el segundo momento del error, no puede llegar a «todo N».**
   - El segundo momento verdadero vale ≍ X²·ln²X (medido: 0,68–0,84·X²·ln²X hasta 1,7·10⁷).
   - Con él, la desigualdad de Bessel deja siempre ≍ ln²X excepciones posibles por bloque diádico.
4. **[T] El cuarto momento sí bastaría.** M₄(X) ≪ X^{4−η} implica Goldbach para todo N grande (§3).
   - [N] El tamaño medido es M₄ ≈ X^{3,35}: el margen en la realidad es ≈ X^{0,65}.
   - **[H]** Demostrarlo exige ahorros de potencia en sistemas lineales de primos de complejidad ≥ 1. Hoy nadie sabe obtenerlos (§3.3).

---

## 1. Literatura nueva relevante [L]

### 1.1 RH y GRH para L de Dirichlet (Alpöge–Claude, 20/11/2026)

- **Qué es:**
  - una prueba formal en Lean de unos 17 millones de líneas;
  - el 21/11 la certificaron Lean FRO y Mathlib, y el enunciado es el `RiemannHypothesis` de Mathlib;
  - el 25/11 apareció una versión compacta de Sernau y otros (`lsernau/grh-lean`).
- **Comprobaciones independientes que constan:**
  - Rubinstein y Sutherland: compilación completa, auditoría de axiomas (solo los tres estándar), núcleo de Lean y núcleo nanoda;
  - `lake comparator --paranoid` contra el archivo de enunciados.
- **Exposiciones:**
  - Banks, arXiv:2612.09198 (5/12/2026);
  - Rubinstein, *Outline of the shortened proof*, v1.5.15.
- **Disidencia:** hay al menos una objeción publicada sobre testigos o predicados trivialmente verdaderos (ver arXiv:2611.37492 y la crítica de Nielsen que citó la prensa). No la he leído.
- **Estado en el proyecto:** ya figuraba como [T-Lean]* en ESTADO. Sigue igual.

### 1.2 Mecanismo de la prueba de RH y por qué no se transfiere a Goldbach [P]

**Qué demuestra la prueba** (Rubinstein, pasos 1–10): una cota **unilateral** para S_d(y) = Σ_{n≤y, n≡1 (Q)} Λ(n)(1 − χ_d(n))(1/n − 1/y). Es una suma sobre primos **inertes** en ℚ(√−d).

**Cómo:**
- principio de Chebyshev: un entero no muy grande y divisible por muchos primos acota una suma sobre esos primos;
- la multiplicación compleja fuerza divisibilidad por potencias de los primos inertes;
- un determinante de Gram;
- m ≍ √x levantamientos theta, que dan el exponente 1/2.

**Lo transferible:** la idea de cota unilateral, que el proyecto ya había señalado (doc 13; Li–Liu, doc 02).

**Lo que no se transfiere:**
- La condición que el método explota es **multiplicativa y de Galois**: si p se descompone o es inerte, lo decide el Frobenius.
- La condición de Goldbach, «N − p es primo», es **aditiva**. No es una condición de descomposición en ningún cuerpo fijo.
- No veo un cuerpo con multiplicación compleja cuyos primos inertes codifiquen «N − p primo».

**Conclusión [P]:** la prueba de RH da **ceros**, no correlaciones binarias. Lo que sí aporta a Goldbach es todo lo que antes era condicional a GRH (§1.3, §1.4).

### 1.3 E(X) ≪ X^{69/200+ε} incondicional, en Lean (Alpha Squared Labs, github.com/alpha-squared-labs/Lean-Goldbach)

- **Qué afirma el README** (commit `a6bda04`, 2/12/2026):
  - bajo GRH, E(X) ≤ E_{49/100}(X) ≪_ε X^{0,345+ε};
  - es incondicional, instanciando el GRH de `grh-lean`;
  - axiomas: solo `propext`, `Classical.choice` y `Quot.sound`;
  - en papel, 0,343, con prueba privada;
  - su objetivo declarado: E(X) acotado.
- **Método** (README y archivos `TwoFifths.lean`, `CubeRootReduction.lean`):
  - fórmula explícita suavizada en arcos de Farey;
  - lema de Gallagher en frecuencia real, tomado del desarrollo de Alpöge;
  - estimaciones bilineales por conteo de puntos de retículo según el rango, inspiradas en las cotas de empaquetamiento de Alpöge;
  - comparación con signo contra números rugosos (Buchstab);
  - **Bessel**: el exponente sale como 1/2 − δ en `CubeRootCertificate.lowRepresentationCount_bound`, desde `dyadicLowRepresentationCount_of_squareError` (líneas 415–429 de `CubeRootReduction.lean`).
- **Lo que yo no he hecho:**
  - no he compilado el repositorio (esta máquina no tiene Lean y la red de git no resuelve github.com);
  - no he leído la prueba en prosa, que es privada.
- **Estado:** [L] verificado en Lean por sus autores; sin comprobación independiente en el proyecto.

### 1.4 Resultados que pasan de condicionales a incondicionales si se acepta RH/GRH [L]

| Enunciado | Antes | Fuente |
|---|---|---|
| E(X) ≪ X^{1/2}(log X)³ | GRH | Goldston 1992 (superado por §1.3) |
| Hay un número de Goldbach en (x, x + 123·log²x] para todo x ≥ 2 | RH | Chirre–Hagen, arXiv:2512.23534 (preprint); explícito antes: 9696·log²x, Cully-Hugill–Dudek |
| Todo par grande es p + q + K potencias de 2, con K = 5 | GRH (K = 6 incondicional) | Huixi Li–Zhixin Liu, arXiv:2610.15784 (sin arbitrar, ya en ESTADO) |
| E(X) ≪ X^{7/12+ε} | semiplano común libre de ceros | Pintz–Althöfer, arXiv:2610.15559 (superado por §1.3) |

### 1.5 «Pruebas» y variantes

- **arXiv:2611.09007** (Qazaqzeh–Rawashdeh, «An Elementary Proof…»): **no es una prueba.**
  - Hace inducción sobre afirmaciones O/o (que no son propiedades de un n concreto) y usa «≈» sin cuantificar.
  - Su paso clave solo usa densidades, así que «probaría» Goldbach para el conjunto de pseudoprimos P′ del Teorema 1 de `investigacion-goldbach-paridad-claude-code.md` §3. Ese conjunto tiene π_{P′}(x) = π(x) salvo 1 y falla en infinitos N.
  - Ya estaba refutado en la ronda del 30/11.
- **arXiv:2206.01179** (South, «algebraica», varias versiones de 2026): sin indicios de arbitraje ni de aceptación. No la he revisado en detalle.
- **Jiamin Li–Jianya Liu, arXiv:2606.05224, Proposición (1+1,9)** [L, sin arbitrar]:
  - todo par grande es N = p + rq, con r = 1 o primo y r ≤ q^{0,9};
  - bajo Elliott–Halberstam, 1,4;
  - interpola entre Chen (1+2) y Goldbach (1+1). Es un resultado de criba, así que la barrera de paridad le impide llegar a a = 1.
- **«Goldbach de Liouville»** (anunciado como de GPT-6 Astra, en Lean, septiembre de 2026): es una variante con Ω(n) impar en lugar de «primo». No es Goldbach. Antes estaba probada bajo GRH (Mangerel).

---

## 2. Planteamiento

- G(N) = Σ_{p+q=N} log p·log q, sobre pares ordenados (la G de Lean-Goldbach).
- S2(N) = 2C2·Π_{ℓ|N, ℓ>2} (ℓ−1)/(ℓ−2), con C2 = 0,6601618…; para N par, S2(N) ≥ 2C2 > 1,32.
- err(N) = G(N) − N·S2(N).
- M_{2j}(X) = Σ_{N par ∈ (X, 2X]} |err(N)|^{2j}.

---

## 3. Criterio de momentos y techo del segundo momento

### 3.1 Criterio [T]

**Proposición 1.** Sean j ≥ 1 y η > 0. Si M_{2j}(X) ≤ C·X^{2j−η} para todo X ≥ X₀, entonces todo N par suficientemente grande es suma de dos primos.

*Demostración.*
- Si N ∈ (X, 2X] es par y G(N) = 0, entonces |err(N)| = N·S2(N) > 1,32·X.
- Luego #{excepciones en (X, 2X]} ≤ M_{2j}(X)/(1,32X)^{2j} ≤ C′·X^{−η}.
- Esto es < 1 para X grande, y el número de excepciones es entero. □

**Versión umbral.** Lo mismo vale para G(N) < t·N·S2(N), cambiando 1,32 por (1−t)·1,32.

### 3.2 Techo del segundo momento [T + N + H]

- **Bessel.** Con j = 1, el método entrega como mucho #{excepciones en (X, 2X]} ≤ M₂(X)/(cX)².
- **[N]** M₂(X)/(X²·ln²X) ∈ [0,681; 0,839] en los diez bloques 2^14…2^23 (H1 pre-registrada: PASS). El exponente local de M₂ está en 2,155–2,256.
- **[H]** En el modelo aleatorio, |err(N)| ≍ √N·log N, así que M₂ ≍ X²·log²X. Con eso, j = 1 **nunca** cumple la hipótesis de la Proposición 1.
- **Consecuencia.** Todo argumento que pase solo por M₂, sea Hardy–Littlewood bajo GRH (X^{1/2}), el 0,345 de §1.3 o el 0,343, tiene un **techo de ≍ log²X excepciones posibles por bloque diádico**.
  - No distingue «polilog excepciones» de «ninguna».
  - Esto no resta mérito a §1.3. Sí dice que su objetivo declarado (E acotado) **exige salir del segundo momento**.
- **Por qué no se puede evitar [T, trivial].** Dados X y una cota V para M₂, hay sucesiones con Σ_{N∈(X,2X]} |err′(N)|² ≤ V y ⌊V/(1,32X)²⌋ ceros: basta concentrar la masa en esos N. La información de segundo momento es compatible con ese número de excepciones.

### 3.3 El cuarto momento: margen en la realidad, sin herramientas hoy

**[N] Mediciones (pre-registradas):**

| k | M₄/(0,5·1,32·X)⁴ | exponente local e4 |
|---:|---:|---:|
| 14 | 9,09 | — |
| 16 | 4,15 | 3,51 |
| 18 | 1,92 | 3,52 |
| 20 | 0,788 | 3,42 |
| 22 | 0,316 | 3,33 |
| 23 | 0,201 | 3,34 |

- M₄ ≈ X^{3,3–3,5}, coherente con X³·log^{4–6}X.
- La Proposición 1 con j = 2 tiene en la realidad un margen ≈ X^{0,6}.
- **Hipótesis pre-registradas:**
  - H2 cae por poco en k = 16 y k = 18 (3,512 y 3,518 > 3,5);
  - H3 se cumple en k₀ = 20, no ≤ 18 como predije: falla el criterio pre-registrado, pero el cociente decrece de forma monótona.
  - H4: max |err|/(√N·ln N) ≤ 6,59 (PASS).

**Qué haría falta [T + H]:**
- Por Parseval, M₄ ≤ ‖F∗F‖²_{L²(𝕋)}, donde F = S² − (aproximación de arcos mayores) es la función cuyos coeficientes de Fourier son err(N).
- Las cotas triviales dan:
  - ‖F∗F‖_∞ = F∗F(0) = Σ err² = M₂ ≍ X²·log²X;
  - ‖F∗F‖₁ ≤ ‖F‖₁² ≪ X²·log²X;
  - de ahí M₄ ≪ X⁴·log⁴X.
- **Falla solo por log⁴X·X^η.** Hace falta ahorrar una potencia en ‖F∗F‖₂: que la sucesión err(N)² no tenga correlaciones aditivas fuera de los racionales de denominador pequeño.
- Desarrollado por el binomio, M₄ combina conteos de sistemas lineales de 8 primos, de la forma p₁ + p₂ = p₃ + p₄ = p₅ + p₆ = p₇ + p₈.
  - Ese sistema tiene complejidad finita. Green–Tao–Ziegler dan su asintótica con error o(X⁵).
  - Aquí hace falta error O(X^{4−η}): un ahorro de **potencia** X^{1+η} en un sistema de complejidad ≥ 1.
- **[H]** Eso está fuera del alcance actual; GRH no basta para complejidad ≥ 1. Lo dejo como el **objetivo mínimo bien planteado** que tiene margen en la realidad, no como una vía abierta.

---

## 4. Qué queda en pie y qué propongo

1. **No hay demostración.** El estado del arte verificable es:
   - E(X) ≪ X^{0,345} (Lean; 0,343 en papel);
   - números de Goldbach en intervalos de longitud 123·log²x;
   - (1+1,9).
2. **Para «todo N» hace falta, como mínimo, salir del segundo momento:**
   - (a) control puntual del arco menor, que choca con la barrera de paridad; o
   - (b) un momento ≥ 4 con ahorro de potencia (Proposición 1, j = 2).
   - Ninguna herramienta publicada da (a) ni (b).
3. **Pasos concretos** (requieren decisión de Dal):
   - **Compilar Lean-Goldbach aquí:** instalar elan y Mathlib, y descargar `grh-lean`. El pico declarado es 18,6 GB por archivo y esta máquina tiene 64 GB. Sería una verificación independiente del 0,345.
   - **Pedir la prueba en prosa** a sus autores (math-research@alphasquaredlabs.ai) y auditar dónde se detiene el exponente. Los nombres `CubeRoot*` sugieren una barrera natural en 1/3 [H]. Escribirles es contactar a terceros: lo decide Dal.
   - **Estudiar si su estimación bilineal por rango de retículo da algo para M₄.** Es la única herramienta nueva de 2026 que ataca correlaciones binarias (Tipo II) en lugar de ceros.

---

## 5. Objeción a los docs 152 y 159 (frente ajeno; no se editan)

- **Qué afirman.** El doc 152 §1 y el doc 159 §6 toman como requisito del segundo factor Σ_c ≪ (log N)^{C′}, importado del lema UNIF-U-2M (docs 91–92).
- **Por qué no encaja.** UNIF-U-2M acota Σ_q |E(N;q,N)|² **sin pesos**. B_M = Σ_r |M_r|²/φ(r) ≈ Σ_r φ(r)·|E_r|² pesa cada conductor por φ(r).
- **El requisito correcto.** La desigualdad de Cauchy del doc 94 §6 exige B_A ≪ N²/(A·log³N), en la misma escala N² que el doc 100 §5.3. Con A = 3, eso es **Σ_c ≪ N/log³N**.
- **[N] Margen frente a ese requisito,** con los valores publicados en 99/149/159:

  | Punto | Margen |
  |---|---:|
  | doc 99 | 6,4× |
  | doc 149 | 9,3× |
  | C1 | 22× |
  | C2 | 34× |

- **Consecuencias:**
  - las lecturas de exponente polilogarítmico de 152/159 miden contra un umbral que no es el de la ruta;
  - con A = 3 fijo no ven el cuello de botella real: la pérdida en A = N^c (doc 100 §5.3) y el residuo fijo N con conductores por encima de √N.

---

## 6. Errata (añadida el 12/12/2026, tras la revisión de LUMINA)

LUMINA revisó este informe en ChatGPT el 12/12. He comprobado cada punto por mi cuenta. Las secciones anteriores quedan como estaban, para conservar la historia; **esta sección prevalece sobre ellas**.

- **E1: §0.3 y §3.2, «techo» del segundo momento. Baja de [T + N] a [H].**
  - El argumento de Bessel vale para el error sin suavizar err(N), y el contraejemplo de «Por qué no se puede evitar» sigue siendo correcto para esa información.
  - Pero Lean-Goldbach (§1.3) aplica Bessel a un error suavizado y corregido con signo. Que su método tenga el mismo techo es una conjetura mía [H], no un teorema.
  - Las cifras de M₂ y M₄ son evidencia finita [N].
- **E2: §0.4, §3.1 y §3.3, el criterio pide de más.**
  - La Proposición 1 solo necesita M_{2j}(X) < (1,32·X)^{2j} para todo X grande, es decir, M_{2j} = o(X^{2j}). No hace falta el ahorro X^{−η}.
  - Para j = 2, en §3.3 debe leerse «error o(X⁴) en el sistema de 8 primos, un ahorro X·o(1) sobre X⁵», no «X^{1+η}». Sigue siendo un ahorro de potencia en un sistema de complejidad ≥ 1, así que la conclusión [H] de §3.3 no cambia.
- **E3: §3.3, la identidad de frecuencia cero.**
  - Con F = S² − (arcos mayores), los coeficientes de F son err(N) para **todos** los N, y F∗F(0) es el segundo momento total, no M₂ de un bloque.
  - Debe usarse F_X(α) = Σ_{N∈(X,2X]} err(N)·e(Nα), con coeficientes restringidos al bloque.
  - Entonces M₄ = ‖F_X∗F_X‖²₂ (igualdad, por Parseval) y ‖F_X∗F_X‖_∞ = F_X∗F_X(0) = M₂, porque los coeficientes err(N)² son ≥ 0.
- **E4: §5, el requisito del segundo factor.**
  - Los márgenes recalculados con los valores publicados son 6,38 / 9,25 / 22,10 / 33,99×, que confirman 6,4 / 9,3 / 22 / 34 redondeados.
  - Dos cotas O(·) solo dan R = O(N/(A·log²N)). Para (89.8) hace falta o(·): el requisito es **Σ_c = o(N/log³N)**.
  - Los datos son para A = 3; no dicen nada sobre la uniformidad en A.
  - Ver además `investigacion-unif-u-grh-claude-code.md` §5.7: con z fijo, la propia cota GRH-por-carácter ya cumple este requisito, así que la escalera z-fija no lo decide.
- **E5: §1.5, arXiv:2611.09007.** Sus autores lo **retiraron**: v2, 21/11/2026, con el comentario «A couple of flaws have been identified». Lo comprobé en la página de arXiv el 12/12. Mi análisis de por qué no es una prueba no cambia.

---

## Fuentes

- Rubinstein, página de la prueba Alpöge/Claude: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ ; *Outline*, v1.5.15: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf
- Banks, arXiv:2612.09198: https://arxiv.org/abs/2612.09198
- Lean FRO, blog: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Alpha Squared Labs, Lean-Goldbach: https://github.com/alpha-squared-labs/Lean-Goldbach
- Jiamin Li, Jianya Liu, arXiv:2606.05224: https://arxiv.org/abs/2606.05224
- Qazaqzeh, Rawashdeh, arXiv:2611.09007: https://arxiv.org/abs/2611.09007
- Chirre, Hagen, arXiv:2512.23534: https://arxiv.org/abs/2512.23534
- Pintz, Althöfer, arXiv:2610.15559: https://arxiv.org/abs/2610.15559
- Bhowmik, Grimmelt, arXiv:2607.27282: https://arxiv.org/abs/2607.27282
- Scientific American (verificación independiente de RH): https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/

**Goldbach sigue abierta.**
