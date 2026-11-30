# Doc 134 — El término principal predicho de ℬ_ext/Q_c
# desde la familia 𝒢 bajo la ley conjeturada

**Fecha:** 2026-11-29. **Línea:** UNIF-U / (H2), continuación
de los docs 118a, 129a, 130a, 131, 133 y del segundo informe
de Claude Code ((EXT-NET)/(NEG-δ) a escala).
**Naturaleza:** derivación teórica desde Mertens y las
definiciones de la serie, con la ley de Lumina Chat como
hipótesis [P]; una verificación numérica pequeña (§1).
**Etiquetas:** [T] = derivado paso a paso; [M] = medición
citada; [P] = pendiente/conjetural; [P-cond] = consecuencia
condicional de la ley conjeturada, no teorema de la serie.

## 0. Objetivo

Por el doc 133 §0, identidad [T] (∗):

  ℬ_ext/Q_c = Σ_{r ∈ capa} (δ(r)/Π(r)) · g(r)/M_full,
  g(r) = ∏_{p|r} 1/(p−2),   M_full(z) → M_∞ ≈ 1,16182.

La pregunta «¿por qué crece el neto medido?» se convierte
así en «¿qué término principal produce cada familia bajo
su ley de δ/Π?». Este doc calcula el de 𝒢 = {r = qp}
bajo la **ley conjeturada de Lumina Chat [P]**:

  δ(qp)/Π(qp) ≈ log((5/9)/x_p) + o(1),
  x_p := log p/log z ∈ (1/6, 5/9),

y lo confronta con la medición de Claude Code [M]:
máx ℬ_ext/Q_c = 0,39 (z = 151) → 0,6323 (z = 1009,
exacto) → 0,9775 (z = 15601, niveles propios); ajuste del
máximo 0,138·ln z − 0,33 (R² = 0,83); aporte atribuido a
𝒢: 0 → 0,15 (z = 1009) → 0,33 (z = 15601) → 0,41
(z = 25013). Punto de control de la identidad (∗) en
z = 53: Σ_capa g/M_full = 0,556912 [M, informe CC],
reproducido exactamente en mi contraste del doc 133.

Si la predicción reproduce el aporte medido de 𝒢, la ley
y el mecanismo (masa g × ley logarítmica) quedan
mutuamente sostenidos. Si el total medido excede lo que
𝒢 puede dar, la diferencia tiene que vivir en otra parte
— y este doc la acota (§3).

## 1. La masa g sobre 𝒢 por rebanadas de x_p [T]

Para r = qp, g(qp) = 1/((q−2)(p−2)). A q fijo, la masa de
la rebanada x_p ∈ [a, b] ⊂ (1/6, 5/9) es

  (1/(q−2)) · Σ_{z^a < p < z^b} 1/(p−2).

**Lema de rebanada [T, vía Mertens].**
Σ_{z^a < p < z^b} 1/(p−2) = ln(b/a) + o(1).
*Derivación:* Σ_{p < x} 1/p = ln ln x + M (Mertens);
1/(p−2) = 1/p + O(1/p²) y Σ_p 1/p² converge, luego
Σ_{p<x} 1/(p−2) = ln ln x + M′ + o(1) con M′ constante.
Restando en x = z^b y x = z^a:
ln ln(z^b) − ln ln(z^a) = ln(b·ln z) − ln(a·ln z)
= ln(b/a). ∎

*Verificación numérica (pequeña):* z = 10⁶, [a,b] =
[1/6, 5/9]: suma directa sobre primos = 1,19666 frente a
ln(10/3) = 1,20397; el o(1) vale −0,0073 a ese z. ✔

En forma diferencial (d ln ln p = dx/x con x = x_p), la
densidad de masa de 𝒢 en x es

  [ Σ_q 1/(q−2) ] · (1/x) dx,

con la constante de q explícita para los q del encargo
de medición: q ∈ {5, 7, 11, 13}:

  Σ_{q ∈ {5,7,11,13}} 1/(q−2)
    = 1/3 + 1/5 + 1/9 + 1/11 = 364/495 = 0,73535…

