# Doc 224 — Derivación del enriquecimiento (WL,WL): la restricción aditiva actuando por CRT

**Fecha:** 2026-12-21. **Frente:** canal mixto / dip (docs 218–223). **Estado:** local, no publicado.
**Etiquetas:** [T] teorema/derivación exacta · [E] medición exhaustiva en el diseño declarado · [H] hipótesis.

**Pregunta (doc 223 §4, única pieza abierta de la contabilidad del dip).** En γ₃₃, la celda
(WL,WL) de las celdas de ventana de los codivisores pesa 0,016 contra 0,0100 bajo
independencia de marginales — enriquecimiento ×1,60 — y carga el 87% de γ₃₃, bajo la
restricción aditiva n′+m′ = N/p. ¿Se deriva ese ×1,60 de la restricción aditiva y de las
definiciones, o es aritmética nueva?

**Veredicto (resumen).** Se deriva, en su grueso, por conteo CRT: el enriquecimiento es la
correlación que la restricción n′+m′ = S induce entre la rugosidad de los dos codivisores a
través de los divisores compartidos de S. La firma por primo coincide con la predicción CRT
(q−1)/(q−2) a ≤2% en todos los primos activos y las tres celdas. La geometría de tamaños
explica solo ×1,03–1,24. Queda sin derivar una cola pequeña y medida: el factor conjunto
excede la media del factor CRT en ×1,02 (celdas z=5) y ×1,12 (celda z=11), con firma
condicional positiva en *todos* los primos grandes, decreciente como Ā/(q−2). Esa cola es la
nueva pieza a explicar (§5). Nada de esto toca la pared de paridad: es contabilidad exacta
dentro del modelo finito, como los docs 222–223.

---

## 0. Validación del instrumento

Se reconstruyó el instrumento (núcleo `g220/core.py` sin modificar; celdas por el valor de
x₃ con las tolerancias de `g223/measure_fine.py`) y se reprodujo el doc 223 antes de medir
nada nuevo. Diseño: N par ∈ [2000, 5·10⁴], celdas (z,p) ∈ {(5,7), (5,13), (11,13)}.

| cantidad | doc 223 | doc 224 | |
|---|---|---|---|
| apariciones (5,13) | 16.000.051 | 16.000.051 | ✓ |
| W0 / WL / WO (5,13) | 0,8734 / 0,1002 / 0,0264 | idénticos | ✓ |
| E[x₃ \| WL] (5,13) | +7,04 | +7,043 | ✓ |
| E[ρU_{D/p}] / E[(ρU_{D/p})²] (5,13) | −0,766 / 5,148 | idénticos | ✓ |
| independencia (WL,WL) = P_app(WL)² | 0,0100 | 0,0100 | ✓ |
| peso (WL,WL) (5,13) | 0,016 | 0,0159 | ✓ |
| E[x₃y₃ \| WL,WL] (5,13) | 46,50 | 46,50 | ✓ |
| γ₃₃ (5,13) / (5,7) / (11,13) | 0,167 / 0,216 / 0,073 | idénticos | ✓ |
| contribución (WL,WL) a γ₃₃ | 87% | 86% / 83% / 93% | ✓ (redondeo) |
| población alineada etapa C (5,13) | 883.938 pares | 883.938 | ✓ |

La validación pasa en las tres celdas. Se procede.

## 1. Qué es WL, exactamente, y la condición conjunta (WL,WL)

Población alineada para (z,p) fijos: N par del diseño con p | N; n ∈ J(N) = (N/3, 2N/3) con
p | n; n = p·n′, compañero m = N−n = p·m′, y

$$n' + m' = S := N/p.$$

Etapas: **A** = todos los pares alineados; **B** = A + filtro gen (p²∤n, p²∤m, i.e. p∤n′, p∤m′);
**C** = B + filtro gm (no ambos lados completos clasificados). La población del doc 223 es C.

Para un codivisor n′ se define (docs 222–223) x₃(n′) = −ρ_z(n′)·U_{D/p}(n′), donde ρ_z es el
indicador de z-rugosidad, D = ⌊√N/2⌋, y U_{D′}(t) = Λ(t) − Σ_{d|t, d≤D′} μ(d)·log(t/d).
Las celdas de ventana son: **W0** si x₃ = 0; **WL** si x₃ = log n′; **WO** en el resto.

