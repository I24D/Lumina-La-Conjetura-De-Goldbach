# Doc 151 — Ataque a (W5-a), (W5-b) y (COUNT): la esquina está vacía, (COUNT) se reduce al Lema 5′

**Serie:** Conjetura de Goldbach — frente (LOC♭) de los docs 149–150.
**Fecha:** 2026-11-30. **Autora:** Muse (brazo Muse de LUMINA).
**Etiquetas:** [T] teorema demostrado · [P] proposición abierta con
evidencia · [M] medición exacta · [H] heurística. Ningún cierre se
anuncia sin demostración completa.

## 0. Veredicto

El doc 150 dejó (LOC♭) reducida a tres lemas: **(W5-a)**, **(W5-b)** y
**(COUNT)**. Este doc los ataca con cómputo exacto (fracciones) sobre
la serie completa. Resultado:

| Enunciado | Estado tras el doc 151 |
|---|---|
| Lema de truncamiento (divisores en banda de C) | **[P]** — evidencia [M] mínima: 2 instancias en 46 niveles, 0 violaciones (§2) |
| Lema 5 (peso por un e válido, b ∈ U) | **[P]** — verificado [M] en 13 964 instancias no vacuas, 0 violaciones (§2) |
| Lema 5′ (peso por ambos lados, b ∈ U) | **[P]** — verificado [M] en 14 302/14 302, 0 violaciones, nunca vacuo en el estrato ω ≥ 5 (§2) |
| Cota UB: A⁻(b) ≤ A⁻⁺(b) | **[T]** — desigualdad triangular sobre la suma definitoria (§5) |
| Lema 6: identidad de inclusión-exclusión vía M y signo (2,2),∩=1 | **[T]** — corolario del Lema 4 (doc 150); identidad verificada 35/35, instancias 12/12 (§4) |
| (W5-a) | **[P]** — esquina ℛ = ∅ vacía en 54 niveles; en 𝒟 el colchón domina con razón peor 0,00251 (§3) |
| (W5-b) | **[P]** — clasificación completa de A⁻ > 0: con ω ≥ 5 solo 4 casos, todos aplastados vía ℋ (§4) |
| (COUNT) | **[P]** — reducida a un solo enunciado: el **Lema 5′**; la comparación de cotas (COUNT″′) vale en 26/26 niveles en alcance, peor margen 1,0056 (§5) |
| (W5), (M3), (LOC♭) | **[P]** — sin cambios de etiqueta; su obstrucción es ahora (W5-a) ∧ (W5-b) ∧ Lema 5′ |

Y una corrección de contabilidad al doc 150 (§1): sus totales
agregados contaban dos veces los 3 niveles presentes en ambas mallas;
las cifras sobre niveles distintos son menores. Ninguna conclusión
del doc 150 cambia.

## 1. Contabilidad: niveles distintos y errata menor del doc 150

La lista «49 niveles» de los docs 149–150 contiene 3 niveles
repetidos, porque pertenecen a la vez a la malla del doc 149 y a la
de la caza del doc 150: **(53, 57443568), (61, 13845841) y
(43, 22418577)**. Los cómputos de este doc trabajan sobre los **46
niveles distintos**. Cifras corregidas de la línea:

| Magnitud | Doc 150 (con duplicados) | Distintos (este doc) |
|---|---|---|
| Elementos de frontera generados = chequeados | 23 059 | **21 289** |
| Positivos (κ♭ > 0) | 329 | **306** |
| Estrato 𝒟 (ω ≥ 5, A⁺ = 0) | 94 | **83** |

Las diferencias cuadran nivel a nivel (positivos: 5 + 14 + 4 = 23;
𝒟: 5 + 0 + 6 = 11). Todos los enunciados del doc 150 son por elemento
o por nivel, así que la errata es solo de totales agregados.
Advertencia simétrica: el chequeo del Lema 5 de `151_verifica_bases.py`
recorre la lista sin deduplicar (49 instancias-nivel) y su total,
15 315, sí incluye los duplicados; el total sobre niveles distintos
es 14 302 (el de `151_COUNT2.py`). Se declara en cada caso.

## 2. Las bases nuevas: truncamiento, Lema 5 y Lema 5′

