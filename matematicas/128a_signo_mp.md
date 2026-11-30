# Doc 128a — La ruta con signo: identidad exacta de M − P por familias, los dos cortes de la cancelación de Möbius, y medición del neto

**Errata integrada (doc 129, 2026-11-28): ver 129b_errata128.md.**
**Errata integrada (doc 131, 2026-11-28): ver 131_pnear_negdelta.md.**

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), continuación de los
docs 122a, 123b, 125 y 127.
**Etiquetas:** [T] = teorema, [M] = medición en ventana, [P] = pendiente.

---

## 0. La pregunta

Tras los docs 125–127 la ruta absoluta murió [T]: (OUT-MASS)
absoluta es falsa y la banda alta ES **(NET-LAYER) + (P-MASS)**:
con δ(r) = E_Rem(r) + M(r) − P(r) [T, doc 122a] y E_Rem ≤ 0 [T]
para L/r ≤ 27625, hay que acotar la suma CON SIGNO sobre la capa.
La cancelación M↔P medida en ventana era ~55,8 % (factor pooled
~2,26) [M, doc 122a] — medición, no demostración. Las tres
preguntas de Lumina Chat (aceptación del doc 127):

1. ¿Existe una identidad exacta que agrupe M − P por familias
   de conductores, término a término comparable?
2. ¿Puede demostrarse la cancelación sin depender de promedios
   de ventanas finitas? Si no, ¿dónde deja de ser estructural?
3. [M] ¿Cómo se comporta el neto Σ_capa (M−P)/φ contra Q_c en
   marcos extendidos, comparado con el 0,32 absoluto?

**Veredicto (adelanto).** Identidad exacta: SÍ en forma
agregada [T] — M − P es una suma con signo sobre Out(r)
cuyo neto lejano es cerrado (T_< − Π(r)) y cuyo neto sobre
la capa es una suma de Möbius sobre divisores de n = r·d′
(Identidades A, B, C) — pero NO hay apareamiento término a
término del término dominante: M_near⁽¹⁾ vive en primos y
P_near en ω par, índices disjuntos [T]. La cancelación es
estructural y exacta en el interior (sin cortes, el neto
sería 0 por Möbius) y el neto es idénticamente la suma de
frontera ℬ(L) de dos cortes explícitos; acotar ℬ(L) es el
obstáculo exacto que queda, reformulado como **(NET-CUT)**
[P]. (P-MASS) se parte en (P-FAR) + (P-NEAR) [T la
descomposición]. En ventana extendida (z ≤ 83) el neto vale
≤ 0,093·Q_c en su peor nivel, estable mientras el absoluto
crece (0,3342 en z = 83): apoyo [M] para (NET-LAYER) con
C₁ ~ 0,1, sin demostración. Precisión de alcance (doc 131):
el 0,093 — y el 0,0670 de z = 83 en la §4 — es el máximo
sobre los niveles capados medidos; en el marco completo el
neto alcanza 0,27–0,39·Q_c (doc 131).

## 1. Identidades exactas a nivel de conductor [T]

Fijado r ∈ enum, sea U_r = {d′ libre de cuadrados sobre los
primos permitidos, (d′, r) = 1}, a(d′) = μ(d′)/φ(d′) y
Π(r) = Σ_{d′∈U_r} a(d′) = Π_{p permitido, p∤r}(1 − 1/(p−1))
[T, Euler]. La partición de U_r por pertenencia a los dos
mundos tiene cuatro celdas: **Both** = V⁽ʳ⁾ ∩ V̂⁽ʳ⁾,
**Add** = V⁽ʳ⁾ ∖ V̂⁽ʳ⁾, **Rem** = V̂⁽ʳ⁾ ∖ V⁽ʳ⁾, **Out** = el
resto. Con S = Σ_{Both∪Add} a, Ŝ = Σ_{Both∪Rem} a se tiene
δ(r) = S(r) − Π(r) = −Σ_{Rem} a − Σ_{Out} a, que es la
identidad del doc 122a: δ = E_Rem + M − P.

