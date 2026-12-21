# Doc 225 — Ataque a la cola T̄: la compuestidad de WL hereda la serie de pares primos

**Fecha:** 2026-12-21. **Frente:** canal mixto / dip (docs 218–224). **Estado:** local, no publicado.
**Etiquetas:** [T] teorema/derivación exacta · [E] medición exhaustiva en el diseño declarado · [H] hipótesis.

**Pregunta (doc 224 §5, única pieza abierta de la contabilidad del dip).** El factor
conjunto del (WL,WL) excede la media CRT C̄ en T̄ = 1,020 (5,13), 1,016 (5,7), 1,120
(11,13), con firma condicional en primos inactivos q > B: cociente ≈ 1 + Ā/(q−2),
Ā ≈ 1,3 / 3,5 / 5,2. Interpretación propuesta en el doc 224 [E]: la componente de
*compuestidad* de WL hereda correlaciones CRT en todo primo con fuerza parcial.
¿Tiene esa fuerza parcial forma derivable?

**Veredicto (resumen).** Sí, salvo un factor de ventana medido y acotado. La cola vive
**entera en la compuestidad** (la firma de la rugosidad extendida es plana:
Ā_rug ≈ 0,1 ≈ 0), y dentro de la compuestidad vive en su frontera: ¬C dentro de la
rugosidad extendida es primo en un 96–97%, y la correlación del par (¬C,¬C) bajo
n′+m′ = S es la correlación clásica de **pares primos** — factores locales CRT
(q−1)/(q−2) en primos inactivos — transferida a (C,C) por la identidad exacta de
covarianzas con amplificación κ = (a/(1−a))², donde a = P(¬C | A,A) se deriva de las
densidades PNT×Mertens con error ≤2%. La predicción completa a nivel de fila reproduce
Ā_comp con error 1,5% en (5,7) y 6% en (11,13); en (5,13) sobrepredice un 40%, y la
discrepancia se localiza primo a primo en el fallo, a q grande y S pequeño, de los
propios factores de pares primos (ventana demasiado corta para la equidistribución
mód q) — medido en el lado ¬C, no ajustado a la cola. Residuos de nivel sin firma:
≤1,4% en el factor de rugosidad y ≤1,5% en el nivel del producto de pares primos.
Nada de esto es un insumo tipo II: es CRT + la correlación de Hardy–Littlewood del
modelo finito actuando sobre la frontera primo/compuesto de WL.

---

## 0. Validación del instrumento

Antes de medir nada nuevo se reprodujeron, desde `g224/224_pairs2.csv`, los números
del doc 224 que este experimento usa como base (script `g225/validate.py`):

- Firma CRT de primos activos, etapa A: q=3 → 2,002/2,004/2,009 (doc: idénticos;
  predicción 2,000); q=5 → 1,333/1,330/1,330 (pred. 1,333); q=7 → 1,190/1,199/1,180
  (pred. 1,200). Desviación máxima contra la predicción: 1,7% (q=7 en (11,13)).
- R_A = 1,808/1,803/1,979; C̄ = 1,773/1,775/1,767; **R_A/C̄ = 1,020/1,016/1,120**,
  exactos al tercer decimal.
- Ā de la cola con el estimador del doc 224: 1,29/3,47/5,15 (doc: ≈1,3/3,5/5,2).

La validación pasa. Se procede. (Orden de celdas en todo el documento: (5,13), (5,7),
(11,13).)

## 1. Descomposición exacta: WL = rugosidad extendida ∧ compuestidad

Definiciones por codivisor t, con B = max(z, D/p) (umbral real, por fila):

- **A(t)** — rugosidad extendida: t = 1 o spf(t) > B (ningún primo ≤ B divide a t;
  incluye primos y potencias de primo de base > B).
- **C(t)** — compuestidad limpia: Λ(t) = 0, t no primo, t > 1 (compuesto y no
  potencia de primo). ¬C = primo, potencia de primo, o 1.

**Hecho [E, exacto al entero]:** en este diseño la forma limpia del doc 224 no es
solo dominante: es la totalidad de la celda. P(WL limpio) = P(WL celda x₃) y
P(WL,WL) limpio = celda, con razón 1,0000 en las tres celdas (marginal y conjunta,
conteos crudos idénticos vía la descomposición por Ω de la §4). Por tanto

$$WL = A \wedge C \quad\text{exactamente, y}\quad
R_A \;=\; R_{rug}\cdot R_{comp}^{*},\qquad
R_{rug} = \frac{P(A,A)}{P(A)^2},\;\;
R_{comp}^{*} = \frac{P(C,C\,|\,A,A)}{P(C\,|\,A_L)^2}.$$

Niveles (etapa A, pesos u):