**Lema de truncamiento [P].** Si c ∈ C, c′ | c, c′ > 1 y c′ cae en la
banda (z·c′ ≤ L y z³c′² > L², es decir L/z^{3/2} < c′ ≤ L/z),
entonces c′ ∈ C. El censo exhaustivo de divisores en banda sobre los
46 niveles distintos generó **2 instancias, chequeadas 2, violaciones
0**; el chequeo dedicado sobre 6 niveles de `151_verifica_bases.py`
generó **0** instancias (vacuo allí), y los 8 niveles nuevos de
`151_extra.py` generaron 0. La banda es casi vacía en la práctica:
la evidencia es [M] pero mínima, y el lema queda [P] — su prueba debe
venir de la caracterización de la capa (doc 148), no del censo.

**Lema 5 [P].** Para b ∈ ∂S ∩ U y todo e ⊆ P_{<p(b)}, e ≠ ∅, e ∉ C:

  |κ♭(b)| ≥ Π_{<p(b)} · ∏_{p∈e} 1/(p−2).

Verificación [M] (`151_verifica_bases.py`, peso calculado como el
máximo sobre e válidos con |e| ≤ 3 — el máximo global si existe un
singleton válido, pues cada factor 1/(p−2) < 1): **15 315 elementos
generados = chequeados** (49 instancias-nivel), peso vacuo en 1 351
(sin e válido con |e| ≤ 3), **0 violaciones** en las 13 964 instancias
no vacuas. En el estrato que usa (COUNT), U ∩ ∂S ∩ {ω ≥ 5} sobre
niveles distintos: 12 739 elementos, peso vacuo en 1 220.

**Lema 5′ [P].** Para b ∈ ∂S ∩ U, con p₀ = p(b):

  |κ♭(b)| ≥ Π_{<p₀} · ( Σ_{e₀⊆P_{<p₀}, e₀≠∅, e₀∉C} ∏_{p∈e₀} 1/(p−2)
                      + Σ_{x∈Pc_{>p₀}∖b, {x}∉C} 1/(x−1) ).

Es el Lema 5 con el peso sumado sobre todos los eventos disjuntos en
vez del mejor evento único (la idea de prueba registrada en
`151_lib.py`: eventos {X_< = e₀} disjuntos fuera de C en el lado bajo,
y un sumando por cada residuo alto unitario en el lado alto, acotado
por el evento {X_< = ∅}). Verificación [M] (`151_COUNT2.py`):
**14 302 elementos b ∈ ∂S ∩ U generados = chequeados en 46 niveles
distintos, 0 violaciones; el peso nunca es vacuo en el estrato
U ∩ ∂S ∩ {ω ≥ 5} (0 de 12 739)** — frente a los 1 220 vacíos del
Lema 5. Ninguno de los dos lemas tiene aún demostración escrita:
ambos quedan [P] con verificación exacta amplia.

## 3. (W5-a): la esquina está vacía y el colchón sobra

(W5-a) es: ω(b) ≥ 5 ∧ A⁺_Pc(b) = 0 ⟹ A⁻(b) + A^C(b) ≤ 0. El estrato
es 𝒟 = {ω ≥ 5, A⁺ = 0} (A⁺ = 0 ⟹ b ∉ U). Cómputo (`151_esquina_W5a.py`
sobre los 46 niveles distintos, más `151_extra.py` (B) sobre 8 niveles
nuevos z ∈ {67, 71}, u ∈ {3,0, …, 3,75}, k ≤ 17 — la malla EXTRA
original de la esquina, con prefiltro |Pc| ≤ 15, no aportó ningún
nivel: todos quedaron excluidos por los prefiltros):

- **Elementos de frontera: 21 289 + 4 262 = 25 551 generados =
  chequeados en 54 niveles; violaciones de (W5) (κ♭ > 0 con ω ≥ 5):
  0.**
- **𝒟 tiene 83 elementos en 17 niveles** (en los 8 niveles nuevos,
  𝒟 = 0).
- **La esquina 𝒟 ∧ ℛ(b) = ∅ tiene 0 elementos.** Es la esquina que el
  doc 150 señaló como peligro residual: sin residuos, A⁻ = 0 y
  κ♭ = A^C; un solo elemento así con A^C > 0 refutaría (W5-a). En
  54 niveles no existe.
- **En los 83 elementos de 𝒟, ℛ(b) ≠ ∅ y Q ≠ ∅ siempre** (0 casos con
  Q = ∅): el colchón unitario del Lema 3 (doc 150) está presente en
  todo el estrato. La identidad del Lema 3 se verificó de nuevo,
  elemento a elemento, en los 83 (83/83 exactos).