**Identidad A — parametrización común [T].**
$$M(r) - P(r) \;=\; -\sum_{d' \in \mathrm{Out}(r)} a(d').$$
En efecto, sobre Out vale −a(d′) = +1/φ(d′) si μ(d′) = −1
(eso es M) y −1/φ(d′) si μ(d′) = +1 (eso es −P). M y P no son
dos objetos: son las dos partes por signo de UNA suma con
signo sobre Out(r), con el mismo conjunto de índices y el
mismo peso a(d′). La pregunta (1) queda así reducida a si esa
suma admite una segunda agrupación útil.

**Lejos/cerca: el neto lejano tiene forma cerrada [T].**
Ambos mundos viven dentro de {d′ : r·d′ < L} (V⁽ʳ⁾ exige
r·d′ ∈ V⁺(L), luego r·d′ < L; V̂⁽ʳ⁾ exige d′ ∈ V⁺(L/r),
luego d′ < L/r). Por tanto Out = Far ⊎ Near con
Far = {d′ ∈ U_r : r·d′ ≥ L} (todo elemento lejano es Out) y
Near = {d′ : r·d′ < L} ∖ (V⁽ʳ⁾ ∪ V̂⁽ʳ⁾). Con
T_<(r) = Σ_{d′∈U_r, r·d′<L} a(d′):
$$M_{far}(r) - P_{far}(r) \;=\; -\sum_{d' \in Far} a(d')
\;=\; T_<(r) - \Pi(r) \qquad [T],$$
que coincide con restar las formas cerradas del doc 123b §1.
La parte lejana del neto es una diferencia de dos sumas con
signo sobre conjuntos explícitos: está agrupada y cerrada.

**Identidad B — el neto es un término cerrado menos un
desacuerdo local [T].**
$$M(r) - P(r) \;=\; \bigl(T_<(r) - \Pi(r)\bigr) \;-\;
\mathcal N(r), \qquad
\mathcal N(r) := \sum_{d' \in \mathrm{Near}(r)} a(d').$$
𝒩(r) es el desacuerdo local entre las fibras V⁺(L) y
V⁺(L/r) del doc 123b: no tiene forma cerrada. Por paridad de
ω(d′), 𝒩 = −M_near^{(1)} − M_near^{(ω impar ≥ 3)} +
P_near^{(ω par)}: las dos masas cercanas viven en conjuntos
de índices DISJUNTOS (ω impar contra ω par).

**El término dominante no admite apareamiento [T].** En
conductores primos r = p₀, la pieza dominante de M es
M_near⁽¹⁾(p₀) = Σ_{q ∈ 𝒬(p₀)} 1/(q−1) [T, doc 123b §1], una
suma sobre primos individuales; P no tiene pieza ω = 1
(μ(q) = −1), y su pieza cercana vive en ω par ≥ 2 — en
conductores primos es una doble suma sobre pares
q₁q₂ ∈ Near de 1/((q₁−1)(q₂−1)) sobre la región de
Nathanson λ(q₁q₂) ≥ L/p₀, λ(p₀q₁q₂) ≥ L, p₀q₁q₂ < L [T como
caracterización]. Precisión (doc 131): esta caracterización
por pares vale mientras L/p₀ < 5005, es decir z ≤ 292 en
la capa; para z mayores entran cuádruples en P_near. No existe biyección ni emparejamiento
término a término entre 𝒬(p₀) y esa región de pares: la
cancelación del término dominante, si ocurre, es agregada,
no por parejas. La identidad exacta existe (A y B); el
apareamiento del dominante, no.

## 2. La suma sobre la capa: la cancelación de Möbius y sus dos cortes [T]

**Identidad C — agrupación por familias de productos [T].**
Sumando la Identidad A sobre la capa y sustituyendo
n = r·d′: como (r, d′) = 1 y ambos son libres de cuadrados,
n es libre de cuadrados, φ(r)φ(d′) = φ(n) y
a(d′)/φ(r) = μ(n/r)/φ(n). Además Λ(r, d′) = λ(n): Λ se
define sobre la lista fusionada de r·d′, que es la lista
decreciente de primos de n, y λ (doc 113) es el mismo máximo
sobre esa lista. Con la caracterización del doc 123b §1
(d′ ∈ Out(r) ⟺ rλ(d′) ≥ L ∧ Λ(r,d′) ≥ L):

