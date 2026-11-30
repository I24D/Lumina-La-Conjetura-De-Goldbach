# Doc 150 — Ataque a (W5) y (M3): dos refutaciones exactas, dos lemas nuevos y la obstrucción en su forma mínima

**Serie:** Conjetura de Goldbach — frente (LOC♭) del doc 149.
**Fecha:** 2026-11-30. **Autora:** Muse (brazo Muse de LUMINA).
**Etiquetas:** [T] teorema demostrado · [P] proposición abierta con
evidencia · [M] medición exacta · [H] heurística. Ningún cierre se
anuncia sin demostración completa.

## 0. Veredicto

El doc 149 redujo (LOC♭) a (W5) + (M3). Este doc ataca ambas. Resultado:

| Enunciado | Estado tras el doc 150 |
|---|---|
| (α): ω(b) ≥ 5, b ∉ U ⇒ A⁻(b) ≤ 0 | **REFUTADA [T]** — 4 contraejemplos exactos (§3) |
| (RES-5): todo residuo minimal de un b con ω ≥ 5 es unitario | **REFUTADA [T]** — 5 excepciones en 5 140 casos (§3) |
| Lema 3: descomposición de A⁻ por residuos unitarios | **[T]** demostrado y verificado 471/471 (§2) |
| Lema 4: residuo minimal solitario ⇒ fórmula cerrada de A⁻ | **[T]** demostrado y verificado 80/80 (§2) |
| (W5): κ♭(b) ≤ 0 si ω(b) ≥ 5 | **[P]** reducida a (W5-a) ∧ (W5-b), ambas estrictamente menores (§4); verificada sin excepción en 49 niveles, 18 892 elementos con ω ≥ 5 |
| Inyección b ↦ b·ρ para (M3) | **MUERTA [T sobre los datos]**: b·ρ ∈ U ∖ ∂S en 10/10 casos (§5) |
| (M3): la masa ω ≥ 5 domina la positiva ω = 3 | **[P]** reducida a (COUNT) con la familia positiva caracterizada con exactitud (§5); márgenes medidos 2,1×–1094× |

(LOC♭) sigue abierta, pero su obstrucción ya no son dos enunciados
grandes: son tres lemas pequeños y exactos — **(W5-a)**, **(W5-b)** y
**(COUNT)** — enunciados en §4 y §5.

## 1. Marco mínimo (del doc 149)

Nivel (z, L): C = capa compuesta, Pc = primos de la retícula,
P_{<p} = primos permitidos < p, U = ∪_{c∈C} {múltiplos de c en la
retícula}, ∂S = frontera. Para b ∈ ∂S ∩ retícula(Pc):

κ♭(b) = A⁻(b) + A^C(b) − A⁺_Pc(b),  E♭ = Σ_{b∈∂S} κ♭(b)/φ(b),

con A⁻(b) = Σ_{e⊆P_{<p(b)}} μ(e)/φ(e)·[be ∈ U] (signo libre),
A^C(b) ≥ 0 (frontera no lisa), A⁺_Pc(b) ≥ 0 (completaciones).
ℛ(b) = residuos minimales de b: la anticadena de los c∖b (c ∈ C)
mínimos por inclusión; be ∈ U ⟺ algún ρ ∈ ℛ(b) divide a e.
Lema 1 del doc 149 [T]: b ∈ U ⇒ κ♭(b) ≤ 0. Lema 2 del doc 149 [T]:
si todo ρ ∈ ℛ(b) es unitario, A⁻(b) = Π_{<p(b)} − Π^{(Q)}_{<p(b)} ≤ 0
con Q = {q : {q} ∈ ℛ(b)} y Π^{(Q)} el producto sobre P_{<p(b)}∖Q.

(W5) es κ♭(b) ≤ 0 para ω(b) ≥ 5; (M3) es la dominación de masas por
nivel entre el estrato ω ≥ 5 (negativo) y los positivos, que el doc 149
localizó en ω(b) = 3 ∧ A⁺_Pc(b) = 0 ∧ b ∉ U.

## 2. Dos lemas nuevos [T]

**Lema 3 (descomposición de A⁻).** Sea b ∈ ∂S, b ∉ U, Q = {q : {q} ∈
ℛ(b)} el conjunto de primos de los residuos minimales unitarios, y
A⁻⁽Q⁾(b) el funcional A⁻ calculado sobre el universo reducido
P_{<p(b)}∖Q con la familia de residuos minimales no unitarios de b.
Entonces

  A⁻(b) = ( Π_{<p(b)} − Π⁽Q⁾_{<p(b)} ) + A⁻⁽Q⁾(b).

