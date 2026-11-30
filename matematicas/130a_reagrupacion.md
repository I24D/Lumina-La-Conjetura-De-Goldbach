# Doc 130a — Reagrupación de EXT-FAR por el complemento d″:
# ¿una identidad exacta en la variable dual?

**Fecha:** 2026-11-28. **Línea:** UNIF-U / (H2), continuación de
los docs 128a (Identidad C) y 129a (descomposición de ℬ(L)).
**Pregunta fijada por la auditoría de Lumina Chat al doc 129:**
«¿Podemos transformar la suma externa lejana en una suma sobre
complementos pequeños y obtener una identidad exacta que
permita cancelar o acotar la contribución de los extremos?»

**Veredicto (adelanto).** La transformación SÍ existe y es
exacta [T]: EXT-FAR(κ) = Σ_{d″} a(d″)·F_κ(d″), con
a(d″) = μ(d″)/φ(d″) y F_κ(d″) ≥ 0 una suma de conteo explícita
sobre la fibra de d″. Pero la identidad exacta que CANCELA no
existe en esta agrupación [T]: dentro de cada fibra todos los
pesos son positivos — el signo de Möbius vive entero en la
variable externa d″ — y la pieza extrema no se cancela con
EXT-FAR ni término a término ni fibra a fibra [T]. Sobre el
soporte, la medición corrige la intuición en un punto clave:
la rama «ρ₁ bajo» del teorema de soporte de la §3 es VACÍA en
ventana (0,0 % de la masa); la masa lejana vive en la rama
(lado G, ρ₁ > κ) — conductores grandes con ρ₁ por ENCIMA del
corte 1 — y sus complementos son pequeños como enteros
(73 % con d″ ≤ z a κ = 2) pero con λ(d″) grande (44 % con
λ(d″) ≥ L), que es exactamente lo que empuja ρ₁ sobre κ. La
cancelación que queda es de tipo Mertens sobre d″
(oscilación de μ(d″) contra masas positivas F_κ(d″)), no
algebraica. Identidad parcial con residuo caracterizado; la
cancelación de los extremos sigue viviendo en la agrupación
por n (Id. C), no en la dual.

## 0. Notación y definición de EXT-FAR

Se fijan los marcos del doc 129a (K0): z ∈ {37, 53, 61} y los
15 niveles (z, L) de `frame_levels` más L = z⁵//5. En cada
nivel: capa = capa(z, L) de la serie; 𝒩(L) = {n libres de
cuadrados : λ(n) ≥ L, n con un divisor en capa}; para n ∈ 𝒩(L)
y r′ | n, d″ := n/r′ y ρ₁(r′, n) := r′·λ(d″)/L;
u(x) := log(L/x)/log z; du(r′) := dist(u(r′), [1, 3/2)).

**Definición (EXT-FAR, criterio κ del doc 129a §3/K2).**
Para κ ∈ {3/2, 2, 4} (κ = 2 es el primario, el de la cifra
99,4 % del 129a), EXT-FAR(κ) es el conjunto de pares (n, r′)
con n ∈ 𝒩(L), r′ | n, r′ ∉ capa, 1 < r′ < n (externo no
extremo), y κ-lejano:

  ρ₁(r′, n) ∉ [κ⁻¹, κ]   y   z^{du(r′)} > κ.

Su suma es FAR(κ) := Σ_{(n,r′) ∈ EXT-FAR(κ)} μ(d″)/φ(n) — la
«pieza κ-lejana» de ℬ_ext^{ne} del doc 129a.

## 1. Reescritura exacta: la suma sobre complementos [T]

Como n es libre de cuadrados, (r′, d″) = 1 y
φ(n) = φ(r′)·φ(d″). Intercambiar el orden de suma en FAR(κ)
— suma externa sobre el complemento d″, suma interna sobre
los r′ con n/r′ = d″ — da la identidad exacta

  FAR(κ) = Σ_{d″} a(d″) · F_κ(d″),
  a(d″) := μ(d″)/φ(d″),
  F_κ(d″) := Σ_{r′ ∈ A_κ(d″)} 1/φ(r′),