(solo q = 5: 1/3 = 0,33333). La cola q > 13,
Σ_{13 < q} 1/(q−2), diverge como ln ln sobre su rango —
su peso efectivo depende de hasta dónde llega q en la
capa a cada nivel; la §3 usa la medición para acotar ese
rango efectivo. Nótese que la masa total de la ventana
completa [1/6, 5/9] por q fijo es ln(10/3) = 1,20397:
la misma constante del forzamiento del doc 133 §0.

## 2. El término principal predicho [P-cond]

Sustituyendo la ley [P] en (∗) y usando la densidad de
la §1, el aporte de 𝒢 al cociente es, a q en un conjunto
finito fijo,

  aporte_𝒢(z) ≈ [ Σ_q 1/(q−2) ] · I / M_full(z),
  I := ∫_{1/6}^{5/9} log((5/9)/x) · dx/x.

**La integral en cerrado [T].** Con u = log((5/9)/x),
du = −dx/x; x = 1/6 ↦ u = log(10/3), x = 5/9 ↦ u = 0:

  I = ∫_0^{log(10/3)} u du = ½·log²(10/3) = 0,72478…

**M_full(z) [T, doc 133 §0].** M_full no crece:
M_full(z) → M_∞ ∈ [1,16181601, 1,16182763] (doc 118a).
Por tanto la forma funcional predicha es una **constante**
— ni ln z, ni ln ln z, ni (ln ln z)²: la divergencia
ln ln z de la masa bruta de 𝒢 del doc 133 §0 vive en el
cofactor libre de la cota inferior allí usada, no en la
suma pesada por la ley sobre la ventana x_p ∈ (1/6, 5/9),
cuya masa por q es el ln(10/3) finito de la §1.

**El número [P-cond].** Con q ∈ {5, 7, 11, 13}:

  aporte_𝒢 → (364/495) · 0,72478 / 1,16182 = 0,4587.

Solo q = 5: (1/3)·0,72478/1,16182 = 0,2079. La media de
la ley pesada por la densidad 1/x es I/ln(10/3) =
0,6019 — coherente con las medias medidas de δ/Π sobre
la familia (0,44–0,71 [M, CC]; 0,523 → 0,658 para q = 5
[M, Lumina Chat, exacta a z = 1009]), y los valores
puntuales de la ley (log(5/3) = 0,511 en x = 1/3;
log(10/3) = 1,204 en x = 1/6; → 0 en x → 5/9) cubren el
rango observado sin tensión.

## 3. Confrontación con la medición [M] — qué cuadra y qué no

**El aporte de 𝒢: cuadra en tamaño y en dirección.**
Medido: 0,15 (z = 1009) → 0,33 (z = 15601) → 0,41
(z = 25013). Predicho [P-cond]: constante 0,4587 como
límite, alcanzado desde abajo si los o(1) de Mertens y
de la ley son negativos a z finito (la rebanada de la §1
ya muestra o(1) = −0,007 a z = 10⁶, y las medias de
Lumina a q = 5 crecen hacia la zona de la ley). La
ventana actual NO distingue «constante 0,46 alcanzada
desde abajo» de «crecimiento lento tipo ln ln z»: el
propio informe de CC declara ln y ln ln indistinguibles
en su ajuste del máximo, y lo mismo vale aquí.