| celda | R_A | R_rug | C̄ | R_rug/C̄ | R_comp (dentro de (A,A)) | T̄ = R_A/C̄ |
|---|---|---|---|---|---|---|
| (5,13) | 1,808 | 1,783 | 1,773 | 1,005 | 1,015 | 1,020 |
| (5,7) | 1,803 | 1,800 | 1,775 | 1,014 | 1,000 | 1,016 |
| (11,13) | 1,979 | 1,766 | 1,767 | 1,000 | 1,115 | 1,120 |

El factor de rugosidad extendida **es** C̄ salvo un exceso de nivel ≤1,4% (sin firma,
§5). Dentro de (A,A), con a := P(¬C | A,A) y ḡ := P(¬C,¬C | A,A)/a², vale la identidad
exacta [T, álgebra sobre las mismas cuentas]

$$R_{comp} - 1 \;=\; \frac{a^{2}\,(\bar g - 1)}{(1-a)^{2}},$$

verificada al tercer decimal en las tres celdas (0,015=0,015; 0,000=0,000; 0,115=0,115).
Datos: a = 0,611/0,646/0,736; ḡ = 1,006/1,000/1,015. Nótese (5,7): ḡ = 1,000 exacto —
la correlación de pares ¬C tiene media 1 sobre el diseño y sin embargo firma (§2):
la cola ahí es redistribución pura entre clases de S, sin desplazamiento de nivel.

## 2. Pregunta 1: la cola vive entera en la compuestidad

Firmas por primo inactivo (filas con B < q, q ≠ p; residuo por fila con marginales de
la propia fila, razón de sumas con pesos u·población de condicionamiento, como en el
doc 224):

| firma | Ā (5,13) | Ā (5,7) | Ā (11,13) | predicción |
|---|---|---|---|---|
| r_rug (rugosidad sola) | 0,09 | 0,08 | 0,11 | 0 |
| r_noC (par ¬C,¬C dentro de (A,A)) | 0,52 | 0,86 | 0,78 | 1 (CRT pleno) |
| r_comp (par C,C dentro de (A,A)) | 1,07 | 2,78 | 3,80 | §3 |

La rugosidad extendida no ve a los primos inactivos: cocientes 0,99–1,02 sin tendencia
en q ∈ {13,…,47}. Confirmación por factores (contraste q|S vs q∤S con cuentas
agregadas por grupo, q=17): P(A) idéntica (0,2079 vs 0,2076 en (11,13)), R_rug plano
(1,778 vs 1,766), P(C|A) idéntica (0,2635 vs 0,2630) — **todo el contraste está en
R_comp** (1,553 vs 1,088 en (11,13); 1,172 vs 0,990 en (5,7); 1,133 vs 1,009 en (5,13),
q=17, agregación agrupada; con el estimador por fila: 1,326/1,181/1,112).

El Ā_comp condicionado (1,07/2,78/3,80) es menor que el Ā del doc 224
(1,29/3,47/5,15): la diferencia es el condicionamiento — el residuo del doc 224 se
mide sobre la población completa y mezcla los canales de marginales/mezcla de filas
que esta descomposición condiciona fuera; la atribución (qué factor porta la firma)
coincide con ambos estimadores.

## 3. Pregunta 2: mecanismo y derivación de Ā

**Paso 1 — ¬C es primo.** Dentro de (A,A), ¬C se reparte: primo 95,8%/96,8%/96,9%,
potencia de primo 4,2%/3,2%/3,1% (el 1 no aparece: n′ ∈ (S/3, 2S/3)). La correlación
del par (¬C,¬C) es, en su grueso, la correlación de pares primos que suman S.

**Paso 2 — factores locales de pares primos [CRT, mismo conteo que el doc 224 §3.1
aplicado a la primalidad].** Fijado S y un primo inactivo q: bajo n′+m′ = S, los
residuos mód q de n′ compatibles con "q∤n′ y q∤m′" son q−1 si q | S (los eventos
coinciden) y q−2 si q ∤ S. Para valores primos, la probabilidad conjunta relativa a
independencia es por tanto f_q = q/(q−1) si q | S y q(q−2)/(q−1)² si q ∤ S, con
cociente (q−1)/(q−2) — el mismo factor que en los primos activos gobierna la
rugosidad, actuando aquí sobre la primalidad. La firma medida del lado ¬C lo confirma
en forma: cocientes > 1 decrecientes en q en las tres celdas, con Ā_noC =
0,52/0,86/0,78 en vez del 1 ideal (§5 discute la atenuación).

**Paso 3 — transferencia exacta a (C,C).** Por la identidad de covarianzas
Cov(C_L,C_R) = Cov(¬C_L,¬C_R) dentro de (A,A), un desplazamiento δḡ de la correlación
de pares ¬C se transfiere a r_comp amplificado por