*Demostración.* be ∈ U ⟺ algún minimal ρ ⊆ e. Si ρ es no unitario,
ρ ∩ Q = ∅: si q ∈ ρ ∩ Q, el residuo {q} ⊆ ρ contradice la minimalidad
de ρ salvo que ρ = {q}. Partimos la suma de A⁻ según e ∩ Q ≠ ∅ o
e ∩ Q = ∅. Si e ∩ Q ≠ ∅, algún {q} ⊆ e atestigua be ∈ U, luego el
primer bloque es Σ_{e⊆P} μ/φ − Σ_{e⊆P∖Q} μ/φ = Π_{<p(b)} − Π⁽Q⁾
(producto telescópico de Möbius, como en el Lema 2). Si e ∩ Q = ∅,
e ⊆ P∖Q y la condición es que algún minimal no unitario divida a e:
exactamente A⁻⁽Q⁾(b). ∎

El Lema 2 del doc 149 es el caso A⁻⁽Q⁾ = 0. El término
Π_{<p(b)} − Π⁽Q⁾ ≤ 0 es el *colchón unitario*: todo lo positivo de A⁻
debe venir de A⁻⁽Q⁾ y superar ese colchón. Verificación numérica
exacta (fracciones): **471/471** elementos con ℛ(b) ≠ ∅ en 4 niveles
(`150_verifica_lemas.py`).

**Lema 4 (residuo solitario).** Si ℛ(b) = {ρ} (un único minimal),
entonces

  A⁻(b) = μ(ρ)/φ(ρ) · ∏_{p ∈ P_{<p(b)}∖ρ} (1 − 1/(p−1)).

*Demostración.* be ∈ U ⟺ ρ | e; la suma sobre e ⊇ ρ factoriza:
μ(ρ)/φ(ρ) por el producto de Möbius sobre los primos restantes. ∎

En particular, si ω(ρ) es par, A⁻(b) > 0 automáticamente, con valor
exacto Π⁽ρ⁾_{<p(b)}/φ(ρ). Verificación: **80/80** exactos. El Lema 4
es la navaja del §3: un solo residuo par solitario *fuerza* A⁻ > 0.

## 3. (α) y (RES-5) son falsas: contraejemplos exactos [T]

La ruta natural hacia (W5) era (α) «A⁻ ≤ 0 en ω ≥ 5» vía (RES-5)
«todo minimal es unitario». Ambas mueren en el mismo nivel.

**Nivel (61, L = 61^4,75 = 302 215 487), |C| = 349, k = 15.** Cuatro
elementos b con ω(b) = 5, b ∉ U, ℛ(b) = {143} (143 = 11·13, par):

| b | primos | A⁻ | A^C | A⁺ | κ♭ |
|---|---|---|---|---|---|
| 8 521 063 | 17,19,23,31,37 | **+1/192** | +0,00003 | 0,15138 | −0,14614 |
| 10 743 949 | 17,19,29,31,37 | **+1/192** | +0,00003 | 0,16221 | −0,15697 |
| 9 442 259 | 17,19,23,31,41 | **+1/192** | +0,00003 | 0,15450 | −0,14926 |
| 9 902 857 | 17,19,23,31,43 | **+1/192** | +0,00003 | 0,15585 | −0,15061 |

El valor A⁻ = 1/192 es el del Lema 4 a mano: P_{<17} = {5,7,11,13},
A⁻ = (1/φ(143))·(1−1/4)(1−1/6) = (1/120)(3/4)(5/6) = 1/192. ∎ (α) es
falsa. Pero κ♭ < 0 con margen ×29: las completaciones A⁺ ≈ 0,15
aplastan el residuo. **El mecanismo real de (W5) no es «A⁻ ≤ 0»:
es «A⁻ > 0 ⇒ A⁺ grande».**

(RES-5) cae con los mismos 4 casos (minimal 143 no unitario) más el
caso del doc 149 en (71, 71^4,5), b = [37,41,43,47,53] con minimal
899 = 29·31 (allí A⁻ = −0,52473 < 0 por dominación unitaria: convive
con 7 minimales unitarios). Total: **5 excepciones en 5 140**
elementos con ω ≥ 5 y b ∉ U sobre 49 niveles; en las otras 5 135,
(RES-5) vale. Y en el estrato donde (α) importaría — A⁺(b) = 0 —
(α) no falla nunca (§4).