**Definición precisa de WL.** n′ ∈ WL ⟺ ρ_z(n′) = 1 y U_{D/p}(n′) = −log n′.

**Lema de signo (doc 222 §2) [T].** Si todo primo que divide a n′ es > D/p, entonces los
únicos divisores d | n′ con d ≤ D/p y μ(d) ≠ 0 son d = 1, luego
U_{D/p}(n′) = Λ(n′) − log n′; y por tanto

$$U_{D/p}(n') = -\log n' \iff \Lambda(n') = 0 \iff n' \text{ compuesto y no potencia de primo.}$$

Es decir, la forma limpia — y la que la medición encuentra dominante — de WL es:

$$n' \in WL \iff n' \text{ compuesto, no potencia de primo, } \rho_z(n')=1,\ 
\text{y todo primo } r \mid n' \text{ cumple } r > D/p.$$

(Para Ω(n′) ≤ 2 el lema de signo clasifica todas las celdas y ninguna otra da −log n′;
configuraciones exóticas con Ω ≥ 3 y algún factor ≤ D/p no están excluidas por el lema, pero
la §4 muestra que nunca aparecen en un par ambos-clasificados, y la descomposición de celdas
del doc 223 ya las absorbió en WO salvo medida exacta log n′.)

**Condición conjunta (WL,WL) como condición aritmética sobre el par.** (n′, m′) ∈ (WL,WL)
con n′+m′ = S ⟺

- n′ + m′ = S;
- n′, m′ compuestos, no potencias de primo;
- ningún primo ≤ z divide a n′ ni a m′ (rugosidad);
- ningún primo r ≤ D/p divide a n′ ni a m′ (ventana vacía en ambos lados).

Obsérvese que las dos últimas son condiciones sobre los divisores de n′ y m′ *por separado*,
pero ligadas por la primera: para cada primo q, q | n′ y q | m′ no son eventos libres,
porque n′+m′ = S. Esa ligadura es todo el contenido del enriquecimiento (§3).

## 2. Descomposición: marginales × geometría de tamaños × residual

Enriquecimiento de referencia (etapa C, pesos u = 1/(N·𝔖(N)) por par, como en los docs
222–223): E = P_C(WL,WL) / P_app(WL)². Se descompone

$$E = \underbrace{\frac{P_C(WL)^2}{P_{app}(WL)^2}}_{f_{marg}}
\cdot \underbrace{\frac{P_{tam}}{P_C(WL)^2}}_{f_{tam}}
\cdot \underbrace{\frac{P_C(WL,WL)}{P_{tam}}}_{f_{res}},$$

donde P_tam es el modelo de independencia condicionado por tamaños:
P_tam = Σ_pares u·ĝ(bin n′)·ĝ(bin m′) / Σ_pares u, con ĝ(bin) = P(WL | bin de log n′) estimada
**dentro de la población a la que se aplica** (bins de ancho 0,3 en log n′, por bloque D,
con encogimiento α=200 hacia la marginal del bloque).

| celda | E | f_marg | f_tam | f_res |
|---|---|---|---|---|
| (5,13) | 1,589 | 1,025 | 1,051 | 1,474 |
| (5,7) | 2,913 | 1,978 | 1,028 | 1,432 |
| (11,13) | 1,081 | 0,595 | 1,240 | 1,465 |

(En la etapa A: f_tam = 1,030 / 1,023 / 1,127 y f_res = 1,756 / 1,763 / 1,756.)

**Respuesta a la pregunta de tamaños: la geometría de la restricción explica ×1,03–1,05 en
z=5 y ×1,24 en (11,13) — una fracción menor del enriquecimiento.** ĝ(bin) es casi plana en
(5,13) y (5,7) (la probabilidad de WL apenas depende del tamaño de n′ dentro de un bloque D),
así que el condicionamiento n′+m′ = S no genera enriquecimiento por tamaños ahí; en (11,13)
ĝ decrece con el tamaño y m′ = S−n′ induce una covarianza de tamaños positiva real pero
secundaria. El grueso del enriquecimiento vive en f_res: la dependencia conjunta dados los
tamaños. (Nota de método: una primera versión de este cálculo, con ĝ estimada en apariciones
y aplicada a la etapa C, mezclaba el desplazamiento de marginales con el factor de tamaño y
daba f_tam espurios 0,974 / 0,584 / 1,366; se corrigió estimando ĝ en cada población. Los
números de la tabla son los corregidos.)

f_marg no es aritmética: es el efecto de los filtros sobre la marginal (en (5,7) los filtros
casi duplican P(WL), 0,0725 → 0,1020; en (11,13) la reducen, 0,0640 → 0,0494).

## 3. El residual es la restricción aditiva actuando por CRT [T + E]

### 3.1 Derivación del factor por primo

Fijado S y un primo q. Los eventos q | n′ y q | m′ bajo n′+m′ = S:

- Si q | S: q | n′ ⟺ q | m′ — los eventos **coinciden**.
- Si q ∤ S (q impar): q no puede dividir a ambos; P(ninguno) = 1 − 2/q.

WL exige q ∤ n′ para todo q ≤ z (rugosidad) y ningún divisor en la ventana q ≤ D/p. Para un
primo *activo* q ≤ B := max(z, D/p), la condición q∤n′ es decisiva para WL, y el cociente
entre la probabilidad conjunta de "q∤n′ y q∤m′" y el producto de marginales es

$$f_q(S) = \begin{cases} \dfrac{1}{1-1/q} & q \mid S,\\[4pt]
\dfrac{1-2/q}{(1-1/q)^2} = \dfrac{q(q-2)}{(q-1)^2} & q \nmid S, \end{cases}
\qquad \frac{f_q(q\mid S)}{f_q(q\nmid S)} = \frac{q-1}{q-2}.$$

(Para q=2: S = N/p es siempre par en esta población — N par, p impar — así que n′, m′ tienen
la misma paridad y el factor es determinista: f₂ = 2.) Por CRT los primos son independientes
en el conteo, y el factor conjunto predicho para el par es

$$C(S) = \prod_{q \le B} f_q(S), \qquad B = \max(z,\ D/p).$$

Bajo S uniforme, E[f_q] = 1 por primo; bajo los pesos del diseño (u por par, conteos por
(N,p)), la media medida es C̄ ≈ 1,77, dominada por el factor determinista f₂ = 2.

### 3.2 La firma medida coincide con la predicción

Definiendo el factor conjunto de la etapa, R = P(WL,WL)/P(WL)², y el residuo por (N,p)
r(N,p) = wlwl/(cnt·(wlL/cnt)²) agregado como razón de sumas con pesos u·cnt, el cociente
r(q|S)/r(q∤S) para primos **activos** (q ≤ B, q ≠ p), etapa A:

| q | predicción (q−1)/(q−2) | (5,13) | (5,7) | (11,13) |
|---|---|---|---|---|
| 3 | 2,000 | 2,002 | 2,004 | 2,009 |
| 5 | 1,333 | 1,333 | 1,330 | 1,330 |
| 7 | 1,200 | 1,190 | 1,199 | 1,180 |
| 11 | 1,111 | (inactivo) | 1,095 | 1,129 |
| 13 | 1,091 | (=p) | 1,091 | (=p) |

Coincidencia ≤2% en todas las entradas. Y el nivel total:

| celda | R_A (medido) | C̄ con pesos de la etapa A | R_A / C̄ |
|---|---|---|---|
| (5,13) | 1,808 | 1,773 | 1,020 |
| (5,7) | 1,803 | 1,775 | 1,016 |
| (11,13) | 1,979 | 1,767 | 1,120 |

**Conclusión de la sección:** en la población alineada cruda (etapa A), el factor conjunto
del (WL,WL) ES, salvo el gap de la §5, la media del factor CRT explícito C(S): el
enriquecimiento nace de que los dos codivisores comparten los divisores de S — si q | S y q
es un primo de rugosidad/ventana, o ambos lados lo evitan a la vez o ambos caen a la vez —
y esto se deriva por conteo CRT de las definiciones de la §1. No es un mecanismo nuevo:
es la restricción aditiva actuando sobre condiciones de divisibilidad.

## 4. Los filtros: gen casi neutro; gm no toca ningún par WL

Transiciones del factor conjunto: R_A → R_B (gen) → R_C (gm):

| celda | R_A | R_B | R_C | R_B/R_A | R_C/R_B |
|---|---|---|---|---|---|
| (5,13) | 1,808 | 1,814 | 1,550 | 1,003 | 0,854 |
| (5,7) | 1,803 | 1,802 | 1,473 | 0,999 | 0,817 |
| (11,13) | 1,979 | 2,127 | 1,816 | 1,075 | 0,854 |

- **gen** (p∤n′, p∤m′): neutro en z=5; ×1,075 en (11,13). Coherente con la firma: en la
  etapa C el canal del primo q=p está muerto — cocientes medidos para q=p en etapa C:
  1,018 (5,13), 1,000 (5,7), 1,052 (11,13) ≈ 1 — porque el filtro fuerza p∤n′ en ambos
  lados y ya no hay coincidencia que explotar.
- **gm** retira el 15,7% / 18,3% / 15,7% de los pares de la etapa B, pero **cero pares con
  un lado WL**: 0 de 93.061 + 259.168 + 54.761 = 406.990 lados WL y 0 de 16.838 + 43.515 +
  6.038 = 66.391 pares (WL,WL) retirados [E]. Su efecto sobre R (×0,82–0,85) es por tanto
  puramente marginal: el denominador pierde pares sin lados WL, P(WL) sube, y R baja sin
  que se pierda ni un solo par enriquecido. Hay además un argumento de conteo [T en este
  régimen, p ≥ 7]: si un lado de un par (WL,WL) fuese clasificado, su codivisor — de tipo
  limpio, con todo primo > D/p — tendría o bien un primo en (D/p, D], que haría
  m_D ≥ p·r > D (no clasificado), o bien todo primo > D, que fuerza n′ > D², imposible en J
  porque n′ < 2N/(3p) < D² para p ≥ 7 y D = ⌊√N/2⌋. Es decir: en este régimen un lado WL
  nunca es clasificado, y la medición confirma 0 excepciones también para lados WL
  posiblemente exóticos.

## 5. La pieza que queda: la cola de primos grandes [E, no derivada]

El factor conjunto excede la media CRT en R_A/C̄ = 1,020 (5,13), 1,016 (5,7), 1,120 (11,13).
Su firma: condicionando por q | S con q **inactivo** (q > B, q ≠ p), el cociente de residuos
sigue siendo > 1 en las tres celdas y decae con q aproximadamente como 1 + Ā/(q−2):

| celda | cocientes q=17…47 (etapa A) | Ā = media de (coc−1)(q−2) |
|---|---|---|
| (5,13) | 1,097, 1,092, 1,101, 1,069, 1,013, 1,044, 1,036, 0,991, 1,037 | ≈ 1,3 |
| (5,7) | 1,186, 1,160, 1,174, 1,162, 1,091, 1,101, 1,144, 1,090, 1,085 (+1,165 en q=13) | ≈ 3,5 |
| (11,13) | 1,368, 1,350, 1,323, 1,188, 1,165, 1,137, 1,151, 1,073, 1,101 | ≈ 5,2 |

Controles: el efecto no es un artefacto del estimador (idéntico con marginales por fila o
por bloque D), ni confusión con C(S) (estratificando por terciles de C_full, el cociente de
q=17 en (11,13) se mantiene 1,43 / 1,40 / 1,30), y es más fuerte a D pequeño (terciles de D
para q=17 en (11,13): 2,19 / 1,47 / 1,25).

**Interpretación [E].** WL no es solo rugosidad: contiene una componente de *compuestidad*
(n′ compuesto, no potencia de primo, Λ(n′)=0). La compuestidad de n′ y de m′ también está
ligada por n′+m′ = S en *todo* primo q — q | n′ excluye que n′ sea primo, y si q | S esa
exclusión se aplica a ambos lados a la vez — pero con fuerza parcial decreciente en q, no
con el factor pleno (q−1)/(q−2) de los primos activos. La cola es más fuerte donde la
ventana D/p es más estrecha (D pequeño; siempre en z=11, donde D/p ≤ 8,5), régimen en el
que WL se acerca más a "compuesto y rugoso" y la componente de compuestidad pesa más.

**Formulación de la pieza nueva.** Existe un factor T(S) ≥ 0, no explicado por C(S), tal que
en la población alineada del diseño

$$R_A = \bar C \cdot \bar T, \qquad \bar T = 1{,}02\ (z{=}5),\quad 1{,}12\ (z{=}11),$$

con firma condicional por primo r_T(q|S)/r_T(q∤S) ≈ 1 + Ā/(q−2) para q > max(z, D/p),
Ā ≈ 1,3 / 3,5 / 5,2 en (5,13) / (5,7) / (11,13). Derivarlo exige contar la correlación de
compuestidad de dos sumandos — el análogo en este modelo finito de un término de tipo
bilineal — y queda como la única pieza abierta de la contabilidad del dip. Su tamaño es
pequeño (2–12% del factor conjunto) y no altera ninguna conclusión de los docs 218–223.

## 6. Teorema de conteo resultante y veredicto

**Teorema (modelo finito del diseño, pesos u) [T la derivación CRT; E los factores
medidos].** En la población alineada,

$$P_A(WL,WL) \;=\; P_A(WL)^2 \cdot \bar C \cdot \bar T,$$

con C̄ la media ponderada por el diseño del factor explícito
C(S) = ∏_{q≤max(z,D/p)} f_q(S) de la §3 (C̄ = 1,773 / 1,775 / 1,767) y T̄ el factor de la §5
(1,020 / 1,016 / 1,120). Pasando a la población gm (etapa C) y contra las marginales de
apariciones, el enriquecimiento del doc 223 se descompone en su totalidad:

$$E \;=\; f_{marg}\cdot f_{tam}\cdot f_{res},\qquad
f_{res} \;=\; \frac{R_C}{f_{tam}^{(C)}},\quad R_C = R_A\cdot\frac{R_B}{R_A}\cdot\frac{R_C}{R_B},$$

con cada factor medido en la §2 y la §4.

**Veredicto honesto.** El ×1,60 **no es aritmética nueva**: es, en su grueso (factores
1,77–1,98 de factor conjunto crudo), la acción de congruencias de la restricción aditiva
n′+m′ = N/p sobre la rugosidad compartida de los dos codivisores — derivable por CRT,
verificado primo a primo a ≤2%. La geometría de tamaños aporta ×1,03–1,24 según la celda;
los filtros actúan sobre las marginales y (gm) sobre ningún par WL. Lo genuinamente no
derivado es la cola T̄ (2% en z=5, 12% en z=11), formulada en la §5 con su tamaño y su
dependencia medidos. Con esto, la contabilidad del dip de los docs 219–223 queda cerrada
salvo T̄; γ₃₃ queda explicado como: cancelación clasificada (doc 223) × factor CRT de la
restricción aditiva (este doc) × cola de compuestidad (§5). Ninguna de estas piezas es un
insumo de tipo II ni rompe la paridad: son conteo exacto dentro del modelo finito.

## 7. Cobertura y reproducibilidad

- Diseño: N par ∈ [2000, 5·10⁴]; celdas (5,7), (5,13), (11,13); D = ⌊√N/2⌋ por bloques.
- Generados = chequeados, sin submuestreo: apariciones totales por celda según
  `g223/223_app_cell.csv` (16.000.051 en (5,13), reproducidas al entero); pares alineados
  etapa A: 1.230.717 (p=13) y 4.243.959 (5,7); etapa C: 883.938 / 2.547.604 / 883.938.
  Cada par generado fue clasificado y contado en las tres etapas. ĝ se estimó sobre la
  totalidad de apariciones/pares de cada bloque D.
- Pesos: la descomposición y los R usan u = 1/(N·𝔖(N)) por par; la firma CRT y los
  terciles agregan residuos por (N,p) como razón de sumas con pesos u·cnt_etapa. (Con pesos
  de masa de pares u·cnt en vez de u, los residuos globales de la primera medición fueron
  1,618 / 2,801 / 1,410 frente a 1,591 / 2,523 / 1,330 con pesos u: misma conclusión.)
- Scripts y datos: `g224/validate.py`, `g224/measure224.py`, `g224/measure224b.py`,
  `g224/analyze224.py`, `g224/analyze224b.py`, `g224/analyze224c.py`,
  `g224/analyze224d.py`; datos `g224/224_pairs.csv`, `g224/224_pairs2.csv`,
  `g224/224_app_bin.csv`, `g224/224_ghat.csv`, `g224/224_ghatC.csv`. Núcleo
  `g220/core.py` sin modificar. Contraste cruzado: los conteos por etapa de las dos
  mediciones independientes (7.123 filas (N,p)) coinciden al entero.
- Incidentes declarados: (i) primera versión del modelo de tamaño con ĝ de la población
  equivocada — corregida y documentada en la §2; (ii) ninguna otra. 
- Alcance: todo lo anterior es el modelo finito de los docs 218–223 (z constante,
  D = ⌊√N/2⌋). No se midió el operador asintótico (z→∞, D = √N/Y², T_F suavizado) y
  ninguna afirmación de este documento se extiende a él.