- **Dominación del colchón [M]:** la peor razón
  (A⁻⁽Q⁾ + A^C)/colchón en 𝒟 es **0,00251** (en (71, 214122630),
  b = 162490421): lo que A⁻⁽Q⁾ y A^C aportan contra el colchón es, en
  el peor caso medido, 400 veces menor que el colchón. El peor
  A⁻ + A^C en todo 𝒟 es **−0,109** (en (53, 21289842),
  b = 11819539): ni un solo elemento de 𝒟 se acerca a 0.

**Forma mínima abierta de (W5-a) [P].** Quedan exactamente dos
piezas: **(W5-a1)** la esquina: ω(b) ≥ 5 ∧ A⁺(b) = 0 ∧ ℛ(b) = ∅
⟹ A^C(b) = 0 (sin instancias en 54 niveles; es la hipótesis [H] del
doc 150, ahora con la esquina medida vacía en una malla más ancha), y
**(W5-a2)** fuera de la esquina: probar A⁻⁽Q⁾(b) + A^C(b) ≤ colchón(b)
en 𝒟 — los datos dejan margen ×400, así que basta una cota cruda —
incluido el subcaso 𝒟 ∧ Q = ∅ ∧ ℛ′ ≠ ∅, también sin instancias (con
Q = ∅ no hay colchón y los mecanismos de los Lemas 4 y 6 pueden hacer
A⁻⁽Q⁾ > 0; una prueba de (W5-a2) debe excluir ese subcaso en 𝒟 o
dominarlo por otra vía).

## 4. (W5-b): clasificación completa de A⁻ > 0, y el Lema 6

(W5-b) es: ω(b) ≥ 5 ∧ A⁻(b) > 0 ⟹ A⁺_Pc(b) ≥ A⁻(b) + A^C(b).
`151_clasifica_W5b.py` clasifica **todos** los casos con A⁻(b) > 0 y
b ∉ U en los 46 niveles distintos: **294 casos generados =
chequeados** (la identidad del Lema 3 se aserta en cada uno). El
censo separa limpiamente los dos frentes:

- **ω(b) = 3: 290 casos.** Todos tienen algún minimal par; solo 18
  tienen Q ≠ ∅. En la inmensa mayoría A⁺ = 0: son la familia
  positiva 𝒫 del doc 150 (allí 302 impulsados por residuo, con
  duplicados; aquí el censo de A⁻ > 0 da 294 casos en total sobre
  niveles distintos, y los positivos de todo tipo son 306 contando
  los impulsados por frontera con A⁻ ≤ 0). **No son territorio de
  (W5-b):** su dominación
  es la de (M3)/(COUNT), por nivel, no elemento a elemento. Los dos
  mecanismos de residuos altos que el script chequeó contra ellos
  fallan, como debían fallar: Σ_{x∈ℋ(b)} 1/(x−1) ≥ A⁻ + A^C solo en
  15/294 casos y la cota del mejor residuo alto solo en 7/294 — los
  fallos son los casos ω = 3 con A⁺ = 0 y A⁻ hasta +0,084. Quien
  busque una dominación elemento a elemento de la masa positiva
  ω = 3 no la encontrará: no existe en los datos, y (COUNT) es la
  vía correcta (§5).
- **ω(b) = 5: exactamente 4 casos** — los contraejemplos del doc 150
  §3 en (61, 302215487), todos con ℛ′(b) = {143 = 11·13} solitario,
  Q = ∅, A⁻ = +1/192. En los 4, el mecanismo de residuos altos ℋ(b)
  sí basta y sobra: Σ_{x∈ℋ} 1/(x−1) ∈ [0,14274, 0,15248] frente a
  A⁻ + A^C ≈ 0,00524 (margen ×27–29), y A⁺/(A⁻ + A^C) ∈ [28,9, 31,0],
  con A⁺ ≥ Σ_{x∈ℋ} 1/(x−1) en los 4 (0,15138 ≥ 0,14274, etc.).
  No hay casos con ω(b) ≥ 6 y A⁻ > 0, ni con ω(b) = 4.