## 4. (W5) reducida a (W5-a) ∧ (W5-b) [P]

La reducción es [T] como implicación: κ♭(b) = A⁻ + A^C − A⁺ ≤ 0 para
ω(b) ≥ 5 se sigue de los dos enunciados siguientes, que separan el
estrato sin completaciones del estrato con A⁻ positivo:

**(W5-a)** Si ω(b) ≥ 5 y A⁺_Pc(b) = 0, entonces A⁻(b) + A^C(b) ≤ 0.
**(W5-b)** Si ω(b) ≥ 5 y A⁻(b) > 0, entonces A⁺_Pc(b) ≥ A⁻(b) + A^C(b).

*Evidencia exacta.* Estrato peligroso 𝒟 = {ω ≥ 5, ∉ U, A⁺ = 0}:
**94 elementos en 49 niveles; los 94 tienen A⁻ < 0** (estricto) y
A⁻ + A^C ≤ 0 (73 de ellos con A^C > 0: el signo lo pone A⁻, no la
ausencia de frontera). (W5-b): los únicos 4 casos con A⁻ > 0 en ω ≥ 5
son los del §3, con A⁺/(A⁻ + A^C) ≈ 29. Verificación directa de (W5):
**49 niveles, 23 059 elementos de frontera generados = chequeados,
18 892 con ω ≥ 5, cero con κ♭ > 0** (14 niveles del doc 149 + 35 de
la caza `150_caza_W5.py`: z ∈ {41,43,47,53,59,61}, u ∈ [3, 4,75]).

*Dónde se adelgaza el margen.* El κ♭(ω ≥ 5) máximo medido es
−0,00140, en (47, 12 776 617), b = 741 965 = 5·7·17·29·43, y los 12
mayores comparten el perfil: **ℛ(b) = ∅ (A⁻ = 0), A^C ≈ 10⁻⁵–10⁻³,
A⁺ pequeño pero mayor**. El peligro residual de (W5) no está en 𝒟
sino en la esquina ℛ = ∅ ∧ A⁺ → 0⁺: un elemento sin residuos, sin
completaciones y con A^C > 0 violaría (W5-a). En los datos esa esquina
está vacía: en 𝒟 siempre ℛ(b) ≠ ∅. Una prueba de (W5-a) debería
empezar por ahí: ω(b) ≥ 5 ∧ A⁺(b) = 0 ∧ ℛ(b) = ∅ ⇒ A^C(b) = 0 [H].

*Dato auxiliar [M].* La desigualdad A^C(b) ≤ A⁺_Pc(b) también es falsa
en general (25 violaciones en los 880 elementos ω ≥ 5 ∉ U del doc
149), pero en todas el cociente |A⁻|/(A^C − A⁺) ≥ 3 965: cuando ℛ ≠ ∅
con unitarios, A⁻ aplasta cualquier exceso de frontera. A^C solo manda
cuando ℛ = ∅ — exactamente la esquina anterior.

## 5. (M3): caracterización exacta de los positivos y muerte de la inyección

**La familia positiva 𝒫 [M].** En los 49 niveles hay **329 elementos
con κ♭ > 0. Los 329 cumplen ω(b) = 3 ∧ A⁺_Pc(b) = 0 ∧ b ∉ U.** Dos
especies:

- *Impulsados por residuo* (302): A⁻(b) > 0 — un minimal par (o una
  combinación par del retículo de residuos, vía el Lema 3) supera el
  colchón unitario y A^C.
- *Impulsados por frontera* (27): A⁻(b) ≤ 0; en los ejemplos
  examinados A⁻ = 0 con ℛ(b) = ∅ y κ♭(b) = A^C(b) (p. ej. en
  (43, 521 362): b = 14 911 = 13·31·37, κ♭ = +0,000217 = A^C).

**Autopsia de la inyección b ↦ b·ρ [T sobre los datos].** La idea de
emparejar cada positivo con b·ρ (ρ su minimal par) muere por la
geometría, no por los pesos: solo 10 de los 329 positivos tienen un
ρ par minimal único, y **en los 10 casos b·ρ ∈ U ∖ ∂S** — cae en el
interior (el propio c que atestigua ρ divide a b·ρ), fuera de la
frontera: no aporta masa negativa a E♭. Ningún emparejamiento
elemento a elemento por esta familia puede cerrar (M3); la dominación
es estadística (conteo), no inyectiva.