$$\kappa \;=\; \Bigl(\frac{a}{1-a}\Bigr)^{2},\qquad
\bar A_{comp}(q)\;\approx\;\kappa\cdot \bar A_{noC}(q)\;=:\;\kappa\,\alpha(q),$$

con α(q) := Ā_noC(q) la firma medida del lado ¬C (en el límite CRT ideal α(q) = 1 y
Ā_comp(q) → κ·q(q−2)/(q−1)²). Y **a se deriva de densidades** [E]:
a ≈ [1/ln(S/2)] / ∏_{q≤B}(1−1/q) (densidad de primos PNT sobre densidad de rugosos
Mertens, promediado por fila con pesos u·aa):

| celda | a heurístico | a medido | κ heurístico | κ medido |
|---|---|---|---|---|
| (5,13) | 0,598 | 0,611 | 2,22 | 2,46 |
| (5,7) | 0,635 | 0,646 | 3,02 | 3,31 |
| (11,13) | 0,728 | 0,736 | 7,16 | 7,80 |

Errores: a ≤ 2%, κ ≤ 10%. La dependencia en los parámetros es la esperada: a crece
con la densidad prima (S pequeño) y con B (rugosidad más fina ⇒ el primo pesa más
dentro de A), y κ lo amplifica cuadráticamente. Esto deriva también la dependencia
en D del doc 224 ("más fuerte a D pequeño"): en (11,13), por terciles de D,
a = 0,843/0,703/0,659 y Ā_comp = 10,92/4,84/3,17 — el gradiente en D es el gradiente
de a vía S, con Ā_noC por tercil ≈ 0,70/0,92/0,87 sin tendencia comparable.

**Contraste de la predicción, en tres niveles de refinamiento:**

| predicción de Ā_comp | (5,13) | (5,7) | (11,13) |
|---|---|---|---|
| medido | 1,07 | 2,78 | 3,80 |
| κ(ā)·Ā_noC (primer orden) | 1,28 | 2,85 | 6,09 |
| modelo por fila (a_r, gmod CRT, nivel c) | 1,50 | 2,74 | 3,59 |

El modelo por fila — P(C,C)_r = (1−a_r)² + a_r²(c·gmod_r − 1) con a_r medido por
fila, gmod_r = ∏_{q>B} f_q(S) el producto de factores locales de pares primos de la
propia S, y un único escalar de nivel por celda c = 1,011/1,002/1,015 — reproduce la
firma **primo a primo** en (5,7) (error medio 1,5%) y en (11,13) (6% en media, con
inclinación ±30%: medido más fuerte a q ≤ 23 y más débil a q ≥ 37, espejo de las
desviaciones del propio lado ¬C). La fórmula de primer orden con ā de celda falla en
(11,13) (6,09 vs 3,80) por heterogeneidad de filas: a_r varía con S y la transferencia
es convexa en a_r; el modelo por fila la resuelve. En (5,13) el modelo por fila
sobrepredice (1,50 vs 1,07): §5.

El mismo modelo por fila, aplicado al lado ¬C, predice Ā_noC = 0,74/0,86/0,79 contra
0,52/0,86/0,78 medidos: en (5,7) y (11,13) la "atenuación" de la serie de pares
primos respecto al CRT ideal es un efecto de agregación del diseño (pesos
u = 1/(N·𝔖(N)) y mezcla de filas), reproducido por el modelo sin ningún parámetro
de atenuación. 

## 4. Reparto semiprimo / Ω ≥ 3

La masa (C,C) dentro de (A,A) es abrumadoramente semiprima en este régimen:

| celda | masa (2,2) | cruzados (2,≥3)+(≥3,2) | (≥3,≥3) | Ā(2,2) |
|---|---|---|---|---|
| (5,13) | 88,7% | 11,0% (factor cruzado 1,051) | 0,4% (factor 1,281) | 1,05 |
| (5,7) | 97,6% | 2,4% (factor 1,038) | 0,03% | 2,79 |
| (11,13) | 100% | 0% | 0% | 3,80 |

En (11,13) el canal Ω≥3 es **aritméticamente imposible**, no solo raro: todo primo
de n′ es > 11 y n′ < 2S/3 ≤ 2564 < 13·17·19 = 4199. La cola la porta el canal (2,2)
con Ā(2,2) ≈ Ā_comp en las tres celdas — coherente con el mecanismo: la cola es un
efecto de la frontera primo/compuesto, y el compuesto genérico de este régimen es el
semiprimo; no hay mecanismo Ω≥3 separado que medir (en (5,13), donde el canal ≥3
pesa 11%, su firma propia no es medible: grupos q|S con cuentas vacías en varios q).