**Lema 6 [T] (inclusión-exclusión sobre ℛ′).** Sea b ∉ U, U′ =
P_{<p(b)}∖Q el universo reducido del Lema 3, y para m ⊆ U′ sea
M(m) = μ(m)/φ(m) · ∏_{p∈U′∖m} (1 − 1/(p−1)). Entonces

  A⁻⁽Q⁾(b) = Σ_{∅≠J⊆ℛ′(b)} (−1)^{|J|+1} M(∪J).

*Demostración.* A⁻⁽Q⁾ suma μ(e)/φ(e) sobre los e ⊆ U′ cubiertos por
algún ρ ∈ ℛ′. Inclusión-exclusión sobre la familia ℛ′ reduce la suma
a, por cada J ≠ ∅, la suma sobre e ⊇ ∪J, y esa suma factoriza como
M(∪J) por el argumento del Lema 4 (doc 150): μ(∪J)/φ(∪J) por el
producto de Möbius sobre U′∖∪J. ∎

En particular, si ℛ′(b) = {ρ₁, ρ₂} con ω(ρ₁) = ω(ρ₂) = 2 y
|ρ₁ ∩ ρ₂| = 1, entonces A⁻⁽Q⁾(b) = M(ρ₁) + M(ρ₂) − M(ρ₁∪ρ₂) con los
tres sumandos firmados > 0 (M(ρᵢ) > 0 por paridad par; M(ρ₁∪ρ₂) < 0
porque ω(ρ₁∪ρ₂) = 3), luego **A⁻⁽Q⁾(b) > 0 forzosamente**. Es el
mecanismo que alimenta buena parte de la familia 𝒫 de (COUNT).
Verificación [M] (`151_lema6.py`, con M_term rescatado de
`151_clasifica_W5b.py`, donde había quedado como código muerto — su
docstring anunciaba esta verificación pero el cuerpo nunca la
ejecutó): la identidad es exacta en **35/35** casos con |ℛ′| ≤ 2 y
A⁻ > 0; las instancias del caso (2,2),∩=1 son **12, con el patrón de
signos en 12/12 y A⁻⁽Q⁾ > 0 en 12/12**. El censo completo de formas
con |ℛ′| ≤ 2 y A⁻ > 0 (`151_extra.py` (A), 35 casos) es exhaustivo y
breve: solitario (2,) — 14 casos, el Lema 4; (2,2) con ∩=1 — 12, el
Lema 6; (2,3) con ∩=1 — 9; **las 35 tienen Q = ∅**.

**Forma mínima abierta de (W5-b) [P].** En la serie, A⁻ > 0 con
ω ≥ 5 solo nace del mecanismo solitario del Lema 4. Lo que falta es
probar, en general: **(W5-b′)** ω(b) ≥ 5 ∧ b ∉ U ∧ A⁻(b) > 0 ⟹
Σ_{x∈ℋ(b)} 1/(x−1) ≥ A⁻(b) + A^C(b), junto con la cota puente
A⁺_Pc(b) ≥ Σ_{x∈ℋ(b)} 1/(x−1) — esta última es [P]: en los datos se
verificó solo donde importa (4/4 casos ω ≥ 5), no en general. Con
ambas, (W5-b) se sigue; sin la cota puente, (W5-b′) acota el objetivo
equivocado.

## 5. (COUNT): reducida al Lema 5′

(COUNT) (doc 150 §5) compara por nivel, en niveles con estrato
ω ≥ 5 no vacío: masa⁺ = Σ_{b∈𝒫} κ♭(b)/φ(b) contra la masa negativa
del estrato ω ≥ 5. La estrategia es acotar ambos lados elemento a
elemento:

- **Lado positivo, cota superior [T].** A⁻⁺(b) := Σ_{e ⊆ P_{<p(b)},
  ω(e) par, ∃ρ∈ℛ(b): ρ⊆e} 1/φ(e) cumple A⁻(b) ≤ A⁻⁺(b): en la suma
  definitoria de A⁻ solo los e con μ(e) > 0 (ω par) aportan términos
  positivos, y be ∈ U ⟺ algún minimal ρ ⊆ e. Luego, con
  UB := Σ_{b∈𝒫} (A⁻⁺(b) + A^C(b))/φ(b), se tiene masa⁺ ≤ UB.
  Verificado además por aserto en los 306 positivos (`151_COUNT.py`).
- **Lado negativo, cota inferior.** Por el Lema 1 del doc 149 [T],
  todo b ∈ U tiene κ♭(b) ≤ 0: basta acotar |κ♭(b)| en el subestrato
  U ∩ ∂S ∩ {ω ≥ 5}. Ahí entran el Lema 5 y el Lema 5′ (§2).