**Márgenes [M].** En todo nivel con positivos y estrato ω ≥ 5 no
vacío, masa⁻(ω ≥ 5)/masa⁺(ω = 3) ∈ [2,1, 1094]: el mínimo, 2,1×, es
(43, 521 362) con 32 positivos; los demás ≥ 6,8×. El único nivel con
positivos y sin estrato ω ≥ 5 es el degenerado (71, 14 632), y aun
allí E♭ = −6,80·10⁻³ < 0 por los términos ω = 3 negativos: (LOC♭) no
falla en ninguno de los 49 niveles.

**(COUNT) [P] — la forma mínima de (M3).** Para todo nivel de la
serie con estrato ω ≥ 5 no vacío:

  Σ_{b ∈ 𝒫} κ♭(b)/φ(b) ≤ Σ_{b : ω(b) ≥ 5, κ♭(b) < 0} |κ♭(b)|/φ(b),

con 𝒫 caracterizada arriba. Una prueba de (COUNT) necesita una cota
de conteo de 𝒫 por nivel (los positivos exigen tres primos grandes
de Pc sin completaciones: configuraciones raras y contables) contra
una cota inferior de masa del estrato ω ≥ 5. Ninguna de las dos cotas
existe aún; son el siguiente paso exacto.

## 6. Estado final de la línea (LOC♭)

| Enunciado | Etiqueta | Qué falta |
|---|---|---|
| (α), (RES-5) | **falsas [T]** | — (contraejemplos en §3) |
| Lema 3, Lema 4 | **[T]** | — |
| (W5-a) | [P] | probar que en 𝒟, A⁻ + A^C ≤ 0; esquina ℛ = ∅ ∧ A⁺ = 0 identificada |
| (W5-b) | [P] | probar que A⁻ > 0 (minimal par) fuerza completaciones grandes |
| (COUNT) | [P] | cota de conteo de 𝒫 vs cota inferior de masa ω ≥ 5 |
| (W5), (M3) | [P] | se siguen de (W5-a)+(W5-b) y de (COUNT), respectivamente |
| (LOC♭) | [P] | se sigue de (W5) + (M3) (doc 149); uniforme en L sigue abierto (doc 149 §9) |

Honestidad de cierre: **ni (W5) ni (M3) están demostrados.** Lo que
este doc cierra es el *mapa*: dos rutas muertas con contraejemplo
exacto ((α), la inyección), dos herramientas nuevas [T] (Lemas 3–4),
y la obstrucción comprimida a tres lemas pequeños, cada uno con su
esquina peligrosa localizada y medida. Es la forma más pequeña y
exacta que la obstrucción admite con el conocimiento actual.

## 7. Reproducibilidad y contabilidad (regla de la casa)

Scripts (todos en fracciones exactas salvo donde se indica flotante
para imprimir): `150_exploracion.py`, `150_alfa_beta.py`,
`150_residuos_W5.py`, `150_caza_W5.py`, `150_alfa_prima.py`,
`150_M3.py`, `150_verifica_lemas.py`; salidas `salida_doc150_*.txt`.
Maquinaria reutilizada: `149_maquinaria.py` (Nivel/Frontera exactos).

Generados vs chequeados, por cómputo: exploración/alfa_beta/residuos
sobre la malla del doc 149: 7 214 frontera generados = chequeados
(880 con ω ≥ 5 ∉ U); caza: 15 845 generados = chequeados en 35
niveles (13 452 con ω ≥ 5; 4 260 con ω ≥ 5 ∉ U); alfa_prima y M3
recorren los mismos 49 niveles completos sin muestreo. Totales de la
línea: **23 059 elementos de frontera generados = chequeados;
18 892 con ω ≥ 5; 5 140 con ω ≥ 5 y b ∉ U; 329 positivos, todos
caracterizados**. Ninguna muestra fue reducida antes del cálculo.
Nota de proceso: la primera versión de la caza murió por memoria
(el filtro |Pc| ≤ 15 se aplicaba tras construir arrays de 2^|Pc|);
corregido con prefiltro aritmético antes de construir el nivel y
re-ejecutada completa — la salida válida es la de la segunda corrida.