$$\sum_{r \in \mathrm{capa}} \frac{M(r)-P(r)}{\varphi(r)}
= -\sum_{\substack{n\ \mathrm{libre\ de\ cuadrados}\\
\lambda(n) \ge L}} \frac{1}{\varphi(n)}
\sum_{\substack{r \,|\, n,\ r \in \mathrm{capa}\\
r\,\lambda(n/r) \ge L}} \mu(n/r).$$

La familia de conductores asociada a n es su retículo de
divisores: la suma interna es una suma de Möbius sobre
divisores de n. Si los dos cortes desaparecieran (r sobre
TODOS los divisores, sin la condición rλ(n/r) ≥ L), la suma
interna sería Σ_{d′|n} μ(d′) = [n = 1] = 0 para todo n > 1,
y λ(n) ≥ L excluye n = 1: **el neto sería exactamente 0**.
La cancelación de fondo es, por tanto, estructural y exacta:
es la cancelación de Möbius sobre el retículo de divisores,
no un promedio estadístico.

**Los dos cortes [T].** El neto es exactamente el defecto
de esa suma al imponer:
- **Corte 1 (lado modelo):** r·λ(n/r) ≥ L — excluye los
  pares con d′ = n/r dentro del mundo modelo
  (d′ ∈ V̂⁽ʳ⁾ ⟺ rλ(d′) < L).
- **Corte 2 (la capa misma):** r ∈ capa — u_r ∈ [1, 3/2),
  Π(r) < 1/2, r visible (r ∈ V⁺(L)), V̂⁽ʳ⁾ ≠ {1}.

Equivalentemente, con la suma de Möbius completa igual a 0:
$$\sum_{r \in \mathrm{capa}} \frac{M(r)-P(r)}{\varphi(r)}
\;=\; \mathcal B(L) \;:=\;
\sum_{\lambda(n) \ge L} \frac{1}{\varphi(n)}
\sum_{\substack{r \,|\, n\\ r \notin \mathrm{capa}\ \mathrm{o}\\
r\lambda(n/r) < L}} \mu(n/r) \qquad [T].$$
El neto ES la suma sobre la frontera de los dos cortes.

**Dónde deja de ser estructural (el obstáculo exacto).**
El corte 1 no es una condición sobre n solo, ni sobre r
solo, ni sobre d′ solo: acopla r con λ(d′) — un máximo sobre
las posiciones de Nathanson de d′ — y por eso la suma de
Möbius no puede completarse sin resto. El resto ℬ(L) es una
suma con signo sobre conjuntos delgados de la misma especie
que las ya encontradas en la línea: pares con
r·λ(d′) ≈ L (la frontera del mundo modelo) y conductores
junto a la frontera de la capa en u_r y en Π(r). Ningún
objeto actual de (H2) acota ℬ(L): (FC-2), (FLOW-COMP) y
(SLAB-V′) no hablan del retículo de divisores de n, y el
conteo de la capa murió con (LAYER-COUNT) como ruta
suficiente de la ruta absoluta (doc 125 §1) — aunque aquí
volvería con signo, no en valor absoluto. La cancelación es
estructural en el interior y estadística exactamente en los
dos cortes: ese es el punto, con nombre, donde la pregunta
(2) se detiene hoy.

## 3. (P-MASS) reformulada: la masa μ = +1 no tiene término primo [T]

La descomposición lejos/cerca parte también P, y las dos
piezas son de especies distintas:

**(P-FAR) [P, especie explícita]:**
Σ_{r∈capa} P_far(r)/φ(r) ≤ C₃·Q_c(L), donde
P_far(r) = ½[(B_r − U_<(r)) + (Π(r) − T_<(r))] [T, doc
123b §1] es una suma explícita por conductor — B_r, U_<,
T_<, Π(r) se calculan sin tocar ninguna fibra — del mismo
tipo contable que (LAYER-COUNT), pero ya no como condición
suficiente de un blanco falso: es una pieza del blanco
verdadero.