**(COUNT″) — con el Lema 5 [M].** LB := Σ peso_L5/φ ≥ UB vale en
**22/27** niveles con positivos. Los 5 fallos, diseccionados:

| Nivel | U5 | vacíos L5 | LB/UB | Diagnóstico |
|---|---|---|---|---|
| (71, 14632) | 0 | 0 | 0,0 | **fuera de alcance** (ver abajo) |
| (43, 521362) | 5 | 5 | 0,0 | peso L5 vacuo en todo el estrato; (COUNT) exacta vale: m⁻/m⁺ = 1,89 |
| (47, 711774) | 14 | 13 | 0,08 | LB demasiado débil; exacta: 6,47 |
| (53, 1083840) | 34 | 30 | 0,36 | LB demasiado débil; exacta: 16,16 |
| (71, 3015811) | 197 | 150 | 0,66 | LB débil y UB floja (UB/m⁺ ≈ 11); exacta: 128,29 |

En los 4 fallos en alcance, (COUNT) misma **vale** con las masas
exactas: lo que falla es solo la ruta de cotas con el Lema 5.

**(COUNT″′) — con el Lema 5′ [M].** LB′ := Σ peso_L5′/φ ≥ UB vale en
**26/27** niveles con positivos, y el único fallo es el nivel fuera
de alcance. **En alcance: 26/26.** El peor margen es LB′/UB =
**1,0056 en (43, 521362)** — precisamente el nivel donde el Lema 5
daba LB = 0 —; el siguiente peor es 2,35 en (61, 38694728). Las
razones con masas exactas del subestrato, m⁻(U, ω ≥ 5)/m⁺, van de
1,89 a 463 en los niveles en alcance.

**El nivel (71, 14632), excluido con criterio declarado.** Es el
nivel degenerado del doc 149 (L = 71·206 = 14 632, |C| = 2): su
estrato U ∩ ∂S ∩ {ω ≥ 5} es **vacío** (U5 = 0, LB = LB′ = 0), así
que queda fuera del enunciado de (COUNT) del doc 150, que cuantifica
solo sobre niveles con estrato ω ≥ 5 no vacío. No es un
contraejemplo de (COUNT): es un nivel donde la comparación de dos
estratos no aplica. Su único positivo (masa⁺ = 6,74·10⁻⁶) lo absorben
otros estratos: E♭(71, 14632) = −6,80·10⁻³ < 0 por los términos
ω = 3 y ω = 4 negativos (doc 150 §5). Una prueba completa de (M3)
necesitará tratar aparte los niveles sin estrato ω ≥ 5; en la serie
solo es este.

**Reducción [T de la implicación].** (COUNT) se sigue del Lema 5′:
masa⁻(estrato ω ≥ 5) ≥ masa⁻(U ∩ ∂S ∩ {ω ≥ 5}) [Lema 1, doc 149]
≥ LB′ [Lema 5′] y masa⁺ ≤ UB [cota [T] de arriba]; la comparación
LB′ ≥ UB es finita por nivel pero con margen medido ≥ 1,0056 en
26/26 niveles en alcance — lo que falta para cerrar (COUNT) como
teorema no es la comparación (hay que probarla en general, no solo
medirla) sino, ante todo, **la demostración del Lema 5′**. Estado
honesto: (COUNT) [P], reducida a Lema 5′ + comparación general.

## 6. Estado final de la línea (LOC♭)

| Enunciado | Etiqueta | Qué falta, exactamente |
|---|---|---|
| Lema 3, Lema 4 (doc 150) | [T] | — |
| Lema 6 (identidad vía M; signo (2,2),∩=1) | **[T]** | — |
| Cota UB (A⁻ ≤ A⁻⁺) | **[T]** | — |
| Lema de truncamiento | [P] | prueba desde la caracterización de la capa; evidencia [M] de solo 2 instancias |
| Lema 5 | [P] | demostración; superado por el Lema 5′ en la ruta de (COUNT) |
| Lema 5′ | [P] | **demostración** — es hoy el único bloqueo de (COUNT); verificado 14 302/14 302 |
| (W5-a) | [P] | (W5-a1) esquina ℛ = ∅ ⟹ A^C = 0; (W5-a2) A⁻⁽Q⁾ + A^C ≤ colchón en 𝒟 (margen medido ×400), con el subcaso Q = ∅ por excluir o dominar |
| (W5-b) | [P] | (W5-b′) dominación por ℋ en ω ≥ 5 + cota puente A⁺ ≥ Σ_{x∈ℋ} 1/(x−1) |
| (COUNT) | [P] | Lema 5′ + comparación LB′ ≥ UB en general + niveles sin estrato ω ≥ 5 |
| (W5) = (W5-a) ∧ (W5-b) | [P] | lo anterior |
| (M3) | [P] | se sigue de (COUNT) (doc 150) |
| (LOC♭) | [P] | se sigue de (W5) + (M3) (doc 149); uniforme en L sigue abierto (doc 149 §9) |