donde la fibra A_κ(d″) queda caracterizada sin ambigüedad:
r′ ∈ A_κ(d″) si y solo si

  (C1) r′ libre de cuadrados, (r′, d″) = 1, r′ > 1
       (r′ < n es automático: d″ ≥ 2 porque r′ < n);
  (C2) r′ ∉ capa;
  (C3) n := r′·d″ ∈ 𝒩(L): λ(r′d″) ≥ L y r′d″ tiene un
       divisor en capa;
  (C4) ρ₁ ∉ [κ⁻¹, κ], que a d″ fijo es condición solo
       sobre r′: r′ ∉ [L/(κ·λ(d″)), κL/λ(d″)];
  (C5) z^{du(r′)} > κ, condición solo sobre r′:
       r′ > κL/z  o  r′ < L/(κ·z^{3/2}).

La suma interna NO es una suma de Möbius sobre un intervalo
de divisores ni una función de conteo de la fibra en forma
cerrada: es la suma de los pesos positivos 1/φ(r′) sobre el
conjunto A_κ(d″) definido por (C1)–(C5). No se ha encontrado
— y por la §2 no puede existir — una forma cerrada que la
anule o la evalúe sin enumerar la fibra: F_κ(d″) depende de
la posición de d″ frente a la capa vía (C3), que acopla r′
con d″ a través de los divisores de r′d″.

**Fibra completa.** Si se retiran solo los cortes lejanos
(C4)–(C5), la fibra completa F(d″) := Σ_{r′ : (C1)–(C3)}
1/φ(r′) reagrupa ℬ_ext^{ne} entero, exactamente:

  Σ_{d″} a(d″)·F(d″) = ℬ_ext^{ne}   [T, reindexación].

EXT-FAR es la parte de esta suma sobre las subfibras
A_κ(d″) ⊊ fibra completa; el residuo en la variable d″ es,
fibra a fibra, a(d″)·(F(d″) − F_κ(d″)) = la pieza κ-cercana
reagrupada. La frontera en d″ no es un conjunto de valores
de d″: es, dentro de cada fibra, el corte (C4)–(C5) sobre r′.

## 2. No hay identidad de Möbius dentro de la fibra [T]

**Positividad [T].** F_κ(d″) ≥ 0 siempre, y F_κ(d″) > 0 si y
solo si A_κ(d″) ≠ ∅; igual para la fibra completa F(d″).
Todo el signo de la suma reagrupada reside en el factor
externo a(d″) = μ(d″)/φ(d″).

**Por qué la Id. C no desciende a las fibras.** La
cancelación de la serie es la identidad de Möbius a n fijo:
Σ_{d | n} μ(d) = [n = 1] = 0 (doc 128a, Id. C). En la
agrupación por n, la fibra de n contiene TODOS los
complementos d | n con sus signos μ(d), y se anula. En la
agrupación dual por d″, la fibra de d″ mezcla pares de
muchos n distintos y el peso interno 1/φ(r′) no lleva ningún
μ(r′): no hay nada que cancelar dentro de la fibra. La
«cancelación por pares» del 128a en la variable dual no
existe: el par natural (r′, d″) ↔ (d″, r′) no preserva la
suma, porque la condición de capa y el corte ρ₁ no son
simétricos en r′ ↔ d″ (la capa es una condición sobre r′;
ρ₁ pesa r′·λ(d″), no d″·λ(r′)).

**Consecuencia [T].** Ninguna parte de EXT-FAR es una fibra
completa que se anule: la parte de fibra completa de la
reagrupación es ℬ_ext^{ne} entero (§1), que no es 0 — es la
pieza negativa que cancela a los extremos en la agrupación
por n (doc 129a §2). En la variable d″, la cancelación solo
puede venir de la oscilación de μ(d″) entre fibras contra
las masas positivas F_κ(d″): una cancelación de tipo
Mertens sobre d″, analítica y no algebraica. Toda cota
futura de FAR(κ) por esta vía necesita o bien variación
lenta de F_κ(d″) en d″ (no demostrada; F_κ depende de λ(d″)
y de (C3)), o bien una cota absoluta
|FAR(κ)| ≤ Σ_{d″ ∈ sop} F_κ(d″)/φ(d″) sobre el soporte de
la §3 — que es la masa absoluta de EXT-FAR, medida en el
doc 129a en 2,54/2,15/1,51 unidades crudas pooled
(κ = 3/2, 2, 4): no pequeña contra Q_c. La reagrupación, por
sí sola, no acota: reorganiza el obstáculo en la variable
donde la medición dice que vive (d″ pequeño), y lo deja en
forma Σ a(d″)F_κ(d″) con F_κ ≥ 0 explícita.

## 3. Soporte: el teorema, su rama vacía, y dónde vive d″ de verdad [T] + [M]