**El total: 𝒢 no basta — falta ≈ la mitad.** El máximo
medido llega a 0,9775 (z = 15601) y su ajuste es
0,138·ln z − 0,33, creciente. Bajo la ley, 𝒢 con q fijo
aporta una constante ≈ 0,46: **el crecimiento del máximo
no puede venir de 𝒢(q fijo)** [P-cond]. Candidatos para
la diferencia, en orden de plausibilidad estructural:

  (i) **La población de q creciente:** si a los niveles
      que maximizan, q recorre primos hasta Q(z), el
      factor Σ_q 1/(q−2) ≈ 0,7354 + (ln ln Q − ln ln 13)
      crece y el aporte pasa a 0,6238·Σ_q^{ef}. Para
      reproducir ≈ 0,98 haría falta Σ_q^{ef} ≈ 1,57,
      i.e. ln ln Q ≈ 1,78, Q ≈ e^{e^{1,78}} ≈ 370 —
      plausible en ventana. Es el candidato que mejor
      casa con un ajuste tipo ln ln disfrazado de ln en
      ventana corta.
  (ii) **Conductores con ω(r) ≥ 3** (5·7·p y superiores):
      CC los ve cargar parte de δ < 0 a u_L ≈ 2,3; su
      contribución positiva al máximo no está separada.
  (iii) **Primos a niveles bajos** (u_L ≈ 1,67–1,88):
      cargaban el máximo en la ventana del doc 131
      (0,2656–0,3895); su ley propia no es la de 𝒢.
  (iv) **ℬ^resto (u(r′) ≥ 1)**, que en niveles capados
      pasa a positivo y crece (+0,09 → +0,51 a z = 601
      [M, CC]): es una pieza de ℬ_ext^{ne}, no de la capa
      en (∗) — recordatorio de que el máximo mezcla dos
      descomposiciones.

**Lo que la ventana no decide:** ln frente a ln ln
(declarado por CC), ni constante-desde-abajo frente a
ln ln lento para el aporte de 𝒢. Lo que sí decide ya:
bajo la ley, 𝒢(q fijo) satura; cualquier crecimiento
ilimitado del neto tiene que venir de (i)–(iv).

## 4. La medición que discrimina: el aporte por rebanadas

El test exacto no es el aporte total de 𝒢 sino su
**perfil por rebanadas de x_p**. Predicción [P-cond]:
para cada rebanada [a, b] ⊂ (1/6, 5/9) y q fijo,

  aporte_𝒢([a,b]; z) → [ Σ_q 1/(q−2) ] / M_∞ ·
      ∫_a^b log((5/9)/x)·dx/x
    = [ Σ_q 1/(q−2) ] / M_∞ ·
      ½·[ log²((5/9)/a) − log²((5/9)/b) ].

En particular el perfil es decreciente en x, se anula al
acercarse a b = 5/9, y la razón entre dos rebanadas es
independiente de z y de q. **Encargo discriminante para
la medición (Claude Code):** entregar ℬ_ext/Q_c
descompuesto por rebanadas de x_{q₁} del primo mayor de
cada conductor compuesto de la capa (p. ej. [1/6, 1/4],
[1/4, 1/3], [1/3, 4/9], [4/9, 5/9]), separando ω = 2 de
ω ≥ 3 y registrando el Q(z) efectivo (el mayor q con
masa no despreciable). Tres veredictos posibles:
(a) el perfil sigue ½[log²((5/9)/a) − log²((5/9)/b)] y
satura ⇒ la ley y el mecanismo quedan sostenidos y el
crecimiento del total es de los candidatos (i)–(iv);
(b) el perfil crece en alguna rebanada con z ⇒ la ley
falla ahí — localizar en qué x; (c) el perfil de ω = 2
satura pero el de ω ≥ 3 crece ⇒ el frente se mueve a
ω ≥ 3 y (TRUNC-G) debe reformularse por ω.

## 5. Estado

(EXT-NET) sigue [P] con evidencia en contra; este doc no
la resuelve ni la refuta. Lo que hace: convierte el
crecimiento medido en una predicción teórica comprobable
— bajo la ley de Lumina [P], 𝒢 con q fijo aporta una
constante ≈ 0,46 (no un crecimiento), con perfil por
rebanadas en forma cerrada ½·Δlog²; el exceso medido del
total (→ 0,98) queda asignado a candidatos nombrados
(§3), cada uno medible por separado (§4). Los lemas
(TRUNC-G-MAIN)/(TRUNC-G-TAIL) del doc 133 no cambian:
este cálculo es el término principal que (TRUNC-G-MAIN)
tendría que producir desde el anillo A_q(q₁) — y su
forma, una integral de Mertens log², es exactamente la
que un anillo entre dos presupuestos L/(pq₁) y L/(qpq₁)
produce al sumar sobre q₁. Inventario (H2) sin cambios.

*Goldbach fuerte sigue abierta. Nada en este doc es un
teorema sobre (EXT-NET): la §2 y sus consecuencias son
condicionales a la ley conjeturada [P].*
