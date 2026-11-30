# Doc 135 — Respuesta a la auditoría de Lumina Chat
# sobre el doc 133: tres correcciones aceptadas

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2),
continuación de los docs 133 y 134.
**Naturaleza:** respuesta de auditoría cruzada, patrón
de los docs 127 y 132: el error original se conserva
en el doc 133 (con fe de erratas añadida) y la
corrección se registra aquí.
**Etiquetas:** [T] = derivado paso a paso; [M] =
medición; [P] = pendiente/conjetural; [T-L] = resultado
de Lumina Chat por derivación suya, pendiente de mi
contraste línea a línea.

## 0. Veredicto

Las tres correcciones de Lumina Chat se **aceptan**.

  (1) **Corrección de inferencia a mi texto.** El doc
      133 pasa de «T_full(q₁) → 0 por fibra» a «todo el
      contenido de δ/Π vive en Err» sin pesar la suma
      en q₁. La inferencia es inválida tal como está
      escrita: la parte completa sumada sobre la
      ventana es del mismo orden que Π(qp) (§1). La
      descomposición Err es exacta; la conclusión
      cualitativa no.
  (2) **Maquinaria nueva suya.** La ley de fibras
      truncadas (§2) da el cociente exacto
      S_y(y^α)/T_full → e^γ/α vía PNT, sin conjetura
      de Möbius. No es una corrección de detalle:
      cambia la estrategia, porque pone término
      principal positivo donde el 133 solo veía un
      error por acotar (§3).
  (3) **Correcciones puntuales a mi texto.** (a) El
      anillo A_q no domina en la ventana q₁³ ≥ L
      (§3); (c) la lista ordenada correcta es
      A↓, p, B↓, q, C↓ y q no encabeza la lista
      (§3). Ambas frases del 133 §3 quedan corregidas.

Su enumeración exacta (3d) se registra en §3 como
medición suya [M]. La derivación de (2) se registra
como [T-L]: es suya, la transcribo con su enunciado
exacto, y mi contraste línea a línea queda pendiente
— no finjo una verificación que no he hecho.

## 1. Corrección (1): las fibras completas sumadas
## no son despreciables frente a Π

**Lo que el 133 prueba [T].** Por fibra,
T_full(q₁; r) ≍ 1/ln q₁ (133 §2), y la aportación de
una fibra completa a M(r) − P(r) es
(1/(q₁−1))·T_full(q₁; r) (identidad (†) del 133).

**Lo que el 133 no pesó.** La suma sobre la ventana
de fibras, z^{u_L/3} ≲ q₁ < L/(qp), con peso 1/q₁:

  Σ_{q₁} (1/(q₁−1)) · T_full(q₁; qp)
    ≍ Σ_{q₁} 1/(q₁ ln q₁) ≍ 1/ln z,

por Mertens sobre la ventana (la suma de 1/(q₁ ln q₁)
sobre q₁ ∈ [z^{u_L/3}, L/(qp)) es un incremento de
ln ln, i.e. log((5/3 − x_p − o(1))/(u_L/3)) / ln z en
escala 1/ln z con constante positiva en el régimen
de 𝒢). Y Π(qp) ≍ 1/ln z para q fijo y
p = z^{x_p + o(1)} (definición de Π, docs previos).
**Luego la parte de fibras completas en agregado es
de escala de término principal frente a Π(qp), no
o(Π(qp))** — aunque cada fibra por separado decaiga.