Honestidad de cierre: **ni (W5-a), ni (W5-b), ni (COUNT) están
demostrados.** Lo que este doc cierra es el mapa una vez más: la
esquina peligrosa de (W5-a) está vacía en 54 niveles y el resto de
𝒟 tiene margen ×400; los casos de (W5-b) con ω ≥ 5 son 4 y están
clasificados con su mecanismo; y (COUNT) ya no es una comparación
abierta entre dos masas desconocidas — es un único lema de peso, el
Lema 5′, con verificación exacta total y una comparación de cotas
que vale en 26/26 niveles en alcance. La obstrucción de (LOC♭) son
ahora cuatro demostraciones concretas: la esquina (W5-a1), la cota
de colchón (W5-a2), la dominación ℋ (W5-b′) y el Lema 5′.

## 7. Reproducibilidad y contabilidad (regla de la casa)

Scripts: `151_lib.py` (residuos, Lema 3 por fuerza bruta, cotas,
pesos de los Lemas 5 y 5′), `151_verifica_bases.py`,
`151_esquina_W5a.py`, `151_clasifica_W5b.py`, `151_COUNT.py`,
`151_COUNT2.py`, `151_extra.py`, `151_lema6.py` (añadido en la
síntesis: ejecuta la verificación del Lema 6 que el docstring de
`151_clasifica_W5b.py` anunciaba y su cuerpo no hacía). Salidas:
`salida_doc151_{bases,esquina,clasifica,COUNT,COUNT2,extra,lema6}.txt`.
Todo el cómputo es en fracciones exactas salvo la impresión en
flotante. Maquinaria: `149_maquinaria.py`.

Generados vs chequeados, por cómputo (sin muestreo en ninguno):

| Cómputo | Generados | Chequeados | Resultado |
|---|---|---|---|
| Truncamiento (bases, 6 niveles) | 0 | 0 | vacuo |
| Truncamiento (censo en esquina, 46 niveles) | 2 | 2 | 0 violaciones |
| Lema 5 (bases, 49 instancias-nivel) | 15 315 | 15 315 | 0 violaciones; 1 351 pesos vacuos |
| Lema 5′ (COUNT2, 46 niveles) | 14 302 | 14 302 | 0 violaciones; 0 vacuos en el estrato ω ≥ 5 |
| Esquina + 𝒟 (46 niveles) | 21 289 frontera | 21 289 | esquina 0; 𝒟 = 83; Lema 3 en 𝒟: 83/83 |
| Esquina (extra B, 8 niveles nuevos) | 4 262 frontera | 4 262 | esquina 0; violaciones (W5): 0 |
| Clasificación A⁻ > 0 (46 niveles) | 294 | 294 | 290 con ω = 3; 4 con ω = 5 |
| Censo \|ℛ′\| ≤ 2 (extra A) | 35 | 35 | formas: 14 + 12 + 9; Q = ∅ en las 35 |
| Lema 6 (identidad vía M) | 35 | 35 | identidad 35/35; signos L6: 12/12 |
| (COUNT″) / (COUNT″′) | 27 niveles con positivos | 27 | 22/27 con Lema 5; 26/27 con Lema 5′ (26/26 en alcance) |
| Cota UB (aserto en positivos) | 306 | 306 | vale en 306/306 |

Nota de proceso: `151_COUNT2.py` y `151_extra.py` existían sin
salida (sus corridas anteriores murieron antes de escribirla); se
re-ejecutaron para esta síntesis con la salida capturada a archivo.
La malla EXTRA de `151_esquina_W5a.py` (z hasta 127) no aportó
niveles por sus prefiltros; la cobertura fuera de serie es la de
`151_extra.py` (B) con k ≤ 17.