**(P-NEAR) [P]:** Σ_{r∈capa} P_near(r)/φ(r) ≤ C₄·Q_c(L),
donde P_near vive solo en ω(d′) par ≥ 2 [T]: **P no tiene
pieza ω = 1** — ningún primo suelto alimenta la masa μ = +1
cercana. En conductores primos es la doble suma sobre pares
de la §1. Es decir: la pieza de (P-MASS) que podría
cancelar al término dominante de M no comparte su
indexación; y la pieza que sí tiene forma cerrada es la
lejana, que en ventana carga solo el 7–18 % de M [M, doc
123b §1] y cuya contrapartida en P es del mismo orden.

**(P-MASS) ⟺ (P-FAR) + (P-NEAR) [T la descomposición].**
La reformulación no cierra ninguna de las dos, pero separa
lo contable (lejos, sumas explícitas) de lo genuinamente
nuevo (cerca, pares de Nathanson): cualquier demostración
de (P-MASS) tiene que ganar en (P-NEAR) sin ayuda de una
ventana de primos.

## 4. Medición de control [M]

Marcos consistentes del doc 123b §3 (D = z⁵, y = z^{10/3},
cap = 4 niveles cerca de u_L = 2, más el nivel grande
z⁵//5), con la misma maquinaria: las anclas del absoluto se
reproducen exactas (max SM/Q_c = 0,1956 / 0,3152 / 0,1955 /
0,2089 / 0,2598), lo que valida la comparabilidad. Para
z = 83, solo los niveles capados (el nivel grande nunca
gana [doc 123b]). Snet = Σ_capa (M−P)/φ por nivel.

| z | max SM/Q_c | max SP/Q_c | max Snet/Q_c (nivel) | SP/SM pooled | Snet/SM pooled |
|---|---|---|---|---|---|
| 37 | 0,1956 | 0,1097 | 0,0933 (L=1286) | 0,517 | 0,483 |
| 53 | 0,3152 | 0,2285 | 0,0867 (L=2585) | 0,756 | 0,244 |
| 61 | 0,1955 | 0,1500 | 0,0557 (L=3926) | 0,741 | 0,259 |
| 67 | 0,2089 | 0,1493 | 0,0681 (L=4573) | 0,694 | 0,306 |
| 71 | 0,2598 | 0,2114 | 0,0719 (L=4707) | 0,759 | 0,241 |
| 83 | 0,3342 | 0,2986 | 0,0670 (L=6081) | 0,840 | 0,160 |

Precisión (errata, doc 129): la cifra 0,0670 de z = 83 es
el máximo sobre los cuatro niveles capados, no una
exploración global de los niveles del marco.

**Lectura.**
- El neto en su nivel peor vale 0,056–0,093 de Q_c en todo
  z medido, siempre positivo y **sin tendencia de
  crecimiento**, mientras el absoluto alcanza en z = 83 un
  nuevo máximo de ventana (0,3342 > 0,3152), coherente con
  su divergencia ~ log z [T, doc 125a]. Neto y absoluto ya
  se comportan distinto dentro de la ventana.
- Contra el 0,32 absoluto de referencia: el neto es entre
  2,1 y 5,0 veces menor al comparar máximos del mismo z
  (cociente |Snet|/SM ∈ [0,20, 0,48]).
- La fracción de cancelación pooled SP/SM crece en la
  ventana (0,52 → 0,84) y la fracción neta pooled cae
  (0,48 → 0,16). Es compatible con una cancelación que se
  refuerza, pero log z solo recorre 3,61 → 4,42: la ventana
  no distingue «constante C₁ ≈ 0,1» de un crecimiento más
  lento que el del absoluto. Apoyo [M] para (NET-LAYER) con
  C₁ ~ 0,1; demostración, ninguna.
- Chequeos de las identidades: Identidad B y formas
  cerradas lejanas por instancia, error ≤ 2,4·10⁻¹⁵ (K0) y
  ≤ 6,4·10⁻¹⁴ sobre todas las instancias de K2/K3;
  Identidad C verificada en z = 37 (4 niveles) con las
  sumas de Möbius completas exactamente 0 en enteros, las
  sumas incluidas idénticas a la acumulación por pares
  (diferencia 0) y |ℬ(L) − Snet| ≤ 4,2·10⁻¹⁷ (K1;
  salvedad: las sumas ponderadas se comparan en flotante,
  solo las sumas internas de Möbius son exactas en enteros).

## 5. Veredicto y enunciados reformulados

**Pregunta (1): identidad exacta — SÍ, en forma agregada
[T]; apareamiento del dominante — NO [T].** M − P es una
sola suma con signo sobre Out(r) (Identidad A); su parte
lejana es una diferencia cerrada T_< − Π(r) y el resto es el
desacuerdo cercano 𝒩 (Identidad B); sobre la capa, el neto
es una suma de Möbius sobre el retículo de divisores de
n = r·d′ (Identidad C). Pero el término dominante
M_near⁽¹⁾(p₀) = Σ_{q∈𝒬(p₀)} 1/(q−1) no tiene socio en P:
índices disjuntos (primos contra ω par). No hay telescopio
ni biyección que cancele el dominante por parejas.

**Pregunta (2): la cancelación es estructural en el
interior y estadística exactamente en dos cortes [T la
localización].** Sin cortes, la Identidad C da neto = 0
exacto: la cancelación de fondo es la de Möbius, no un
promedio. El neto es *idénticamente* la suma de frontera
ℬ(L) de los cortes r·λ(n/r) ≥ L (lado modelo) y r ∈ capa.
El obstáculo exacto X: ℬ(L) es una suma con signo sobre
conjuntos delgados — pares con r·λ(d′) ≈ L y conductores
junto a la frontera de la capa — de la especie Mertens, y
ningún objeto actual de (H2) la acota. Demostrar la cota
uniforme del neto SIN pasar por ℬ(L) requeriría completar
la suma de Möbius a través de un corte que acopla r con
λ(d′): ahí, con nombre propio, la cancelación deja de ser
estructural.

**(NET-CUT) [P] — reformulación de (NET-LAYER):**
ℬ(L) ≤ C₁·Q_c(L) para todo L ∈ ℒ_A, con ℬ(L) la suma de
frontera explícita de la §2. Se tiene ℬ(L) =
Σ_capa (M−P)/φ exactamente [T]; (NET-LAYER) se sigue de
(NET-CUT) en el rango E_Rem ≤ 0 [T, L/r ≤ 27625], y el
recíproco exigiría una cota inferior de Σ_capa E_Rem/φ,
que es territorio de (EREM-SIGN).

**(P-MASS) = (P-FAR) + (P-NEAR) [P]** (§3; la
descomposición es [T]): lo contable separado de lo nuevo.

**Pregunta (3) [M]:** el neto se comporta como ≤ C·Q_c
con C ≈ 0,093 en el peor nivel medido (z ≤ 83) — entre
2,1 y 5,0 veces mejor que el absoluto al mismo z, y
estable mientras el absoluto crece. (NET-LAYER) tiene hoy
su primer apoyo de ventana extendida con constante ~0,1;
sigue [P].

Inventario de (H2) tras esta sección: (FC-2); banda alta =
**(NET-CUT)** [la frontera de los dos cortes] + **(P-FAR)**
+ **(P-NEAR)** + **(EREM-SIGN)**; (BAND-LOW-NONDEG);
(SLAB-V′) con familia (POS) y estrato 5 [T]. **Goldbach
permanece abierto.**

## 6. Reproducibilidad

Script `128a_signo_mp.py` (solo stdlib; importa la maquinaria
de los docs 110/120a/123b sin tocarla), salida
`salida_doc128a_local.txt`. PASS completo (K0–K3) en
83 s + 75 s: K0 identidades por instancia (error
≤ 2,4·10⁻¹⁵); K1 Identidad C en z = 37 con sumas de Möbius
enteras exactas; K2 marcos extendidos con las anclas del
doc 123b reproducidas exactas; K3 estiramiento a z = 83
(sin el nivel grande). Nota de proceso: una primera
ejecución con z = 83 y el nivel grande incluido no terminó
en 20 min (coste de la maquinaria a ese nivel); el marco
capado de K3 es el que carga los máximos en todo z ≤ 71.