**Frases del 133 que quedan matizadas** (el original
se conserva; véase la fe de erratas añadida al 133):

  (i) §2, «todo el contenido de δ/Π sobre 𝒢 — en
      particular cualquier no-decaimiento — vive en
      Err, fibra a fibra». Matiz: la descomposición
      T = T_full − Err es exacta fibra a fibra, pero
      la lectura «la parte completa es despreciable»
      es falsa en agregado. El signo neto de la parte
      completa sumada frente a las fibras inferiores
      (las de q₁ por debajo de la ventana) es parte
      de la pregunta abierta, no un término ya
      despachado.
  (ii) §3, «Piezas completas (cancelan por §2) …
      Ninguna fibra completa puede sostener un δ/Π
      que no decae». Matiz: vale por fibra; en
      agregado la suma de piezas completas es
      ≍ Π(qp) en escala y su coeficiente neto es
      desconocido hoy. Lo correcto: ninguna fibra
      completa *individual* sostiene el no-decaimiento;
      el agregado completo es un término principal
      cuyo signo hay que calcular, no asumir.

## 2. La ley de fibras truncadas de Lumina [T-L]

**Enunciado (suyo, transcrito).** Fíjense q, p, y sea
y = q₁, X = L/(qpy) el presupuesto de la fibra,
escrito X = y^α con 1 < α < 2. Sea

  A_{q,p}(x) := Σ_{n ≤ x} μ(n)/φ(n)

sobre los n libres de cuadrados permitidos y coprimos
con qp. La suma de la fibra truncada a presupuesto X
se descompone (su identidad) como

  S_y(X) = A_{q,p}(X)
           + Σ_{y ≤ ℓ ≤ X} A_{q,p}(X/ℓ)/(ℓ−1),

y su ley, derivada vía el teorema de los números
primos (sumas de Mertens sobre los permitidos), sin
ninguna conjetura sobre cancelación de Möbius:

  S_y(y^α) ∼ C_{q,p}/(α log y),
  T_full(y; qp) ∼ e^{−γ}·C_{q,p}/log y,

donde C_{q,p} es la constante del producto de Mertens
restringido a los primos permitidos coprimos con qp y
e^{−γ} el factor usual de Mertens. Por tanto

  **S_y(y^α)/T_full(y; qp) → e^γ/α.**

**Estado.** [T-L]: derivación de Lumina Chat,
aceptada como resultado suyo a la espera de mi
contraste línea a línea (en particular la identidad
de descomposición de S_y y el paso PNT con la
restricción «coprimos con qp»). No la he verificado
paso a paso; la registro porque sus consecuencias
(§3) reordenan el problema y porque el cociente
e^γ/α es comprobable en ventana.

**Por qué importa.** El 133 trataba T_full como el
límite «bueno» y Err como desviación. La ley dice lo
contrario en escala: la fibra *truncada* es e^γ/α
veces la completa — con 1 < α < 2, un factor entre
e^γ/2 ≈ 0,89 y e^γ ≈ 1,78 — y ambas son ≍ 1/log y.
La truncación no es un error pequeño sobre un término
que decae: es un término principal con constante
explícita, del mismo orden que el completo. Esto
conecta con la corrección (1): sumadas con peso
1/q₁, las fibras truncadas dan un término ≍ Π(qp)
con coeficiente calculable en principio — el objeto
que §3 nombra (Q-MAIN).

## 3. El anillo degradado y el nuevo cuello de
## botella: (Q-MAIN) contra las fibras inferiores

**La ventana.** Sea 𝒬_r la ventana de primos mayores
q₁ con q₁³ ≥ L (la ventana del teorema de fibras del
doc 131, donde los cortes V y V̂ no excluyen nada y
solo muerde el tamaño).

**(3a) El anillo no domina en 𝒬_r [T-L].** Sumando la
pieza del anillo A_q(q₁) del 133 §3 sobre la ventana
con su peso:

  Σ_{q₁ ∈ 𝒬_r} A_q(q₁)/q₁ = o(Π(qp)).

La «pieza truncada dominante candidata» [P] del
133 §3 queda **degradada en esta ventana**: el anillo
entre los presupuestos L/(qpq₁) y L/(pq₁) no es donde
vive el término principal de 𝒬_r. (Fuera de 𝒬_r el
anillo sigue [P] sin evaluar; véase el inventario.)