**Teorema [T].** Sea (n, r′) ∈ EXT-FAR(κ) del lado de
conductores grandes, u(r′) < 1 − log κ/log z (equivalentemente
r′ > κL/z), con ρ₁ < κ⁻¹ (equivalentemente
r′ < L/(κ·λ(d″))). Entonces λ(d″) < z/κ².
*Demostración.* κL/z < r′ < L/(κλ(d″)) obliga
κλ(d″) < z/κ. ∎
Simétricamente, del lado de conductores pequeños
(u(r′) > 3/2 + log κ/log z) con ρ₁ > κ se fuerza
λ(d″) > κ²·z^{3/2}.

**La rama del teorema es vacía en ventana [M].** Reparto de
la masa absoluta de EXT-FAR(κ) en las cuatro combinaciones
lado × ρ₁ (pooled, 15 niveles; masa total 2,5413 / 2,1525 /
1,5118 para κ = 3/2, 2, 4 — idénticas a las del doc 129a K2,
lo que valida el conjunto EXT-FAR término a término):

  κ = 2:  (G, ρ₁ < 1/2) = 0,0000 · (G, ρ₁ > 2) = 2,1391
          (P, ρ₁ < 1/2) = 0,0002 · (P, ρ₁ > 2) = 0,0131.

Es decir: el 99,4 % de la masa lejana está en la combinación
(G, ρ₁ > κ) — la opuesta a la del teorema — y la combinación
del teorema carga 0,0000. El teorema es correcto pero no
describe el soporte real; la masa con λ(d″) < z/κ² es 0,0 %
para los tres κ (medición suplementaria). La otra rama con
contenido, (P, ρ₁ > κ), es el 0,6 % y sí cumple su
conclusión λ(d″) > κ²z^{3/2}.

**El soporte real [M]** (medición suplementaria,
130a_supl.py; cobertura declarada: z = 37 ×5 niveles,
z = 53 ×5, z = 61 capados L = 3450, 3926; generados =
chequeados en esos niveles; masa lejana en ellos a κ = 2:
1,7215 de los 2,1525 pooled). A κ = 2:

  d″ ≤ z: 73,0 % · d″ ≤ z^{3/2}: 90,5 % · d″ ≤ z²: 97,3 %
  d″ ≤ z³: 99,8 % · d″ < r′: 89,5 % · λ(d″) ≥ L: 44,1 %.

(a κ = 3/2 y 4 el perfil es el mismo: 69–73 % con d″ ≤ z,
97 % con d″ ≤ z², 44–45 % con λ(d″) ≥ L.) El complemento de
la pieza lejana ES pequeño como entero — pocas fibras,
d″ ≤ z² en el 97 % de la masa — pero su λ es grande, y esa
es la causa mecánica de que ρ₁ caiga sobre el corte: la
imagen correcta del soporte no es «λ(d″) pequeño» sino
«d″ pequeño con λ(d″) grande». Para la vía de cota esto es
mejor y peor a la vez: mejor, porque las fibras relevantes
son pocas y explícitas (d″ ≤ z²); peor, porque F_κ(d″) no
hereda ninguna pequeñez de λ(d″).

## 4. Conexión con los extremos: fibras compartidas, cancelación ninguna [T] + [M]

La pieza extrema por n es (1 + μ(n))/φ(n) (doc 129a §2 [T]),
suma de dos términos que en la agrupación por d″ caen en
sitios distintos:

  - el término r′ = n, μ(1)/φ(n) = 1/φ(n), vive en la fibra
    d″ = 1: contribuye G₁ := Σ_{n ∈ 𝒩(L)} 1/φ(n), con
    a(1) = +1 — ninguna oscilación de Möbius toca jamás esta
    pieza en la agrupación dual; es una suma positiva pura;
  - el término r′ = 1, μ(n)/φ(n), vive en la fibra d″ = n:
    contribuye a(n)·1, presente si y solo si n ∈ 𝒩(L).

EXT-FAR vive en fibras d″ ≥ 2 con r′ > 1. Por tanto:

**Fibras compartidas [T].** Una fibra d″ ≥ 2 contiene a la
vez un término extremo (el de r′ = 1, si d″ ∈ 𝒩(L)) y
términos de EXT-FAR (si A_κ(d″) ≠ ∅) exactamente cuando
d″ ∈ 𝒩(L) ∩ sop(A_κ). Dentro de una fibra compartida, el
término extremo vale a(d″)·1 y los lejanos a(d″)·F_κ(d″),
con F_κ(d″) ≥ 0: **mismo factor de signo a(d″), masas que se
suman — cancelación término a término o por fibra entre
EXT-EXT y EXT-FAR es imposible en esta agrupación** [T].
La cancelación extremos ↔ no-extremos medida en el doc 129a
(−0,18…−0,51·Q_c contra +0,24…+0,61·Q_c) es un fenómeno de
la agrupación por n: cada n aporta su suma de Möbius casi
completa, y al reagrupar por d″ los divisores de cada n se
dispersan por todas las fibras. La reagrupación dual, en
consecuencia, NO da una identidad que cancele ni acote la
contribución de los extremos: la aísla parcialmente (la
fibra d″ = 1 es exactamente G₁ ≥ 0) y dispersa el resto.

**Medición [M]** (script, §5): la fibra d″ = 1 aísla una
parte principal de los extremos: G₁/Q_c = 0,18–0,47 en los
niveles capados (z = 37: 0,185–0,280; z = 53: 0,278–0,466;
z = 61: 0,323), frente a ℬ_ext^{ext}/Q_c = 0,24–0,61 en los
mismos niveles: G₁ es el 60–78 % de la pieza extrema, una
suma positiva pura sin socio de cancelación en la agrupación
dual. Fibras compartidas a κ = 2 (pooled sobre niveles):
159 727 fibras d″ ≥ 2 contienen a la vez el término extremo
de r′ = 1 y términos lejanos; la masa lejana dentro de ellas
es 0,2428 (el 11,3 % de la masa lejana pooled 2,1525) y su
combinado con signo Σ a(d″)(1 + F₂(d″)) = +0,4772 en
unidades crudas sumadas — se suman, no se cancelan, como
exige el [T] de arriba.

## 5. Verificación exacta (script 130a_reagrupacion.py)

En los 15 niveles del doc 129a, con fracciones exactas:
generados = todos los n ∈ 𝒩(L) y todos sus términos externos
no extremos; chequeados = los mismos (la clasificación κ se
aplica término a término, sin muestreo). Chequeos:
(K1) FAR(κ) directo = Σ_{d″} a(d″)F_κ(d″) reagrupado, con
diferencia racional exactamente 0, para κ ∈ {3/2, 2, 4};
(K2) Σ_{d″} a(d″)F(d″) = ℬ_ext^{ne} exacto (fibra completa);
(K3) F(d″) > 0 en toda fibra completa no vacía (la «fibra
completa que suma 0» no existe); (K4) G₁ + Σ_{n ∈ 𝒩(L)}
μ(n)/φ(n) = ℬ_ext^{ext} exacto. Resultados: **PASS en los 15
niveles** — K1, K2, K3, K4 verdaderos en todos; 71 186 055
términos externos no extremos generados = chequeados
(sin muestreo); fibras completas no vacías por nivel:
508–32 766, todas con F(d″) > 0. FAR(κ) con signo, pooled
como cociente de sumas sobre los 15 niveles: −0,1632
(κ = 3/2), −0,1617 (κ = 2), −0,1138 (κ = 4) en unidades de
Q_c; por nivel capado, FAR(2)/Q_c ∈ [−0,31, −0,13]. La
distribución de d″ de la §3 viene del script auxiliar
130a_supl.py (bloque suplementario en la salida). Tiempo de
la corrida principal: 1827 s.

## 6. Veredicto

**Identidad parcial con residuo caracterizado.** Respuesta a
la pregunta de la auditoría, por partes: transformar la suma
lejana en una suma sobre complementos pequeños, SÍ — forma
exacta FAR(κ) = Σ_{d″} a(d″)F_κ(d″) [T], con soporte
dominante en complementos pequeños como enteros (73 % con
d″ ≤ z y 97 % con d″ ≤ z² a κ = 2) aunque de λ(d″) grande
[M]; identidad exacta que cancele o acote los extremos, NO
— imposible dentro de la agrupación [T, §§2 y 4]: la
cancelación de los extremos es intrínseca a la agrupación
por n, y en la variable dual el residuo queda caracterizado
como Σ_{d″} a(d″)F_κ(d″) con F_κ ≥ 0 explícita por
(C1)–(C5), cuya única vía de cota es la oscilación de
Mertens en d″ o el control directo de las fibras pequeñas
d″ ≤ z², pocas y explícitas. Goldbach no queda demostrado;
(NET-CUT′) no se resuelve en este doc.