## 5. Residuo honesto: lo que no se deriva

1. **Atenuación genuina de ventana en (5,13).** En la celda de S menor, los factores
   de pares primos a q grande fallan de verdad: Ā_noC(q) medido cae a 0,05 en q=37 y
   0,29 en q=47, contra 0,65/0,44 del modelo de fila; Ā_noC total 0,52 vs 0,74. La
   ventana de sumandos tiene longitud S/3 ≈ 50–1300, y para q ≳ 30 la
   equidistribución mód q de los primos en ella es pobre. Es el mismo fallo, visto en
   el lado ¬C, que produce el exceso de predicción de Ā_comp en (5,13) (1,50 vs
   1,07). Efecto de tamaño finito sobre la serie de pares primos: medido, localizado
   en (celda, q), sin firma adicional.
2. **Exceso de nivel de rugosidad** R_rug/C̄ = 1,005/1,014/1,000 (≤1,4%, sin firma:
   Ā_rug ≈ 0,1). No derivado; compatible con correcciones de segundo orden de
   ventana/Buchstab sobre el evento A. Es, en nivel, el grueso de T̄ en (5,7)
   (1,014 de 1,016) — pero no porta firma alguna.
3. **Nivel del producto de pares primos:** c = 1,011/1,002/1,015 (ḡ medido contra
   la media del producto CRT truncado en q ≤ 300): ≤1,5%, un escalar por celda.

Ningún residuo presenta firma de primo inactivo sin explicar: toda la dependencia en
q | S de la cola está en el canal de pares primos y su transferencia.

## 6. Estado final de la contabilidad del dip

$$T̄ \;=\; \underbrace{\frac{R_{rug}}{\bar C}}_{1{,}005\,/\,1{,}014\,/\,1{,}000}
\cdot \underbrace{R_{comp}^{*}}_{1{,}014\,/\,1{,}002\,/\,1{,}121},
\qquad
R_{comp} - 1 = \frac{a^{2}(\bar g-1)}{(1-a)^{2}},$$

con ḡ la correlación de pares primos (Hardy–Littlewood) del modelo finito sobre los
primos inactivos, a la densidad ¬C dentro de la rugosidad extendida, y la firma
condicional de T̄ dada por Ā_comp(q) ≈ κ·α(q), κ = (a/(1−a))², α la firma del lado
¬C. Con esto la
contabilidad del dip de los docs 219–224 queda cerrada salvo los tres residuos de
nivel acotados de la §5 (≤1,5%, sin firma). γ₃₃ queda explicado como: cancelación
clasificada (doc 223) × factor CRT de la restricción aditiva sobre la rugosidad
(doc 224) × cola de compuestidad = correlación de pares primos transferida por la
frontera primo/compuesto (este doc). **Veredicto: la fuerza parcial de la cola tiene
forma derivable** — no es una correlación nueva ni un análogo de término bilineal
dentro de este modelo: es la serie singular de pares primos, clásica, vista a través
de la identidad de covarianzas con la amplificación κ(a) que el régimen (a ≈ 0,6–0,7)
hace grande. Nada de lo anterior toca la pared de paridad: es conteo dentro del
modelo finito, como los docs 222–224.

## 7. Cobertura y reproducibilidad

- Diseño: N par ∈ [2000, 5·10⁴]; celdas (5,7), (5,13), (11,13); D = ⌊√N/2⌋ por
  bloques; población alineada etapa A. 7.123 filas (N,p); pares etapa A:
  4.243.959 (5,7), 1.230.717 (5,13), 1.230.717 (11,13) — 6.705.393 en total; pares
  (A,A): 359.131 / 149.021 / 106.607. Generados = chequeados, sin submuestreo.
- Scripts: `g225/validate.py` (validación §0), `g225/measure225.py` (descomposición
  por fila; núcleo `g220/core.py` sin modificar), `g225/analyze225.py`,
  `g225/analyze225b.py` (modelo por fila y Ā_noC por terciles),
  `g225/analyze225c.py` (modelo por fila sobre el lado ¬C),
  `g225/analyze225d.py` (contraste por factores y heurística de a).
  Datos: `g225/225_pairs.csv`.
- Contraste cruzado: cntA, wlL_A, wlwl_A de la medición nueva idénticos fila a fila
  a `g224/224_pairs2.csv` en las 7.123 filas.
- Incidentes declarados: ninguno en la medición; los subeventos (≥3,≥3) de (5,7) y
  (11,13) tienen cuentas casi nulas o nulas y sus "firmas" crudas (divisiones por
  grupos vacíos) se descartan como ruido — se reporta solo su masa.
- Alcance: modelo finito de los docs 218–224 (z constante, D = ⌊√N/2⌋). Nada se
  afirma del operador asintótico.