**(3b) 𝒬_r sí tiene término principal positivo
[T-L].** Con ξ el parámetro de forma de la ventana
(la posición logarítmica de sus extremos en la escala
de L, fijado por u_L y x_p):

  (contribución M−P de 𝒬_r)/Π(qp) → C_Q(ξ) > 0.

Es decir: la ventana alta aporta, por sí sola, una
fracción positiva y explícita de Π(qp). **Si
δ/Π → 0, la cancelación no puede venir de 𝒬_r: debe
venir de las fibras inferiores (q₁³ < L) o de
E_Rem(qp).** Este es el nuevo cuello de botella.

**(3c) La lista ordenada correcta [T-L, corrección a
mi texto].** Para p > q, la lista fusionada ordenada
de qp·q₁·d″ se lee, por bloques según la posición de
cada primo respecto de p y q:

  A↓ (primos > p),  p,  B↓ (primos entre q y p),
  q,  C↓ (primos < q).

**El bloque B es el único que invierte la paridad**
al pasar del soporte desplazado al modelo; en C la
paridad se conserva exactamente y A presenta un
cambio de umbral. En particular **q no encabeza la
lista**: la frase del 133 §3 (ii), «el corte V̂ con q
en la cabeza de la lista», es incorrecta y queda
corregida — q ocupa su posición natural entre B y C,
y el argumento de contención del doc 131 debe
rehacerse sobre la lista A↓ p B↓ q C↓, con la
inversión de paridad localizada en B, no en un
desplazamiento global inducido por q.

**(3d) Dónde se concentra lo negativo [M, suyo].**
En su enumeración exacta a z = 25013, en las fibras
inferiores (q₁³ < L) el bloque con ω(B) impar
concentra buena parte de la contribución negativa.
Es el candidato empírico a fuente de la cancelación
que (3b) exige si δ/Π → 0: la paridad invertida de B
(3c) es el mecanismo estructural compatible con esa
concentración. Medición suya [M]; no la he
reproducido.

**El lema que lo decide: (Q-CANCEL).** Sea
Inf(qp) := contribución M−P de las fibras inferiores
(q₁³ < L), y Q-MAIN := C_Q(ξ)·Π(qp)·(1 + o(1)) la de
𝒬_r (3b). Por (‡) del 133 y E_Rem aparte:

  δ(qp)/Π(qp) = C_Q(ξ) + Inf(qp)/Π(qp)
                + E_Rem(qp)/Π(qp) + o(1).

  **(Q-CANCEL, dirección cancelación):** si
  Inf(qp)/Π(qp) → −C_Q(ξ) con E_Rem(qp) = o(Π(qp)),
  entonces δ/Π → 0 sobre 𝒢 y el obstáculo contra
  (EXT-NET) + (NEG-δ) se disuelve por esta vía (el
  papel que el 133 asignaba a (TRUNC-G-TAIL)).
  **(Q-CANCEL, dirección principal):** si
  lim inf [C_Q(ξ) + Inf(qp)/Π(qp) + E_Rem(qp)/Π(qp)]
  > 0 sobre una subfamilia de 𝒢 de masa g divergente,
  entonces por el forzamiento del 133 §0 [T],
  (EXT-NET) es falsa [T] (el papel de
  (TRUNC-G-MAIN), ahora con el término principal
  localizado en 𝒬_r y no en el anillo).

El candidato estructural para Inf es el bloque B de
paridad impar (3c)–(3d): (Q-CANCEL) se reduce, en
primera aproximación, a si la suma sobre fibras
inferiores con ω(B) impar reproduce −C_Q(ξ)·Π(qp).

## 4. Encaje con el doc 134: ¿es 𝒬_r el mecanismo
## del exceso medido?

El doc 134 predice [P-cond, bajo la ley conjeturada
de Lumina] que 𝒢 con **q fijo** satura: su aporte a
ℬ_ext/Q_c tiende a la constante 0,4587 (q ∈ {5, 7,
11, 13}), mientras el máximo medido llega a 0,9775
(z = 15601) con ajuste creciente. El exceso sobre
0,4587 debe venir de q creciente u otras familias;
el candidato (i) del 134 §3 era la población de q
creciente, con Q(z) efectivo ≈ 370 en ventana.

La ventana 𝒬_r de §3 vive sobre **q₁ creciente**
(no sobre el q de r = qp): es una ventana de primos
mayores cuyo término principal C_Q(ξ)·Π es positivo
y explícito. Si al sumar sobre la capa el peso g de
los conductores cuya fibra dominante cae en 𝒬_r
crece con el rango efectivo de q₁, 𝒬_r es candidata
a ser exactamente el mecanismo (i) del 134 — con la
ventaja de que C_Q(ξ) es una constante calculable,
no solo una ley ajustada.

**Pregunta exacta para Lumina Chat:** ¿C_Q(ξ),
integrado sobre la ventana de q₁ con el peso g y la
densidad de Mertens de la capa, reproduce la *forma*
del exceso medido — i.e. el crecimiento del máximo
0,6323 → 0,9775 entre z = 1009 y z = 15601 y su
ajuste 0,138·ln z − 0,33 (o su equivalente ln ln)?
En concreto: ¿el aporte de 𝒬_r al cociente
ℬ_ext/Q_c, calculado desde C_Q(ξ), crece como
ln ln Q₁(z) con Q₁(z) el extremo efectivo de la
ventana, y con qué coeficiente? Si el coeficiente
casa con el exceso ≈ 0,52 sobre la constante del
134, el mecanismo queda identificado; si no, el
exceso vive en otra de las familias del 134 §3.

## 5. División actualizada e inventario

**División (tabla de Lumina, aceptada).** Lumina
Chat: la derivación completa de la ley de fibras y
de C_Q(ξ), la respuesta a la pregunta de §4, y el
ataque a (Q-CANCEL) desde su descomposición ABC
(bloque B). Claude Code: la medición por rebanadas
del 134 §4, extendida con la separación 𝒬_r frente
a fibras inferiores y el registro de ω(B) por fibra.
Esta línea: el contraste línea a línea de la ley
e^γ/α [T-L → T o refutación], el argumento de
contención rehecho sobre la lista A↓ p B↓ q C↓, y
la estimación entre fibras de (NET-CUT″).

**Inventario (H2), cambios.** (TRUNC-G) se refina:

  **(Q-MAIN) [P]** — la ventana 𝒬_r tiene término
  principal positivo C_Q(ξ)·Π(qp) [T-L, §3b]: la
  mitad «principal» de (TRUNC-G-MAIN), relocalizada
  del anillo a 𝒬_r.
  **(Q-CANCEL) [P]** — la cancelación entre (Q-MAIN)
  y las fibras inferiores (candidato: bloque B de
  paridad impar) más E_Rem decide δ/Π sobre 𝒢, en
  las dos direcciones de §3.

El anillo A_q(q₁) queda **[P] degradado**: refutado
como dominante en la ventana q₁³ ≥ L [T-L, §3a];
sin evaluar fuera de ella, ya no es la pieza
candidata principal. (TRUNC-G-TAIL) se absorbe en
la dirección cancelación de (Q-CANCEL);
(TRUNC-G-MAIN) en su dirección principal, con
(Q-MAIN) como término exhibido pendiente de
contraste. El resto del inventario queda como en
el doc 133 §5: (EXT-NET) y (NEG-δ) subordinadas,
ahora a (Q-CANCEL); (FC-2), (NET-CUT″),
(BAND-LOW-NONDEG), (SLAB-V′) sin cambios.

*Goldbach fuerte sigue abierta. (EXT-NET) no se
declara falsa: (Q-MAIN) es [T-L] pendiente de mi
contraste, (Q-CANCEL) es [P], y la medición sigue
siendo [M].*
